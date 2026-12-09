# Di Mino's keystone, tested against our ledgers — 2026-12-06

Source: Tom di Mino, *Ya Diktu: Grammar of the Minoan Peak Sanctuary Libation Formula* (60 pp., dated December 2026; PDF Erik downloaded), and his public repo `github.com/plasma-ai/kaphtor` (`data/linear-a/translations.json`, 655 texts, 428 of them Hagia Triada). His full `lexicon.json` and `corpus.json` sit in Git LFS and the session proxy wouldn't fetch them; the translations file was enough for this pass.

Erik's push (14:02): don't be so skeptical, one right keystone is all it takes. Agreed. The test of a keystone is what it unlocks that it wasn't built from.

## His keystone
IO Za 2 (Juktas): A-TA-I-*301-WA-JA · JA-DI-KI-TU · JA-SA-SA-RA-[ME · U-NA-KA-NA]-SI · I-PI-NA-MA · SI-RU-TE · TA-NA-RA-TE-U-TI-NU · I-DA-[
→ "I make myself a dwelling — O Diqqitu! — in righteousness. So, behold my gathering in the presence of sacred song. May you be favorable toward us."
*301 = /na/ (√n-w-y "dwell"); also a logogram for *nawā* "dwelling, temple" when it stands alone (236 of 272 attestations, mostly Hagia Triada nodules).

## Against our lexicon (his readings vs. what we found from structure alone)
| Word | Ours (structure, before reading him) | His | Verdict |
|---|---|---|---|
| ku-ro | total (consensus) | *kull* "all" (Gordon) | agree; old evidence, not his |
| ki-ro | deficit (consensus) | *kilʾu* "owed" | agree |
| ka-pa | a place / district heading (HT 6, 94, 102) | *kapa(r)* "village" | **converges** with our independent finding |
| da-qe-ra | a level above ka-pa; heads a list that includes Phaistos | *ḏā-Qīra* "the walled town" | **converges** in rank |
| pa-i-to | Phaistos | Phaistos | consensus |
| da-me | a place (first entry under da-qe-ra; takes grain on HT 95+113bis) | *damʿu* "sanctuary's share / blood" | **conflicts**: in HT 120 his list mixes a ritual category, a name, a gentilic and a town where ours reads one class |
| *86 | ship / crew sign, warrior reading unproven | "ship: its crew" | agrees |
| sa-ra₂ (HT 102, 976 units) | big ration allocation, ≈318 person-years | *šarra* "queen / royal establishment" | compatible |
| TE | "from"? untested | *terûmā* "contribution" | untested both ways |

## Arithmetic (where a reading should still add up)
- HT 13: his entries (re-za 5½, 56, 27½, 18, 19, 5) sum to 131, not the 130½ he prints. Our earlier finding stands: the total only works if the damaged re-za line was 5.
- HT 9a: his entries sum to 31, not the 31¾ he prints (a damaged entry, probably).
- HT 88: six ki-ro entries of 1 = 6. Checks.
So the readings ride on totals the tool doesn't verify. Not fatal to the language claim, but a scribe would have caught it.

## The fair worry
Glosses come from a wide pool: Akkadian, Ugaritic, Hebrew, Aramaic, Amorite, Ge'ez, Arabic, plus Hurrian, Egyptian and Ugaritic personal names, and gods from Eshmun to Sokar to Anat. With that much freedom almost any role can be filled with a fitting word. Barber's point: below a corpus threshold a decipherment can be neither proved nor disproved. The convergences above are real, but they may be fitted *to* the structure rather than predicted *from* it.

## A clean test we can run
Make him predict before we look. His *301 logogram = "temple/dwelling" on 236 nodules. Prediction: those nodules cluster with cult goods and cult findspots, not with ordinary storeroom traffic. Check SigLA/GORILA contexts for the HT Wa *301 nodules against the rest. If *301 nodules come from the same deposits and co-occur with the same signs as everything else, the logogram reading loses; if they cluster with cult, it gains.

## Run 1: the *301 test (2026-12-06, 15:20 CST)
Erik downloaded his `lexicon.json` (743 entries) and `corpus.json` (1,719 records) at his ask; both match the LFS hashes in the repo (e0abe94c…, b1c1d49b…).
- *301 appears in 286 documents. 235 times it stands alone, 230 of them on Hagia Triada nodules.
- **All 861 Hagia Triada nodules come from one deposit** (Portico 11 and Room 13): the *301 nodules (230) and the rest (631) alike. So findspot can't tell *301 apart. The cult-clustering test I proposed can't discriminate here.
- *301 is the commonest single-sign label in that deposit: *301 225, KU 152, KA 149, SI 92, RO 90, ZE 40, TE 25, I 25. It behaves exactly like the other one-sign labels.
- His own lexicon already reads it that way. Entry for *301: *nawā* "abode, encampment: the pastoral camp as a unit of people, counted and supplied; perhaps the peak sanctuary shrines" (PROBABLE), with the note that its fellows on the nodules are single syllabograms and the nodules hung from documents, not goods. So the data version is more careful than the paper's "temple".
- The other labels he reads as first-sign abbreviations: KU *kull*, KA *kapp* "bowl/measure", SI *šay* "tribute", RO *rōš* "first grade", ZE *zēru* "seed-grain", TE *terûmā*, I *ḥipru* "ration". Each is plausible, and each is chosen from every Semitic word that begins with that syllable. Abbreviations can't be tested one at a time.
- **Verdict on *301:** inconclusive, not against him. The deposit is uniform and his reading already fits the label pattern.

## The test that would decide
He has built it himself: the Shoresh root-match engine (`docs/shoresh-preregistration.md`), pre-registered before it was built, with decoys and thresholds fixed in advance. It asks whether a word sits closer to a Semitic root than chance would put it. Its status: "PRE-REGISTERED (engine built; no gold run)". The gold run, the decisive one, hasn't been done. Running a simple version of that null test here would need his `semitic_roots.json` (8.6 MB, also in LFS).

## Run 2: is the Semitic match better than chance? (2026-12-06, 15:30 CST)
Erik downloaded `semitic_roots.json` too (5,189 Proto-Semitic roots, SED-based; hash matches the repo's LFS pointer, bbfb18eb…). Scripts: `linear_a/dimino_tests/nulltest*.py`.

**Method.** Uses only the standard Linear B sound values, none of di Mino's new ones, so it's independent of his readings. Take every Linear A word of 2–4 signs whose signs all have known values: 436 distinct words. Reduce each to its written consonants. Reduce each root to the consonants Linear A could write: stops merged by place, r and l merged, the sibilants merged, laryngeals dropped. Count how many words match a root. Then scramble which consonant each Linear A sign series stands for and count again. If the true values don't beat the scrambles, any match rate is luck.

**Results** (words with 3 or more written consonants, n = 282):
| Root list | Matches with true values | Scrambled mean | z | p |
|---|---|---|---|---|
| Semitic (5,189) | 59.6% | 49.7% | +2.3 | ≈0.006 |
| Luwian (1,677) | 25.9% | 19.5% | +1.4 | ≈0.09 |
| Egyptian (3,053) | 41.5% | 37.7% | +0.7 | ≈0.24 |
| Hattic (299) | 8.9% | 6.6% | +0.9 | ≈0.19 |
| Hurrian (129) | 5.7% | 2.4% | +2.7 | ≈0.01 (tiny list, noisy) |
| A random fake language, same size and consonant frequencies as the Semitic list | 52.5% | 45.6% | +2.0 | ≈0.02 |

The raw match rates are high for every list, because merged consonant classes make short skeletons easy to hit. That's the flexibility worry in numbers. And even a fake language beats the scrambles, because Linear A's common consonants line up with common consonants anywhere.

**The decisive comparison:** 40 fake languages built to the Semitic list's size, length mix and consonant frequencies. Their z-scores ran from −0.54 to +2.51 (mean +1.16). Semitic scored **+2.69, above all 40**.

**Verdict.** There is a real but modest signal: Linear A's consonant skeletons fit Proto-Semitic roots better than chance, and better than a frequency-matched fake language. It's about two standard deviations, not a landslide. It doesn't prove the language is Semitic: loanwords and names from Semitic-speaking trade partners (measures, goods, persons) would produce the same kind of signal in a non-Semitic language. But it is the first test I've run that the Semitic hypothesis could have failed, and it didn't. Next: rerun with names and logogram-adjacent words separated out, to see whether the signal lives in the vocabulary or only in the names.

## Run 3: names or vocabulary? (2026-12-06, 15:35 CST)
The question: is the Semitic signal in the language itself, or only in names and loans that trade would bring in? Words were split by how they're used, from the corpus alone, with no meanings assigned:
- **Hapax list entries:** written once, on a tablet, followed by a number. Mostly personal names.
- **Recurrent words:** in 3 or more documents. Terms, places, the formula.
- **Words on religious objects:** stone vessels, libation tables, metal votives. Di Mino's keystone domain.

Each group was scored against the Semitic roots and against the same 40 frequency-matched fake languages (words with 3+ written consonants).
| Group | n | Semitic match | z | Fakes scoring ≥ Semitic |
|---|---|---|---|---|
| Hapax list entries (names) | 110 | 64.5% | +2.28 | 2 / 40 |
| Recurrent words | 17 | 58.8% | +0.77 | 12 / 40 |
| Words on religious objects | 43 | 44.2% | +0.39 | 21 / 40 |

**Verdict.** The signal lives in the names. The recurrent vocabulary and the religious words, the prayer included, show nothing beyond what a fake language gets. That fits trade contact: Semitic-named people in the Hagia Triada ledgers, which di Mino himself partly reads as Ugaritic, Hurrian and Egyptian names. It does not, so far, support the core language being Semitic. Power is low for the small groups (17 and 43 words), so this is "no evidence yet", not "evidence against". Script: `dimino_tests/nulltest4.py`.

## Run 4: the languages compete (2026-12-06, 15:55 CST)
Erik's melting-pot point: a trading island would mix many languages, which is why di Mino opened his search beyond Semitic. So each candidate language got the same test, judged against 40 fake languages built to its own size and consonant mix. "Excess" below is how far the real language sits above its own fakes, in standard deviations. Words with 2+ written consonants. Script: `tests/nulltest5.py`.

| Group | Semitic | Luwian | Egyptian | Hurrian | Hattic |
|---|---|---|---|---|---|
| Names (hapax list entries, n=174) | **+2.19** (1/40 fakes beat it) | −0.72 | +1.39 (3/40) | −0.71 | +0.01 |
| Core vocabulary (2+ documents, n=80) | +0.52 (11/40) | +0.27 | +1.64 (4/40) | +0.63 | +1.63 (1/40) |
| Religious words (n=80) | +0.43 (17/40) | +0.91 | +1.20 (6/40) | −0.33 | −0.16 |

**Reading it.**
- **Names:** Semitic wins clearly, with Egyptian a distant second. A melting pot with a Semitic majority among the named people, which agrees with di Mino's own onomasticon (316 of 384 names Semitic).
- **Core vocabulary:** no clear winner. Hattic and Egyptian lead faintly, Semitic is middling. With 15 comparisons on the table, a single 1-in-40 result is about what luck delivers. Worth noting only because Davis's typology (2025) also found Minoan features that resemble Hattic.
- **Religious words:** no language stands out.

**Where this leaves the Semitic hypothesis.** It earns the names. It hasn't yet earned the language the scribes wrote their own terms and prayers in. The honest state is open: a Semitic-named population, recorded in a script whose working language remains unidentified.

## Correction and his own test suite (2026-12-06, 16:10 CST)
**Correction.** In Run 1, I said the decisive test "hasn't been run". That was true only of his Shoresh root-match engine (pre-registered, no gold run). Erik pointed to his separate twelve-test kernel suite (linear-a.ai/about, public API at api.linear-a.ai/v1, no key), which has been run and calibrated: every calibrated test is first checked on Linear B tablets and must identify them as Greek. That is the right control, and I didn't credit it.

**What the kernel summary shows** (read from `/v1/kernel/summary` and `/v1/kernel/anchors?subset=full_8`):
- The headline joint Z = +3.504 combines A, B and D by Stouffer's method: (−0.21 − 1.09 + 7.37)/√3 = 3.50. **It is carried entirely by D.**
- **A** (word shape, all vocabulary): Semitic ranks first, but permutation p = 0.587. **B** (Kober trios): first, p = 0.846. The whole-vocabulary tests don't beat chance. That agrees with our Run 3/4 finding.
- **D** (8 anchor words): KU-RO *kullu*, KI-RO *kilu*, A-KA-NU *aganu*, SU-PU *suppu*, PA-TA-QE *karpatu*, KA-DI *kadu*, KU-NI-SU *kunišu*, PA-RA *barru*. Z = 7.37. Without 3 trade loans: Z = 6.22. Arithmetic-only KU-RO/KI-RO: Z = 4.59. These are Gordon's classic matches: totals, vessels, grain. Their meanings are fixed independently of language (by arithmetic and ideograms), which is the strength. They're also the word class that travels with trade, which is the weakness.
- **I** (bound-affix morphology, 505 words, lexicon-free): M = +40.03, p = 0.0036 (5-seed mean p = 0.0385). Linear B calibrates as Greek, 5 of 5 seeds. **This is the strongest evidence about the language itself**, not its loans. It counts in his favour, and our root-skeleton tests can't see morphology.
- **H** (roster names, n = 57): Mycenaean Linear B ranks first, Amorite second, p = 0.094. **E** (votive verbs): p = 0.208.

**Updated verdict.** Stronger than I said. Accounting and vessel words look Akkadian beyond chance. That could mean Minoan was Semitic, or that Minoan scribes borrowed Near Eastern bookkeeping words along with the tin trade (Mari's archive names Crete). The test that separates the two is Kernel I. Next: ask whether I's affix signal holds with names and commodity words removed.

## Run 5: where each language's matches fall (H1, H3, H6, H7) — 2026-12-06, 16:30 CST
From `notes/BORROWING_HYPOTHESES.md`. Words are sorted into fields by their place in the texts only (no meanings): vessel names (beside vessel signs), commodity words (just before a goods sign), tablet headings, list entries (just before a number: people and places), ritual words (libation tables, votives), labels on objects. Six languages scored, now including a Pre-Greek list (1,156 Greek words of the Aegean substrate, from di Mino's repo). "Excess" is how far each language sits above 30 fake languages built like it (sd). Scripts: `tests/nulltest6.py`, `tests/nulltest6_egyptian_check.py`.

| Field (n) | Semitic | Egyptian | Pre-Greek | Hurrian | Hattic | Luwian |
|---|---|---|---|---|---|---|
| Vessel names (10) | −0.06 | +1.65 | +0.86 | +1.78 | +1.85 | −0.67 |
| Commodity words (67) | +1.59 | **+2.55** (0/30) | +1.53 | +0.38 | −0.04 | +0.51 |
| Tablet headings (98) | +1.00 | **+2.76** (1/30) | +0.66 | +1.39 | +0.65 | +0.21 |
| List entries: people, places (215) | **+2.35** (0/30) | +1.37 | +1.88 (1/30) | −0.46 | +0.49 | −0.23 |
| Ritual words (50) | −0.38 | +2.10 (1/30) | −0.82 | −1.37 | −0.21 | +0.29 |
| Labels on objects (58) | +0.17 | +0.76 | +0.92 | +0.59 | +0.28 | −0.57 |

**Robustness of the Egyptian result** (three ways of spelling Egyptian):

| Field | Yod kept | Yod dropped | 3+ consonants only |
|---|---|---|---|
| Commodity words | +2.79 | +1.74 | +2.15 |
| Headings | +3.29 | +1.92 | +2.26 |
| Ritual | +1.59 | +0.67 | +2.01 |

The commodity and heading results hold under all three; the ritual one depends on the spelling choice.

**What it says, with the caveats first.** This is exploratory: 36 comparisons, small fields, and no Linear B calibration yet. Di Mino calibrates every test on Linear B as Greek; ours hasn't been checked that way. With that said:
1. **H1 (Semitic = loans clustered in trade fields):** not as predicted. Semitic is strongest in **people and places** (+2.35), middling on commodity words (+1.59), and absent from ritual words (−0.38), the opposite of di Mino's prayer reading.
2. **H3 (Egypt in crafts and luxuries, not accounts):** half right, half surprising. Egyptian leads on **commodity words and tablet headings**, robustly, and on ritual words in some spellings. It's the strongest field-specific signal in our tests so far. Nobody, us included, expected Egyptian in the headings.
3. **H6 (Minoan = the pre-Greek substrate):** a modest yes in two fields: names (+1.88) and commodity words (+1.53). Greek words of the substrate share sound shapes with Linear A's people, places and goods, which fits Minoan being at least part of that substrate.
4. **H7 (cumin):** KU-MI-NA is on a Hagia Triada roundel next to the goat sign (HT Wc 3014: KU-MI-NA QE · CAP). Di Mino reads it "cumin, by the *qê*-measure; goat" (PROBABLE). A Semitic spice word on a receipt is just where a trade loan should sit.

**The picture now:** a Semitic-named population (with pre-Greek-sounding names alongside), counting goods whose words lean Egyptian, in a script whose prayers fit no tested language. That is a melting pot, not a single answer. The calibration step that comes next: run the same field test on Linear B (whose language we know is Greek) and check that Egyptian doesn't light up there too. That needs a Linear B word list, which isn't in di Mino's repo.

---

## Run 6 (2026-12-06): the Greek calibration, and town by town

Linear B word list: `shannon_Linear_B_Lexicon.csv` from the Hugging Face dataset Nacryos/ancient-scripts-datasets (MIT). Usable 2–4-sign words: 844 personal names, 158 places and ethnics, 554 other words. Scripts: `tests/nulltest7.py` (6a) and `tests/nulltest8_greek_control.py` (6b); results in `tests/nulltest8_results.csv`.

### 6a. The calibration fails, and that changes the earlier runs

Linear B is Greek. None of our root lists is Greek, so Greek should score near zero on all of them. It doesn't (excess sd over fake languages):

| Linear B set | Semitic | Egyptian | Pre-Greek | Luwian | Hattic | Hurrian |
|---|---|---|---|---|---|---|
| Names (825) | +5.01 | +3.76 | +4.29 | +1.99 | +0.43 | −0.99 |
| Places (153) | +2.41 | +2.99 | +1.55 | +1.88 | +1.25 | −0.30 |
| Vocabulary (526) | +2.46 | +2.83 | +2.32 | +1.61 | +1.69 | −0.64 |

So the fake-language null is too easy. Any real language written in this script beats random strings on Semitic and Egyptian, probably because real words share sound shapes (common consonant pairs, CV structure) that fakes lack. **Runs 3–5's "beats the fakes" results are not evidence for Semitic or Egyptian on their own.** The fair question is: does Linear A match X more than Greek does, at the same sample size?

### 6b. Linear A against same-size Greek samples

Each Linear A set is scored against 25 random Linear B samples of the same size (names against Linear B names, other fields against Linear B vocabulary, towns against all of Linear B). The figure is Linear A's excess over Greek in Greek-sd units; in brackets, how many of the 25 Greek samples matched or beat it.

| Set (n) | Semitic | Egyptian | Pre-Greek | Hurrian | Hattic | Luwian |
|---|---|---|---|---|---|---|
| List entries: people, places (222) | −0.58 | −1.94 | **+1.91** (1) | +0.36 | +0.89 | −2.50 |
| Commodity words (70) | +0.62 | +0.97 | **+2.51** (0) | +1.51 (1) | +0.39 | −0.06 |
| Tablet headings (107) | +0.48 | −0.07 | **+2.26** (0) | **+4.28** (0) | +1.12 | −0.43 |
| Ritual words (57) | −2.50 | +1.33 | −2.01 | −1.18 | −1.06 | −0.15 |
| Labels on objects (67) | −1.88 | +0.06 | +0.19 | +1.11 | +0.17 | −0.65 |
| Hagia Triada (249) | +0.49 | −2.95 | +1.51 (2) | **+2.11** (1) | +0.70 | −1.51 |
| Zakros (65) | −0.66 | −0.73 | **+2.42** (0) | +1.00 | −0.01 | −0.71 |
| Khania (42) | −1.02 | −1.43 | **+2.58** (0) | **+2.40** (0) | +0.86 | +0.68 |
| Knossos + Arkhanes (48) | −1.55 | +0.69 | −0.59 | +1.38 | −0.21 | −1.81 |
| Phaistos (30) | +0.71 | −1.10 | +0.79 | +0.37 | +0.66 | +0.39 |
| East Crete: Palaikastro, Petras (39) | −0.55 | +1.69 (1) | +0.99 | +0.65 | +0.76 | +0.32 |
| Sanctuaries: Iouktas, Syme (18) | −2.95 | +1.04 | −2.07 | −1.42 | −1.72 | −1.52 |

**What survives the calibration:**
1. **Semitic names: gone.** Linear A's names match Semitic roots *less* well than Greek names do (z 2.96 against a Greek mean of 3.40). Caveat: many Linear B names, especially at Knossos, are themselves non-Greek (likely Minoan), so this control is conservative for names. Di Mino's eight trade-word anchors (KU-RO, KI-RO, SU-PU…) aren't touched by this; they rest on meaning and position, not on skeleton rates.
2. **Egyptian commodity words and headings: gone** (+0.97, −0.07). Run 5's strongest result was produced by the method, not by Egypt.
3. **Pre-Greek: the one consistent survivor.** Linear A matches the pre-Greek substrate list better than Greek does in names, commodity words and headings, and at Zakros, Khania and (weaker) Hagia Triada. Greek's own pre-Greek loans are the words Greek took from whoever lived in the Aegean before it. Linear A resembling that layer more than ordinary Greek does is what you'd expect if Minoan was part of the source. Examples of matches, which are suggestive but each could be chance: MI-NU-TE ~ *minthē* "mint"; A-PA-RA-NE ~ *aparinē* "cleavers"; TA-PA ~ *tapēs* "carpet"; MA-KA-RI-TE ~ *amakrōtis* "wild leek".
4. **Hurrian: a new, unexplained thread.** Strongest single cell (headings +4.28), plus Hagia Triada and Khania. It was flat against fakes, so it's flagged to watch, not claimed. With 72 comparisons a few cells above +2 are expected by chance; Hurrian's root list is small and its fit to this skeleton method hasn't been checked.

**Erik's town-by-town idea:** the split works, and towns do differ, but not along the predicted line. Zakros, the port facing Egypt and the Levant, shows *no* Egyptian or Semitic lean; it leans pre-Greek, like Khania in the west. The only Egyptian-positive area is far-east Crete (Palaikastro and Petras, +1.69, n=39), which is small and weak. Hagia Triada, the big Mesara estate, is the *least* Egyptian-like set we have (−2.95). Samples per town are small (18–65 words outside Hagia Triada), so this rules out a strong port-merchant Egyptian layer in the vocabulary, not a weak one; loan words can be few and still real.

**Method lesson:** every future test runs against a Greek-in-the-same-script control first. The fake-language null alone is not enough.


## Run 6: the control we didn't run (2026-12-09)
Pre-registered in `PREREG_LINB_NAMES_CONTROL.md`. The same test on Linear B personal names, which are Greek, gives Semitic z = +3.69 (0/40 fakes), above the Linear A names' +2.28, and +2.70 at equal size. **The test finds Semitic in Greek, so Runs 2–5's "beats the fake languages" results don't count as evidence for any language until each is rerun beside a Linear B control.** The anchor-word matches (meanings fixed by arithmetic) and di Mino's morphology kernel stand apart from this.


## Run 7: the Greek control, and the method retired (2026-12-09)
Pre-registered in `PREREG_GREEK_CONTROL.md`. Against Greek words written in Linear B, Linear A shows no excess for Semitic, Egyptian, Luwian, Hurrian or Hattic in any group (0 of 25 at the corrected threshold). A backwards power check suggests the method can't tell Greek from Minoan even with a Greek-derived word list. **Runs 2–5 are withdrawn as evidence for or against any language.** The tool was too loose to see anything. That's my error in building it, and it's corrected here.
