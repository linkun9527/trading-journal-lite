# Trading Journal Lite

[![Python tests](https://github.com/linkun9527/trading-journal-lite/actions/workflows/python-tests.yml/badge.svg)](https://github.com/linkun9527/trading-journal-lite/actions/workflows/python-tests.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)

[English](README.md) | **简体中文**

一个轻量级、**本地优先**的交易日志工具，用 CSV 文件复盘你的交易记录。不需要注册账号、不需要 API Key、不上传云端——在自己电脑上运行时，交易记录不会离开你的机器。

![由内置示例数据生成的仪表盘预览](docs/assets/dashboard-preview.svg)

## 为什么做这个

大多数交易日志工具要么让你交出交易所 API Key，要么收月费。Trading Journal Lite 反着来：从交易所导出 CSV，拖进来，就能看到复盘真正需要的数字——净盈亏、胜率、盈亏比、最大回撤，以及按品种、策略标签、日期、周拆分的盈亏。

## 功能

- **内置三种 CSV 格式**：通用标准格式、Binance Futures 导出、Bybit 导出
- **内置示例数据**：一键加载 24 笔示例交易，不准备文件也能先逛仪表盘
- **核心绩效指标**：净盈亏、胜率、平均盈亏、盈亏比、最大回撤、最佳/最差交易
- **资金曲线**，以及按品种、策略标签、每日、每周的盈亏拆分
- **交易标签**：给交易打上 `breakout`、`pullback`、`scalp` 等标签，看清到底哪种打法在赚钱
- **本地优先、保护隐私**：单个 Streamlit 应用，数据不发送到任何地方
- **有测试保障**：每次推送都通过 GitHub Actions 自动跑单元测试

## 快速开始

```bash
git clone https://github.com/linkun9527/trading-journal-lite.git
cd trading-journal-lite
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

打开后勾选 **"Try the built-in sample data"** 就能立刻看到仪表盘，也可以直接上传自己的 CSV。

## CSV 格式

### Standard（通用格式）

| 字段 | 必需 | 说明 |
|---|---:|---|
| `date` | 是 | 交易日期 |
| `symbol` | 是 | 交易品种、ticker 或合约 |
| `side` | 是 | `long` 或 `short` |
| `qty` | 是 | 仓位数量 |
| `entry_price` | 是 | 开仓价格 |
| `exit_price` | 是 | 平仓价格 |
| `fee` | 否 | 手续费 |
| `tag` | 否 | 策略标签（缺省为 `untagged`） |

```csv
date,symbol,side,qty,entry_price,exit_price,fee,tag
2026-11-02,BTCUSDT,long,0.08,102400,104150,3.28,breakout
2026-11-03,ETHUSDT,long,1.2,3410,3355,1.64,pullback
```

### Binance Futures

字段：`Date, Symbol, Side (LONG/SHORT), Quantity, Entry Price, Exit Price, Fee`

### Bybit

字段：`Created Time, Contract, Side (Buy/Sell), Qty, Entry Price, Exit Price, Trading Fee`

完整示例见 [`sample_trades.csv`](sample_trades.csv)。

## 开发

```bash
pip install -r requirements-dev.txt
pytest
```

修改示例数据后，重新生成 README 预览图：

```bash
python scripts/generate_preview.py
```

## 路线图

- [x] 最大回撤指标
- [x] 每日和每周盈亏汇总
- [x] Binance Futures CSV 导入
- [x] Bybit CSV 导入
- [x] 交易标签与按标签统计盈亏
- [x] 内置示例数据
- [ ] OKX CSV 导入
- [ ] 每笔交易备注
- [ ] 可导出的 HTML 报告
- [ ] 更多风险指标（夏普比率、期望值、R 倍数）

路线图事项在 [GitHub Issues](https://github.com/linkun9527/trading-journal-lite/issues) 里跟踪，欢迎提建议和 PR，见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 项目状态

早期阶段，但已经可用。目标是做一个小而可靠的 CSV 复盘工具，把几件事做好，而不是又一个大而全的交易平台。版本记录见 [CHANGELOG.md](CHANGELOG.md)。

## 免责声明

Trading Journal Lite 只是一个交易记录和复盘工具，不构成任何金融建议，不会下单，也不连接任何交易所账户。

## License

[MIT](LICENSE)
