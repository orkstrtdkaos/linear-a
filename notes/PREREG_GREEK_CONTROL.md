# Pre-registration: the language tests rerun against a Greek control

*Written 2026-12-09 11:50 CST, before any of this was run.*

**Prior art.** Measuring chance resemblance is an old problem in comparative linguistics: Ringe (1992, *On Calculating the Factor of Chance in Language Comparison*), the Oswalt shift test, Turchin, Peiros and Gell-Mann (2010) on consonant classes, and Monte Carlo estimates of false cognates. Testing an undeciphered Aegean script against a known-language control is established too. Davis runs a control experiment on Cypriot Syllabic in his syllabotactic work, and di Mino calibrates his kernel suite on Linear B. So the idea isn't new. What's new here is applying it to our own root-skeleton runs, which lacked it (Run 6 showed the cost).

**The question.** Does Linear A match candidate language X better than Greek words written in the same script do?

**Data.**
- *Linear A*, from the Kaphtor corpus. Three groups as in Runs 3–5: all words of 2–4 signs with known values; names (hapax list entries); vocabulary (words in 3 or more documents). Plus the two Run 5 fields that gave the Egyptian signal: commodity words and tablet headings.
- *Linear B control*, from Shannon's Linear B lexicon (Chadwick and Ventris tags). All entries; personal names (*anthroponym*); non-name vocabulary (no anthroponym, toponym, theonym or ethnic tag). The Linear A names are compared with Linear B names, and every other Linear A group with Linear B non-name vocabulary.
- Same sign values, consonant merging and root lists as Runs 2–5: Semitic, Egyptian (yod kept), Luwian, Hurrian, Hattic. **Pre-Greek is left out**, because its list is made of Greek words and a Greek control would bias against it by construction.

**Statistic.** For each language and group: Linear A's match rate minus Linear B's, with words of 2 or more written consonants, compared within strata of the same skeleton length (2, 3 or 4 consonants) so that length can't drive the result. Significance comes from 2,000 permutations of the Linear A/B labels within each length stratum, one-sided (is Linear A higher?).

**Multiple comparisons.** 5 languages × 5 groups = 25 tests, so a result counts at **p < 0.002** (Bonferroni). Anything between 0.002 and 0.05 is reported as a hint, not a finding.

**Predictions and kill conditions, fixed now.**
- **Run 2 (Semitic, whole vocabulary):** I predict no significant excess over Greek. If none, the claim that Linear A fits Semitic better than chance is dead.
- **Run 4 (Semitic names):** already killed by Run 6. Predict no excess; this run is the stratified confirmation.
- **Run 5 (Egyptian commodity words and headings):** no prediction; I don't know. It survives only at p < 0.002.
- **Any other language** that shows up at p < 0.002 counts as a new lead, to be tested next on its own, with its own pre-registration.

Script, written after this commit: `tests/nulltest8_greek_control.py`.
