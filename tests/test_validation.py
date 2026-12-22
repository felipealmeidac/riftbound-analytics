from __future__ import annotations

from riftbound_analytics.models import Deck
from riftbound_analytics.validation import deck_problems, validate


def test_all_nasus_lists_are_legal(nasus_decks: list[Deck]) -> None:
    assert len(nasus_decks) == 13
    assert validate(nasus_decks) == {}


def test_every_broken_rule_is_reported() -> None:
    broken = Deck(
        name="broken",
        placement=1,
        main={"Defy": 3, "Charm": 30},
        side={"Defy": 1},
        battlefields=("A", "B"),
        runes=(6, 5),
    )
    problems = deck_problems(broken)
    assert any("main deck has 33" in p for p in problems)
    assert any("sideboard has 1" in p for p in problems)
    assert any("11 runes" in p for p in problems)
    assert any("2 battlefields" in p for p in problems)
    assert any("'Defy'" in p for p in problems)
    assert any("'Charm'" in p for p in problems)
