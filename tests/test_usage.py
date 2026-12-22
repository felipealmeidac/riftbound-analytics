from __future__ import annotations

import pytest

from riftbound_analytics.models import Deck
from riftbound_analytics.usage import battlefield_presence, card_usage
from riftbound_analytics.weighting import reciprocal, tiered

WINNER = Deck("winner", 1, main={"A": 3, "B": 1}, side={"C": 2}, battlefields=("X", "Y"))
FOURTH = Deck("fourth", 4, main={"A": 2}, side={"B": 1}, battlefields=("Y",))


def test_hand_computed_example() -> None:
    # weights: 1/1 and 1/4 -> total 1.25
    report = card_usage([WINNER, FOURTH], reciprocal)
    rows = {r.card: r for r in report.cards}
    assert report.total_weight == pytest.approx(1.25)

    a = rows["A"]
    assert a.decks == 2
    assert a.usage_rate == 1.0
    assert a.presence == pytest.approx(1.0)
    assert a.avg_main == pytest.approx((1 * 3 + 0.25 * 2) / 1.25)
    assert a.avg_copies == pytest.approx(2.5)

    b = rows["B"]
    assert b.avg_main == pytest.approx(1 / 1.25)
    assert b.avg_side == pytest.approx(0.25 / 1.25)

    c = rows["C"]
    assert (c.decks, c.usage_rate) == (1, 0.5)
    assert c.presence == pytest.approx(1 / 1.25)


def test_rows_sorted_by_weighted_copies() -> None:
    report = card_usage([WINNER, FOURTH], reciprocal)
    assert [r.card for r in report.cards] == ["A", "C", "B"]


def test_battlefield_presence() -> None:
    assert battlefield_presence([WINNER, FOURTH], [1.0, 0.25]) == [
        ("Y", pytest.approx(1.0)), ("X", pytest.approx(0.8))
    ]


def test_empty_input_is_rejected() -> None:
    with pytest.raises(ValueError, match="no decks"):
        card_usage([], reciprocal)


def test_nasus_top_cards_match_the_report(nasus_decks: list[Deck]) -> None:
    report = card_usage(nasus_decks, tiered)
    assert len(report.cards) == 47
    by_card = {r.card: r for r in report.cards}
    # Played as a 3-of in every list.
    assert by_card["Find Your Center"].avg_main == pytest.approx(3.0)
    assert by_card["Find Your Center"].presence == pytest.approx(1.0)
