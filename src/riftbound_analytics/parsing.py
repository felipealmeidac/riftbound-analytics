"""Parse riftdecks.com deck pages that were saved from a browser.

The site blocks automated clients, so this project does not fetch pages. Open the
deck page in a normal browser, save it (Ctrl+S, "HTML only" is enough) and point
the CLI at the saved files. Parsing is offline and deterministic, which also makes
it testable.

Decklist tables on the site have the columns ``rarity | quantity | name | price | domain``.
"""

from __future__ import annotations

import re
from pathlib import Path

from bs4 import BeautifulSoup

from riftbound_analytics.models import Deck

_PLACEMENT = re.compile(r"\b(\d+)(?:st|nd|rd|th)\b", re.IGNORECASE)
_QTY_COL = 1
_NAME_COL = 2


class ParseError(ValueError):
    """A saved page does not contain a recognisable decklist."""


def extract_placement(text: str) -> int | None:
    """``"4th at Regional Open"`` -> ``4``."""
    match = _PLACEMENT.search(text)
    return int(match.group(1)) if match else None


def parse_deck_html(html: str, source: str = "") -> Deck:
    soup = BeautifulSoup(html, "html.parser")

    h1 = soup.find("h1")
    name = h1.get_text(strip=True) if h1 else (source or "unnamed deck")

    placement: int | None = None
    for elem in soup.find_all(["p", "div", "span", "h2", "h3"]):
        text = elem.get_text(" ", strip=True)
        if " at " in text.lower():
            placement = extract_placement(text)
            if placement is not None:
                break

    main: dict[str, int] = {}
    for row in soup.find_all("tr"):
        cols = row.find_all("td")
        if len(cols) <= _NAME_COL:
            continue
        try:
            quantity = int(cols[_QTY_COL].get_text(strip=True))
        except ValueError:
            continue
        card = cols[_NAME_COL].get_text(strip=True)
        if card and quantity > 0:
            main[card] = main.get(card, 0) + quantity

    if not main:
        raise ParseError(f"{source or name}: no decklist table found")
    if placement is None:
        raise ParseError(f"{source or name}: no placement found (expected e.g. '4th at ...')")
    return Deck(name=name, placement=placement, main=main, source=source)


def parse_deck_file(path: Path) -> Deck:
    try:
        html = path.read_text(encoding="utf-8", errors="replace")
    except OSError as err:
        raise ParseError(f"cannot read {path}") from err
    return parse_deck_html(html, source=path.name)
