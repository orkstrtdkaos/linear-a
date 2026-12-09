# Theory scoring: one rubric for our claims and everyone else's

*2026-12-09, Erik's idea. Prior art: a quick search found qualitative criteria (Pope's* The Story of Decipherment*, Robinson's* Lost Languages*, Zender's conditions for decipherment, Ferrara and Tamburini's survey of methods), and the standing complaint against bad decipherments, that a method is "too flexible" if other languages fit just as well. I didn't find a published numeric scoring rubric. This one turns those criteria into a score.*

## The eight questions (0, 1 or 2 points each; 16 maximum)

1. **Kill condition.** Does the claim say what would prove it wrong? 2 = stated and checkable now; 1 = vague or only checkable with new finds; 0 = none.
2. **Prediction.** Did it predict something it wasn't built from? 2 = a prediction that came true on new or held-out data; 1 = it predicts, but nothing has been checked yet; 0 = it only fits what it was built on.
3. **Beats chance.** Would a random or fake alternative do as well? 2 = tested against a null and clearly beats it; 1 = beats it modestly, or many tests were run (so the winner might be luck); 0 = untested, or the null does as well.
4. **Freedom.** How many choices did the author get to make per thing explained? 2 = few (the data forced the answer); 1 = some; 0 = many (sound changes, emendations or meanings picked to fit).
5. **Independent lines.** How many separate kinds of evidence agree: internal arithmetic, Linear B continuity, archaeology or findspot, typology? 2 = three or more; 1 = two; 0 = one.
6. **Coverage.** Does it face the awkward cases? 2 = explains the relevant cases and deals openly with the counterexamples; 1 = explains most and mentions the rest; 0 = cherry-picks.
7. **Survived checking.** Has anyone outside the author tested it? 2 = checked independently and held up; 1 = checked once, or only by us; 0 = not yet.
8. **Knows the field.** Does it cite what's already published on the question? 2 = yes, and says what's new; 1 = partly; 0 = no. (We lost this point ourselves on 2026-12-08.)

**Gate:** with 0 on question 1 (no kill condition), the claim can't rank above *speculation*, whatever else it scores.

**Bands:** 14–16 *established* · 10–13 *strong* · 6–9 *live hypothesis* · 3–5 *speculation* · 0–2 *noise*.

## Calibration: the rubric has to rank known cases correctly

If these come out in the wrong order, the rubric is wrong, not the cases. The scores are my judgment, written down so Erik and Klee can argue with them.

| Claim | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Total | Band |
|---|---|---|---|---|---|---|---|---|---|---|
| Ventris: Linear B is Greek | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 16 | established |
| *ku-ro* means "total" | 2 | 2 | 2 | 2 | 1 | 1 | 2 | 2 | 14 | established |
| Montecchi 2010: nine HT miscalculations | 2 | 1 | 2 | 2 | 1 | 2 | 1 | 2 | 13 | strong |
| di Mino, narrowed: Semitic loanwords in Linear A names and accounting words | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 9 | live hypothesis |
| Scribe 2 underlines his headings (ours, today) | 2 | 0 | 1 | 2 | 0 | 1 | 0 | 0 | 6 | live hypothesis |
| *je-di* is a month name (ours) | 2 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 5 | speculation |
| di Mino, whole claim: Minoan is a Semitic language | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 4 | speculation |

What the calibration shows:
- The order looks right: Ventris on top, a whole-language decipherment near the bottom.
- **Narrowing a claim can raise its score.** The same di Mino data scores 9 as "loanwords in names and accounts" and 4 as "Minoan is Semitic". The rubric rewards saying exactly as much as the evidence carries.
- **Our own two new claims score low, and they should.** Neither has been checked for prior art, and neither has predicted anything yet. Prior art is the cheapest point either can pick up.

## How to use it
Every note that makes a claim gets a score line under its Prior art line: `Score: 6/16 (live hypothesis). Weakest: 2, 5, 7.` The weakest questions are the to-do list.


## Impact: how much it matters if true (Erik, 2026-12-09)

Strength says how well supported a claim is. Impact says how much reading Linear A would change if it were true. Three questions, 0–2 each, 6 maximum:

1. **Reach.** How much of the corpus does it touch? 0 = under 1% of the 1,719 inscriptions; 1 = 1–10%; 2 = more than 10%.
2. **Leverage.** What does settling it unlock? 0 = nothing beyond itself; 1 = a whole class of questions (all the metrology, all the attributions); 2 = readings across the corpus.
3. **Language.** Does it bear on what language Minoan is, or on sound values? 0 = no; 1 = indirectly; 2 = directly.

| Claim | Strength /16 | Reach | Leverage | Language | Impact /6 |
|---|---|---|---|---|---|
| Ventris: Linear B is Greek | 16 | 2 | 2 | 2 | 6 |
| *ku-ro* = "total" (34 inscriptions) | 14 | 1 | 1 | 0 | 2 |
| Montecchi: HT miscalculations (9 tablets) | 13 | 0 | 1 | 0 | 1 |
| Fraction values, Corazza et al. 2021 (~168 inscriptions) | 11 | 1 | 1 | 0 | 2 |
| Semitic loanwords in names and accounting words | 9 → **names part killed 2026-12-09** (Linear B control) | 1 | 1 | 1 | 3 |
| Scribe 2 underlines his headings (ours) | 6 | 0 | 1 | 0 | 1 |
| *je-di* is a month (ours; 4 inscriptions) | 5 | 0 | 1 | 0 | 1 |
| Minoan is a Semitic language (570 inscriptions with syllabic words) | 4 | 2 | 2 | 2 | 6 |

**Priority** comes from the two together. Work goes first to claims that are **high-impact and not yet strong**, where a test would move the most. The shaded corner of `figures/claims_strength_vs_impact.png` marks them. A strong, low-impact claim (the miscalculations) is settled and small. A weak, low-impact claim (*je-di*, Scribe 2) is fine for a free hour, not the main line.

**What it says now:** the main line is the Semitic question, narrowed. "Minoan is Semitic" carries the biggest impact on the board, but our test already found the whole vocabulary doesn't beat chance. "Loanwords in names and accounts" is the version with signal. The next test should push that one either up to *strong* or down to *noise*: pre-register it on Hagia Triada tablets the earlier runs didn't use.


**Update, 2026-12-09 afternoon:** the pre-registered Linear B control killed the names half of the loanword claim (`PREREG_LINB_NAMES_CONTROL.md`). What survives is the narrower anchor-word claim: *ku-ro* and *ki-ro*, *su-pu* and a few vessel and grain words whose meanings are fixed by arithmetic and ideograms, matching Akkadian. That's Gordon's, decades old (prior art), strength about 9/16, impact 2/6. It's the version to test next, beside a Linear B control: do Greek accounting words match Akkadian as well?


**Update, 2026-12-09, Run 7:** with a Greek control, none of the root-skeleton language signals survive, and the method itself looks blind (`PREREG_GREEK_CONTROL.md`). Rescored: *Semitic loanwords in names*, noise. *Linear A fits Semitic better than chance* (Run 2), noise. *Egyptian in commodity words and headings* (Run 5), noise. Unchanged, because they don't rest on root-skeleton matching: the arithmetic anchor words (Gordon's, about 9/16) and di Mino's morphology kernel, which we haven't independently tested.
