"""Validation for declarative prework artifacts."""

import json
from pathlib import Path
from typing import Dict, List


REQUIRED_DICTIONARIES = [
    "lexical.yaml",
    "grammatical.yaml",
    "semantic.yaml",
    "predicate.yaml",
    "objective.yaml",
    "realization.yaml",
    "contextual.yaml",
]


def _load_json_yaml(path: Path) -> Dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def validate_prework(prework_root: Path) -> Dict[str, object]:
    issues: List[str] = []
    dictionaries_root = prework_root / "dictionaries"
    loaded_dictionaries: Dict[str, Dict[str, object]] = {}
    for filename in REQUIRED_DICTIONARIES:
        file_path = dictionaries_root / filename
        if not file_path.exists():
            issues.append(f"missing_dictionary:{filename}")
            continue
        payload = _load_json_yaml(file_path)
        if "entries" not in payload or not isinstance(payload["entries"], list):
            issues.append(f"invalid_dictionary_entries:{filename}")
            continue
        loaded_dictionaries[filename] = payload

    required_files = [
        prework_root / "objects" / "object_definitions.yaml",
        prework_root / "relations" / "core_relations.yaml",
        prework_root / "relations" / "four_hop_fixture.yaml",
        prework_root / "evidence" / "evidence_records.yaml",
        prework_root / "rules" / "authorized_rules.yaml",
        prework_root / "specialties" / "manifests" / "core.yaml",
        prework_root / "specialties" / "manifests" / "support.yaml",
    ]
    for file_path in required_files:
        if not file_path.exists():
            issues.append(f"missing_file:{file_path.name}")

    return {
        "ok": len(issues) == 0,
        "issues": issues,
        "dictionary_count": len(loaded_dictionaries),
    }
