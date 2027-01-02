"""Offline compilation of prework artifacts into a prepared snapshot."""

import json
from pathlib import Path
from typing import Dict, List

from .snapshot_manager import snapshot_identity, write_snapshot
from .validator import validate_prework


def _load_json(path: Path) -> Dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def compile_snapshot(prework_root: Path, output_path: Path) -> Dict[str, object]:
    validation = validate_prework(prework_root)
    if not validation["ok"]:
        raise ValueError(f"prework validation failed: {validation['issues']}")

    dictionaries_root = prework_root / "dictionaries"
    dictionary_payloads: Dict[str, Dict[str, object]] = {}
    for dictionary_file in dictionaries_root.glob("*.yaml"):
        dictionary_payloads[dictionary_file.name] = _load_json(dictionary_file)

    objects_payload = _load_json(prework_root / "objects" / "object_definitions.yaml")
    core_relations_payload = _load_json(prework_root / "relations" / "core_relations.yaml")
    fixture_relations_payload = _load_json(prework_root / "relations" / "four_hop_fixture.yaml")
    evidence_payload = _load_json(prework_root / "evidence" / "evidence_records.yaml")
    rules_payload = _load_json(prework_root / "rules" / "authorized_rules.yaml")
    manifests: List[Dict[str, object]] = []
    for manifest_path in (prework_root / "specialties" / "manifests").glob("*.yaml"):
        manifests.append(_load_json(manifest_path))

    snapshot = {
        "snapshot_version": "KS_0001",
        "dictionary_version": "DICT_0001",
        "schema_version": "1.0",
        "dictionaries": dictionary_payloads,
        "objects": objects_payload["entries"],
        "relations": core_relations_payload["entries"] + fixture_relations_payload["entries"],
        "evidence": evidence_payload["entries"],
        "rules": rules_payload["entries"],
        "specialty_manifests": manifests,
    }
    digest = write_snapshot(snapshot, output_path)
    return {
        "snapshot_version": snapshot["snapshot_version"],
        "dictionary_version": snapshot["dictionary_version"],
        "snapshot_hash": digest,
        "output_path": str(output_path),
        "artifact_inventory_count": len(snapshot["dictionaries"]) + 5,
        "validation": validation,
        "reproducibility_key": snapshot_identity(snapshot),
    }
