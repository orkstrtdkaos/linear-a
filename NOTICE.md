# Third-party material in this repository

Erik's own work in this repository is licensed as set out in `LICENSE`. The material below is not his. Each item keeps its own licence and credit, and those terms win over `LICENSE` for that item. The ancient objects themselves (frescoes, tablets, vessels) are in the public domain; the licences below are for the modern photographs, drawings and data.

Because several items are **non-commercial (NC)**, the public site in `docs/` and the sea chart in `map/`, as published with these pictures, may not be sold or used commercially. Erik's own code (MIT) can be reused commercially once the third-party material is taken out; his writing and figures are non-commercial under `LICENSE`.

## Tablet drawings: SigLA (CC BY-NC-SA 4.0)

SigLA, The Signs of Linear A, by Ester Salgarella and Simon Castellan, https://sigla.phis.me, after GORILA (Godart and Olivier). CC BY-NC-SA 4.0.

- `docs/kupanu/tab/*.jpg`, `docs/akrotiri/img/THE*.jpg`, `docs/chart/img/tab-*.jpg`, `map/img/tab-*.jpg`
- The coloured boxes and labels drawn over them (`docs/*/boxes.json` and the page code) are Erik's additions; the combined pictures are adaptations and carry CC BY-NC-SA 4.0.

## Satellite imagery: EOX (CC BY-NC-SA 4.0)

Sentinel-2 cloudless 2020 by EOX IT Services GmbH (contains modified Copernicus Sentinel data 2020), https://s2maps.eu. CC BY-NC-SA 4.0.

- `docs/kupanu/sat/`, `docs/akrotiri/sat/`, `docs/iouktas/sat/`, and `docs/akrotiri/sites/caldera.jpg`

## Coastlines: Natural Earth (public domain)

Natural Earth, https://www.naturalearthdata.com, public domain; the 50m land file via the world-atlas package.

- `docs/chart/land-50m.json`, `map/land-50m.json`, `docs/kupanu/crete-10m.json`, `docs/iouktas/crete-10m.json`, `docs/akrotiri/aegean-10m.json`

## Photographs from Wikimedia Commons

Each is credited on its page with a link to its file page. Licences as recorded in the repository:

| File(s) | Subject | Photographer | Licence |
|---|---|---|---|
| `docs/kupanu/cast/{kupanu,teki,dasi}.jpg` (and `big/`) | Hagia Triada sarcophagus | ArchaiOptix | CC BY-SA 4.0 |
| `docs/kupanu/cast/madi.jpg` | "La Parisienne", Knossos | Zde | CC BY-SA 4.0 |
| `docs/kupanu/cast/crew.jpg` | Fisherman fresco, Akrotiri | Zde | CC BY-SA 4.0 |
| `docs/kupanu/cast/patane.jpg` | "Prince of the Lilies", Knossos | Zde | CC BY-SA 4.0 |
| `docs/kupanu/cast/ship.jpg` | Flotilla fresco detail | not given | public domain (stated, not confirmed) |
| `docs/akrotiri/cast/*`, `docs/akrotiri/img/{fisher1,fisher2,priestess,ikria,shipwreck}.jpg` | Akrotiri frescoes | Zde | CC BY-SA 4.0 |
| `docs/akrotiri/img/{flotilla,town}.jpg` | Flotilla fresco, West House town | unknown | public domain (per Commons metadata in `img/meta.json`) |
| `docs/akrotiri/sites/{stairs,westhouse}.jpg` | Akrotiri site | Olaf Tausch | CC BY 3.0 |
| `docs/akrotiri/sites/{site,shelter}.jpg` | Akrotiri site | Norbert Nagel | CC BY-SA 3.0 |
| `docs/kupanu/sites/{ht_*,ph_*}.jpg` | Agia Triada, Phaistos | Jonashtand | CC BY-SA 4.0 |
| `docs/kupanu/sites/ko_above.jpg` | Kommos | Jebulon | CC0 |
| `docs/kupanu/sites/ko_above2.jpg` | Kommos | C messier | CC BY-SA 4.0 |
| `docs/kupanu/sites/ko_ruins.jpg` | Kommos | Zde | CC BY-SA 4.0 |
| `docs/kupanu/sites/ga_beach.jpg` | Gavdos | Artemis Katsadoura | CC BY-SA 4.0 |
| `docs/kupanu/sites/ga_sarakiniko.jpg` | Gavdos | Varvac | CC BY-SA 4.0 |
| `docs/iouktas/cast/cup.jpg` (and `big/`) | Cup-Bearer fresco, Knossos | Jebulon | CC0 |
| `docs/iouktas/sites/mountain.jpg` | Mt Iouktas | Handydad | CC BY 3.0 |
| `docs/iouktas/sites/{summit,summit2}.jpg` | Iouktas summit | Olaf Tausch | CC BY 3.0 |
| `map/img/` and `docs/chart/img/`: `tablet`, `harvester`, `kamares`, `grapes`, `flotilla`, `saffron` | museum objects | Zde | likely CC BY-SA 4.0, as for his other photos here (not confirmed) |
| same folders: `ingot` | oxhide ingot, Zakros | Chris 73 | see file page (not confirmed) |
| same folders: `liongate` | Lion Gate, Mycenae | Andreas Trepte | CC BY-SA 2.5 |
| same folders: `bull`, `flotilla2`, `labrys` | Knossos bull-leaping fresco; Flotilla fresco; gold labrys | not given | **not confirmed** |
| same folders: `keftiu` | Tomb of Rekhmire facsimile | The Metropolitan Museum of Art | **not confirmed** (likely Open Access) |

Cropped versions (the "cast" portraits) are adaptations and stay under the photo's licence. CC BY-SA items carry share-alike terms.

## Other pictures

- `docs/iouktas/img/sceptre.jpg`: ivory sceptre from the Anetaki plot, Knossos. Photo: A. Kanta et al. / Ph. Sapirstein, via World History Encyclopedia, CC BY-NC-SA 4.0.
- `docs/akrotiri/sites/cesme.jpg`: Fig. 5 of V. Şahoğlu et al., *PNAS* 119 (2022), doi:10.1073/pnas.2114213118, CC BY-NC-ND 4.0, shown unaltered. It may not be edited.
- `docs/iouktas/img/{IOZA2,KNZA10}.jpg`: Erik's renderings of the published readings set in the Noto Sans Linear A font (SIL Open Font License 1.1). The font itself is not in this repository.

## Data behind the tests

The scripts in `tests/` read Tom di Mino's Kaphtor repository (https://github.com/plasma-ai/kaphtor), which is not copied here. Kaphtor's own data and writing are CC BY 4.0 and its code Apache-2.0; its Linear A corpus builds on SigLA (CC BY-NC-SA 4.0) and lineara.xyz by Rob Hogan (no licence stated), and some of its word lists come from Wiktionary (CC BY-SA 4.0) and DAMOS (CC BY-NC-SA 4.0). See Kaphtor's NOTICE.

- `tests/*.csv` and `tests/*_results.json` that list tablets, signs or words (`tablet_sort_*`, `header_words_*`, `ht_*`) are derived from that SigLA-based corpus and carry **CC BY-NC-SA 4.0**.
- `tests/run7_shared_with_linear_b.csv` quotes Linear B definitions drawn from Kaphtor's word lists (citing Chadwick and Ventris, Aura Jorro and Wiktionary); treat it as **CC BY-NC-SA 4.0**.
- Files that hold only Erik's statistics (z-scores, p-values, counts) are his work under `LICENSE`.

## Loaded from outside, not included

The pages load these at view time; none is stored in this repository: D3 (ISC licence) and topojson-client (ISC licence) from cdnjs, and the Inter and Literata fonts from Google Fonts (SIL Open Font License 1.1).

## Cited, not copied

Readings and facts cited from GORILA, John Younger's Linear A pages, Montecchi, Schrijver, Chiapello, Boulotis, Michailidou, Kanta et al., Wikipedia and the other works named in the pages and notes are credited where used. No text from them is reproduced beyond short quotation.
