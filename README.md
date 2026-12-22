# Riftbound Analytics

Data analysis for tournament decklists of **Riftbound**, the League of Legends trading card game:
which cards the best players actually run, weighted by how well they placed, and how
consistently a deck reaches its key turn — estimated by Monte Carlo simulation.

The flagship output is a full case study: **[Nasus deck analysis](reports/nasus-final-report.md)**
([versão em português](reports/nasus-relatorio-final-pt.md)) — 13 top lists from events of up to
1,240 players, a weighted card table and 6 million simulated games, ending in a recommended list.

## What it does

| Command | Purpose |
|---|---|
| `usage` | Weighted card-usage table across decklists (per-deck columns, averages, presence) |
| `validate` | Checks deckbuilding rules (39-card main deck, 10-card sideboard, 12 runes, 3 battlefields, max 3 copies) |
| `ramp` | Monte Carlo simulation: chance of 7+ / 8+ runes at the start of turn 3, going first or second, under different opponent-removal rates |

Decklists come from a JSON file or from **deck pages saved from riftdecks.com in a browser**.
The site blocks automated clients, and this project respects that: it never fetches pages,
it only parses files you saved yourself. That also keeps every analysis reproducible offline.

## Example

```
$ riftbound-analytics usage --decks data/nasus/decks.json --weighting tiered --compact --top 5

| Card | Avg Main | Avg Side | Presence | Decks |
|---|---|---|---|---|
| Defy | 2.9 | 0.1 | 100% | 13/13 |
| Find Your Center | 3.0 | 0.0 | 100% | 13/13 |
| Thousand-Tailed Watcher | 3.0 | 0.0 | 100% | 13/13 |
| Scuttle Crab | 3.0 | 0.0 | 100% | 13/13 |
| Bellows Breath | 2.6 | 0.2 | 100% | 13/13 |

Total weight: 70.00
...
Weighted runes: Calm 5.11 / Mind 6.89
```

## Methodology

**Weighting.** Two schemes, selectable with `--weighting`:

- `reciprocal` — weight = 1 / placement. Needs only the placement.
- `tiered` — placement points (1st = 4, top 8 = 3, top 16 = 2, rest = 1) × event-size tier
  (100+ = 1, 250+ = 2, 500+ = 3, 700+ = 4, 1000+ = 5). Bigger events mean more rounds, so a
  top finish there carries more information.

**Metrics per card.** *Avg Main / Avg Side*: weighted average copies (decks without the card
count as 0). *Presence*: share of the total weight coming from decks that play the card.

**Simulation.** Each game shuffles a 39-card deck, applies a mulligan heuristic, and plays
turns 1–2. Each turn's play is chosen by an exhaustive, memoised search over action sequences
that maximises ramp first, then board presence, then cards drawn. The model, its rules and its
known simplifications are documented in [`ramp_sim.py`](src/riftbound_analytics/ramp_sim.py).
Results are deterministic for a given seed, and a test checks that the published report's numbers
are reproduced exactly.

## Project layout

```
src/riftbound_analytics/
  models.py      Deck dataclass + JSON loading
  parsing.py     saved riftdecks.com pages -> Deck
  weighting.py   reciprocal and tiered schemes
  usage.py       weighted card statistics
  validation.py  deckbuilding rules
  ramp_sim.py    Monte Carlo turn-3 rune simulation
  report.py      Markdown rendering
  cli.py         command-line interface
data/nasus/decks.json   13 tournament decklists (public results)
reports/                the Nasus case study (EN + PT)
tests/                  50 tests: parsing, weighting, statistics, rules, simulation, CLI
```

## Getting started

Requires Python 3.12+.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate   ·   Linux/macOS: source .venv/bin/activate
pip install -c requirements.lock -e ".[dev]"

riftbound-analytics validate --decks data/nasus/decks.json
riftbound-analytics usage --decks data/nasus/decks.json --weighting tiered
riftbound-analytics usage --html saved_pages/*.html --top 30
riftbound-analytics ramp --games 100000
```

`requirements.lock` pins every package, including transitive ones. No dependency younger than
7 days at adoption is used (a supply-chain cooldown rule).

## Quality checks

```bash
pytest          # 50 tests
ruff check .
mypy            # strict mode
```

## License

[MIT](LICENSE). Riftbound and its card names are property of Riot Games; this is an unofficial
fan project for analysis purposes.
