"""How much each decklist counts in the aggregate.

Two schemes are provided:

* ``reciprocal`` -- 1 / placement. Simple and needs nothing but the placement.
* ``tiered`` -- placement tier points multiplied by an event-size tier. Bigger events
  mean more rounds played, so a top finish there carries more information.
"""

from __future__ import annotations

from collections.abc import Callable

from riftbound_analytics.models import Deck

Weighting = Callable[[Deck], float]


def reciprocal(deck: Deck) -> float:
    return 1.0 / deck.placement


def event_tier_weight(players: int) -> int:
    """Tier 4 = 100+, Tier 3 = 250+, Tier 2 = 500+, Tier 1 = 700+, Regional Open = 1000+."""
    if players >= 1000:
        return 5
    if players >= 700:
        return 4
    if players >= 500:
        return 3
    if players >= 250:
        return 2
    return 1


def placement_points(placement: int) -> int:
    """1st = 4 points, 2nd-8th = 3, 9th-16th = 2, 17th+ = 1."""
    if placement == 1:
        return 4
    if placement <= 8:
        return 3
    if placement <= 16:
        return 2
    return 1


def tiered(deck: Deck) -> float:
    if deck.players is None:
        raise ValueError(f"{deck.name}: the tiered weighting needs the event size (players)")
    return float(placement_points(deck.placement) * event_tier_weight(deck.players))


SCHEMES: dict[str, Weighting] = {"reciprocal": reciprocal, "tiered": tiered}
