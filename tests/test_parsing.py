from __future__ import annotations

from pathlib import Path

import pytest

from riftbound_analytics.parsing import (
    ParseError,
    extract_placement,
    parse_deck_file,
    parse_deck_html,
)
from tests.conftest import deck_page


@pytest.mark.parametrize(
    ("text", "expected"),
    [("1st at Shanghai", 1), ("2nd at X", 2), ("3rd at X", 3), ("42nd at Budapest", 42),
     ("12TH at Qingdao", 12), ("no placement here", None)],
)
def test_extract_placement(text: str, expected: int | None) -> None:
    assert extract_placement(text) == expected


def test_parses_name_placement_and_cards() -> None:
    html = deck_page("Nasus Ramp", "6th at Budapest Regional on 2026-10-01",
                     [("3", "Retreat"), ("2", "Scuttle Crab")])
    deck = parse_deck_html(html, source="page.html")
    assert deck.name == "Nasus Ramp"
    assert deck.placement == 6
    assert deck.main == {"Retreat": 3, "Scuttle Crab": 2}
    assert deck.source == "page.html"


def test_header_row_and_non_numeric_quantities_are_skipped() -> None:
    html = deck_page("D", "1st at X", [("x", "Bogus"), ("3", "Defy")])
    assert parse_deck_html(html).main == {"Defy": 3}


def test_repeated_rows_are_summed() -> None:
    html = deck_page("D", "1st at X", [("2", "Defy"), ("1", "Defy")])
    assert parse_deck_html(html).main == {"Defy": 3}


def test_page_without_table_is_rejected() -> None:
    with pytest.raises(ParseError, match="no decklist table"):
        parse_deck_html("<html><h1>D</h1><p>1st at X</p></html>")


def test_page_without_placement_is_rejected() -> None:
    html = deck_page("D", "Tournament deck", [("3", "Defy")])
    with pytest.raises(ParseError, match="no placement"):
        parse_deck_html(html)


def test_parse_deck_file(tmp_path: Path) -> None:
    page = tmp_path / "deck.html"
    page.write_text(deck_page("D", "4th at X", [("3", "Defy")]), encoding="utf-8")
    deck = parse_deck_file(page)
    assert (deck.placement, deck.source) == (4, "deck.html")


def test_missing_file_raises_parse_error(tmp_path: Path) -> None:
    with pytest.raises(ParseError):
        parse_deck_file(tmp_path / "missing.html")
