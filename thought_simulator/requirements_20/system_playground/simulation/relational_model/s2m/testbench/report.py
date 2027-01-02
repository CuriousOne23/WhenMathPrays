"""Consolidated quality report writer."""

import json
from pathlib import Path
from typing import Dict


def write_quality_report(report: Dict[str, object], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(report, indent=2, sort_keys=True), encoding="utf-8")
