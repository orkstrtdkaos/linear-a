# Pre-registration: does the Semitic "names" signal also show up in Greek names?

*Written 2026-12-09 11:30 CST, before the test is run. Committed so the prediction can't move afterwards.*

**Prior art:** the Semitic matches in Linear A accounting words are Gordon's (*ku-ro* = *kullu*, and others). Di Mino's kernel suite calibrates every test on Linear B as Greek, but our own root-skeleton test (DIMINO_KEYSTONE_TEST.md, Runs 2–5) never had that control. Our tests ran on the whole corpus, so there are no unused Hagia Triada tablets to hold out. That's why the decisive test is the Linear B control, not a held-out set. (Correcting what I told Erik at 11:16: I said "tablets the earlier runs didn't use", and there aren't any.)

**Claim under test:** "Semitic loanwords in Linear A names and accounting words." Strength 9/16, impact 3/6. Its main evidence is Run 3: hapax list entries (likely personal names) matched Proto-Semitic roots at z = +2.28, beaten by only 2 of 40 fake languages.

**The control.** Run the identical test, same code, sign values, consonant merging, Semitic root list and 40 fake-language recipe, on **Linear B personal names**. These are the entries tagged *anthroponym* in the Chadwick and Ventris lexicon (Shannon's Linear B lexicon CSV), 2–4 signs, with 3 or more written consonants, as in Run 3. Linear B names are Greek or pre-Greek, not Semitic, apart from a handful.

**Predictions, fixed now:**
- **If the method is sound:** Linear B names show no Semitic excess. At least 4 of the 40 fakes score as high as Semitic, and Semitic's z sits below the Linear A names' +2.28.
- **Kill condition for the Linear A names result:** if Linear B names score as high as Linear A names (Semitic z ≥ +2.0, with 2 or fewer of 40 fakes reaching it), the test finds "Semitic" in Greek names too. The Linear A names signal is then an artifact of the method, and the claim drops to *noise* for names.
- **In between** (Semitic z between +1 and +2, or 3 of 40 fakes reaching it): the Linear A names result is weakened. I'll report it as weakened, without rescuing it.

**Descriptive only, not scored:** whether the method recognises four known Semitic loans in Linear B: *ku-mi-no* (cumin), *sa-sa-ma* (sesame), *ki-to* (tunic), *ku-ru-so* (gold). With only four words, this is a sanity check, not a test.

Script to be written after this commit: `tests/nulltest7_linb_names.py`.


## Result (run 2026-12-09, 17:25 UTC, after the commit above)

**The kill condition fired.**

| Names tested | n | Semitic z | Fakes reaching it |
|---|---|---|---|
| Linear A hapax list entries (Run 3) | 110 | +2.28 | 2 / 40 |
| **Linear B personal names (Greek)** | 575 | **+3.69** | **0 / 40** |
| Linear B names, subsampled to n ≈ 110 (post-hoc, 40 draws) | 110 | +2.70 mean | — |

Greek names "match Semitic" better than the Minoan names did, even at equal size. So the test can't tell a Semitic name from a Greek one, and the Linear A names result was never evidence of Semitic names. **The names claim drops to noise.**

The positive control matched all four known loans (*ku-mi-no*, *sa-sa-ma*, *ki-to*, *ku-ru-so*). With merged consonant classes and short skeletons, that says little, because almost anything matches.

**Why it fails, and what that takes down with it.** The null is the problem. The 40 fake languages are random strings drawn with Semitic consonant frequencies. A real language's words have shapes that random strings don't, and so does a real root list. Any natural language therefore "beats the fakes" against any natural root list. That reaches back past this claim. Runs 2–5 in DIMINO_KEYSTONE_TEST.md all used this null, so the Semitic whole-vocabulary edge (Run 2) and the Egyptian headings and commodity edge (Run 5) are suspect in the same way until rerun with a Linear B control. Not affected: di Mino's anchor words, whose meanings are fixed by arithmetic and ideograms (Gordon's *ku-ro* = *kullu* and the rest), and his morphology kernel (I), which uses no root list.

Script: `tests/nulltest7_linb_names.py`.
