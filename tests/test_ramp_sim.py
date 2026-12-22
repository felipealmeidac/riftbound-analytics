from __future__ import annotations

import pytest

from riftbound_analytics.ramp_sim import NASUS_DECKS, RampDeck, simulate


def test_same_seed_gives_same_result() -> None:
    deck = NASUS_DECKS["Shanghai (1st, 16th)"]
    assert simulate(deck, 500, seed=7) == simulate(deck, 500, seed=7)


def test_going_second_always_reaches_seven() -> None:
    # 3 runes on turn 1 + 2 on turn 2 + 2 at the start of turn 3 = 7 with no ramp at all.
    empty = RampDeck({}, ripper_in_deck=False)
    result = simulate(empty, 200)
    assert result.second_7 == 1.0
    assert result.second_8 == 0.0
    assert result.first_7 == 0.0  # going first, no ramp: 2 + 2 + 2 = 6


def test_ripper_bay_helps_going_first() -> None:
    with_rb = simulate(NASUS_DECKS["Recommended (Budapest + RB)"], 5000)
    without = simulate(NASUS_DECKS["Budapest (6th, 17th)"], 5000)
    assert with_rb.first_8 > without.first_8
    # Ripper's Bay is only active on the play, so going second is identical.
    assert (with_rb.second_7, with_rb.second_8) == (without.second_7, without.second_8)


def test_unknown_card_type_is_rejected() -> None:
    with pytest.raises(ValueError, match="unknown card types"):
        RampDeck({"dragon": 3}, ripper_in_deck=False)


def test_reproduces_the_published_report() -> None:
    """Section 6 of reports/nasus-final-report.md: 100,000 games, seed 20261201."""
    r = simulate(NASUS_DECKS["Recommended (Budapest + RB)"], 100_000, removal_rate=0.0)
    assert [round(x * 100, 1) for x in (r.first_7, r.first_8, r.second_7, r.second_8)] == [
        89.0, 56.2, 100.0, 90.8
    ]
