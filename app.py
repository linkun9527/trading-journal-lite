from pathlib import Path

import plotly.express as px
import streamlit as st

from trading_journal.loaders import load_binance_futures_csv, load_bybit_csv, load_trades_from_csv
from trading_journal.metrics import daily_pnl, enrich_trades, pnl_by_tag, summary_stats, weekly_pnl

SAMPLE_DATA_PATH = Path(__file__).with_name("sample_trades.csv")

st.set_page_config(
    page_title="Trading Journal Lite",
    layout="wide",
)

st.title("Trading Journal Lite")
st.caption(
    "A lightweight, local-first trading journal for CSV-based trade review. "
    "No account, no API keys — your trade history stays on your machine."
)

csv_format = st.selectbox(
    "CSV format",
    ["Standard", "Binance Futures", "Bybit"],
)

use_sample_data = st.checkbox(
    "Try the built-in sample data",
    help="Load 24 sample trades to explore the dashboard without uploading a file.",
)

uploaded_file = st.file_uploader("Upload your trades CSV", type=["csv"])

if not use_sample_data and uploaded_file is None:
    st.info(
        "Upload a CSV file with columns: date, symbol, side, qty, entry_price, "
        "exit_price, fee — or tick the sample-data box above to explore first."
    )
    st.stop()

try:
    if use_sample_data:
        raw_df = load_trades_from_csv(SAMPLE_DATA_PATH)
    elif csv_format == "Binance Futures":
        raw_df = load_binance_futures_csv(uploaded_file)
    elif csv_format == "Bybit":
        raw_df = load_bybit_csv(uploaded_file)
    else:
        raw_df = load_trades_from_csv(uploaded_file)

    trades = enrich_trades(raw_df)
    stats = summary_stats(raw_df)
except Exception as exc:
    st.error(f"Failed to process file: {exc}")
    st.stop()

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Net PnL", f'{stats["net_pnl"]:,.2f}')
col2.metric("Win Rate", f'{stats["win_rate"]}%')
col3.metric("Avg PnL", f'{stats["avg_pnl"]:,.2f}')
col4.metric(
    "Profit Factor",
    stats["profit_factor"] if stats["profit_factor"] is not None else "—",
)
col5.metric("Max Drawdown", f'{stats["max_drawdown"]:,.2f}')

col6, col7, col8 = st.columns(3)
col6.metric("Total Trades", stats["total_trades"])
col7.metric("Best Trade", f'{stats["best_trade"]:,.2f}')
col8.metric("Worst Trade", f'{stats["worst_trade"]:,.2f}')

st.subheader("Equity Curve")
fig = px.line(trades, x="date", y="equity_curve", markers=True)
st.plotly_chart(fig, width="stretch")

st.subheader("PnL by Symbol")
symbol_pnl = trades.groupby("symbol", as_index=False)["pnl"].sum()
fig2 = px.bar(symbol_pnl, x="symbol", y="pnl")
st.plotly_chart(fig2, width="stretch")

st.subheader("PnL by Tag")
tag_pnl = pnl_by_tag(raw_df)
fig_tag = px.bar(tag_pnl, x="tag", y="pnl")
st.plotly_chart(fig_tag, width="stretch")

st.subheader("Daily PnL")
daily = daily_pnl(raw_df)
fig3 = px.bar(daily, x="date", y="pnl")
st.plotly_chart(fig3, width="stretch")

st.subheader("Weekly PnL")
weekly = weekly_pnl(raw_df)
fig4 = px.bar(weekly, x="date", y="pnl")
st.plotly_chart(fig4, width="stretch")

st.subheader("Trades")
st.dataframe(trades, width="stretch")
