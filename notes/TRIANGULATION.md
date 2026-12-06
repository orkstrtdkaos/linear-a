# Triangulating the Minoan language (Run 7, 2026-12-06)

With ~650 distinct words and no bilingual, Linear A can't be translated outright. Instead we ask several *independent* questions, each checked against Greek written in the same script (Linear B), and look for where the answers converge.

Figures: `figures/vowel_triangulation.png`, `figures/triangulation_matrix.png`. Data: `tests/run7_*.csv`. Code: `tests/run7_notebook.ipynb` (every cell as run).

## Step 0: why the old method was dropped

Run 6 showed the root-matching test (does a Linear A consonant skeleton appear in language X's root list?) passes for Greek too. Run 7 tightened it: each word set is compared with shuffles of *its own* consonants, so a set with more S and D (Linear A) isn't rewarded for overlapping an S-rich list. Under that control **Linear A beats Greek on no language at all** (all of Linear A: Semitic −2.00, Egyptian −0.65, Luwian −1.21, Hurrian +0.05, Hattic −0.62, pre-Greek −1.62; `tests/run7_shuffle_null_vs_greek.csv`). Two of 72 cells reach +2, about what chance gives.

- **Hurrian:** the earlier +4.28 in headings fell to +2.42. It rests on a 64-root list rich in R and S, and Linear A uses more S (12.7% against Greek's 9.1%) and D (11.3% against 7.1%), with almost no W or J. Treated as noise.
- **The lesson:** skeleton matching measures sound inventory and word shape, not relatedness. The tests below use other properties.

## The tests

### 1. Vowel profile, same script (Linear A vs Linear B)

Share of all syllable vowels; Greek is the mean of 200 same-size Linear B samples, with the 95% range in brackets.

| | a | e | i | o | u |
|---|---|---|---|---|---|
| Linear A | 0.410 | 0.139 | 0.252 | **0.032** | 0.168 |
| Greek (Linear B) | 0.300 | 0.203 | 0.151 | 0.259 [0.245–0.273] | 0.086 |

- **Back vowels:** Linear A almost never writes *o*; its back-vowel share goes to *u*.
- **Other vowels:** *a* and *i* are high, and *e* is low but present (and commonest at word ends, 22%).
- **Combined:** *e*+*o* make up 17% of Linear A's vowels against 46% of Greek's [44.5–48.0%].

### 2. Eteocretan as an outside witness

Eteocretan is the non-Greek language of eastern Crete (Dreros, Praisos), written in the Greek alphabet around 650–300 BC. The test uses 8 inscriptions, leaving out the proven fake (Psychro) and the Eteocypriot control: 156 vowel letters. The Greek comparison is 4,016 vowel letters from the Greek cognates cited in the Linear B lexicon.

| | a | e | i | o | u | o+u |
|---|---|---|---|---|---|---|
| Eteocretan | 0.301 | 0.224 | 0.244 | **0.160** | 0.071 | **0.231** |
| Greek | 0.248 | 0.213 | 0.185 | 0.271 | 0.083 | 0.354 |
| p | 0.14 | 0.77 | 0.063 | **0.002** | 0.67 | **0.001** |

- **Whole profile:** it differs from Greek (chi-square p = 0.019), and the difference sits in the back vowels.
- **Comparison with Linear A:** Linear A's back-vowel share (*o*+*u*) is 0.200; Eteocretan's is 0.231.
- **What it means:** a thousand years later, in a script with full vowels, the local language is still short of back vowels. So Linear A's missing *o* is a feature of the language, not a quirk of the syllabary, and it ties Linear A to the island's later non-Greek language.
- **The *o*/*u* split:** Eteocretan writes most of its back vowel as *o* (16%) and little *u* (7%), while Linear A writes *u*. That fits a single back vowel that each script spelled its own way.

### 3. Pre-Greek loanwords as a second witness

These are Greek words listed as pre-Greek (Wiktionary, 1,156 words), with endings stripped so only stem vowels count. Ordinary Greek is the cited cognates, with pre-Greek words removed. Each p-value is a binomial test against the ordinary-Greek share.

| | a | e | i | o | u |
|---|---|---|---|---|---|
| Pre-Greek stems | **0.358** | **0.171** | 0.171 | 0.154 | **0.147** |
| Ordinary Greek stems | 0.283 | 0.255 | 0.191 | 0.171 | 0.099 |
| p | 1e-13 | 6e-20 | 0.016 | 0.033 | 1e-11 |

- **Direction:** the shifts run the same way as Linear A's on four of the five vowels (*a* up, *e* down, *o* down, *u* up). *i* is the exception: it goes down in pre-Greek and up in Linear A.
- **Beekes:** this fits his account of the pre-Greek vowel system, probably just /a i u/, with /a/ coloured toward /e/ or /o/ by nearby sounds (Beekes, *Pre-Greek*, 2014; summary on Wikipedia, "Pre-Greek substrate").

### 4. Where vowels change (internal patterns vs endings)

Pairs of words with identical consonants that differ in one vowel. "Expected" is the average over 100 shuffles of each corpus's own vowels.

| | Pairs (observed / expected) | At word end | Inside the word |
|---|---|---|---|
| Linear A (652 words) | 138 / 113.5 | **80 / 55.2** | **58 / 58.2** |
| Greek, same size (652) | 41 / 23.7 | 19 / 10.4 | 22 / 13.3 |
| Greek, all (2,299) | 405 / 232.6 | 144 / 99.5 | 261 / 133.0 |

- **Linear A:** vowels vary above chance only at word ends, like endings. Inside the word they vary exactly at chance.
- **Greek:** at the same sample size, Greek shows excess variation in both places.
- **What it cuts against:** languages that build words by changing internal vowels, the Semitic *kataba*/*kutiba* pattern. It fits a suffixing language.

### 5. Front vs back growth (prefixing)

Count how often a word appears as another word plus one sign at the front, or at the back. Ratios are observed over the shuffle expectation.

| | Front | Back |
|---|---|---|
| Linear A | 1.7× | 2.1× |
| Greek, same size | 1.9× | 2.8× |
| Greek, all | 1.5× | 2.1× |

- **Result:** Linear A has no more prefixing than Greek; words grow at the back.
- **Bare-vowel openings:** the alternating ones (A-/I-, as in A-DA/I-DA) are no commoner than in Greek, at 14 stems in 652 words against 35 in 2,299.
- **What it cuts against:** a strongly prefixing language such as Hattic.

### 6. Words carried into Linear B

These are Linear A words that reappear in Linear B with only the final vowel changed, the way Greek scribes added Greek endings. Chance is from 200 syllable-shuffled copies of Linear A.

| Class | Observed | Chance | p |
|---|---|---|---|
| Personal names | 57 | 36.4 | < 0.005 |
| Other words | 35 | 19.2 | < 0.005 |
| Places | 6 | 5.8 | 0.52 |

- **Exact matches:** 30 against a chance level of 20.7 (maximum 34), so not significant on their own. They include *mi-ta* (LB "mint", cf. μίνθα), *ki-ri-ta* (LB "barley"), *ka-ti* (a jug) and *pa-i-to* (Phaistos).
- **What it shows:** Minoan names and some vocabulary passed into Mycenaean Greek records. It's a continuity of people and words, with Greek as the borrower.
- **Final vowels:** where Linear A ends in *-u*, Linear B often ends in *-o* (12 against 6.5 by chance). That's weak but consistent with the shared back vowel in test 2.

## The matrix

`figures/triangulation_matrix.png`. Each cell is a judgment: does the test's result fit the candidate or cut against it? The vowel-system and prefixing judgments rest on standard descriptions of each language, not on data computed here:

- **No /o/ phoneme:** West Semitic, Akkadian (a e i u) and Luwian (a i u).
- **Has /o/:** Hurrian and Greek.
- **Egyptian:** its vowels are reconstructed, not written, so its fit is weaker.
- **Hattic:** its vowel system is uncertain, but it is strongly prefixing.
- **Internal-vowel morphology:** a Semitic hallmark.

| Test | Semitic | Egyptian | Luwian | Hurrian | Hattic | Greek | Aegean substrate |
|---|---|---|---|---|---|---|---|
| Root matching, consonant mix held | · | · | · | · | · | · | · |
| Almost no *o* | + | + | + | − | ? | − | + |
| Eteocretan keeps the back-vowel shortage | · | · | · | · | · | − | + |
| Pre-Greek vowels lean the same way | · | · | · | · | · | − | + |
| Vowels change at word ends, not inside | − | · | + | + | · | − | · |
| No extra prefixing | · | · | + | + | − | · | · |
| Names and words carried into Linear B | · | · | · | · | · | − | + |
| Di Mino's trade words (as loans) | + | · | · | · | · | · | · |

Rows 2–4 are all vowel evidence and are not independent of one another, so the columns are not meant to be added up.

## Where it points

**The direction:** Minoan looks like a **local Aegean language**. It is:
- not Greek;
- short of back vowels, with likely a single back vowel and no separate *o*;
- built with endings rather than internal vowel patterns or heavy prefixing;
- related to the substrate that left loanwords in Greek;
- probably ancestral to (or a sibling of) Eteocretan.

**Contact layers on top:** Semitic trade words (Di Mino's KU-RO/kullu set, KU-MI-NA cumin) look like a borrowed layer, not the base language. The base language doesn't show Semitic internal vowel patterns.

**What stays open:**
- **An Anatolian link.** Luwian fits the shape (no *o*, suffixing), and Beekes links some pre-Greek words to Luwian and Hittite ones (τολύπη ~ *taluppa*). But root matching gives Luwian nothing under control, so this is "similar shape", not "same family". The wider Aegean–Anatolian substrate idea is the hypothesis to test next.
- **Egypt** shows up in art, objects and the Keftiu records. We found no structural sign of it in the language.

**Caveats:**
- Eteocretan rests on 156 vowel letters, its readings are partly uncertain, and some of its texts are fragmentary.
- The pre-Greek list is Wiktionary's, and some entries will be wrong.
- The Linear B lexicon is a word list, not running text, which may bias the ending tests.
- All of it rests on standard Linear B sound values projected onto Linear A, the usual assumption.

## Next tests that would sharpen this

1. **Pre-Greek suffixes in Linear A.** Do Linear A words end in the shapes of Beekes's pre-Greek suffixes (-nth-, -ss-, -ra/-re)? Calibrate on Linear B.
2. **Anatolian place-name shapes.** Do the Linear A place names (from Linear B matches) share the Anatolian *-ssa*/*-nda* patterns?
3. **Eteocretan word endings and openings** against Linear A's, projected into a syllabic spelling.
4. **The Cretan Hieroglyphic corpus** (in Di Mino's repo): does the same vowel skew hold there, pushing it back before Linear A?
