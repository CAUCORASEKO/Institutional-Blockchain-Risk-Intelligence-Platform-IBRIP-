# ibrip_core/reporting/exporter.py



from typing import Dict
import json


def export_report(report: Dict, path: str):
    with open(path, "w") as f:
        json.dump(report, f, indent=2)