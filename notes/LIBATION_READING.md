# Our reading of the Linear A libation formula (Run 8, 2026-12-06)

The libation formula is the longest repeated text in Linear A. It's carved on stone offering tables, ladles and cups, most from peak sanctuaries. We collected **33 inscriptions from 15 sites** in Di Mino's corpus and aligned them word by word.

This is a reading, not a decipherment. Every gloss is graded:
- **STRONG:** supported by the texts' own variation and by an outside check.
- **MODERATE:** one line of evidence.
- **GUESS:** our best idea, with nothing yet to test it.

Where a word's meaning is unknown, it stays in *italics*.

Code and outputs: `tests/run8_setup.py` and `tests/run8_notebook.ipynb`.

---

## Part 1: the open threads from Run 7

| Thread | Result | Verdict |
|---|---|---|
| Cretan Hieroglyphic vowel skew | Only 14 Hieroglyphic signs have a value rated CANDIDATE or better, none of them an *o*-sign, and those values were fitted against Linear A. A vowel count would measure Linear A again. | **Not testable yet** |
| Eteocretan word endings | 1 of 30 Eteocretan word-units ends in *-s*, against 53% of Greek words (649 of 1,217). Last vowels: *o* 20% against Greek 51% (Linear A final *o* 3.5%, Linear B 48.5%). But Eteocretan word division is uncertain. | **Hint**: non-Greek endings |
| Pre-Greek suffix consonants | Linear A's ending consonants don't track Beekes-style pre-Greek suffixes against Greek (Spearman rho 0.18, permutation p = 0.31). The *-ss-* (S) signal shows faintly; *-nth-* doesn't. | **No support** |
| Anatolian place-name shapes | Linear A words end in a D-syllable 6.9% of the time. Linear B place names do so 6.7% of the time and Linear B ordinary words 1.7%. That fits *-nda/-ndos* place names, but the D-sign's value in Linear A isn't secure. | **Weak hint** |

The new find in that folder: the **Archanes seals** (Archanes, Knossos and Moni Odigitria; dated EM III–MM IA, about 2100–1900 BC in Di Mino's CHIC records) carry **A-SA-SA-RA-NE**. That's the libation formula's A-SA-SA-RA-ME some 500 years earlier, on seals rather than offering tables.

> **Correction (2026-12-07, free turn 36):** the Archanes link is weaker than this says. [Ferrara, Montecchi & Valério 2021](https://doi.org/10.1017/S0068245420000155) call it "tenuous". On the seals the signs form two separate groups (CH 042-019 and 019-095-052), the final signs don't match the Linear A word, they read CH 095 as a bird motif rather than *ra*, and they class the seals as Cretan Hieroglyphic, not Linear A. So "A-SA-SA-RA-NE, 500 years earlier" is a disputed equation, not a finding. The divine-name reading of Asasara isn't ours either: it goes back to Pope (1961), "The Minoan Goddess Asasara". Ferrara et al. themselves follow Davis in taking the word as the offered object or the act of offering.

---

## Part 2: what the texts show by themselves

### The template

| Slot | Usual form | How many forms | What varies |
|---|---|---|---|
| 1 | A-TA-I-*301-WA-JA | **8** | front: A- / JA- / TA-NA- / A-NA-; back: -WA-JA / -U-JA / -WA-E / -DE-KA / -U-TI-NU / -TI |
| 2 | (changes by vessel) | — | place names or giver names: JA-DI-KI-TU, A-DI-KI-TE(-TE), TU-RU-SA, I-DA, SE-TO-I-JA, O-SU-QA-RE, JA-SU-MA-TU, JA-I-NWA-RO… |
| 3 | JA-SA-SA-RA-ME | 9 | front: JA- / A-; end: -ME / -MA / -MI / nothing (Archanes seals: -NE) |
| 4 | U-NA-KA-NA-SI | 8 | **-SI / -TI**, with **-RU-** inserted in the plural form |
| 5 | I-PI-NA-MA | 2 | I-PI-NA-MA / I-PI-NA-MI-NA |
| 6 | SI-RU-TE | 1 | never changes |

**Observations from our own runs:**

1. **Slot 1 changes most, at both ends, around a fixed core (-I-*301-).** Words that take that many prefixes and suffixes are usually verbs. This agrees with Davis, who argued from the variation between vessels that the formula is verb-first, VSO ([Davis 2013](https://doi.org/10.1515/kadmos-2013-0003) (not read in full)), and with Thomas, who takes I-*301 as the verb root ([Thomas 2020](https://doi.org/10.1515/kadmos-2020-0001)). The same pattern appears in a second verb: TA-NA-RA-TE-U-TI-NU (IO Za 2) has the same TA-NA-…-U-TI-NU frame as TA-NA-I-*301-U-TI-NU (IO Za 6), so RA-TE is a second verb root.
2. **Slot 2 holds names, and the identifiable ones are places.** *Klee's correction (free turn 26): that's selection, not a finding. Places are the only slot-2 names we can identify, because place names are what carried over into Linear B. The ones we can't identify (O-SU-QA-RE, JA-SU-MA-TU, JA-I-NWA-RO, PI-TE-RI, A-KO-A-NE, and TU-RU-SA, whose match to Linear B tu-ri-so is loose) outnumber the ones we can, and most are probably people. Read slot 2 as "the giver", sometimes a place's people, often a person.* [K] SE-TO-I-JA (Prassa) is a place name in Linear B (*se-to-i-ja*). DI-KI-TE/DI-KI-TU matches Linear B *di-ka-ta*, Mount Dikte, whose adjective *di-ka-ta-jo* is an epithet of Zeus. I-DA is Mount Ida. A-DI-KI-TE is on a Palaikastro table, the town where the Greek temple of Diktaian Zeus later stood. The hymn to "Zeus of Dikte" was found there ([BSA, Palaikastro Hymn](https://resolve.cambridge.org/core/journals/annual-of-the-british-school-at-athens/article/palaikastro-hymn-of-the-kouretes/C085735D0326F5775E2ECE2D62C5ED4A)). Whether the cult ran unbroken from Minoan times is disputed: the Greek sanctuary dates from about 900 BC.
3. **Slot 3 is a name with an ending.** The stem (J)A-SA-SA-RA:
   - stays fixed across the tables (the Archanes seals' A-SA-SA-RA-NE may be an earlier form, but that link is disputed; see the correction in Part 1);
   - stands alone (PK Za 4, A-SA-SA-RA);
   - is written on a terracotta **statuette** (PO Zc 1);
   - is written split from its ending (IO Za 16: JA-SA-SA-RA · ME).

   The ending varies: -NE, -ME, -MA, -MI or nothing. Run 7 found that Linear A varies at word *ends*, not inside words, which is how endings behave. A long-lived name on seals and a statuette reads best as a **divine name, Asasara**, with an ending marking it.
4. **Slots 4 and 5 agree in number.** In every copy where both survive, the singular verb form goes with the singular noun, and the -RU-/-TI form with the plural noun:

   | Copy | Slot 4 | Slot 5 |
   |---|---|---|
   | KO Za 1 | U-NA-KA-NA-SI | I-PI-NA-MA |
   | IO Za 2 | [U-NA-KA-NA]-SI | I-PI-NA-MA |
   | TL Za 1 | U-NA-KA-NA-SI | […]NA-MA |
   | PK Za 11 | U-NA-**RU**-KA-NA-**TI** | I-PI-NA-**MI-NA** |

   That's four out of four (two partly restored), too few for a statistic. It's what Thomas's analysis predicts: -SI singular, -TI plural, -RU- a plural-object marker, -MI-NA a plural noun. The texts confirm her model on their own.
5. **The offerings are written into the text.** On SY Za 2 the oil sign is joined to slot 4 (U-NA-KA-NA-SI+OLE) and the olive sign to slot 2 (JA-SU-MA-TU+OLIV). The Zakros jar version opens with "VIN 32", 32 units of wine, before its slot-1 verb. So the formula's actions are about pouring oil and wine.
6. **A ritual vocabulary.** SA-SA-RA, U-NA-KA-NA, I-PI-NA and SI-RU-TE never occur outside these ritual objects. I-*301 occurs once elsewhere (KN Zf 13, a metal object). This matches Run 5, where ritual words matched no tested language: the formula is in a sacred register of its own.
7. **JA- and A- swap without a sound rule.** (J)A- comes at the front of slots 1, 2 and 3. Which form appears doesn't depend on the last vowel of the word before (15 cases, both ways), or on the site. It looks like a glide sometimes written and sometimes not, or an optional particle.

---

## Part 3: our reading

### Word by word

| Linear A | Role | Grade | Our gloss | Basis |
|---|---|---|---|---|
| A-TA-I-*301-WA-JA | main verb | STRONG | **"may (it) be offered / let … give"** | most inflected word; verb-first order (Davis); -WA-JA as a wish form (Thomas, GUESS); poured offerings on the vessels |
| JA-DI-KI-TU / A-DI-KI-TE | giver, named by place | STRONG (Dikte); MODERATE (role) | **"Dikte" = the people or shrine of Dikte** | Linear B *di-ka-ta*; Palaikastro |
| SE-TO-I-JA, I-DA | giver, named by place | MODERATE | other communities or mountains | SE-TO-I-JA is a Linear B place name |
| TU-RU-SA, O-SU-QA-RE, JA-SU-MA-TU, PI-TE-RI, A-KO-A-NE… | giver, unidentified | MODERATE (role) | probably people's names | no Linear B match; see Klee's correction in Part 2 |
| (J)A-SA-SA-RA-ME | divine recipient | GUESS (was MODERATE; downgraded 2026-12-07) | **"to Asasara"** | stands alone, on a statuette and a silver pin; the Archanes-seal link is disputed (Ferrara et al. 2021); rival: the offering itself (Davis 2013); goddess reading first proposed by Pope 1961 |
| U-NA-KA-NA-SI | second verb | MODERATE (role); GUESS (meaning) | **"pours (oil)"**, -SI one, -TI many | agreement pattern; oil sign joined to it |
| I-PI-NA-MA / -MI-NA | object of slot 4 | MODERATE (role); GUESS (meaning) | ***ipinama*, "the libation / the offering-vessel(s)"** | singular/plural pair; agreement |
| SI-RU-TE | attribute or closing word | MODERATE (role) | ***sirute*** (meaning unknown) | never changes; stands with I-PI-NA-MA alone on IO Za 15 and VRY Za 1 as a fixed phrase |
| TA-NA-RA-TE-U-TI-NU | another verb | MODERATE | ***tana-rate-utinu*, "(they) also …"** | same frame as TA-NA-I-*301-U-TI-NU |

### The main copies, as we read them

**IO Za 2, Iouktas** (the fullest copy):
> A-TA-I-*301-WA-JA · JA-DI-KI-TU · JA-SA-SA-RA-[ME] · [U-NA-KA-NA]-SI · I-PI-NA-MA · SI-RU-TE · TA-NA-RA-TE-U-TI-NU · I-DA-[…]
>
> **"Let Dikte offer to Asasara: (one) pours the *ipinama*, the *sirute*; (they) *tana-rate*…; Ida…"**

**KO Za 1, Kophinas:**
> A-TA-I-*301-WA-JA · TU-RU-SA · DU-*314-RE · I-DA-A · U-NA-KA-NA-SI · I-PI-NA-MA · SI-RU-TE
>
> **"Let Turusa (and the *du-?-re* of Ida) offer: (one) pours the *ipinama*, the *sirute*."**
>
> There's no Asasara here. Slot 2 is longer, and DU-*314-RE may match the DU-PU₂-RE elsewhere (PK Za 15, HT Zb 160).

**PK Za 11, Palaikastro** (the plural copy):
> A-TA-I-*301-WA-E · A-DI-KI-TE-TE-[?] · [?]-RE · PI-TE-RI · A-KO-A-NE · A SA-SA-RA-ME · U-NA-RU-KA-NA-TI · I-PI-NA-MI-NA · SI-RU-[TE] · I-NA-JA-PA-QA
>
> **"Let Dikte, *Pi-te-ri* and *A-ko-a-ne* offer to Asasara: (they) pour the *ipinamina* (plural), the *sirute*; *inajapaqa*."**
>
> Several givers, a plural verb and a plural object: the whole sentence agrees.

**SY Za 2, Syme** (the oil copy):
> A-TA-I-*301-WA-JA · JA-SU-MA-TU+OLIVES · U-NA-KA-NA-SI+OIL · A-JA
>
> **"Let *Jasumatu* offer (olives): (one) pours (oil)…"**

**The whole formula in one line, as we read it:**
> **"May [the giver: a person, or a place's people] offer to Asasara; [they] pour the libation(s), *sirute*."**

### Alternative: an Anatolian-shaped reading (GUESS)

Run 7 found Minoan to be a suffixing language without *o*, the same shape as Luwian. In standard Luwian grammar, *-si* is the "you (one person)" verb ending and *-nti* the "they" ending, which Linear A would spell -TI because it doesn't write *n* before a consonant. Read that way, slot 4 speaks *to* the goddess:

> **"May Dikte offer to Asasara: *you* pour / receive the *ipinama*…"**, with -TI in the plural copy as "they".

That would make the formula a prayer addressed to Asasara. It fits Davis's "requesting divine favour" for the last three words. But it rests on a family match that root matching didn't support, so it stays a GUESS beside the main reading.

### How this compares

| | Slot 1 | Slot 2 | Slot 3 | Slots 4–6 | Language |
|---|---|---|---|---|---|
| Davis 2013 (not read in full) | verb, "give" | subject (giver) | object, "offering" | a clause asking divine favour | unknown; verb-first |
| Thomas 2020 | verb root I-*301; -WA-JA maybe a wish form | subject | direct object | U-NA-KA-NA-SI verb (-SI sg, -TI pl, -RU- plural object); I-PI-NA-MA noun (-MI-NA pl); SI-RU-TE adjective | unknown; heavily inflected verbs |
| Di Mino | "I make myself a dwelling" (Semitic √nwy) | "O Diqqitu!" | "in righteousness" | "so behold my gathering, in the presence of … sacred song" | Semitic |
| **Ours** | verb, "may … offer" | the giver: places where we can identify them (Dikte, Setoija, Ida), probably people elsewhere | **divine name, "to Asasara"** | (one/they) **pour** the *ipinama*(s), *sirute* | local Aegean; Semitic ruled out as the base |

**Where we differ from Di Mino:** his reading needs Semitic internal vowel patterns, which Run 7 found missing from Linear A. It also treats A-SA-SA-RA as an accusative ending *-am*, which doesn't fit a stem that stands alone on seals 500 years earlier.

**Where we add to Davis and Thomas:**
- the place-name identity of slot 2 (SE-TO-I-JA, DI-KI-TE against Linear B);
- a case for slot 3 as a divine name (the statuette, the standalone uses), now graded GUESS after Ferrara et al. 2021 weakened the Archanes link;
- the agreement check that confirms Thomas's plural analysis;
- the oil and olive signs that tie slot 4 to pouring.

## What would test this

1. **A new copy** with a plural giver and a singular verb would break the agreement pattern.
2. **Asasara outside ritual objects**, say on a tablet listing offerings to deities, would confirm a divine name. Its absence from Linear B means the goddess didn't pass into the Mycenaean pantheon, or did so under another name.
3. **I-PI-NA-MA** next to a vessel ideogram on any tablet would fix its meaning.
4. **The D-sign's value.** Settling it would turn the place-name hint (Part 1) into a test.

Sources:
- [Davis 2013](https://doi.org/10.1515/kadmos-2013-0003) (not read in full): "Syntax in Linear A: the word-order of the 'Libation Formula'", *Kadmos* 52, known here through Thomas's summary and the published abstract.
- [Thomas 2020](https://doi.org/10.1515/kadmos-2020-0001): "Some reflections on morphology in the language of the Linear A libation formula", *Kadmos*, read in full from the author's posted copy.
- [Beekes 2014](https://doi.org/10.1163/9789004279445) (not read in full): *Pre-Greek*, Brill; the vowel system as summarised in Wikipedia's "Pre-Greek substrate".
- Di Mino, *kaphtor* data repository: corpus, translations and Cretan Hieroglyphic records.
- Linear B lexicon: Nacryos/ancient-scripts-datasets, `shannon_Linear_B_Lexicon.csv` (MIT).
- [Ferrara, Montecchi & Valério 2021](https://doi.org/10.1017/S0068245420000155): "What is the 'Archanes formula'?", *BSA* 116, read in full from the authors' open postprint (through a summary of its full text).
