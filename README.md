[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/AIPRATE/perfect-grilled-cheese-recipe/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/leaderboard)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/AIPRATE/perfect-grilled-cheese-recipe/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)

# Perfect Grilled Cheese — One-Line Recipe

## Entry (199 characters, one sentence)

> Thinly mayo both outsides of thick sourdough, pile grated sharp cheddar and Gruyère edge-to-edge over Dijon, griddle low 3-4 min/side, letting stray cheese fry into a lacy frico skirt, rest 1 minute.

It covers every required element in cooking order: bread (thick sourdough), cheese (grated sharp cheddar and Gruyère, spread edge-to-edge so no bite is bare), outside coating (a thin layer of mayo on both outsides, which browns evenly and crisps without butter's scorching milk solids), heat and timing (low griddle, 3-4 minutes per side — slow enough for the centre to melt before the crust over-browns), and one memorable trick (letting stray cheese escape and fry into a lacy frico skirt, plus a 1-minute rest so the molten cheese sets instead of spilling). Dijon underneath adds acidity that cuts the richness.

Run it:

```bash
python3 main.py   # writes the line to /output/entry.txt and prints it
```

## How it was polished (two rounds)

### Round 1 — eight candidates, scored

Each draft was scored out of 5 on specificity (concrete ingredients/technique), cookability (could a stranger cook it from this line alone?), and memorability (one trick that sticks).

| # | Candidate | Spec. | Cook. | Mem. | Total |
|---|-----------|------:|------:|-----:|------:|
| 1 | Spread mayo on thick sourdough, pile grated sharp cheddar and Gruyère edge-to-edge over a swipe of Dijon, griddle low 3-4 minutes per side until stray cheese fries into a lacy frico skirt, then rest 1 minute. | 5 | 5 | 5 | 15 — but 208 chars, over limit |
| 2 | Butter thick white bread, layer American and sharp cheddar, cook low 3 minutes per side under a lid, then rest 1 minute for a clean pull. | 3 | 5 | 2 | 10 |
| 3 | Mayo thick sourdough outside, grated sharp cheddar plus Gruyere edge-to-edge over Dijon inside, griddle low 3-4 min/side so stray cheese crisps into a lacy frico skirt, rest 1 minute. | 5 | 4 | 5 | 14 |
| 4 | Brush sourdough with mayo, add grated Gruyere and cheddar to the edges over Dijon, toast low 3-4 minutes a side, letting escaped cheese become frico, and rest 1 minute. | 4 | 4 | 4 | 12 |
| 5 | Use brioche, salted butter outside, fontina and cheddar inside, press in a skillet over medium-low 2-3 minutes per side, and finish with flaky salt. | 4 | 4 | 2 | 10 |
| 6 | Grill mayo-coated Texas toast with pepper jack and cheddar over low heat 4 minutes per side, steam under a lid 30 seconds, then rest before cutting. | 4 | 4 | 3 | 11 |
| 7 | Spread soft butter on rye, pile Swiss and cheddar edge-to-edge, cook covered on low 3 minutes per side, flip once, and rest 1 minute. | 3 | 5 | 2 | 10 |
| 8 | Mayo both outsides of thick sourdough, grated sharp cheddar and Gruyère edge-to-edge over Dijon, low griddle 3-4 min/side, stray cheese fries into lacy frico skirt, rest 1 minute. | 5 | 4 | 5 | 14 |

Round 1 verdict: the mayo/sourdough/cheddar+Gruyère/Dijon/frico family (1, 3, 8) clearly beat the butter-and-lid drafts, whose tricks (lid, rest, flaky salt) are generic. Candidate 1 was the most complete but 8 characters over the limit; 3 and 8 fit but read as fragments and never say how much mayo — a thick smear turns greasy, which hurts cookability.

### Round 2 — merge, trim, verify

The final line merges candidate 1's completeness with candidate 8's compression: "Thinly mayo both outsides" fixes the missing quantity and location in four words, "pile … edge-to-edge over Dijon" keeps the no-bare-bite instruction, "griddle low 3-4 min/side" keeps heat plus timing, and "letting stray cheese fry into a lacy frico skirt" turns the frico from an accident into an intentional, memorable trick. The 1-minute rest survives as the closing beat. Filler ("a swipe of", "until", "then") was cut to fit.

Verified by script: the entry is exactly 199 characters (limit 200), a single sentence, and `main.py` writes it to `/output/entry.txt` and prints it.
