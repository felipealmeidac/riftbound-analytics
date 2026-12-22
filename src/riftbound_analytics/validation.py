"""Deckbuilding rule checks for complete (Nasus-style) decklists.

Returns a list of problems instead of raising, so the CLI can report every broken
list at once rather than stopping at the first.
"""

from __future__ import annotations

from collections.abc import Sequence

from riftbound_analytics.models import Deck

MAIN_SIZE = 39  # 40-card main deck minus the Champion, which starts outside the deck
SIDE_SIZE = 10
RUNE_COUNT = 12
BATTLEFIELDS = 3
MAX_COPIES = 3


def deck_problems(deck: Deck) -> list[str]:
    problems = []
    if (n := sum(deck.main.values())) != MAIN_SIZE:
        problems.append(f"main deck has {n} cards, expected {MAIN_SIZE}")
    if (n := sum(deck.side.values())) != SIDE_SIZE:
        problems.append(f"sideboard has {n} cards, expected {SIDE_SIZE}")
    if deck.runes is not None and sum(deck.runes) != RUNE_COUNT:
        problems.append(f"rune deck has {sum(deck.runes)} runes, expected {RUNE_COUNT}")
    if len(deck.battlefields) != BATTLEFIELDS:
        problems.append(f"{len(deck.battlefields)} battlefields, expected {BATTLEFIELDS}")
    for card in sorted(deck.cards):
        if (n := deck.copies(card)) > MAX_COPIES:
            problems.append(f"{n} copies of {card!r} across main and side, max {MAX_COPIES}")
    return problems


def validate(decks: Sequence[Deck]) -> dict[str, list[str]]:
    """Map of deck name -> problems, only for decks that have any."""
    return {d.name: p for d in decks if (p := deck_problems(d))}
