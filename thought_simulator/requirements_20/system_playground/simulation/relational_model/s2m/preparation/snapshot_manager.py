"""Snapshot identity and reproducibility support."""

import hashlib
import json
from pathlib import Path
from typing import Dict


def snapshot_identity(snapshot: Dict[str, object]) -> str:
    encoded = json.dumps(snapshot, sort_keys=True).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def write_snapshot(snapshot: Dict[str, object], output_path: Path) -> str:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    digest = snapshot_identity(snapshot)
    payload = dict(snapshot)
    payload["snapshot_hash"] = digest
    output_path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
    return digest
