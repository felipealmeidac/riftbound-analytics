# Nasus (Riftbound): Deck Analysis Report

*Updated: 2026-12-07. Data: 13 tournament decklists from events held 2026-11-27 to 2026-12-06, including the first 1000+ Regional Open that Nasus played.*

---

## 1. Summary

**Recommended list: the "Budapest" build with Ripper's Bay** (Section 9). Its three Battlefields are **Rockfall Path, Sigil of the Storm and Ripper's Bay** (Ripper's Bay replaced Forgotten Monument on 2026-12-07, by the player's decision).

**Target:** a Tier 1 event (700+ players), with the goal of finishing as the **best Nasus**, not necessarily winning. That goal rewards consistency (few games where the deck fails to work) more than peak power.

Five findings support it:

1. **Ramp consistency.** The deck's plan is to reach 7–8 runes on turn 3 and then cast its big units. In a 100,000-game-per-case simulation, the Budapest build reaches that target more often than the Shanghai, Classic and Heron builds in every scenario. With Ripper's Bay, the recommended list reaches (Section 7):

   | | Going 1st | Going 2nd |
   |---|---|---|
   | 7+ runes on T3 | 89% | 100% |
   | 8+ runes on T3 | 56% | 91% |

2. **Tournament results.** Each list is weighted by its placement and by its event tier, because bigger events mean more rounds played. With that weighting, the Budapest build carries the most weight: 40%, against 31% for Shanghai, 24% for Classic and 4% for Heron. Its two pilots in the 545-player Budapest event went a combined 17-4-2, losing only 17% of their matches. Classic and Heron each lost about 25%. At the first 1000+ Regional Open (Qingdao, 1240 players), the best Nasus (10th) played the same ramp core: Retreat, Steel Paws, Lonely Poro and Life from Stone.
3. **Battlefields.** Rockfall Path, Sigil of the Storm and Ripper's Bay are the exact trio of the 3 best Ripper's Bay lists (1st Shanghai, 10th and 12th Qingdao). Ripper's Bay raises the chance of 8 runes on T3 going first from 51% to 56% (Section 9).
4. **It follows the 3 best Ripper's Bay lists** (1st Shanghai, 10th and 12th Qingdao). The Main is the 6th Budapest Main with Not So Fast in place of Charm, and every card in it is played by those lists. The Sideboard follows the player's "9 ramp 9 drop 2" base lists (Section 9). Astral Heron left the list: none of them plays it.
5. **Life from Stone.** The 5 lists with 2–3 Life from Stone finished, on average, in the top 1.6% of their events; the other 8 in the top 5.8% (Section 8). The recommended list plays 3.

---

## 2. Source data

Each list was weighted by its placement and by the tier of its event.

| List | Event | Players | Event tier | Placement | Percentile | Build | Weight points |
|---|---|---|---|---|---|---|---|
| 1st Shanghai | S5 Shanghai City Challenge | 128 | 4 | 1 | 0.8% | Shanghai | 4 |
| 6th Budapest | Budapest Showdown – Main | 545 | 2 | 6 | 1.1% | Budapest | 9 |
| 8th Manila | Riftbound Showdown Manila 2026 | 513 | 2 | 8 | 1.6% | Classic | 9 |
| 13th $9K | $9K Riftbound 1st Anniversary | 171 | 4 | 13 | 7.6% | Classic | 2 |
| 15th Guangzhou | S5 Guangzhou City Challenge | 128 | 4 | 15 | 11.7% | Shanghai | 2 |
| 16th Shanghai | S5 Shanghai City Challenge | 128 | 4 | 16 | 12.5% | Shanghai | 2 |
| 17th Budapest | Budapest Showdown – Main | 545 | 2 | 17 | 3.1% | Budapest | 3 |
| 42nd Budapest | Budapest Showdown – Main | 545 | 2 | 42 | 7.7% | Heron | 3 |
| 3rd Convergence V | Convergence V | 269 | 3 | 3 | 1.1% | Classic | 6 |
| 6th Convergence V | Convergence V | 269 | 3 | 6 | 2.2% | Budapest | 6 |
| 10th Convergence V | Convergence V | 269 | 3 | 10 | 3.7% | Shanghai | 4 |
| 10th Qingdao | S5 Qingdao Regional Open | 1240 | Regional | 10 | 0.8% | Budapest (with Ripper's Bay) | 10 |
| 12th Qingdao | S5 Qingdao Regional Open | 1240 | Regional | 12 | 1.0% | Shanghai | 10 |

- **Percentile** = placement ÷ number of players. Lower is better.
- **Duplicates:** the 17th Budapest list was submitted twice and is counted once.
- **Selection:** the lists are the best-performing Nasus players of each event. All 13 are kept so the card-usage metric has enough data.
- **Match records:** these are available only for the four Tier 2 lists below; none were provided for Convergence V or Qingdao. For the other events only placements exist, so placement remains the main measure. "Match points" counts a win as 3, a draw as 1 and a loss as 0.

  | List | Build | Record (W-L-D) | Matches | Win % | Match points |
  |---|---|---|---|---|---|
  | 6th Budapest | Budapest | 9-2-1 | 12 | 75% | 28/36 (78%) |
  | 17th Budapest | Budapest | 8-2-1 | 11 | 73% | 25/33 (76%) |
  | 8th Manila | Classic | 9-3-0 | 12 | 75% | 27/36 (75%) |
  | 42nd Budapest | Heron | 8-3-0 | 11 | 73% | 24/33 (73%) |

  Combined, the Budapest build went **17-4-2** in 23 matches and lost 17% of them. The Classic and Heron lists each lost about 25% (3 of 12 and 3 of 11). For a goal of being the best Nasus, losing fewer matches matters, so this slightly favors the Budapest build.

### How the weight points are calculated

Weight points = placement points × event tier weight. The 13 lists total 70 points.

- **Placement points:** the placement tiers set for this analysis were 1st = weight 1, 2nd–8th = 2, 9th–16th = 3, 17th and below = 4, where a lower weight means a better finish. To make better finishes count more, each weight is converted with *5 − weight*:

  | Placement | Weight | Placement points |
  |---|---|---|
  | 1st | 1 | 4 |
  | 2nd–8th | 2 | 3 |
  | 9th–16th | 3 | 2 |
  | 17th+ | 4 | 1 |

- **Event tier weight:** events are grouped into tiers by size. Bigger events mean more rounds played, so a good finish there is stronger evidence.

  | Event tier | Players | Weight |
  |---|---|---|
  | 4 | 100+ | 1 |
  | 3 | 250+ | 2 |
  | 2 | 500+ | 3 |
  | 1 | 700+ | 4 |
  | Regional Open | 1000+ | 5 |

  The Regional tier was added on 2026-12-07: S5 Qingdao (1240 players) was the first 1000+ event Nasus played with the current card pool. No list comes from a Tier 1 (700–999) event. Qingdao is larger than the target event, so its two lists carry the most weight per list (10 points each).

---

## 3. Rules that matter for this deck

The rules below were explained by an experienced player during the analysis and checked against official card text where possible.

### Runes

- **Base runes:** each player channels runes from their own rune deck. The **first player gets 2 runes on turn 1** and the **second player gets 3**. After that, each player gets 2 per turn.
- **Without ramp:** the first player reaches **6 runes on T3 and 8 on T4**. The second player reaches **7 on T3**.
- **Energy vs Power:**
  - **Energy (E)** is paid by exhausting runes (turning them sideways).
  - **Power (P)** is paid by recycling runes, which sends them back to the rune deck. The player calls this "the rune goes back" ("volta"), so paying Power shrinks your rune count.
  - **An exhausted rune can still be recycled for Power.** That is why a 7E + 1P card (Thousand-Tailed Watcher) is playable with exactly 7 runes.
  - Unspent Energy stays available for the rest of your turn and is lost when the turn ends.

### Hidden

- **Hiding a card costs 1 Power.** You can pay it by recycling an exhausted rune, so you can hide a card even with every rune exhausted.
- Hiding a card before T3 costs one rune of ramp.
- **Hiding is not "playing a card".** Playing a card from hidden **is**, and it pays the card's normal cost (cost discounts apply).
- **Temporal Breach** is a Hidden spell without Action or Reaction. You can only use it in response, or during the opponent's turn, **if it was hidden beforehand**.
- **Back Off** has Action, so it can be played from hand during a showdown without being hidden.

### Deflect

- **To target a unit with Deflect N, the opponent must pay N extra Power** (recycle N runes).
- Example: to deal 1 damage to Steel Paws (Deflect 1) with a cheap unit on their T1, the opponent must give up a rune. Some opponents pay it for tempo, some don't.
- Nasus, Ascended has Deflect 2.

### Hands and drawing

- The **opening hand is 4 cards**. You may put up to 2 on the bottom of the deck and draw 2 replacements.
- **Each player draws 1 card every turn.**

### Scoring

- The **first player to 8 points wins**. Points come from:
  - **Conquer:** +1 when you take a Battlefield.
  - **Hold:** +1 at the start of your turn for each Battlefield you control.
  - **Card effects.**
- **Final-point rule:** if your last point would come from a conquer and you have not scored every Battlefield this turn, you draw a card instead.

### Matches and deckbuilding

- **Matches are best-of-3.** You cannot use the same Battlefield twice in a match.
- **Deck limits:** at most 3 copies of a card across Main Deck and Sideboard combined. The Rune Pool holds exactly 12 runes, split freely between Calm and Mind.
- **The Champion** (Nasus, Ascended) starts outside the deck and can be played from the Champion zone at any time, so it is always available as an 8-rune play.

### The Nasus Legend

**Official text:** *"When you play a unit, gear, or activated ability with Energy cost 7 or more, you may exhaust me to ready up to 2 runes."*

- **Triggers it:** Thousand-Tailed Watcher, Astral Heron, Tasty Faefolk, The Empyrean, Nasus Ascended and Vilemaw. The Empower costs of Steel Paws (7) and Nasus Ascended (8) also count, because Empower is an activated ability.
- **Also triggers it:** blinking a 7+ unit with Temporal Breach, because the unit is played again.
- **Cost discounts don't stop it:** a 7+ card that a discount (e.g., Astral Heron) brings below 7 Energy still triggers it.
- **Does not trigger it:** spells such as Time Warp and Unchecked Power.
- **Consequence:** a turn with **7 runes is already a strong turn**, because the Legend refunds 2 runes.
- **Play the big card first:** the 2 readied runes then pay for a cheap card in the same turn. Use the refund **before** hiding a card, so those 2 runes stay ready for the opponent's turn.

### Choosing to go first or second

You may choose to go second, but there is a cost. Nasus rarely contests the board before T3, and the order of turns gives the opponent extra time:

| You go | Turn order up to your T3 | Opponent turns before your T3 |
|---|---|---|
| **First** | You T1 → Opp T1 → You T2 → Opp T2 → **You T3** | 2 |
| **Second** | Opp T1 → You T1 → Opp T2 → You T2 → Opp T3 → **You T3** | 3 |

Going second gives the opponent one extra uncontested turn of conquers and holds.

---

## 4. Card reference (recommended list)

**Notation:** E = Energy, P = Power, Might = combat stat.

### Main Deck

| Card | Copies | Cost | Might | Effect | Role in the deck |
|---|---|---|---|---|---|
| Nasus, Curator of the Sands (Legend) | 1 | – | – | See Section 3. | Refunds 2 runes on 7+ plays |
| Nasus, Ascended (Champion) | 1 | 8E + 1P | 8 | Deflect 2. Empower 8: when it conquers, you score 1 point. | Finisher; always available at 8 runes |
| Back Off | 1 | 3E | – | Hidden, Action. Stun a unit. Draw 1 if played from hand. | Hold protection |
| Bellows Breath | 3 | 1E + 1P | – | Action. Deal 1 to up to three units at the same location. Repeat for 1E + 1P. | Sweeper; pairs with Watcher's −3 Might |
| Not So Fast | 1 | 2E + 1P | – | Reaction. Counter an enemy spell or ability that targets your unit or gear. | Protects Watcher, Empyrean or Nasus from targeted removal. Its Power cost sets your ramp back by 1 rune before T3 |
| Defy | 3 | 1E + 1P | – | Reaction. Counter a spell costing ≤4E and ≤1P. | Counter; the Power cost sets your ramp back by 1 rune |
| Discipline | 3 | 2E | – | Reaction. Give **a unit** (yours or an enemy's) +2 Might this turn. Draw 1. | Protection and card draw |
| Find Your Center | 3 | 3E | – | Draw 1, channel 1 rune exhausted. Costs 2 less if an opponent is within 3 points of winning. | Ramp that needs no unit |
| Life from Stone | 3 | 1E | – | Reaction. Extra cost: exhaust a friendly unit. Draw 1, channel 1 rune exhausted. | Ramp; the unit must be ready |
| Lonely Poro | 3 | 2E | 2 | When it dies **alone**, draw 1. | Early unit that still gives value if removed |
| Retreat | 3 | 1E | – | Reaction. Return a friendly unit to hand; channel 1 rune exhausted. | Ramp; can also save a unit from removal |
| Scuttle Crab | 3 | 2E | 0 | When played, draw 1. When it dies, the opponent reveals their hand and you gain 1 XP. | Early unit with card draw |
| Steel Paws | 3 | 1E | 0 | Deflect. Empower 7: +7 Might (triggers the Legend). | Cheap early unit that is costly to target; late threat |
| Temporal Breach | 3 | 2E + 1P | – | Hidden. Banish a unit, then its owner plays it again at the same location, ignoring its cost. | Removal at Rockfall Path; blinks your own units |
| The Empyrean | 3 | 8E | 8 | Show Off a card. When played, if you showed off, Predict equal to that card's Power cost, then draw 2. | Card advantage at 8 runes |
| Thousand-Tailed Watcher | 3 | 7E + 1P | 7 | Accelerate (+1E +1P to enter ready). When played, enemy units get −3 Might this turn (minimum 1). | Main 7-rune play |
| Time Warp | 1 | 10E + 4P | – | Take an extra turn, then banish this card. | Late-game finisher |

### Astral Heron: confirmed interactions (not in the recommended list since 2026-12-07)

The Heron's text was checked against official sources. The interactions below were confirmed by the player.

| # | Rule |
|---|---|
| 1 | The discount (2E + 2P) **does not stop the Legend**, even when the card ends up below 7E. |
| 2 | The Heron **can be played directly at a Battlefield you control**, except Rockfall Path, where units can't be played. In game 1 (Rockfall Path), it can go straight to a Battlefield only if the opponent's one is free. |
| 3 | The effect also works **during the opponent's turn** ("first card each turn"). |
| 4 | Retreat or Temporal Breach **on the Heron itself** does not trigger the effect. |
| 5 | **Temporal Breach on your own unit as the first card wastes the discount:** the replayed unit counts as the next card and uses it up. |
| 6 | Hiding does not trigger the Heron; playing a card from hidden does (Section 3). |
| 7 | A card played from hidden pays its normal cost and **takes the discount**. |

**What it enables:**

- **T3 with 7 runes, Heron played at a Battlefield you control:** the Heron is the first card, so the next card costs 2E + 2P less. With the 2 runes the Legend readies, Temporal Breach (on an enemy unit), Bellows Breath and Discipline become free, and Back Off costs 1E.
- **Opponent's turn:** Discipline (first card) → hidden Temporal Breach for free; or Back Off → Defy for free.
- **T4 with the Heron alive at a Battlefield:** a cheap first card (for example Retreat on **another** unit, which also ramps), then The Empyrean or Nasus, Ascended for 6E, or **Time Warp for 8E + 2P** (an extra turn on T4).
- **Use Temporal Breach as the card that receives the discount**, not as the one that triggers it.

### Battlefields

| Card | Effect |
|---|---|
| Rockfall Path | Units can't be played here. |
| Sigil of the Storm | When you conquer here, recycle one of your runes. This discourages the opponent from conquering it. |
| Ripper's Bay | *Described by the player, not checked:* Retreat on a unit here ramps +2 instead of +1. The unit must have been on the board since the start of the turn; no conquer is needed. |
| Forgotten Monument *(alternative)* | Players can't score here until their third turn. |

### Sideboard

| Card | Cost | Effect |
|---|---|---|
| Decree of Focus | 1E | Reaction. +4 Might to a friendly unit fighting, or targeted by, an enemy **Fury** card. |
| Decree of Insight | 1E | Reaction. Ignores Deflect. An enemy **Body** unit gets −5 Might this turn. |
| Hush | 1E + 2P (Calm) | Reaction. Counter a spell with a Power cost of 2 or more. |
| Charm | 1E + 1P | Move an enemy unit. |
| Tomb-Raider Barbara | 4E (Might 4) | When played, if you control 7+ runes, kill an enemy gear, or disempower it if it is Empowered. |
| Twilight Shroud | 1E | +1 Might, and enemy spells and abilities can't target the unit this turn. Flow 2 (can be replayed from the trash). |
| Convergent Mutation | 2E | Reaction. Choose a friendly unit; this turn, increase its Might to the Might of another friendly unit. *(errata text pasted by the player)* |
| Vilemaw | 8E + 2P (Might 8) | Ambush. Enemy units here with less Might don't deal combat damage. When it holds, draw 1. |

### Cards outside the recommended list

**Checked against official text:**

| Card | Cost | Might | Effect |
|---|---|---|---|
| Astral Heron | 7E | 7 | When you play your first card each turn, if I'm at a Battlefield, the next card you play this turn costs 2E + 2P less. *(errata text; in the recommended list from 2026-12-01 to 2026-12-07)* |
| Unchecked Power | 7E + 2P | – | Exhaust all your units, then deal 12 to ALL units at Battlefields. (Left the Sideboard on 2026-12-07.) |
| Tasty Faefolk | 7E | 6 | Accelerate (1E + 1 Calm Power to enter ready). Deathknell: channel 2 runes exhausted and draw 1. |

**Tasty Faefolk** and **Astral Heron** are alternative 7-cost payoffs. Tasty Faefolk costs no Power, triggers the Legend, and turns enemy removal into 2 runes and a card. It has a lower ceiling than the Heron, but it is never a dead card. Consider it against removal-heavy fields.

**Described by the player, not checked against official text:**

| Card | Effect as described |
|---|---|
| Ravenbloom Student | 2E, Might 2. +1 Might this turn for each spell you play. |
| Stupefy | 1E. An enemy unit gets −1 Might (minimum 1). Draw 1. |
| Ruined Monastery (Battlefield) | Ramp 1 when you conquer it, but you must discard a card. |
| Sprite Queen | Alternative 7-cost unit. |

**Card text pasted by the player (2026-12-07), not cross-checked:**

| Card | Cost | Might | Effect |
|---|---|---|---|
| Strigian Oracle | 2E | 2 | Unit (Freljord · Bird). When I become exhausted, Predict (look at the top card of your Main Deck; you may recycle it). |
| Energy Conduit | 3E | – | Gear. Exhaust: Reaction – add 1 Energy. |
| Whiteflame Protector | 8E | 8 | Unit (Mount Targon · Dragon). When you play me, give a unit +8 Might this turn. Triggers the Legend. |
| Siphoning Strike | 4E | – | Deal 4 to a unit at a Battlefield, or 7 if you control 7+ runes. When it dies this turn, channel 1 rune exhausted. |
| En Garde | 1E | – | Reaction. Give a friendly unit +1 Might this turn, and +1 more if it is the only unit you control there. |

**Not researched:** the cards unique to the Heron list (Nasus, Guardian of Knowledge · Premonition · Emperor's Divide · Last Stand · Consult the Past · Wind Wall), and the Sideboard-only cards Supernova, Turn to Dust, Helm of Suppression and Singularity.

---

## 5. The four builds

| | **Budapest** (6th, 17th Budapest · 6th Convergence · 10th Qingdao) | **Shanghai** (1st, 16th Shanghai · 15th Guangzhou · 10th Convergence · 12th Qingdao) | **Classic** (8th Manila · 13th $9K · 3rd Convergence) | **Heron** (42nd Budapest) |
|---|---|---|---|---|
| Retreat + Steel Paws | 2–3 + 3 | 2–3 + 3 | – | 3 + 2 |
| Ravenbloom + Stupefy | – | 1–3 + 2–3 | 3 + 2–3 | – |
| Lonely Poro | 3 | – | 2 | – |
| Life from Stone | 2–3 | 0–2 | 1 | – |
| Ramp cards (FYC + LfS + Retreat) | **8–9** | 6–7 | 4 | 6 |
| Cheap units | 9 | 8–9 | 8 | 5 |
| 7+ payoffs in the Main | 6–7 | 6–7 | 7 | 8 (3 Heron, 3 Watcher, 2 Vilemaw) |
| Runes (Calm/Mind) | 5/7 or 4/8 | 5/7 | 6/6 | 5/7 |
| Battlefields | Forgotten Monument, Rockfall Path, Sigil (10th Qingdao: Ripper's Bay instead of Forgotten Monument) | Ripper's Bay + 2 others | Targon's Peak, Rockfall Path, Sigil | Forgotten Monument, Ripper's Bay, Sigil |
| Main idea | Most ramp; does not depend on a Battlefield | Less ramp plus Ripper's Bay; adds early interaction | Slower, interaction-heavy | Champion is Nasus, Guardian of Knowledge (Nasus, Ascended in the Side); fewer cheap units, more payoffs |

**Variants inside a build:**

- **6th Convergence (Budapest):** 2 Retreat, only 1 Discipline, plus 1 Siphoning Strike, 1 Whiteflame Protector and 1 Not So Fast in the Main.
- **10th Qingdao (Budapest):** Ripper's Bay instead of Forgotten Monument, 2 Life from Stone, 2 Bellows Breath, **2 Time Warp** and 1 Energy Conduit.
- **10th Convergence (Shanghai):** no Life from Stone; Ruined Monastery as the third Battlefield, like the 16th Shanghai.
- **12th Qingdao (Shanghai):** 2 Strigian Oracle replace 2 Ravenbloom Student; 2 Life from Stone and 2 Retreat.

---

## 6. Weighted card usage (placement + event tier)

### How to read the table

- **Cells:** `3` = Main Deck copies. `1+1` = 1 in Main + 1 in Side. `0+2` = Sideboard only. `–` = not played.
- **Retreat cells:** `RB✓` means the list also plays Ripper's Bay; `RB✗` means it does not.
- **Avg Main / Avg Side:** average number of copies, with better-placed lists counting more.
- **Presence:** the share of the total weight that comes from lists playing the card at all.
- **Column headers:** list (weight points). Budap. = Budapest, Guangz. = Guangzhou, Conv. = Convergence V.

| Card | 1st Shanghai (4) | 6th Budap. (9) | 8th Manila (9) | 13th $9K (2) | 15th Guangz. (2) | 16th Shanghai (2) | 17th Budap. (3) | 42nd Budap. (3) | 3rd Conv. (6) | 6th Conv. (6) | 10th Conv. (4) | 10th Qingdao (10) | 12th Qingdao (10) | Avg Main | Avg Side | Presence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Defy | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 2+1 | 2.9 | 0.1 | 100% |
| Find Your Center | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3.0 | 0.0 | 100% |
| Thousand-Tailed Watcher | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3.0 | 0.0 | 100% |
| Scuttle Crab | 3 | 3 | 3 | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3.0 | 0.0 | 100% |
| Bellows Breath | 3 | 3 | 2+1 | 2+1 | 3 | 3 | 3 | 3 | 2+1 | 3 | 3 | 2 | 3 | 2.6 | 0.2 | 100% |
| The Empyrean | 3 | 3 | 3 | 3 | 2 | 3 | 3 | – | 3 | 3 | 3 | 3 | 3 | 2.8 | 0.0 | 96% |
| Discipline | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 1 | 3 | 3 | 3 | 2.8 | 0.0 | 100% |
| Temporal Breach | 3 | 3 | 2 | 3 | 2 | 3 | 3 | 3 | 2 | 3 | 3 | 3 | 3 | 2.8 | 0.0 | 100% |
| Steel Paws | 3 | 3 | – | – | 3 | 3 | 3 | 2 | – | 3 | 3 | 3 | 3 | 2.2 | 0.0 | 76% |
| Retreat | 3 RB✓ | 3 RB✗ | – | – | 3 RB✓ | 3 RB✓ | 3 RB✗ | 3 RB✓ | – | 2 RB✗ | 3 RB✓ | 3 RB✓ | 2+1 RB✓ | 2.0 | 0.1 | 76% |
| Tomb-Raider Barbara | 0+2 | 0+2 | 1+1 | 1+1 | 0+2 | 1+1 | 1+1 | 1+1 | 0+2 | 1 | 1+1 | 0+1 | 0+2 | 0.4 | 1.4 | 100% |
| Lonely Poro | – | 3 | 2 | 2 | – | – | 3 | – | 2 | 3 | – | 3 | – | 1.7 | 0.0 | 64% |
| Life from Stone | 1 | 3 | 1 | 1 | – | 1 | 3 | – | 1 | 3 | – | 2 | 2 | 1.7 | 0.0 | 87% |
| Stupefy | 2 | – | 3 | 2 | 3 | 3 | – | – | 3 | – | 3 | – | 2 | 1.4 | 0.0 | 56% |
| Ravenbloom Student | 3 | – | 3 | 3 | 3 | 3 | – | – | 3 | – | 3 | – | 1 | 1.4 | 0.0 | 56% |
| Time Warp | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1+1 | 1 | 2 | 1 | 1.1 | 0.1 | 100% |
| Twilight Shroud | 0+1 | 0+1 | 0+1 | 1+1 | 0+1 | 0+2 | 0+1 | – | 1+1 | 0+2 | 0+1 | 0+1 | 1 | 0.3 | 0.9 | 96% |
| Back Off | 1 | 1 | 2 | 2 | 1 | 0+1 | 1 | – | 2 | 1 | – | 1 | 1 | 1.1 | 0.0 | 90% |
| Hush | 0+1 | 0+1 | 1 | 0+1 | 0+1 | 0+1 | 0+1 | 1+1 | 0+1 | 0+2 | 0+1 | 0+1 | 0+1 | 0.2 | 1.0 | 100% |
| Decree of Insight | 0+1 | 0+2 | 0+2 | 0+1 | 0+2 | – | 0+1 | – | 0+1 | 0+1 | 0+2 | – | 0+1 | 0.0 | 1.1 | 79% |
| Not So Fast | 0+1 | 0+2 | 0+1 | 0+1 | 0+1 | – | 0+1 | 1+2 | – | 1 | 0+1 | 1 | 0+1 | 0.3 | 0.8 | 89% |
| Charm | – | 1 | 1 | 1+1 | 1 | – | 0+1 | – | 1+1 | – | 1 | 0+1 | 1+1 | 0.6 | 0.4 | 79% |
| Vilemaw | 0+1 | 0+1 | 0+1 | 0+1 | 0+1 | – | 0+1 | 2 | 0+1 | – | 0+1 | 0+1 | 0+1 | 0.1 | 0.8 | 89% |
| Decree of Focus | 0+1 | – | 0+2 | 0+1 | – | 0+1 | 0+1 | – | 0+1 | 0+1 | 0+1 | 0+1 | 0+1 | 0.0 | 0.9 | 80% |
| Unchecked Power | – | 0+1 | 0+1 | – | – | 0+1 | 0+1 | 0+1 | 0+1 | 0+1 | 0+1 | – | – | 0.0 | 0.6 | 60% |
| Whiteflame Protector | 1 | – | – | – | – | 0+1 | – | – | – | 1 | – | 0+1 | – | 0.1 | 0.2 | 31% |
| Astral Heron | – | – | 1 | – | 1 | – | – | 3 | – | – | – | – | – | 0.3 | 0.0 | 20% |
| En Garde | – | – | 1 | 1 | – | – | – | – | 1 | – | – | – | – | 0.2 | 0.0 | 24% |
| Singularity | – | – | – | – | 0+1 | – | – | – | – | – | – | 0+1 | – | 0.0 | 0.2 | 17% |
| Tasty Faefolk | – | – | – | 1 | 1 | – | – | – | 1 | – | – | – | – | 0.1 | 0.0 | 14% |
| Sprite Burst | 0+2 | – | – | – | – | 0+1 | – | – | – | – | – | – | – | 0.0 | 0.1 | 9% |
| Consult the Past | – | – | – | – | – | – | – | 0+1 | 1 | – | – | – | – | 0.1 | 0.0 | 13% |
| Siphoning Strike | – | – | – | – | 0+1 | – | – | – | – | 1 | – | – | – | 0.1 | 0.0 | 11% |
| Pickpocket | – | – | – | – | – | 0+1 | – | 0+1 | – | – | – | – | – | 0.0 | 0.1 | 7% |
| Sprite Queen | – | – | – | 0+1 | – | – | 0+1 | – | – | – | – | – | – | 0.0 | 0.1 | 7% |

**Played by one list only:** 15th Guangzhou: Lecturing Yordle (1) · 42nd Budapest: Last Stand (1+1), Premonition (2), Emperor's Divide (1), Nasus, Ascended (0+1), Wind Wall (0+1) · 6th Convergence V: Supernova (0+1), Turn to Dust (0+1) · 10th Convergence V: Helm of Suppression (0+1) · 10th Qingdao: Convergent Mutation (0+2), Energy Conduit (1) · 12th Qingdao: Strigian Oracle (2).

**Battlefields (weighted presence):** Rockfall Path 96% · Sigil of the Storm 91% · Ripper's Bay 50% · Forgotten Monument 30% · Targon's Peak 24% · Ruined Monastery 9%.

**Runes (weighted average):** 5.11 Calm / 6.89 Mind, which rounds to **5 / 7**.

### Weight by build

| Build | Lists | Weight points | Share |
|---|---|---|---|
| **Budapest** | 6th, 17th Budapest · 6th Convergence · 10th Qingdao | 28 | **40%** |
| Shanghai | 1st, 16th Shanghai · 15th Guangzhou · 10th Convergence · 12th Qingdao | 22 | 31% |
| Classic | 8th Manila · 13th $9K · 3rd Convergence | 17 | 24% |
| Heron | 42nd Budapest | 3 | 4% |

### Patterns across the 13 lists

- **The same in every list (Main + Side combined):** Defy, Find Your Center and Thousand-Tailed Watcher, 3 each. Find Your Center and Watcher are always 3 in the Main.
- **No longer the same in every list since the 5 new lists:**
  - Discipline: 3, except 1 in the 6th Convergence.
  - Bellows Breath: 3, except 2 in the 10th Qingdao.
  - Tomb-Raider Barbara: 2, except 1 in the 6th Convergence and the 10th Qingdao.
  - Time Warp: 1, except 2 in the 10th Qingdao (Main) and the 6th Convergence (1 Main + 1 Side).
  - Hush: 1 or 2.
- **Retreat and Ripper's Bay:** 66% of the weight among Retreat users (35 of 53 points) now comes from lists that also play Ripper's Bay, up from 48%. Both Qingdao lists play it. The 6th and 17th Budapest and the 6th Convergence play Retreat without it.
- **Astral Heron** fell from 41% to 20% presence: none of the 5 new lists plays it.

---

## 7. Ramp simulation

### What it measures

The chance of having **at least 7 runes and at least 8 runes at the start of turn 3**. It was run for 10 deck configurations, going first and going second, at three levels of opponent removal. Each case was played 100,000 times (seed 20261201). The code is `src/riftbound_analytics/ramp_sim.py`.

**Correction (2026-12-01):** earlier runs let Lonely Poro draw a card when played. It only draws when it dies alone. The fix lowered Budapest by about 1–2 points; every conclusion still holds.

### What the model includes

- A 4-card opening hand and a mulligan of up to 2 cards. The mulligan keeps one cheap unit plus ramp cards.
- A draw every turn. Scuttle Crab, Life from Stone, Find Your Center, Discipline and Stupefy also draw a card when played.
- **Ramp cards:**
  - Find Your Center: 3E, needs no unit.
  - Retreat: 1E, needs a unit of yours, which may have been played this turn. It returns that unit to hand.
  - Life from Stone: 1E, needs a ready unit, i.e. one that has been on the board since a previous turn.
  - Every ramp rune enters exhausted, so it can be used from the next turn.
- **Ripper's Bay:** Retreat ramps +2 instead of +1, but only on a ready unit, and only when going first.
- **Cheap units:** Steel Paws 1E, Scuttle Crab 2E, Lonely Poro 2E, Ravenbloom Student 2E, Strigian Oracle 2E. The Oracle's Predict is not modeled.
- **Energy Conduit** (3E gear, exhaust for 1 Energy) counts as one extra rune from the next turn on. It adds Energy only: it is not a rune, so it pays no Power and does not count for "control 7+ runes" effects.
- **Discipline** can target any unit. Stupefy needs an enemy unit, assumed to exist once the opponent has taken a turn.
- **Opponent removal:** between your T1 and your T2, the opponent removes one of your units at random, with a 0%, 25% or 50% chance. Lonely Poro draws a card when removed.
- **Turn decisions:** each turn, the script searches all legal orders of play and picks the one that maximizes ramp first, then board presence, then cards drawn.
- **Unknown cards** (the Heron list's Premonition, Emperor's Divide, Last Stand) count as blanks.

### Results

| Deck | Removal | 1st: 7+ | 1st: 8+ | 2nd: 7+ | 2nd: 8+ |
|---|---|---|---|---|---|
| **Budapest** | 0% | **89%** | **51%** | 100% | **91%** |
| | 25% | 86% | 41% | 100% | 89% |
| | 50% | 82% | 31% | 100% | 87% |
| Shanghai (1st, 16th) | 0% | 84% | 46% | 100% | 87% |
| | 25% | 82% | 38% | 100% | 86% |
| | 50% | 79% | 29% | 100% | 85% |
| Shanghai Guangzhou (15th) | 0% | 78% | 38% | 100% | 82% |
| | 50% | 76% | 25% | 100% | 81% |
| Budapest Convergence (6th) | 0% | 86% | 44% | 100% | 87% |
| | 50% | 78% | 26% | 100% | 82% |
| **Budapest Qingdao (10th)** | 0% | **90%** | **54%** | 100% | **92%** |
| | 25% | 88% | 44% | 100% | 91% |
| | 50% | 86% | 33% | 100% | 90% |
| Shanghai Convergence (10th) | 0% | 79% | 41% | 100% | 83% |
| | 50% | 77% | 26% | 100% | 83% |
| Shanghai Qingdao (12th) | 0% | 83% | 43% | 100% | 86% |
| | 50% | 76% | 25% | 100% | 82% |
| Classic (8th, 13th, 3rd Convergence) | 0% | 64% | 10% | 100% | 68% |
| | 50% | 59% | 5% | 100% | 63% |
| Heron (42nd Budapest) | 0% | 73% | 30% | 100% | 76% |
| | 50% | 70% | 20% | 100% | 76% |
| **Recommended (Budapest + Ripper's Bay)** | 0% | 89% | 56% | 100% | 91% |
| | 50% | 82% | 34% | 100% | 87% |

The full output is in `ramp_simulation_output.txt`.

### Findings

1. **Going second guarantees 7 runes on T3**, and Budapest reaches 8 in 87–91% of games.
2. **Going first, Budapest reaches 7+ runes in 82–89% of games.** Because the Legend refunds 2 runes on a 7+ play, the deck turns on at T3 almost every game.
3. **Removal mostly hurts the first player.** At 50% removal, the chance of 8 runes going first drops about 20 points, but going second it drops only about 3. Retreat with a fresh unit and Find Your Center do not need a unit to survive.
4. **Ripper's Bay never changes the 7+ number.** It only turns some 7-rune turns into 8-rune turns, and only when going first: +5 points with no removal, +2 at 50% removal.
5. **Cutting Life from Stone costs ramp.** The Guangzhou list, which plays none, loses 5–8 points compared with Shanghai.
6. **Classic is a different plan.** It reaches 8 runes on T3 only 5–10% of the time going first.
7. **The Heron build trades ramp for payoffs.** With only 5 cheap units and no Life from Stone, it reaches 7+ going first in 70–73% of games.
8. **The 10th Qingdao list ramps the most** (90% / 54% going first with no removal, 86% / 33% at 50%). Two things explain it: Ripper's Bay (+5 points on 8+, as in the what-if row) and Energy Conduit, which needs no unit, so removal hurts this list the least. The Conduit adds Energy, not a rune.
9. **The 6th Convergence ramps less than the other Budapest lists** (86% / 44%). It plays 1 Retreat and 2 Discipline fewer, and Discipline draws cards.
10. **Strigian Oracle works as a cheap unit** for Retreat and Life from Stone. The 12th Qingdao ramps like the Shanghai lists (83% / 43%).

### What each cut costs in ramp

Every 2-card cut from the Budapest list, going first, ranked by the chance of 7+ runes on T3. "Non-ramp" means a card the model treats as a blank, such as Charm, Back Off or Bellows Breath.

| Cut (−2 cards) | No removal: 7+ | No removal: 8+ | 25% removal: 7+ | 25% removal: 8+ |
|---|---|---|---|---|
| **2 non-ramp** | **89.0%** | **51.1%** | **85.6%** | **41.4%** |
| Non-ramp + Lonely Poro | 87.7% | 48.7% | 84.2% | 39.3% |
| Non-ramp + Steel Paws | 87.7% | 50.1% | 84.0% | 39.6% |
| Non-ramp + Scuttle Crab | 87.2% | 47.9% | 83.8% | 38.8% |
| Non-ramp + Life from Stone | 86.3% | 44.4% | 83.6% | 36.4% |
| 2 Lonely Poro | 86.1% | 45.4% | 82.9% | 37.2% |
| Non-ramp + Retreat | 86.0% | 44.8% | 82.0% | 35.6% |
| Steel Paws + Lonely Poro | 86.0% | 46.9% | 82.5% | 37.3% |
| 2 Steel Paws | 85.8% | 48.6% | 82.1% | 37.6% |
| Lonely Poro + Scuttle Crab | 85.6% | 44.7% | 82.4% | 36.6% |
| Steel Paws + Scuttle Crab | 85.4% | 46.1% | 82.0% | 36.6% |
| Lonely Poro + Life from Stone | 85.2% | 42.3% | 82.4% | 34.4% |
| Steel Paws + Life from Stone | 85.1% | 43.4% | 82.2% | 34.5% |
| 2 Scuttle Crab | 84.9% | 43.8% | 81.8% | 36.0% |
| Lonely Poro + Retreat | 84.9% | 42.4% | 81.0% | 33.6% |
| Steel Paws + Retreat | 84.8% | 43.7% | 80.8% | 34.0% |
| Scuttle Crab + Life from Stone | 84.6% | 41.6% | 81.9% | 33.9% |
| Scuttle Crab + Retreat | 84.3% | 41.8% | 80.5% | 33.1% |
| 2 Life from Stone | 82.8% | 36.9% | 81.0% | 30.4% |
| Life from Stone + Retreat | 82.5% | 36.9% | 79.5% | 29.4% |
| 2 Retreat | 82.1% | 37.9% | 77.7% | 29.3% |

**Cost per copy cut, in the chance of 7+ going first:**

- **Non-ramp card:** about 0.
- **Cheap unit:** about 1.3–1.8 points. Fewer units mean Retreat and Life from Stone get stuck in hand more often (from 32% to 37–40% of games).
- **Life from Stone or Retreat:** about 2.7–3.5 points. Cutting all 3 Life from Stone drops 7+ to 78% and 8+ to 29%, below the Shanghai build.

### Energy Conduit in place of a ramp card

Energy Conduit swapped for 1 Retreat or 1 Life from Stone in the Budapest list, with each third Battlefield. Chance of 7+ / 8+ runes on T3 (Energy Conduit counts as one extra Energy, not a rune):

| Battlefield | Variant | Going 1st, no removal | Going 1st, 50% removal | Going 2nd, no removal |
|---|---|---|---|---|
| Ripper's Bay | 9 ramp (recommended) | 89.0% / 56.2% | 81.8% / 33.8% | 100% / 90.8% |
| Ripper's Bay | −1 Retreat, +1 Conduit | 90.0% / 52.2% | 83.7% / 30.3% | 100% / 91.6% |
| Ripper's Bay | −1 Life from Stone, +1 Conduit | 90.2% / 53.5% | 85.8% / 33.0% | 100% / 91.9% |
| Forgotten Monument | 9 ramp | 89.0% / 51.1% | 81.8% / 31.4% | 100% / 90.8% |
| Forgotten Monument | −1 Life from Stone, +1 Conduit | 90.2% / 48.5% | 85.8% / 30.6% | 100% / 91.9% |
| Forgotten Monument | −1 Retreat, +1 Conduit | 90.0% / 48.8% | 83.7% / 28.6% | 100% / 91.6% |

- **The swap trades 8+ for 7+.** Going first, 7+ rises by about 1 point with no removal and 2–4 points at 50% removal, because the Conduit needs no unit. 8+ falls by about 3–4 points, because a Conduit played on T2 replaces a rune that Retreat or Life from Stone would have added earlier.
- **With Ripper's Bay, swap Life from Stone, not Retreat.** Retreat is worth +2 there, so cutting it loses more 8+ (−4.0 against −2.7).
- **With Forgotten Monument, both swaps cost about the same 8+** (−2.3 to −2.6); cutting Life from Stone keeps more 7+ under removal.

### Adding payoffs: the chance of a 7+ play on T3

A second model tracks the payoffs in hand. A **7-payoff** is Thousand-Tailed Watcher, Astral Heron or Tasty Faefolk with 7+ runes, or Steel Paws already on board (Empower 7). An **8-payoff** is The Empyrean with 8+ runes. Nasus, Ascended, the Champion, is always available with 8+ runes. The mulligan keeps one payoff. Going first:

| Variant (39 cards) | Removal | 7+ | 8+ | Any 7+ play on T3 | Without using Nasus |
|---|---|---|---|---|---|
| Budapest (3 Watcher + 3 Empyrean) | 0% | 88.8% | 49.2% | 82.8% | 77.2% |
| **+2 Heron/Tasty, −2 non-ramp** | 0% | 88.7% | 48.8% | **85.8%** | **83.1%** |
| +2, −2 Discipline | 0% | 88.4% | 48.4% | 85.7% | 82.9% |
| +2, −2 Lonely Poro | 0% | 85.8% | 43.4% | 82.5% | 80.2% |
| +2, −2 Scuttle Crab | 0% | 84.7% | 41.6% | 81.0% | 78.8% |
| +2, −2 Life from Stone | 0% | 82.5% | 35.1% | 78.6% | 76.1% |
| +2, −2 Find Your Center | 0% | 79.1% | 37.2% | 76.3% | 74.2% |
| Budapest | 25% | 85.1% | 39.7% | 76.3% | 71.9% |
| **+2 Heron/Tasty, −2 non-ramp** | 25% | 85.0% | 39.2% | **80.5%** | **78.3%** |

- **Going second,** every variant has a 7+ play in 98–99.5% of games, so the change matters mainly when going first.
- **"Without using Nasus"** shows the gain more clearly. Nasus is a single card; playing it on T3 exposes it to removal and leaves T4 to depend on your hand.
- **Cutting ramp to add payoffs backfires:** you hold the payoff but reach 7 runes less often.
- The base numbers differ slightly from the main table (88.8% vs 89.0%) because this mulligan keeps a payoff.

### Deflect sensitivity

The main model picks the removal target at random. With Deflect, the opponent must pay an extra rune to target Steel Paws, so they usually pick another unit. This test makes the opponent always prefer a non-Deflect unit; when only Steel Paws is on board, they pay the extra rune 100%, 50% or 0% of the time. Going first, chance of 7+ / 8+ on T3:

| Variant | Removal | Random target | Pays 50% | Never pays |
|---|---|---|---|---|
| Budapest | 25% | 85.6% / 41.4% | 86.1% / 42.0% | 86.6% / 42.8% |
| −2 Steel Paws | 25% | 82.1% / 37.6% | 82.3% / 37.9% | 82.5% / 38.2% |
| −2 Lonely Poro | 25% | 82.9% / 37.2% | 83.3% / 37.9% | 83.8% / 38.7% |
| −2 Scuttle Crab | 25% | 81.8% / 36.0% | 82.4% / 36.9% | 83.1% / 38.1% |
| Budapest | 50% | 81.8% / 31.4% | 82.7% / 32.9% | 83.7% / 34.4% |
| −2 Steel Paws | 50% | 78.0% / 26.4% | 78.4% / 27.1% | 78.9% / 27.8% |
| −2 Lonely Poro | 50% | 79.3% / 28.8% | 80.1% / 30.4% | 81.1% / 31.9% |
| −2 Scuttle Crab | 50% | 78.3% / 28.1% | 79.6% / 30.1% | 80.8% / 32.1% |

- **The overall gain is small** (+1 to +2 points). Steel Paws is often returned to hand by Retreat on T1, before any removal happens.
- **It changes the cut order:** with Deflect taken into account, Steel Paws is the cheap unit most worth keeping. If a unit must go, cut Lonely Poro first.

### What the simulation does not capture

- It measures **ramp and payoff availability only**. It does not measure early board fights, which are the strength of Ravenbloom + Stupefy, nor scoring.
- Removal is modeled as one hit between T1 and T2. A real opponent picks the best target; the Deflect test above covers part of that.
- It does not model Battlefield control, so it cannot say how often the Heron can be played straight to a Battlefield.
- The mulligan follows a fixed rule. An expert player would mulligan better.

---

## 8. Single-card checks (tournament placement only)

Win-rate data was not available, so these checks compare the average placement percentile of lists with and without each card. Lower is better.

| Card or package | Lists with it | With | Without | Reading |
|---|---|---|---|---|
| **2–3 Life from Stone** | 6th, 17th Budapest · 6th Convergence · 10th, 12th Qingdao | **1.6%** (median 1.1%) | 5.8% (median 5.7%) | The clearest signal in the data |
| Ripper's Bay | 1st, 15th, 16th Shanghai/Guangzhou · 42nd Budapest · 10th Convergence · 10th, 12th Qingdao | 5.5% (median 3.7%) | 2.8% (median 1.9%) | No sign of improvement, but both Qingdao lists play it |
| Astral Heron | 8th Manila, 15th Guangzhou, 42nd Budapest | 7.0% | 3.4% | No sign of improvement |
| Tasty Faefolk | 13th $9K, 15th Guangzhou, 3rd Convergence | 6.8% | 3.4% | Mostly in weaker finishes; the 3rd Convergence is the exception |
| Sprite Queen (Side) | 13th $9K, 17th Budapest | 5.4% | 4.0% | Neutral |
| Ravenbloom + Stupefy | 1st, 8th, 13th, 15th, 16th · 3rd, 10th Convergence · 12th Qingdao | 5.0% (median 2.6%) | 3.0% (median 2.2%) | Popular; close to neutral |

**Notes on these checks:**

- **Ravenbloom and Stupefy always appear together** in the same lists, so their individual effects cannot be separated.
- **The samples are very small** (2 to 8 lists per card). None of these differences is statistically reliable.
- **The Life from Stone signal overlaps with the Budapest build** (4 of its 5 lists), so it cannot be separated from the rest of that build. It does match the ramp model, where Life from Stone is among the most costly cards to cut (Section 7).
- **Apart from Life from Stone, none of these cards shows evidence of improving results.** Astral Heron was in the recommended list from 2026-12-01 to 2026-12-07 on the strength of the ramp model, not of placement; it was removed because none of the 3 best Ripper's Bay lists plays it.

---

## 9. Final recommendation

```
Legend:
1 Nasus, Curator of the Sands

Champion:
1 Nasus, Ascended

MainDeck:
1 Back Off
3 Bellows Breath
3 Defy
3 Discipline
3 Find Your Center
3 Life from Stone
3 Lonely Poro
1 Not So Fast
3 Retreat
3 Scuttle Crab
3 Steel Paws
3 Temporal Breach
3 The Empyrean
3 Thousand-Tailed Watcher
1 Time Warp

Battlefields:
1 Ripper's Bay
1 Rockfall Path
1 Sigil of the Storm

Rune Pool:
5 Calm Rune
7 Mind Rune

Sideboard:
1 Charm
2 Convergent Mutation
1 Decree of Focus
1 Decree of Insight
1 Hush
2 Tomb-Raider Barbara
1 Twilight Shroud
1 Vilemaw
```

**Rules check:** Main Deck 39 + Champion, Sideboard 10, Runes 12, no card above 3 copies. **Total cards to buy: 66.**

**The Main is the 6th-place Budapest Main with Not So Fast in place of Charm.** Every card in it is played by the 3 best Ripper's Bay lists: 1st Shanghai (4 points), 10th Qingdao (10) and 12th Qingdao (10). The Battlefield and Sideboard changes follow those 3 lists. "Avg" is the weighted average number of copies in them.

| Change from the 6th Budapest | Why |
|---|---|
| Battlefield: **−Forgotten Monument, +Ripper's Bay** | Player's decision (2026-12-07). All 3 best Ripper's Bay lists play exactly Rockfall Path, Sigil of the Storm and Ripper's Bay. |
| Main: **−1 Charm, +1 Not So Fast** | Rule of the player's 4 base lists, weighted by placement points (28 in total): Not So Fast fills this Main slot in 57% of the weight (10th Qingdao, 6th Convergence), against 32% for Tomb-Raider Barbara and 32% for Charm. |
| Side: **−2 Not So Fast** (one moved to the Main), **+1 Decree of Focus**, **+1 Charm** (from the Main) | Charm sits in the Side in 46% of the base-list weight (10th Qingdao, 17th Budapest), against 32% in the Main (6th Budapest). Decree of Focus: all 3 best Ripper's Bay lists play 1. |
| Side: **−1 Decree of Insight (2 → 1), −1 Unchecked Power** | Decree of Insight avg 0.6; none of the 3 best plays Unchecked Power. |
| Side: **+2 Convergent Mutation** | Player's choice; the 10th Qingdao plays 2 in the Side. A 2E Reaction with no Power cost: a small unit takes the Might of a big one, which saves it from damage-based removal or wins a fight. It needs two friendly units, so it does little before T3. |

**Sideboard rule ("9 ramp 9 drop 2", 2026-12-07).** The player named the strategy of 9 ramp cards and 9 cheap units and took as base the 4 lists that play it: 10th Qingdao, 6th Budapest, 6th Convergence and 17th Budapest. Their Sideboards weigh 2; the other best lists (1st Shanghai, 12th Qingdao, 3rd Convergence, 8th Manila) weigh 1. Ranked by weighted Side copies, the 8 cards kept besides Convergent Mutation lead the list: Tomb-Raider Barbara 1.25 (1.67 counting the Main), Twilight Shroud, Hush and Decree of Insight 1.08, Decree of Focus 0.92, Vilemaw 0.83. Unchecked Power (0.67) is next; the player is still considering it, in place of the 2nd Convergent Mutation. The player keeps exactly 1 Charm; it went to the Side and Not So Fast to the Main (see the table above).

**What the 3 best share and this list keeps:** every card all 7 Ripper's Bay lists play (Watcher, Find Your Center, Discipline, Scuttle Crab, Temporal Breach, Steel Paws, Retreat, Defy, Bellows Breath, Time Warp, Tomb-Raider Barbara, Hush), plus Life from Stone, Back Off and The Empyrean, which all 3 best play and some of the other 4 do not.

**History of the list:**

- **2026-12-01:** 2 Astral Heron replaced 1 Charm and 1 Bellows Breath. The reason came from the simulation (+3 points of 7+ plays on T3), not from tournament data.
- **2026-12-07:** with the weight on the 3 best Ripper's Bay lists, none of which plays Astral Heron, the Heron left and Bellows Breath and Charm came back, so the Main is again the 6th Budapest Main. Energy Conduit (from the 10th Qingdao) was tried in the Charm slot and adds ramp, but the player chose Charm. In the Sideboard, Whiteflame Protector and Decree of Insight tied for the last slot in the 3 best (avg 0.58 each). Whiteflame lost the tie on the 7 Ripper's Bay lists (0.46 vs 0.74) and on all 13 lists (0.31 vs 1.13), so Convergent Mutation (avg 0.83) took its slot.
- **2026-12-07 (later):** with the "9 ramp 9 drop 2" Sideboard rule, the Side Charm became a 2nd Convergent Mutation, leaving 1 Charm in total.
- **2026-12-07 (last):** weighted by the 4 base lists' placement points, Not So Fast replaced Charm in the Main and Charm took the Side slot of Not So Fast.

**Do not cut** Defy, Find Your Center, Thousand-Tailed Watcher, Discipline or Time Warp to make room: the first three are 3 copies in every list, Discipline is 3 in 12 of 13 lists, and every list plays at least 1 Time Warp. **Keep all ramp and all cheap units:** every cut there costs ramp (Section 7).

### Battlefield plan (best-of-3, no repeats)

| Game situation | Battlefield | Why |
|---|---|---|
| Game 1 (turn order not yet decided) | Rockfall Path | Neutral. With Temporal Breach it becomes permanent removal, and blinks also trigger the Legend. |
| Going second | Sigil of the Storm | Conquering it costs a rune, which discourages the opponent, who goes first and has the initiative. |
| Going first | Ripper's Bay | Retreat on a ready unit there ramps +2, which only matters going first: 8+ runes on T3 rise from 51% to 56%. |

**Why Ripper's Bay (changed 2026-12-07).** Its weighted presence rose from 32% to 50% with the new lists, and all 3 best Ripper's Bay lists play exactly Rockfall Path, Sigil of the Storm and Ripper's Bay, including the 10th Qingdao, the best Nasus at the 1000+ Regional. It never changes the chance of 7+ runes; it turns some 7-rune turns into 8-rune turns when going first. Placement alone shows no edge for it (Section 8), so the choice rests on the Regional results and on the player's decision.

### Play tips

- **Default to going first**, especially against aggressive or tempo decks. Go second only against slow, control or ramp decks, where the opponent's extra turn is worth little.
- **T1 unit when going first:** Steel Paws is the hardest to remove (Deflect makes the opponent pay a rune), and Steel Paws + Retreat ramps on T1. Lonely Poro still gives value if removed, provided it dies alone.
- **Find Your Center is the safest ramp.** It does not depend on any unit.
- **Ripper's Bay:** keep a unit there from your previous turn, then Retreat it for +2 runes instead of +1.
- **Not So Fast costs 1 Power:** hold it to protect Watcher, Empyrean or Nasus from targeted removal; casting it before T3 costs a rune of ramp.
- **Convergent Mutation:** hold it until you have a 7+ unit on board. In response to damage-based removal on a small unit, raise its Might to the big unit's.
- **Avoid hiding cards before T3.** Hidden costs 1 Power, which is a rune lost from the ramp plan.
- **Play the 7+ card first and use the Legend refund before hiding a card.** The 2 readied runes stay up for the opponent's turn.
- **Temporal Breach needs to be hidden to save a unit from removal** during the opponent's turn. When it resolves it repeats the unit's on-play effect (Watcher −3, Empyrean draw 2, Barbara) and triggers the Legend.
- **Never use Temporal Breach on your own unit at Rockfall Path.** Units can't be played there, so it would stay banished. For the same reason, it is permanent removal against enemy units there.
- **Empyrean Show Off:** normally show a card that is already on the board, so you give the opponent no information. Show Time Warp only when you want Predict 4.

### Alternatives

- **Energy Conduit instead of Not So Fast in the Main,** as the 10th Qingdao plays it. It is the only option that adds ramp: going first, 7+ / 8+ runes on T3 rise from 89% / 56% to 92% / 59%, and at 50% removal from 82% / 34% to 87% / 36%.
- **A 2nd Time Warp or a Main Twilight Shroud instead of Not So Fast:** the 10th Qingdao plays 2 Time Warp; the 12th Qingdao and the 3rd Convergence play Twilight Shroud in the Main.
- **Unchecked Power instead of the 2nd Convergent Mutation:** 3 of the 4 base lists play it in the Side; it is the next card by the Sideboard rule.
- **Astral Heron (1–2) instead of Not So Fast or Bellows Breath:** +3 points of 7+ plays on T3 in the payoff model (Section 7), but none of the 3 best Ripper's Bay lists plays it.
- **Tasty Faefolk** as an extra 7-cost payoff against removal-heavy fields. It has a lower ceiling but is never a dead card.
- **Forgotten Monument instead of Ripper's Bay,** as the 6th and 17th Budapest play it: no scoring there until each player's 3rd turn, which is when Nasus comes online.
- **Shanghai build** if you prefer contesting the board early: 3 Ravenbloom Student, 2–3 Stupefy and Ripper's Bay. It won one of the events but ramps less reliably.

---

## 10. Limitations

- **Small sample.** Only 13 lists, with 1–5 per build.
- **Correlated lists.** Lists from the same event are not fully independent, because players share lists. Three lists come from Budapest, three from Convergence V, and two each from Shanghai and Qingdao.
- **Placement is not win rate.** Match records exist only for the four Tier 2 lists (Budapest 9-2-1, 8-2-1 and 8-3-0; Manila 9-3-0); none were provided for Convergence V or Qingdao, so the analysis still uses placement.
- **The simulation models ramp and payoff availability only** (Section 7). Deflect is covered only as a sensitivity test, and Battlefield control is not modeled.
- **Rules from play experience.** The Astral Heron interactions and the Hidden and Deflect details were confirmed by the player, not by an official rules document.
- **Single source for some cards.** The text of Life from Stone, The Empyrean, Hush and Tasty Faefolk comes from one database only. The text of Strigian Oracle, Energy Conduit, Siphoning Strike, Whiteflame Protector, En Garde and Convergent Mutation was pasted by the player and not cross-checked.

---

## 11. Reproducing the numbers

| File | Content |
|---|---|
| `reports/nasus-final-report.md` | This report |
| `reports/nasus-relatorio-final-pt.md` | Portuguese translation |
| `data/nasus/decks.json` | The 13 decklists |
| `src/riftbound_analytics/ramp_sim.py` | Monte Carlo ramp simulation |
| `src/riftbound_analytics/usage.py` | Weighted card-usage calculator |
| `src/riftbound_analytics/validation.py` | Deckbuilding rule checks |

**To re-run** (from the repository root, after installing):

```bash
riftbound-analytics usage --decks data/nasus/decks.json --weighting tiered
riftbound-analytics validate --decks data/nasus/decks.json
riftbound-analytics ramp --games 100000 --removal 0 0.25 0.5
```

The cut-ranking, payoff and Deflect tables in Section 7 came from one-off variants of the simulation built on the same model.

---

## 12. Sources

- Card text: Riftcodex API, which mirrors Riot's official card gallery — https://api.riftcodex.com/
- riftbound.gg, Life from Stone — https://riftbound.gg/cards/rad-029-life-from-stone/
- riftbound.gg, The Empyrean — https://riftbound.gg/cards/rad-060-the-empyrean/
- riftbound.gg, Hush — https://riftbound.gg/cards/rad-041-hush/
- riftbound.gg, Astral Heron (printed text and errata) — https://riftbound.gg/cards/ven-044-astral-heron/
- Riftbound FAQ, Astral Heron (current text and rulings) — https://www.riftboundfaq.com/cards/astral-heron
- RiftAtlas, Tasty Faefolk — https://riftatlas.com/card/OGN-075
- Hyperlinked Riftbound Core Rules (effective 2026-07-16) — https://jeff425.github.io/hyperlinked-rb-cr/
- Riftbound Nasus Champion Deck Guide — https://riftboundguide.com/2026/07/23/riftbound-nasus-champion-deck-guide/
- Decklists and event results: exported from a decklist site.
- Gameplay rules not stated on cards (rune counts, mulligan, best-of-3 Battlefield rule, Hidden and Deflect details, Astral Heron interactions, common play patterns): explained by an experienced player during the analysis.
