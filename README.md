# henstruct-sdk-examples

Official example repository for the **HENSTRUCT** SDK.

- Python: `pip install henstruct==0.1.2`
- JavaScript / TypeScript: `npm install @hendoi/henstruct@0.1.8`

## Screening disclaimer

Examples in this repository are for **early design screening** and SDK integration
demonstrations only. They are **not** certification-grade CFD, FEA, or loads analysis.
Review Trust / HOLD signals and validate critical decisions with your approved methods.

## HENDOI TECHNOLOGIES PRIVATE LIMITED

| | |
|---|---|
| **Company** | HENDOI TECHNOLOGIES PRIVATE LIMITED |
| **Website** | https://hendoi.com |
| **API docs** | https://api.hendoi.com |
| **Support** | support@hendoi.com |
| **Phone** | +91-9677261485 |

**Get started:** Sign in at [hendoi.com](https://hendoi.com/login), open the product console,
create a developer account, and issue an API key (`hfk_…`, `hflw_…`, etc.). Copy
`.env.example` to `.env` and paste your key — never commit real secrets.

## Layout

| Path | Purpose |
|------|---------|
| `python/examples/` | One script per verified SDK method |
| `javascript/examples/` | ESM `.mjs` samples |
| `typescript/examples/` | TypeScript samples |
| `notebooks/` | Jupyter walkthroughs |
| `datasets/` | Small geometry / reference inputs |
| `results/` | Generated CSV/JSON/plots (gitignored except README) |
| `tests/` | Offline pytest (mocked HTTP) |
| `docs/` | Getting started, auth, troubleshooting |

## Verified Python methods

`create_project`, `fea_2d_plate`, `fea_2d_panel`, `fea_linear_static`, `fea_what_if`, `fea_verification`, `fea_export`, `usage`

## Live vs offline

- Default CI and `pytest` use **offline mocks** (no API key required).
- For live integration tests: copy `.env.example` → `.env`, set your `hstr_…` key, and `LIVE_API=1 pytest -m live`.

## Quick start

```bash
cd python
python -m venv .venv
.venv\\Scripts\\activate   # Windows
pip install -r requirements.txt
python examples/usage.py
```
