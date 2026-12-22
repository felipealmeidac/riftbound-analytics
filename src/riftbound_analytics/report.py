"""Render analysis results as Markdown tables."""

from __future__ import annotations

from collections.abc import Sequence

from riftbound_analytics.models import Deck
from riftbound_analytics.ramp_sim import RampResult
from riftbound_analytics.usage import UsageReport, battlefield_presence


def _cell(deck: Deck, card: str) -> str:
    m, s = deck.main.get(card, 0), deck.side.get(card, 0)
    if not m and not s:
        return "–"
    return f"{m}+{s}" if s else str(m)


def usage_markdown(decks: Sequence[Deck], report: UsageReport, top: int | None = None,
                   per_deck: bool = True) -> str:
    """Card table: one column per deck (``main+side``), then the weighted aggregates."""
    lines = []
    deck_cols = [f"{d.name} ({w:.2f}pt)" for d, w in zip(decks, report.weights, strict=True)]
    head = ["Card", *(deck_cols if per_deck else []), "Avg Main", "Avg Side", "Presence", "Decks"]
    lines.append("| " + " | ".join(head) + " |")
    lines.append("|" + "---|" * len(head))
    for row in report.cards[:top]:
        cells = [_cell(d, row.card) for d in decks] if per_deck else []
        lines.append(
            "| " + " | ".join([row.card, *cells, f"{row.avg_main:.1f}", f"{row.avg_side:.1f}",
                               f"{row.presence:.0%}", f"{row.decks}/{len(decks)}"]) + " |"
        )
    lines.append("")
    lines.append(f"Total weight: {report.total_weight:.2f}")

    bfs = battlefield_presence(decks, report.weights)
    if bfs:
        lines += ["", "| Battlefield | Weighted presence |", "|---|---|"]
        lines += [f"| {b} | {p:.0%} |" for b, p in bfs]

    runes = [(w, d.runes) for w, d in zip(report.weights, decks, strict=True) if d.runes]
    if len(runes) == len(decks):
        calm = sum(w * r[0] for w, r in runes) / report.total_weight
        lines += ["", f"Weighted runes: Calm {calm:.2f} / Mind {12 - calm:.2f}"]
    return "\n".join(lines)


def ramp_markdown(results: dict[str, RampResult], games: int, removal_rate: float,
                  seed: int) -> str:
    lines = [
        f"Opponent removal {removal_rate:.0%} · {games:,} games per cell · seed {seed}",
        "",
        "| Deck | 1st ≥7 | 1st ≥8 | 2nd ≥7 | 2nd ≥8 |",
        "|---|---|---|---|---|",
    ]
    for name, r in results.items():
        lines.append(f"| {name} | {r.first_7:.1%} | {r.first_8:.1%} | "
                     f"{r.second_7:.1%} | {r.second_8:.1%} |")
    return "\n".join(lines)
