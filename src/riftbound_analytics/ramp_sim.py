"""Monte Carlo estimate: chance of having >= 7 and >= 8 runes at the start of turn 3
for Riftbound Nasus ramp decklists.

Rules modelled:

- Opening hand: 4 cards; up to 2 may go to the bottom and 2 replacements are drawn.
- Every player draws 1 card every turn, including turn 1.
- Runes: the first player channels 2 on turn 1, the second player 3; 2 per turn afterwards.
- Ramp (+1 rune):
  * Find Your Center: cost 3, no unit needed, draws 1.
  * Retreat: cost 1, needs a unit on board (may be played the same turn) and RETURNS
    that unit to hand.
  * Life from Stone: cost 1, needs a READY unit (on board since a previous turn), draws 1.
- Ripper's Bay: Retreat ramps +2 when it returns a READY unit. Only active when going first.
- Cheap units: Steel Paws (1), Scuttle Crab (2), Lonely Poro (2), Ravenbloom Student (2),
  Strigian Oracle (2; its Predict when exhausted is not modelled).
  Scuttle Crab draws 1 when played (again if replayed after Retreat).
  Lonely Poro does NOT draw when played; it draws 1 only when it dies alone.
- Discipline: cost 2, needs ANY unit on board (yours, or an enemy one once the opponent
  has had a turn), draws 1.
- Stupefy: cost 1, needs an enemy unit (assumed once the opponent has had a turn), draws 1.
- Opponent removal: between your turn 1 and turn 2, with probability ``removal_rate`` the
  opponent removes one random unit of yours.
- Ramp runes enter exhausted, so they are usable from the next turn.
- Energy Conduit (gear, cost 3) counts as one extra "effective rune" from the next turn on.

Not modelled: Discipline used as protection, Defy, board fights, scoring. The mulligan
follows a fixed heuristic, and each turn's play is chosen by an exhaustive search over
action sequences (memoised).
"""

from __future__ import annotations

import random
from collections.abc import Mapping
from dataclasses import dataclass
from functools import cache

TYPES = ("steel", "scuttle", "poro", "raven", "retreat", "lfs", "fyc", "disc", "stup",
         "oracle", "conduit")
IDX = {t: i for i, t in enumerate(TYPES)}
UNIT_TYPES = ("steel", "scuttle", "poro", "raven", "oracle")
UIDX = {u: i for i, u in enumerate(UNIT_TYPES)}
COST = {"steel": 1, "scuttle": 2, "poro": 2, "raven": 2,
        "retreat": 1, "lfs": 1, "fyc": 3, "disc": 2, "stup": 1, "oracle": 2, "conduit": 3}
UNITS = frozenset(UNIT_TYPES)
DRAWERS = frozenset({"scuttle", "lfs", "fyc", "disc", "stup"})  # cards that draw when played
DECK_SIZE = 39  # 40-card main deck minus the Champion (starts outside the deck)
BLANK = "blank"
DEFAULT_SEED = 20261201

# Search scores: ramp dominates, then ending the turn with a unit, then cards drawn.
RAMP, DRAW, UNIT_END, UNIT_EACH = 1000, 10, 100, 5

Action = tuple[str, ...]
Counts = tuple[int, ...]


@dataclass(frozen=True)
class RampDeck:
    """Card-type counts for the simulation; everything else in the deck is a blank."""

    counts: Mapping[str, int]
    ripper_in_deck: bool

    def __post_init__(self) -> None:
        unknown = set(self.counts) - set(TYPES)
        if unknown:
            raise ValueError(f"unknown card types: {sorted(unknown)}")
        if sum(self.counts.values()) > DECK_SIZE:
            raise ValueError(f"more than {DECK_SIZE} cards")


_BUDAPEST = {"scuttle": 3, "poro": 3, "steel": 3, "raven": 0,
             "retreat": 3, "lfs": 3, "fyc": 3, "disc": 3, "stup": 0}

# The ten configurations from the Nasus report (section 6).
NASUS_DECKS: dict[str, RampDeck] = {
    "Recommended (Budapest + RB)": RampDeck(_BUDAPEST, True),
    "Budapest (6th, 17th)": RampDeck(_BUDAPEST, False),
    "Budapest Convergence (6th)": RampDeck(
        {"scuttle": 3, "poro": 3, "steel": 3, "raven": 0,
         "retreat": 2, "lfs": 3, "fyc": 3, "disc": 1, "stup": 0}, False),
    "Budapest Qingdao (10th)": RampDeck(
        {"scuttle": 3, "poro": 3, "steel": 3, "raven": 0,
         "retreat": 3, "lfs": 2, "fyc": 3, "disc": 3, "stup": 0, "conduit": 1}, True),
    "Shanghai (1st, 16th)": RampDeck(
        {"scuttle": 3, "poro": 0, "steel": 3, "raven": 3,
         "retreat": 3, "lfs": 1, "fyc": 3, "disc": 3, "stup": 2}, True),
    "Shanghai Guangzhou (15th)": RampDeck(
        {"scuttle": 2, "poro": 0, "steel": 3, "raven": 3,
         "retreat": 3, "lfs": 0, "fyc": 3, "disc": 3, "stup": 3}, True),
    "Shanghai Convergence (10th)": RampDeck(
        {"scuttle": 3, "poro": 0, "steel": 3, "raven": 3,
         "retreat": 3, "lfs": 0, "fyc": 3, "disc": 3, "stup": 3}, True),
    "Shanghai Qingdao (12th)": RampDeck(
        {"scuttle": 3, "poro": 0, "steel": 3, "raven": 1, "oracle": 2,
         "retreat": 2, "lfs": 2, "fyc": 3, "disc": 3, "stup": 2}, True),
    "Classic (8th, 13th, 3rd Conv.)": RampDeck(
        {"scuttle": 3, "poro": 2, "steel": 0, "raven": 3,
         "retreat": 0, "lfs": 1, "fyc": 3, "disc": 3, "stup": 3}, False),
    # 42nd Budapest: unknown cards (Premonition, Emperor's Divide, Last Stand) are blanks.
    "Heron (42nd Budapest)": RampDeck(
        {"scuttle": 3, "poro": 0, "steel": 2, "raven": 0,
         "retreat": 3, "lfs": 0, "fyc": 3, "disc": 3, "stup": 0}, True),
}


def _sub(t: Counts, i: int, d: int) -> Counts:
    lst = list(t)
    lst[i] += d
    return tuple(lst)


@cache
def plan(hand: Counts, energy: int, ready: Counts, fresh: Counts,
         ripper: bool, stup_ok: bool) -> tuple[int, Action | None]:
    """Search action sequences for this turn. Returns (value, first_action)."""
    on_board = sum(ready) + sum(fresh)
    best_v = (UNIT_END if on_board else 0) + UNIT_EACH * on_board
    best_a: Action | None = None

    def consider(v: int, a: Action) -> None:
        nonlocal best_v, best_a
        if v > best_v:
            best_v, best_a = v, a

    def nxt(h: Counts, e: int, r: Counts, f: Counts) -> int:
        return plan(h, e, r, f, ripper, stup_ok)[0]

    for u in UNIT_TYPES:
        if hand[IDX[u]] and energy >= COST[u]:
            v = (DRAW if u in DRAWERS else 0) + nxt(
                _sub(hand, IDX[u], -1), energy - COST[u], ready, _sub(fresh, UIDX[u], 1))
            consider(v, ("unit", u))

    if hand[IDX["retreat"]] and energy >= 1:
        base = _sub(hand, IDX["retreat"], -1)
        for u in UNIT_TYPES:
            h = _sub(base, IDX[u], 1)
            if ready[UIDX[u]]:
                gain = 2 if ripper else 1
                consider(gain * RAMP + nxt(h, energy - 1, _sub(ready, UIDX[u], -1), fresh),
                         ("retreat", u, "ready"))
            if fresh[UIDX[u]]:
                consider(RAMP + nxt(h, energy - 1, ready, _sub(fresh, UIDX[u], -1)),
                         ("retreat", u, "fresh"))

    if hand[IDX["lfs"]] and energy >= 1 and sum(ready):
        consider(RAMP + DRAW + nxt(_sub(hand, IDX["lfs"], -1), energy - 1, ready, fresh),
                 ("lfs",))
    if hand[IDX["fyc"]] and energy >= 3:
        consider(RAMP + DRAW + nxt(_sub(hand, IDX["fyc"], -1), energy - 3, ready, fresh),
                 ("fyc",))
    if hand[IDX["conduit"]] and energy >= 3:
        consider(RAMP + nxt(_sub(hand, IDX["conduit"], -1), energy - 3, ready, fresh),
                 ("conduit",))
    if hand[IDX["disc"]] and energy >= 2 and (on_board or stup_ok):
        consider(DRAW + nxt(_sub(hand, IDX["disc"], -1), energy - 2, ready, fresh), ("disc",))
    if hand[IDX["stup"]] and energy >= 1 and stup_ok:
        consider(DRAW + nxt(_sub(hand, IDX["stup"], -1), energy - 1, ready, fresh), ("stup",))

    return best_v, best_a


def card_value(card: str, has_unit: bool, ripper: bool) -> int:
    """Mulligan heuristic: how much a card in the opening hand is worth keeping."""
    if card in UNITS:
        return 8
    if card == "fyc":
        return 7
    if card == "conduit":
        return 5
    if card == "retreat":
        return (9 if ripper else 7) if has_unit else (6 if ripper else 5)
    if card == "lfs":
        return 6 if has_unit else 4
    if card in ("disc", "stup"):
        return 2
    return 0


def play_game(counts: Mapping[str, int], ripper: bool, on_play: bool,
              rng: random.Random, removal_rate: float) -> int:
    """Play turns 1-2 and return the runes available at the start of turn 3."""
    deck = [t for t, n in counts.items() for _ in range(n)]
    deck += [BLANK] * (DECK_SIZE - len(deck))
    rng.shuffle(deck)
    opening, library = deck[:4], deck[4:]
    top = 0

    # Mulligan: bottom up to 2 low-value cards (extra units count as low value).
    has_unit = any(c in UNITS for c in opening)
    vals: list[int] = []
    unit_seen = False
    for c in opening:
        v = card_value(c, has_unit, ripper)
        if c in UNITS:
            v = 4 if unit_seen else v
            unit_seen = True
        vals.append(v)
    order = sorted(range(4), key=lambda k: vals[k])
    to_bottom = [k for k in order if vals[k] < 5][:2]
    for k in sorted(to_bottom, reverse=True):
        library.append(opening.pop(k))
    for _ in to_bottom:
        opening.append(library[top])
        top += 1

    hand = [0] * len(TYPES)
    for c in opening:
        if c != BLANK:
            hand[IDX[c]] += 1

    def draw() -> None:
        nonlocal top
        c = library[top]
        top += 1
        if c != BLANK:
            hand[IDX[c]] += 1

    runes = 0
    ready = [0] * len(UNIT_TYPES)
    fresh = [0] * len(UNIT_TYPES)
    for turn in (1, 2):
        if turn == 2 and removal_rate and rng.random() < removal_rate:
            pool = [u for u in UNIT_TYPES for _ in range(fresh[UIDX[u]] + ready[UIDX[u]])]
            if pool:
                u = rng.choice(pool)
                if fresh[UIDX[u]]:
                    fresh[UIDX[u]] -= 1
                else:
                    ready[UIDX[u]] -= 1
                if u == "poro":
                    draw()
        runes += (2 if on_play else 3) if turn == 1 else 2
        ready = [r + f for r, f in zip(ready, fresh, strict=True)]
        fresh = [0] * len(UNIT_TYPES)
        draw()
        energy = runes
        stup_ok = (not on_play) or turn >= 2
        while True:
            _, a = plan(tuple(hand), energy, tuple(ready), tuple(fresh), ripper, stup_ok)
            if a is None:
                break
            kind = a[0]
            if kind == "unit":
                u = a[1]
                hand[IDX[u]] -= 1
                energy -= COST[u]
                fresh[UIDX[u]] += 1
                if u in DRAWERS:
                    draw()
            elif kind == "retreat":
                u, pool_name = a[1], a[2]
                hand[IDX["retreat"]] -= 1
                hand[IDX[u]] += 1
                energy -= 1
                (ready if pool_name == "ready" else fresh)[UIDX[u]] -= 1
                runes += 2 if (ripper and pool_name == "ready") else 1
            elif kind == "conduit":  # +1 effective rune (Energy only), no draw
                hand[IDX[kind]] -= 1
                energy -= COST[kind]
                runes += 1
            else:  # lfs, fyc, disc, stup
                hand[IDX[kind]] -= 1
                energy -= COST[kind]
                if kind in ("lfs", "fyc"):
                    runes += 1
                draw()
    return runes + 2  # channel at the start of turn 3


@dataclass(frozen=True)
class RampResult:
    """Probabilities of reaching 7+ / 8+ runes on turn 3, going first and second."""

    first_7: float
    first_8: float
    second_7: float
    second_8: float


def simulate(deck: RampDeck, games: int, removal_rate: float = 0.0,
             seed: int = DEFAULT_SEED) -> RampResult:
    if games < 1:
        raise ValueError("games must be >= 1")
    row: list[float] = []
    for on_play in (True, False):
        # Same seed for both seats, exactly as in the original report.
        rng = random.Random(seed)
        ripper = deck.ripper_in_deck and on_play
        res = [play_game(deck.counts, ripper, on_play, rng, removal_rate) for _ in range(games)]
        row += [sum(r >= 7 for r in res) / games, sum(r >= 8 for r in res) / games]
    return RampResult(*row)
