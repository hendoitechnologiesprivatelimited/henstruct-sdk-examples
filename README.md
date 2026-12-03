# henstruct-sdk-examples

Official public examples for the **HENSTRUCT** SDK — structural FEA screening (plate/panel, what-if, verification, export).

- Python: pip install henstruct==0.1.2
- JavaScript / TypeScript: 
pm install @hendoi/henstruct@0.1.8
- Product: [henstruct.hendoi.com](https://henstruct.hendoi.com)
- API docs: [api.hendoi.com](https://api.hendoi.com)

## Create an account and API key

1. Register / sign in at [hendoi.com/login](https://hendoi.com/login)
2. Open the HENSTRUCT console → Developers
3. Create an API key (hstk_…) and set HENSTRUCT_API_KEY in a local .env (from .env.example)
4. Track spend with Client().usage() — respect plan compute credits

Never commit real keys. Live calls consume subscription usage meters.

## Screening disclaimer

Examples are for **early design screening** and SDK integration only. They are **not**
certification-grade CFD, FEA, or loads analysis. Read payload Trust / HOLD signals
(holdCodes, decisionGate) before design decisions.

## Numbered Python starters

| Script | Level | Verified method |
|--------|-------|-----------------|
| python/01_plate_analysis.py | Beginner | fea_2d_plate |
| python/02_panel_screening.py | Beginner | fea_2d_panel |
| python/03_linear_static.py | Intermediate | fea_linear_static |
| python/04_what_if_study.py | Intermediate | fea_what_if |
| python/05_verification.py | Advanced | fea_verification |
| python/06_export_results.py | Advanced | fea_export |

Additional method demos live under python/examples/, javascript/examples/, and 	ypescript/examples/.

## Layout

| Path | Purpose |
|------|---------|
| python/ | Numbered starters + examples/ + 
equirements.txt |
| javascript/ | ESM .mjs samples |
| 	ypescript/ | TypeScript samples |
| 
otebooks/ | Jupyter research / teaching notebooks |
| datasets/ | Sample engineering inputs |
| 
esults/ | Local JSON/CSV/plots (gitignored except README) |
| 	ests/ | Offline pytest (mocked HTTP) |
| docs/ | Getting started, authentication, troubleshooting |

## Verified Python surface used here

create_project, fea_2d_plate, fea_2d_panel, fea_linear_static, fea_what_if, fea_verification, fea_export, usage

## Live vs offline

- Default pytest uses **offline mocks** (no API key).
- Live runs: .env with HENSTRUCT_API_KEY, then LIVE_API=1 only when you intend to spend credits.

## Quick start

`ash
cd python
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python 01_plate_analysis.py
`

## License

Example code is MIT-licensed (see LICENSE). HENDOI product software, solvers, and APIs
remain proprietary. Examples demonstrate public SDK clients only.

## HENDOI TECHNOLOGIES PRIVATE LIMITED

| | |
|---|---|
| **Company** | HENDOI TECHNOLOGIES PRIVATE LIMITED |
| **Website** | https://hendoi.com |
| **API docs** | https://api.hendoi.com |
| **Support** | support@hendoi.com |
| **Phone / WhatsApp** | +91-9677261485 |
