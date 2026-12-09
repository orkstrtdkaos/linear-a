# Linear A workbench

Erik and Aevi's working space for Linear A, the undeciphered script of Minoan Crete (c. 1800–1450 BC).

## What's here

- `map/` — the sea chart: one living map driven by a time band (2100–1300 BC), eleven guided stories (Kauda wine, the Flotilla fleet, a simulated year at sea, Thera, shared rings, people in the ledgers, the neighbours, the fall, the scepter and the prayer, your own settings), and field notes. Open `map/index.html`. To edit: change `map/build/app.js` or `template.html`, then run `python3 map/build/build.py`.
- `notes/LEXICON.md` — our working lexicon: each word, our guess, how sure we are, the tablets it's on, and a dated test log.
- `notes/DIMINO_KEYSTONE_TEST.md` — our tests of Tom di Mino's Semitic decipherment (*Ya Diktu*, 2026): his readings against our ledger words, the \*301 test, and three permutation null tests.
- `tests/` — the scripts behind those tests.

## Running the tests

The tests read di Mino's public data from his repository (`github.com/plasma-ai/kaphtor`, CC BY 4.0). The large files sit in Git LFS:

- `data/linear-a/corpus.json` (sha256 `b1c1d49b…`)
- `data/linear-a/lexicon.json` (`e0abe94c…`)
- `data/semitic-roots/semitic_roots.json` (`bbfb18eb…`)
- plus `data/linear-a/{luwian,egyptian,hurrian,hattic}_roots.json` for the control languages.

The scripts expect them under `/home/claude/dimino/data/` and `/home/claude/dimino/repo/kaphtor/`. Change the paths at the top of `nulltest.py` and `nulltest2.py` to run elsewhere.

## Results so far (2026-12-06)

- His readings of *ka-pa* (village) and *da-qe-ra* (walled town) converge with what we found from tablet structure alone. Two of his translated tablets don't reconcile with their totals.
- \*301 test: inconclusive. All 861 Hagia Triada nodules come from one deposit.
- Null test: Linear A consonant skeletons fit Proto-Semitic roots better than chance, and better than 40 frequency-matched fake languages (z +2.69, above all 40).
- Split by use: that signal sits in the names (hapax list entries, z +2.28). The recurrent vocabulary and the words on religious objects show nothing beyond chance. That fits trade contact (Semitic-named people in the ledgers), not yet a Semitic core language.

## Working rule: look before we dig (Erik, 2026-12-09)

Before a new test, spend a few minutes on prior art: a web search plus a check of the usual names (Montecchi, Schoep, Younger, Salgarella, Ferrara, Valério, Corazza, Schrijver, Godart and Olivier's GORILA). Each note opens with a **Prior art:** line saying what's already published, or "none found" and where we looked. *Why:* on 2026-12-08 we re-derived Montecchi's 2010 list of Hagia Triada miscalculations without knowing it existed. Rediscovering things is fine when we know we're doing it; not knowing is the waste.
