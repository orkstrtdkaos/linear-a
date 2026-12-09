# Ruled lines by scribe: a school, or one man's habit?

**Prior art (Klee, 2026-12-09):** scribal styles in Linear A are studied (H. Tomas, "Linear A Scribes and Their Writing Styles", *Pasiphae* 5, 2011), and the SigLA team is already using machine learning on SigLA's data to propose which inscriptions share a scribe (IWCP 2021 paper). What hasn't turned up yet: numeral layout and ruling as measured features. So the tools aren't new; these particular habits may be. **Score:** Scribe 2 underlines headings, 6/16 (live hypothesis). Weakest: prediction, independent lines, outside checking.

*2026-12-09, with Erik. His observation: some scribes separate lines with a horizontal rule. The question it fed: do the "dash" scribes (2, 9, 11, 24, from TENS_DOTS_DASHES.md) share other habits, as a group trained by one teacher might?*

**Method.** The 103 Hagia Triada tablets that the corpus assigns to a scribe and that have a SigLA drawing. A machine pass found long horizontal strokes covering at least 40% of the tablet's width, ignoring the outline. I checked every hit by eye. One was false (HT 16, the tablet's top edge) and was removed. One known rule was missed (HT 130, which slopes too steeply) and was added by hand. On the three tablets known to be ruled, the detector found 2 of 3. Counts are lower bounds. Data: `tests/ht_scribe_ruling_20261209.csv`. Figure: `figures/ruling_by_scribe.png`.

**Result.** 7 of 103 tablets have a ruled line: HT 101, 108 and 8b (Scribe 2), HT 117a (9), HT 96a (8), HT 86a (6), HT 130 (19). In every one, the rule divides sections (a new account, or the line above a *ku-ro*). None is ruled line by line.

- **Dash scribes as a group:** 4 of 35 ruled, against 3 of 68 for everyone else. Fisher's exact p = 0.22. **No sign of a school.**
- **Scribe 2 alone:** 3 of 10 ruled, against 4 of 93. p = 0.02. **Ruling looks like Scribe 2's own habit.**

**Habit or paperwork? (checked the same morning).** Scribe 2's tablets aren't longer than anyone else's (4.5 lines on average against 4.9), and they hold no more sums (a *ku-ro* on 20% of them against 22%). Among tablets of 5 lines or more, he still rules 3 of 6, against 4 of 54 for everyone else (p = 0.017). None of his three ruled tablets has a *ku-ro*, and on two of them (HT 108, HT 8b) the rule sits right under the first line. **He underlines his heading.** That's a habit, not a sum line. The one thing not controlled for is the number of separate accounts on a tablet, which the corpus doesn't mark.

## Row width (Klee's want), same morning

How the tens are laid out when a number needs several: in rows of two, or rows of three? A machine pass found the short tens-dashes in each drawing, grouped the ones set close together, and counted the columns in each group. It was checked against the four tablets read by eye in the pilot (HT 94a and HT 119 for Scribe 9 in twos, HT 11b for Scribe 24 and HT 89 for Scribe 2 in threes), and it got all four right. Data: `tests/ht_dash_grids_20261209.csv`.

- **Only 26 grids on 21 tablets.** A grid needs 40 or more, so most tablets have none.
- **Scribe 9:** 3 tablets in twos, **2 in threes.** **Scribe 2:** one in twos, two in threes, one in fours.
- **Verdict:** row width doesn't fingerprint a scribe on this evidence. The pilot's "Scribe 9 writes in twos" rested on two tablets, and the full count breaks it. It may just track the number (60 is neat as three rows of two; 90 as three rows of three) rather than the hand. *That* is the next test: for each grid, does the width follow the number?

Two fingerprints were tested this morning. One held for a single scribe (ruling, Scribe 2), and one didn't hold (row width). Neither found a school.

Plain version: in a family, everyone may have learned their handwriting from the same teacher, but only Grandpa underlines his totals. The underlining tells you about Grandpa, not about the school.
