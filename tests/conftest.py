from __future__ import annotations

from pathlib import Path

import pytest

from riftbound_analytics.models import Deck, load_decks

ROOT = Path(__file__).resolve().parents[1]
NASUS_JSON = ROOT / "data" / "nasus" / "decks.json"


@pytest.fixture(scope="session")
def nasus_decks() -> list[Deck]:
    return load_decks(NASUS_JSON)


def deck_page(name: str, placement_line: str, rows: list[tuple[str, str]]) -> str:
    """A minimal page shaped like a saved riftdecks.com deck page."""
    body = "".join(
        f"<tr><td>rare</td><td>{qty}</td><td>{card}</td><td>$0.50</td><td>calm</td></tr>"
        for qty, card in rows
    )
    return f"""<html><body>
      <h1>{name}</h1>
      <div class="meta"><span>{placement_line}</span></div>
      <table>
        <tr><th>Rarity</th><th>Qty</th><th>Card</th><th>Price</th><th>Domain</th></tr>
        {body}
      </table>
    </body></html>"""
