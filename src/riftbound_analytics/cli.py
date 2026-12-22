"""Command-line entry point.

    riftbound-analytics usage --decks data/nasus/decks.json --weighting tiered
    riftbound-analytics usage --html saved_pages/*.html --top 30
    riftbound-analytics validate --decks data/nasus/decks.json
    riftbound-analytics ramp --games 100000 --removal 0 0.25 0.5
"""

from __future__ import annotations

import argparse
import logging
import sys
from collections.abc import Sequence
from pathlib import Path

from riftbound_analytics.models import Deck, load_decks
from riftbound_analytics.parsing import ParseError, parse_deck_file
from riftbound_analytics.ramp_sim import DEFAULT_SEED, NASUS_DECKS, simulate
from riftbound_analytics.report import ramp_markdown, usage_markdown
from riftbound_analytics.usage import card_usage
from riftbound_analytics.validation import validate
from riftbound_analytics.weighting import SCHEMES

log = logging.getLogger("riftbound_analytics")


def _load(args: argparse.Namespace) -> list[Deck]:
    decks: list[Deck] = []
    if args.decks:
        decks += load_decks(args.decks)
    for path in args.html or ():
        try:
            decks.append(parse_deck_file(path))
        except ParseError as err:
            # One unreadable page should not sink the whole analysis.
            log.warning("skipped page: %s", err)
    if not decks:
        raise SystemExit("no decks loaded: pass --decks FILE.json and/or --html PAGE.html ...")
    return decks


def _cmd_usage(args: argparse.Namespace) -> int:
    decks = _load(args)
    report = card_usage(decks, SCHEMES[args.weighting])
    print(usage_markdown(decks, report, top=args.top, per_deck=not args.compact))
    return 0


def _cmd_validate(args: argparse.Namespace) -> int:
    problems = validate(_load(args))
    for name, items in problems.items():
        for item in items:
            print(f"{name}: {item}")
    if not problems:
        print("all decklists follow the deckbuilding rules")
    return 1 if problems else 0


def _cmd_ramp(args: argparse.Namespace) -> int:
    for rate in args.removal:
        results = {name: simulate(deck, args.games, rate, args.seed)
                   for name, deck in NASUS_DECKS.items()}
        print(ramp_markdown(results, args.games, rate, args.seed))
        print()
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="riftbound-analytics", description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    def add_sources(p: argparse.ArgumentParser) -> None:
        p.add_argument("--decks", type=Path, help="JSON file with decklists")
        p.add_argument("--html", type=Path, nargs="+", help="saved riftdecks.com deck pages")

    usage = sub.add_parser("usage", help="weighted card-usage table")
    add_sources(usage)
    usage.add_argument("--weighting", choices=sorted(SCHEMES), default="reciprocal")
    usage.add_argument("--top", type=int, help="only the first N cards")
    usage.add_argument("--compact", action="store_true", help="omit the per-deck columns")
    usage.set_defaults(func=_cmd_usage)

    check = sub.add_parser("validate", help="check deckbuilding rules")
    add_sources(check)
    check.set_defaults(func=_cmd_validate)

    ramp = sub.add_parser("ramp", help="Monte Carlo turn-3 rune simulation (Nasus decks)")
    ramp.add_argument("--games", type=int, default=100_000)
    ramp.add_argument("--removal", type=float, nargs="+", default=[0.0, 0.25, 0.5])
    ramp.add_argument("--seed", type=int, default=DEFAULT_SEED)
    ramp.set_defaults(func=_cmd_ramp)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s",
                        stream=sys.stderr)
    args = build_parser().parse_args(argv)
    code: int = args.func(args)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
