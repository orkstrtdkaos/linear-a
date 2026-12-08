# The bookkeeping words — quick run (2026-12-08, with Erik)

*Erik's go-ahead after a literature check: Schoep 2002 did the qualitative version (a contextual analysis of logograms and sign-groups); Uchitel argues ka-pa, a common opener, is a place-name. This run is the quantitative check, with the kill condition written before it ran (AEVI_WANTS, free turn 68).*

## 1. Do header words specialise by commodity? **No: the kill condition fired.**

Header word = a word on a tablet's first line that isn't followed by a number. 452 tablets; 159 have one.

- **The header slot is mostly one-offs: 130 of its 148 different words appear on a single tablet.** A transaction vocabulary would repeat. This slot behaves like names (who or where), which fits Uchitel's reading of ka-pa as a place.
- **Only 5 header words recur on 3 or more tablets:** a-du (6), ka-pa (4), ki-ro (3), je-di (3), a-ka-ru (3). Each heads a mix: a-du heads grain, wine, cyperus, figs and men; ka-pa heads men, figs, grain and crews (`tests/header_words_20261208.csv`).
- **The pre-registered test:** 14 words on 2+ tablets (29 tablets). How far each word's commodity mix departs from the corpus baseline, against random tablets of the same count: observed 59.1, null mean 54.4, **p = 0.10** (5,000 draws). No reliable specialisation. Power is low (29 tablets), so "no signal found" rather than "no signal".
- **What that tells us:** the transaction type isn't carried by a header word. It's carried by the signs: the commodity logograms, the transaction signs like TE, and the few true accounting words (ku-ro, ki-ro, po-to-ku-ro).

## 2. ki-ro: does it behave like "owed / shortfall"? **Consistent, on every tablet where it can be tested.**

12 tablets carry ki-ro. Two shapes:

- **A list of people, "1" each, under a ki-ro heading:** HT 88, HT 94b, HT 117a, HT 55a. The names are counted, and ku-ro totals them (HT 88: 6; HT 94b: 5; HT 117a: 10). People each short one unit, or each owing one, fits; so does "persons outstanding".
- **A ki-ro amount beside a larger total:** HT 15 (400 beside 684 and 570), HT 34 (30 after 200, 245, 100, 70; an erased 7 beside it), HT 123+124a (ki-ro 6 beside totals of 93½ and 25⅙), HT 123+124b (5 beside 20). **In all of these, ki-ro is smaller than what it sits next to**, as a shortfall must be.
- **The best case is HT 30.** A first list (cyperus 14½, figs 7⅕, wine 8½, *23M 1, …) is followed by a ki-ro list of the *same commodities in smaller or equal amounts* (cyperus 8, wine ½, *23M 1, …). That's the shape of an account that says "due" and then "still owed". It's the same pattern as Linear B's deficit entries.
- **The one that doesn't fit cleanly:** HT 1, where ki-ro 197 opens a list of four names with 70, 52, 109 and 105 (sum 336). Not testable as written.

This is a necessary condition, not proof: a shortfall must be smaller than the total, and every testable ki-ro is. A word meaning "paid" would pass too. HT 30's parallel lists are what tip it toward "owed".

## What next
The header slot is a dead end for transaction words. Use it the other way: as a **list of Minoan names and places**, 148 of them, each tied to the goods it heads. The ki-ro reading is worth one more step: test HT 30-style paired lists across Khania and Zakros, where there are more tablets.
