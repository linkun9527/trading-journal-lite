# Trading Journal Lite

[![Python tests](https://github.com/linkun9527/trading-journal-lite/actions/workflows/python-tests.yml/badge.svg)](https://github.com/linkun9527/trading-journal-lite/actions/workflows/python-tests.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)

**English** | [简体中文](README.zh-CN.md)

A lightweight, **local-first** trading journal for reviewing your trades from CSV exports. No account, no API keys, no cloud upload — when you run it yourself, your trade history never leaves your machine.

![Dashboard preview generated from the built-in sample data](docs/assets/dashboard-preview.svg)

## Why

Most trading journals want your exchange API keys or a monthly subscription. Trading Journal Lite takes the opposite approach: export a CSV from your exchange, drop it in, and get the review numbers that matter — net PnL, win rate, profit factor, max drawdown, and PnL broken down by symbol, strategy tag, day, and week.

## Features

- **Three CSV formats out of the box** — a simple standard format, Binance Futures exports, and Bybit exports
- **Built-in sample data** — 24 sample trades load with one click, so you can explore the dashboard before preparing your own file
- **Core performance metrics** — net PnL, win rate, average PnL, profit factor, max drawdown, best/worst trade
- **Equity curve** plus PnL by symbol, by strategy tag, by day, and by week
- **Trade tagging** — label trades (`breakout`, `pullback`, `scalp`, …) and see which setups actually make money
- **Local-first and private** — a single Streamlit app; nothing is sent anywhere
- **Tested** — unit tests run on every push via GitHub Actions

## Quick start

```bash
git clone https://github.com/linkun9527/trading-journal-lite.git
cd trading-journal-lite
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Then tick **"Try the built-in sample data"** to see the dashboard immediately, or upload your own CSV.

## CSV formats

### Standard

| Column | Required | Description |
|---|---:|---|
| `date` | Yes | Trade date |
| `symbol` | Yes | Trading pair, ticker, or contract |
| `side` | Yes | `long` or `short` |
| `qty` | Yes | Position quantity |
| `entry_price` | Yes | Entry price |
| `exit_price` | Yes | Exit price |
| `fee` | No | Trading fee |
| `tag` | No | Strategy/setup label (defaults to `untagged`) |

```csv
date,symbol,side,qty,entry_price,exit_price,fee,tag
2026-11-02,BTCUSDT,long,0.08,102400,104150,3.28,breakout
2026-11-03,ETHUSDT,long,1.2,3410,3355,1.64,pullback
```

### Binance Futures

Columns: `Date, Symbol, Side (LONG/SHORT), Quantity, Entry Price, Exit Price, Fee`

### Bybit

Columns: `Created Time, Contract, Side (Buy/Sell), Qty, Entry Price, Exit Price, Trading Fee`

See [`sample_trades.csv`](sample_trades.csv) for a complete example file.

## Development

```bash
pip install -r requirements-dev.txt
pytest
```

Regenerate the README preview image after changing the sample data:

```bash
python scripts/generate_preview.py
```

## Roadmap

- [x] Max drawdown metric
- [x] Daily and weekly PnL aggregation
- [x] Binance Futures CSV importer
- [x] Bybit CSV importer
- [x] Trade tagging with PnL by tag
- [x] Built-in sample data
- [ ] OKX CSV importer
- [ ] Per-trade notes
- [ ] Exportable HTML report
- [ ] More risk metrics (Sharpe ratio, expectancy, R-multiples)

Roadmap items are tracked as [GitHub Issues](https://github.com/linkun9527/trading-journal-lite/issues) — suggestions and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Project status

Early-stage but usable. The goal is a small, reliable CSV-based review tool that does a few things well, rather than another all-in-one trading platform. Releases are listed in [CHANGELOG.md](CHANGELOG.md).

## Disclaimer

Trading Journal Lite is a record-keeping and review tool. It is not financial advice and does not place trades or connect to any exchange account.

## License

[MIT](LICENSE)
