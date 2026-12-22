from __future__ import annotations

import pytest

from riftbound_analytics.models import Deck
from riftbound_analytics.weighting import event_tier_weight, placement_points, reciprocal, tiered


def _deck(placement: int, players: int | None = None) -> Deck:
    return Deck(name="d", placement=placement, main={"Defy": 3}, players=players)


@pytest.mark.parametrize(
    ("players", "weight"),
    [(128, 1), (249, 1), (250, 2), (499, 2), (500, 3), (699, 3), (700, 4), (999, 4), (1000, 5)],
)
def test_event_tier_boundaries(players: int, weight: int) -> None:
    assert event_tier_weight(players) == weight


@pytest.mark.parametrize(
    ("placement", "points"), [(1, 4), (2, 3), (8, 3), (9, 2), (16, 2), (17, 1), (42, 1)]
)
def test_placement_points(placement: int, points: int) -> None:
    assert placement_points(placement) == points


def test_tiered_multiplies_placement_and_event_tier() -> None:
    assert tiered(_deck(10, players=1240)) == 2 * 5


def test_tiered_requires_event_size() -> None:
    with pytest.raises(ValueError, match="players"):
        tiered(_deck(1))


def test_reciprocal() -> None:
    assert reciprocal(_deck(4)) == 0.25


def test_nasus_points_match_the_report(nasus_decks: list[Deck]) -> None:
    points = {d.name: tiered(d) for d in nasus_decks}
    assert sum(points.values()) == 70
    assert points["10th Qingdao"] == 10
    assert points["1st Shanghai"] == 4


def test_invalid_placement_is_rejected() -> None:
    with pytest.raises(ValueError, match="placement"):
        _deck(0)
