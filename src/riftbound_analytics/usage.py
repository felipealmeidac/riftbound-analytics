"""Weighted card-usage statistics across many decklists."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from riftbound_analytics.models import Deck
from riftbound_analytics.weighting import Weighting


@dataclass(frozen=True)
class CardUsage:
    card: str
    decks: int  # decks playing the card (main or side)
    usage_rate: float  # share of decks playing it, unweighted
    presence: float  # share of total weight from decks playing it
    avg_main: float  # weighted average copies in the main deck (0 counts)
    avg_side: float  # weighted average copies in the sideboard (0 counts)
    avg_copies: float  # unweighted average copies among decks that play it


@dataclass(frozen=True)
class UsageReport:
    weights: list[float]
    total_weight: float
    cards: list[CardUsage]


def card_usage(decks: Sequence[Deck], weighting: Weighting) -> UsageReport:
    if not decks:
        raise ValueError("no decks to analyse")
    weights = [weighting(d) for d in decks]
    total = sum(weights)
    if total <= 0:
        raise ValueError("total weight must be positive")

    rows = []
    for card in sorted({c for d in decks for c in d.cards}):
        playing = [(w, d) for w, d in zip(weights, decks, strict=True) if d.copies(card)]
        rows.append(
            CardUsage(
                card=card,
                decks=len(playing),
                usage_rate=len(playing) / len(decks),
                presence=sum(w for w, _ in playing) / total,
                avg_main=sum(w * d.main.get(card, 0) for w, d in playing) / total,
                avg_side=sum(w * d.side.get(card, 0) for w, d in playing) / total,
                avg_copies=sum(d.copies(card) for _, d in playing) / len(playing),
            )
        )
    # Most copies first, then the most widely played, then alphabetical for stability.
    rows.sort(key=lambda r: (-(r.avg_main + r.avg_side), -r.presence, r.card))
    return UsageReport(weights=weights, total_weight=total, cards=rows)


def battlefield_presence(
    decks: Sequence[Deck], weights: Sequence[float]
) -> list[tuple[str, float]]:
    total = sum(weights)
    names = sorted({b for d in decks for b in d.battlefields})
    rows = [
        (b, sum(w for w, d in zip(weights, decks, strict=True) if b in d.battlefields) / total)
        for b in names
    ]
    return sorted(rows, key=lambda r: -r[1])
