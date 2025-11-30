from ibrip_core.reporting.micar_exporter import export_micar_report
from ibrip_core.aggregation.daily_window import daily_window 

micar = export_micar_report(
    report_id="MICAR-IBRIP-DEMO-20251129-001",
    reporting_entity={
        "legal_name": "IBRIP Demo Bank AG",
        "lei": "5493001KJTIIGC8Y1R12",
        "nca": "FINMA",
    },
    window=daily_window,
    asset={
        "identifier": "ethereum:ETH:1",
        "daily_net_flow_eur": 12_500_000,
        "hourly_peak_eur": 4_200_000,
        "aggregate_value_eur": 78_000_000,
        "outstanding_value_eur": 120_000_000,
        "market_cap_eur": 350_000_000,
    },
    holders=[],
    transactions=[],
    quality_score=99.1,
)

print(micar)