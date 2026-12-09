# Ruled lines by scribe: a school, or one man's habit?

*2026-12-09, with Erik. His observation: some scribes separate lines with a horizontal rule. The question it fed: do the "dash" scribes (2, 9, 11, 24, from TENS_DOTS_DASHES.md) share other habits, as a group trained by one teacher might?*

**Method.** The 103 Hagia Triada tablets that the corpus assigns to a scribe and that have a SigLA drawing. A machine pass found long horizontal strokes covering at least 40% of the tablet's width, ignoring the outline. I checked every hit by eye. One was false (HT 16, the tablet's top edge) and was removed. One known rule was missed (HT 130, which slopes too steeply) and was added by hand. On the three tablets known to be ruled, the detector found 2 of 3. Counts are lower bounds. Data: `tests/ht_scribe_ruling_20261209.csv`. Figure: `figures/ruling_by_scribe.png`.

**Result.** 7 of 103 tablets have a ruled line: HT 101, 108 and 8b (Scribe 2), HT 117a (9), HT 96a (8), HT 86a (6), HT 130 (19). In every one, the rule divides sections (a new account, or the line above a *ku-ro*). None is ruled line by line.

- **Dash scribes as a group:** 4 of 35 ruled, against 3 of 68 for everyone else. Fisher's exact p = 0.22. **No sign of a school.**
- **Scribe 2 alone:** 3 of 10 ruled, against 4 of 93. p = 0.02. **Ruling looks like Scribe 2's own habit.**

**Caveat that could undo it.** A rule marks a second section, so a scribe who writes more multi-account tablets will rule more often. Scribe 2's tablets may simply hold more separate accounts. The test that separates habit from document type: among tablets with two or more accounts, does Scribe 2 rule them more often than other scribes do? Not run yet.

**Not done today:** row width (how the tens are laid out, in twos or threes), the other fingerprint. That's still Klee's want.

Plain version: in a family, everyone may have learned their handwriting from the same teacher, but only Grandpa underlines his totals. The underlining tells you about Grandpa, not about the school.
