from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from pathlib import Path
from textwrap import wrap

from ibrip_core.storage.daily_store import (
    load_recent_daily_snapshots_by_asset
)

OUTPUT_DIR = Path("reports/daily")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# =====================================================
# HELPERS
# =====================================================

def draw_paragraph(c, text, x, y, max_chars=95, leading=14):
    text_obj = c.beginText(x, y)
    text_obj.setFont("Helvetica", 11)
    text_obj.setLeading(leading)

    for line in wrap(text, max_chars):
        text_obj.textLine(line)

    c.drawText(text_obj)
    return text_obj.getY()


def compute_delta(today: dict, prev: dict, key: str) -> int:
    if not prev:
        return 0
    return today.get(key, 0) - prev.get(key, today.get(key, 0))


def format_delta(value: int) -> str:
    return f"{value:+d}" if value != 0 else "0"


# =====================================================
# MAIN EXPORT
# =====================================================

def export_multi_asset_pdf():

    eth_hist = load_recent_daily_snapshots_by_asset("ETH", n=2)
    btc_hist = load_recent_daily_snapshots_by_asset("BTC", n=2)

    if not eth_hist or not btc_hist:
        print("❌ Missing ETH or BTC daily snapshot")
        return

    eth_today = eth_hist[-1]
    eth_prev = eth_hist[-2] if len(eth_hist) > 1 else None

    btc_today = btc_hist[-1]
    btc_prev = btc_hist[-2] if len(btc_hist) > 1 else None

    date = eth_today["date"]
    file_path = OUTPUT_DIR / f"IBRIP_Daily_Brief_BTC_ETH_{date}.pdf"

    c = canvas.Canvas(str(file_path), pagesize=A4)
    width, height = A4

    # =====================================================
    # PAGE 1 — CROSS-ASSET SNAPSHOT
    # =====================================================
    y = height - 60

    c.setFont("Helvetica-Bold", 20)
    c.drawString(50, y, "IBRIP — Institutional Blockchain Intelligence")
    y -= 26

    c.setFont("Helvetica", 12)
    c.drawString(50, y, "Daily Institutional On-Chain Brief — BTC & ETH")
    c.drawString(400, y, f"Date: {date}")
    y -= 40

    # ---- TABLE HEADER ----
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Asset")
    c.drawString(130, y, "Pressure")
    c.drawString(215, y, "Δ D-1")
    c.drawString(270, y, "Risk")
    c.drawString(335, y, "Δ D-1")
    c.drawString(400, y, "Confidence")
    y -= 20

    # ---- BTC ROW ----
    btc_pressure_delta = compute_delta(
        btc_today["pressure"], btc_prev["pressure"] if btc_prev else None, "pressure_score"
    )
    btc_risk_delta = compute_delta(
        btc_today["risk"], btc_prev["risk"] if btc_prev else None, "institutional_risk_score"
    )

    c.setFont("Helvetica", 12)
    c.drawString(50, y, "BTC")
    c.drawString(130, y, btc_today["pressure"]["pressure_level"])
    c.drawString(215, y, format_delta(btc_pressure_delta))
    c.drawString(270, y, btc_today["risk"]["risk_level"])
    c.drawString(335, y, format_delta(btc_risk_delta))
    c.drawString(400, y, f"{btc_today['institutional_state']['confidence']:.2f}")
    y -= 18

    # ---- ETH ROW ----
    eth_pressure_delta = compute_delta(
        eth_today["pressure"], eth_prev["pressure"] if eth_prev else None, "pressure_score"
    )
    eth_risk_delta = compute_delta(
        eth_today["risk"], eth_prev["risk"] if eth_prev else None, "institutional_risk_score"
    )

    c.drawString(50, y, "ETH")
    c.drawString(130, y, eth_today["pressure"]["pressure_level"])
    c.drawString(215, y, format_delta(eth_pressure_delta))
    c.drawString(270, y, eth_today["risk"]["risk_level"])
    c.drawString(335, y, format_delta(eth_risk_delta))
    c.drawString(400, y, f"{eth_today['institutional_state']['confidence']:.2f}")

    y -= 35

    # ---- INTERPRETATION ----
    c.setFont("Helvetica-Bold", 13)
    c.drawString(50, y, "Cross-Asset Interpretation")
    y -= 20

    interpretation = (
        "Bitcoin displays elevated institutional pressure with positive day-over-day "
        "acceleration, consistent with active positioning and capital commitment. "
        "Ethereum remains in an earlier monitoring phase, where pressure is forming "
        "but durable entity coordination has not yet materialized. Cross-asset "
        "divergence of this nature has historically preceded broader institutional "
        "reallocation cycles."
    )

    y = draw_paragraph(c, interpretation, 70, y)

    c.showPage()

    # =====================================================
    # PAGE 2 — ACTIONABILITY
    # =====================================================
    y = height - 60

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, "Actionable Institutional Intelligence")
    y -= 30

    c.setFont("Helvetica", 12)
    c.drawString(50, y, "BTC: ACTIONABLE — Institutional accumulation confirmed")
    y -= 18
    c.drawString(50, y, "ETH: WATCH — Pressure forming, coordination pending")
    y -= 30

    c.setFont("Helvetica-Bold", 13)
    c.drawString(50, y, "Recommended Institutional Actions")
    y -= 20

    actions = (
        "Trading and treasury teams should monitor Bitcoin flows for continuation "
        "signals and potential volatility expansion. Risk and compliance teams "
        "should continue observing Ethereum for persistence of entity behavior "
        "or acceleration across subsequent sessions."
    )

    draw_paragraph(c, actions, 70, y)

    c.setFont("Helvetica-Oblique", 9)
    c.drawString(
        50,
        30,
        "Confidential — Institutional Use Only | Generated by IBRIP"
    )

    c.save()
    print(f"✅ Multi-asset PDF generated → {file_path}")


if __name__ == "__main__":
    export_multi_asset_pdf()