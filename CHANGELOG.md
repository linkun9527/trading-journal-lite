# Changelog

All notable changes to Trading Journal Lite are documented here.

## [Unreleased]

### Added

- Built-in sample data: explore the dashboard with 24 sample trades, no upload required
- Total trades, best trade, and worst trade metrics on the dashboard
- English README (Chinese version moved to `README.zh-CN.md`), contributing guide, security policy, issue templates, and Dependabot configuration

### Fixed

- Trades are now sorted by date before the equity curve and drawdown are calculated, so out-of-order CSV rows no longer distort results

## [v0.1.5] - 2026-06-11

### Added

- Trade tagging: optional `tag` column in the standard CSV format, with a PnL-by-tag chart

## [v0.1.4] - 2026-06-07

### Added

- Bybit CSV importer

## [v0.1.3] - 2026-06-04

### Added

- Binance Futures CSV importer and CSV format selector

## [v0.1.2] - 2026-06-03

### Added

- Daily and weekly PnL aggregation and charts

## [v0.1.1] - 2026-06-01

### Added

- Maximum drawdown metric

## [v0.1.0] - 2026-06-01

### Added

- Initial release: standard CSV import, long/short PnL, summary metrics, equity curve, PnL by symbol, unit tests, and GitHub Actions CI
