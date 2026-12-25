# Contributing to Trading Journal Lite

Thanks for your interest. This is a small project, so contributing is simple.

## Ways to help

- **Report a bug** — especially CSV files from Binance/Bybit that fail to import. Please anonymize your data first (change quantities and prices) and attach the smallest CSV that reproduces the problem.
- **Request an importer** — OKX is next on the roadmap. If you trade on another exchange, open an issue with a sample export header row so the column mapping can be implemented correctly.
- **Send a pull request** — bug fixes, new importers, metrics, and documentation improvements are all welcome.

## Development setup

```bash
git clone https://github.com/linkun9527/trading-journal-lite.git
cd trading-journal-lite
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
pytest
streamlit run app.py
```

## Guidelines

- Keep the tool local-first: no accounts, no API keys, no telemetry, no network calls with user data.
- New CSV importers go in `trading_journal/loaders.py` and must normalize to the standard columns (`date, symbol, side, qty, entry_price, exit_price, fee, tag`), with `side` as `long`/`short`.
- New metrics go in `trading_journal/metrics.py` as pure functions over a DataFrame.
- Every behavior change needs a test in `tests/`. The test suite must pass (`pytest`) before a PR is merged.
- If you change `sample_trades.csv`, regenerate the README preview with `python scripts/generate_preview.py`.

## Pull requests

1. Fork the repo and create a branch from `main`.
2. Make your change with tests.
3. Open a PR describing what changed and why. Link the related issue if there is one.

By contributing, you agree that your contributions are licensed under the MIT License.
