"""Domain model: one tournament decklist."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class Deck:
    """A decklist as it finished in one event.

    ``players`` is optional because a saved riftdecks page does not always state the
    event size; weighting schemes that need it reject decks without it.
    ``runes`` is ``(calm, mind)`` for Nasus-style lists and ``None`` when unknown.
    """

    name: str
    placement: int
    main: dict[str, int]
    side: dict[str, int] = field(default_factory=dict)
    players: int | None = None
    battlefields: tuple[str, ...] = ()
    runes: tuple[int, int] | None = None
    source: str = ""

    def __post_init__(self) -> None:
        if self.placement < 1:
            raise ValueError(f"{self.name}: placement must be >= 1, got {self.placement}")
        if self.players is not None and self.players < 1:
            raise ValueError(f"{self.name}: players must be >= 1, got {self.players}")

    def copies(self, card: str) -> int:
        """Total copies across main deck and sideboard."""
        return self.main.get(card, 0) + self.side.get(card, 0)

    @property
    def cards(self) -> set[str]:
        return set(self.main) | set(self.side)


def deck_from_dict(raw: dict[str, Any]) -> Deck:
    runes = raw.get("runes")
    return Deck(
        name=str(raw["name"]),
        placement=int(raw["placement"]),
        main={str(k): int(v) for k, v in raw["main"].items()},
        side={str(k): int(v) for k, v in raw.get("side", {}).items()},
        players=int(raw["players"]) if raw.get("players") is not None else None,
        battlefields=tuple(str(b) for b in raw.get("battlefields", ())),
        runes=(int(runes[0]), int(runes[1])) if runes is not None else None,
        source=str(raw.get("source", "")),
    )


def load_decks(path: Path) -> list[Deck]:
    """Load decklists from a JSON file holding ``{"decks": [...]}``."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as err:
        raise ValueError(f"cannot read decklists from {path}") from err
    try:
        return [deck_from_dict(item) for item in data["decks"]]
    except (KeyError, TypeError, ValueError) as err:
        raise ValueError(f"invalid decklist data in {path}: {err}") from err
