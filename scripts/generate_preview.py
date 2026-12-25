"""Generate docs/assets/dashboard-preview.svg from the built-in sample data.

Run after changing sample_trades.csv:
    python scripts/generate_preview.py
"""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from trading_journal.loaders import load_trades_from_csv
from trading_journal.metrics import enrich_trades, pnl_by_tag, summary_stats

WIDTH, HEIGHT = 1200, 630
BG = "#0d1117"
CARD = "#161b22"
BORDER = "#30363d"
TEXT = "#e6edf3"
MUTED = "#8b949e"
GREEN = "#3fb950"
RED = "#f85149"
BLUE = "#58a6ff"
FONT = "font-family='-apple-system, Segoe UI, Helvetica, Arial, sans-serif'"


def esc(value: str) -> str:
    return value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def kpi_card(x: int, label: str, value: str, color: str = TEXT) -> str:
    return (
        f"<rect x='{x}' y='118' width='204' height='92' rx='12' fill='{CARD}' stroke='{BORDER}'/>"
        f"<text x='{x + 20}' y='150' fill='{MUTED}' font-size='17' {FONT}>{esc(label)}</text>"
        f"<text x='{x + 20}' y='190' fill='{color}' font-size='32' font-weight='700' {FONT}>{esc(value)}</text>"
    )


def main() -> None:
    raw = load_trades_from_csv(ROOT / "sample_trades.csv")
    trades = enrich_trades(raw)
    stats = summary_stats(raw)
    tags = pnl_by_tag(raw)

    # Equity curve geometry
    chart_x, chart_y, chart_w, chart_h = 56, 300, 700, 240
    equity = trades["equity_curve"].tolist()
    lo, hi = min(min(equity), 0), max(equity)
    span = (hi - lo) or 1

    def px(i: int) -> float:
        return chart_x + i * chart_w / max(len(equity) - 1, 1)

    def py(v: float) -> float:
        return chart_y + chart_h - (v - lo) / span * chart_h

    points = " ".join(f"{px(i):.1f},{py(v):.1f}" for i, v in enumerate(equity))
    area = f"{chart_x},{py(0):.1f} {points} {px(len(equity) - 1):.1f},{py(0):.1f}"
    dots = "".join(
        f"<circle cx='{px(i):.1f}' cy='{py(v):.1f}' r='3.5' fill='{BLUE}'/>"
        for i, v in enumerate(equity)
    )

    # PnL by tag bars
    tag_x, tag_w = 820, 300
    max_abs = max(abs(v) for v in tags["pnl"]) or 1
    zero_x = tag_x + tag_w / 2
    bars = []
    for row_i, (_, row) in enumerate(tags.iterrows()):
        y = 322 + row_i * 56
        value = float(row["pnl"])
        bar_w = abs(value) / max_abs * (tag_w / 2 - 8)
        x = zero_x if value >= 0 else zero_x - bar_w
        color = GREEN if value >= 0 else RED
        bars.append(
            f"<text x='{tag_x}' y='{y - 8}' fill='{TEXT}' font-size='17' {FONT}>{esc(str(row['tag']))}</text>"
            f"<text x='{tag_x + tag_w}' y='{y - 8}' fill='{color}' font-size='17' text-anchor='end' {FONT}>{value:+,.0f}</text>"
            f"<rect x='{x:.1f}' y='{y}' width='{bar_w:.1f}' height='16' rx='4' fill='{color}'/>"
        )

    profit_factor = stats["profit_factor"]
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="Trading Journal Lite dashboard preview from sample data">
<rect width="{WIDTH}" height="{HEIGHT}" fill="{BG}"/>
<text x="56" y="66" fill="{TEXT}" font-size="40" font-weight="700" {FONT}>Trading Journal Lite</text>
<text x="56" y="98" fill="{MUTED}" font-size="19" {FONT}>Local-first trade review from CSV · preview generated from the built-in sample data ({stats['total_trades']} trades)</text>
{kpi_card(56, "Net PnL", f"{stats['net_pnl']:+,.2f}", GREEN)}
{kpi_card(276, "Win Rate", f"{stats['win_rate']}%")}
{kpi_card(496, "Profit Factor", f"{profit_factor:.2f}" if profit_factor is not None else "—")}
{kpi_card(716, "Max Drawdown", f"{stats['max_drawdown']:,.2f}", RED)}
{kpi_card(936, "Avg PnL", f"{stats['avg_pnl']:+,.2f}")}
<text x="{chart_x}" y="272" fill="{TEXT}" font-size="21" font-weight="600" {FONT}>Equity Curve</text>
<line x1="{chart_x}" y1="{py(0):.1f}" x2="{chart_x + chart_w}" y2="{py(0):.1f}" stroke="{BORDER}" stroke-dasharray="4 4"/>
<polygon points="{area}" fill="{BLUE}" opacity="0.14"/>
<polyline points="{points}" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
{dots}
<text x="{tag_x}" y="272" fill="{TEXT}" font-size="21" font-weight="600" {FONT}>PnL by Tag</text>
<line x1="{zero_x}" y1="300" x2="{zero_x}" y2="540" stroke="{BORDER}" stroke-dasharray="4 4"/>
{''.join(bars)}
<text x="56" y="596" fill="{MUTED}" font-size="16" {FONT}>Standard · Binance Futures · Bybit CSV import — no account, no API keys, data stays on your machine.</text>
</svg>
"""

    out = ROOT / "docs" / "assets" / "dashboard-preview.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(svg, encoding="utf-8")
    print(f"Wrote {out} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
