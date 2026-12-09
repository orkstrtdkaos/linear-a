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
