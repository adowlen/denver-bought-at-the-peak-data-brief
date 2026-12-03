# Who Bought at the Peak - a Machine Readable data brief (2026-12-02)

A same-night extra study. A widely shared PARCL map puts Denver County at 21.5 percent of active listings asking below the seller's purchase price, the highest share among Colorado's large counties, and a popular reply attributes the pattern to weak demand. This brief tests the purchase calendar in public records first. Headline results: 32.3 percent of Denver purchasers since 2015 bought in 2020 to 2022; repriced on Zillow's ZIP-level ZHVI, 65.9 percent of 2021 and 2022 buyers are under water (the 2022 cohort: 97.1 percent, median value ratio 0.901), against 2.2 percent of pre-2020 buyers; the owner analogue across all purchasers is 42.9 percent, about twice PARCL's listing share. Across the seven counties the post labels, the PARCL ranking tracks the size of the fall from peak (Spearman +0.57) and not population growth (+0.14). Denver's price-to-rent ratio is unchanged across the window (23.4 in October 2019, 23.2 in October 2026). The district-level enrollment test could not be run (the Colorado Department of Education's district files were not retrievable); the brief checks enrollment at state level and names the gap.

## Contents
- `brief-draft.md` - the brief.
- `sources.md` - every source, access route, and retrieval date, including the enrollment gap.
- `stats.json` - all computed figures the brief prints.
- `verification.md` - audit, independent-verification, adversarial-review, and story-gate record.
- `reviewer-notes.md` - thesis, series decisions, exception flags, challenge list, and surprises.
- `social-drafts.md` - held social copy (LinkedIn cadence).
- `hero-headline.txt`, `hero.png`, `hero_source/` - the headline and hero image.
- `charts/` - the three charts (cohort shares, county scatter, ZIP ranking).
- `data/` - the raw pulls (ZHVI ZIP and county CSVs, Census county estimates), the warehouse extracts (parcel_purchases.csv, repeat_sales.csv), the computed tables, the pull log with hashes, the CDE record, and the audit output.
- `code/` - `pull_data.py` (ZHVI and Census downloads), `pull_cde.py` (the CDE record and the gap), `extract_warehouse.py` (warehouse extracts and the parcels-layer control), `audit.py` (pre-flight audit), `build_stats.py` (all printed figures), `verify_independent.py` (stdlib-only re-derivation), `make_charts.py`, `hero_composite.py`, `deposit_layer.py` (deposits the purchase-cohort layer into the locality stack warehouse).

## Dependencies
- `pull_data.py`: requests.
- `pull_cde.py`: standard library only (records published figures and the retrieval gap).
- `extract_warehouse.py`: pandas, pyarrow (reads the locality stack parquet layers).
- `audit.py`: pandas, pyarrow.
- `build_stats.py`: pandas, numpy (Spearman computed in-package; no scipy).
- `verify_independent.py`: Python standard library only.
- `make_charts.py`: matplotlib, pandas (run with system python3).
- `hero_composite.py`: Pillow.
- `deposit_layer.py`: pandas, pyarrow.

Reproduce: `~/workspace/tools/venv-data/bin/python code/pull_data.py && ~/workspace/tools/venv-data/bin/python code/pull_cde.py && ~/workspace/tools/venv-data/bin/python code/extract_warehouse.py && ~/workspace/tools/venv-data/bin/python code/audit.py && ~/workspace/tools/venv-data/bin/python code/build_stats.py && ~/workspace/tools/venv-data/bin/python code/verify_independent.py && python3 code/make_charts.py && ~/workspace/tools/venv-data/bin/python code/deposit_layer.py`

## License
CC BY 4.0. Suggested citation: Machine Readable, "Who bought at the peak" (2026-12-02), https://github.com/adowlen/denver-bought-at-the-peak-data-brief

Part of the Machine Readable locality data brief series: https://adowlen.github.io/machine-readable/
