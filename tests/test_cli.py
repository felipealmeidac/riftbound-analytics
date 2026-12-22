from __future__ import annotations

from pathlib import Path

import pytest

from riftbound_analytics.cli import main
from tests.conftest import NASUS_JSON, deck_page


def test_usage_from_json(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["usage", "--decks", str(NASUS_JSON), "--weighting", "tiered", "--top", "5"]) == 0
    out = capsys.readouterr().out
    assert "Total weight: 70.00" in out
    assert "Weighted runes: Calm" in out


def test_usage_from_saved_pages_skips_bad_ones(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], caplog: pytest.LogCaptureFixture
) -> None:
    good = tmp_path / "good.html"
    good.write_text(deck_page("Good", "2nd at X", [("3", "Defy")]), encoding="utf-8")
    bad = tmp_path / "bad.html"
    bad.write_text("<html>nothing</html>", encoding="utf-8")

    assert main(["usage", "--html", str(good), str(bad), "--compact"]) == 0
    assert "| Defy | 3.0 | 0.0 | 100% | 1/1 |" in capsys.readouterr().out
    assert "skipped page" in caplog.text


def test_validate_passes_for_nasus(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["validate", "--decks", str(NASUS_JSON)]) == 0
    assert "all decklists follow" in capsys.readouterr().out


def test_no_input_is_an_error() -> None:
    with pytest.raises(SystemExit):
        main(["usage"])
