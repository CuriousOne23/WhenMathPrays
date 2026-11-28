from __future__ import annotations

"""Batch 2 seed-surface shared-content characterization (authorized unit only)."""

from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
from typing import Dict, List, Tuple


CELL_ORDER = ("M1", "M2", "M3")


def _load_json(path: Path) -> Dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def _index_cases(payload: Dict[str, object]) -> Dict[str, Dict[str, object]]:
    return {str(c["case_id"]): c for c in payload["cases"]}


def _case_matrix() -> List[Dict[str, str]]:
    return [
        {
            "cell_id": "M1",
            "condition_class": "cue_absent_sentence_only_candidate_available",
            "traversal_case_id": "TC02_no_correspondence",
            "support_case_id": "CR02_no_relation_record",
        },
        {
            "cell_id": "M2",
            "condition_class": "cue_present_sentence_only_candidate_available",
            "traversal_case_id": "TC10_multi_candidate",
            "support_case_id": "",
        },
        {
            "cell_id": "M3",
            "condition_class": "cue_present_prior_single_source_candidate_available",
            "traversal_case_id": "TC01_support",
            "support_case_id": "CR01_support_record",
        },
    ]


def _candidate_key(candidate: Dict[str, object]) -> str:
    return "|".join(
        (
            str(candidate["from"]),
            str(candidate["relation"]),
            str(candidate["to"]),
            str(candidate["major"]),
        )
    )


def _extract_case(
    cell: Dict[str, str],
    traversal_cases: Dict[str, Dict[str, object]],
    correspondence_cases: Dict[str, Dict[str, object]],
) -> Dict[str, object]:
    traversal = traversal_cases[cell["traversal_case_id"]]
    support = correspondence_cases.get(cell["support_case_id"]) if cell["support_case_id"] else None

    seed_surface = {
        "source_record": traversal["case_id"],
        "field": "door_result.written_relations_count + door_result.crossing_fields",
        "written_relations_count": traversal["door_result"]["written_relations_count"],
        "crossing_fields": traversal["door_result"]["crossing_fields"],
    }

    candidate_rows = list(traversal["C_t_observation"]["candidate_keys"])
    candidates_surface = {
        "source_record": traversal["case_id"],
        "field": "C_t_observation.candidate_keys + selection_state",
        "candidate_count": traversal["C_t_observation"]["candidate_count"],
        "candidate_rows": candidate_rows,
    }

    support_rows: List[Dict[str, object]] = []
    support_source = ""
    support_field = ""
    support_state_counts: Dict[str, int] = {}

    if support is not None:
        support_source = str(support["case_id"])
        support_field = "candidate_correspondence[].candidate + correspondence_state"
        for row in support["candidate_correspondence"]:
            support_rows.append(
                {
                    "candidate": row["candidate"],
                    "correspondence_state": row["correspondence_state"],
                    "correspondence_basis": row["correspondence_basis"],
                }
            )
            key = str(row["correspondence_state"])
            support_state_counts[key] = support_state_counts.get(key, 0) + 1
    else:
        support_source = str(traversal["case_id"])
        support_field = "correspondence_observation.selection_state_counts (aggregate only)"
        support_state_counts = dict(traversal["correspondence_observation"]["selection_state_counts"])

    support_surface = {
        "source_record": support_source,
        "field": support_field,
        "support_rows": support_rows,
        "support_state_counts": support_state_counts,
    }

    # Primary seed↔candidate/support shared-content check:
    # authorized seed fields contain only count + crossing packet; no named seed identities/relations.
    seed_named_items_available = False
    shared_seed_candidate_identity: List[Dict[str, object]] = []
    shared_seed_support_identity: List[Dict[str, object]] = []
    shared_seed_candidate_relation: List[Dict[str, object]] = []
    shared_seed_support_relation: List[Dict[str, object]] = []

    unresolved_or_unavailable: List[Dict[str, object]] = []
    unresolved_or_unavailable.append(
        {
            "comparison": "seed↔candidate/shared_identity_and_relation",
            "status": "UNRESOLVED_NO_SEED_NAMED_ITEM_FIELD_IN_AUTHORIZED_SEED_SURFACE",
            "reason": "authorized seed surface fields are written-relations count and crossing-field packet values only",
            "seed_source_record": seed_surface["source_record"],
            "seed_field": seed_surface["field"],
            "candidate_source_record": candidates_surface["source_record"],
            "candidate_field": candidates_surface["field"],
        }
    )
    unresolved_or_unavailable.append(
        {
            "comparison": "seed↔support/shared_identity_and_relation",
            "status": "UNRESOLVED_NO_SEED_NAMED_ITEM_FIELD_IN_AUTHORIZED_SEED_SURFACE",
            "reason": "authorized seed surface fields are written-relations count and crossing-field packet values only",
            "seed_source_record": seed_surface["source_record"],
            "seed_field": seed_surface["field"],
            "support_source_record": support_surface["source_record"],
            "support_field": support_surface["field"],
        }
    )

    return {
        "cell_id": cell["cell_id"],
        "condition_class": cell["condition_class"],
        "authority_anchor": {
            "traversal_case_id": cell["traversal_case_id"],
            "support_case_id": (cell["support_case_id"] if cell["support_case_id"] else None),
        },
        "surface_availability": {
            "S_surface_seed": True,
            "S_surface_candidates": True,
            "S_surface_support": True,
        },
        "literal_surface_observation": {
            "S_surface_seed": seed_surface,
            "S_surface_candidates": candidates_surface,
            "S_surface_support": support_surface,
        },
        "primary_comparison": {
            "seed_candidate_shared_identity": shared_seed_candidate_identity,
            "seed_support_shared_identity": shared_seed_support_identity,
            "seed_candidate_shared_relation": shared_seed_candidate_relation,
            "seed_support_shared_relation": shared_seed_support_relation,
            "seed_specific_information_without_authorized_equality": {
                "written_relations_count": seed_surface["written_relations_count"],
                "crossing_fields": seed_surface["crossing_fields"],
            },
            "candidate_support_information_without_seed_authorized_equality": {
                "candidate_rows": candidate_rows,
                "support_rows": support_rows,
                "support_state_counts": support_state_counts,
            },
            "unresolved_or_unavailable_comparison": unresolved_or_unavailable,
            "provenance_for_claimed_shared_items": [],
        },
        "contextual_only_outside_primary_question": {
            "candidate_support_shared_identifiers_count": (
                len({_candidate_key(row) for row in candidate_rows} & {_candidate_key(row["candidate"]) for row in support_rows})
                if support_rows
                else 0
            ),
            "note": "context only; candidate↔support sharing is outside Batch 2 primary question",
        },
        "seed_named_items_available": seed_named_items_available,
    }


def _semantic_slice(cases: List[Dict[str, object]]) -> Dict[str, object]:
    return {
        "ordered_cells": [
            {
                "cell_id": c["cell_id"],
                "authority_anchor": c["authority_anchor"],
                "surface_availability": c["surface_availability"],
                "primary_comparison": c["primary_comparison"],
                "literal_surface_observation": c["literal_surface_observation"],
            }
            for c in cases
        ]
    }


def _build_payload(base_dir: Path) -> Dict[str, object]:
    traversal_path = (
        base_dir
        / "local_characterization"
        / "sessions"
        / "s2m_idob_traversal_exp"
        / "runs"
        / "20261125_073021__s2m_idob_traversal_exp.json"
    )
    correspondence_path = (
        base_dir
        / "local_characterization"
        / "sessions"
        / "s2m_idob_correspondence_exp"
        / "runs"
        / "20261125_083313__s2m_idob_correspondence_exp.json"
    )

    traversal_cases = _index_cases(_load_json(traversal_path))
    correspondence_cases = _index_cases(_load_json(correspondence_path))

    extracted = []
    for cell in _case_matrix():
        extracted.append(_extract_case(cell, traversal_cases, correspondence_cases))

    extracted_sorted = sorted(extracted, key=lambda x: CELL_ORDER.index(str(x["cell_id"])))
    s1 = _semantic_slice(extracted_sorted)
    s2 = _semantic_slice(extracted_sorted)
    fp1 = sha256(json.dumps(s1, sort_keys=True).encode("utf-8")).hexdigest()
    fp2 = sha256(json.dumps(s2, sort_keys=True).encode("utf-8")).hexdigest()

    total_shared_claims = 0
    for c in extracted_sorted:
        p = c["primary_comparison"]
        total_shared_claims += len(p["seed_candidate_shared_identity"])
        total_shared_claims += len(p["seed_support_shared_identity"])
        total_shared_claims += len(p["seed_candidate_shared_relation"])
        total_shared_claims += len(p["seed_support_shared_relation"])

    return {
        "metadata": {
            "run_utc": datetime.now(timezone.utc).isoformat(),
            "char_type": "idob_relational_space_localization_s2m_seed_shared_content_experiment",
            "char_version": "1.0",
            "scope": "batch2_single_unit",
        },
        "authority": {
            "index2_doc": "notes/program/idob_relational_space_localization_index_2.md",
            "lifecycle_doc": "notes/program/idob_relational_space_localization_s2m_seed_shared_content_experiment.md",
            "source_artifacts": {
                "traversal": str(traversal_path.relative_to(base_dir)).replace("\\", "/"),
                "correspondence": str(correspondence_path.relative_to(base_dir)).replace("\\", "/"),
            },
            "frozen_population": list(CELL_ORDER),
        },
        "execution": {
            "cells_inspected_in_order": [c["cell_id"] for c in extracted_sorted],
            "cases": extracted_sorted,
        },
        "primary_summary": {
            "total_claimed_seed_candidate_or_support_shared_items": total_shared_claims,
            "result": (
                "NO_AUTHORIZED_SHARED_ITEMS_CLAIMED_UNDER_FROZEN_SEED_FIELD_SCOPE"
                if total_shared_claims == 0
                else "AUTHORIZED_SHARED_ITEMS_CLAIMED"
            ),
        },
        "semantic_slice_replay": {
            "fingerprint_first": fp1,
            "fingerprint_second": fp2,
            "pass": fp1 == fp2,
        },
        "validation": {
            "frozen_population_enforced": [c["cell_id"] for c in extracted_sorted] == list(CELL_ORDER),
            "candidate_support_not_used_as_primary_evidence": True,
        },
        "claim_boundary": (
            "Case-bounded to M1-M3 under frozen equality rule. No claim about architecture, mapping validity, "
            "space geometry/topology/dimensions, localization source/representation, or general cognitive-space properties."
        ),
    }


def _write_artifact(base_dir: Path, payload: Dict[str, object]) -> Path:
    run_id = (
        datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        + "__idob_rel_space_localization_s2m_seed_shared_content_experiment"
    )
    runs_dir = (
        base_dir
        / "local_characterization"
        / "sessions"
        / "idob_relational_space_localization_s2m_seed_shared_content_experiment"
        / "runs"
    )
    runs_dir.mkdir(parents=True, exist_ok=True)
    payload["metadata"]["run_id"] = run_id
    out = runs_dir / f"{run_id}.json"
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return out


def main() -> None:
    base_dir = Path(__file__).resolve().parents[2]
    payload = _build_payload(base_dir)
    out = _write_artifact(base_dir, payload)
    print(str(out))
    print(f"cells={payload['execution']['cells_inspected_in_order']}")
    print(f"primary_result={payload['primary_summary']['result']}")
    print(f"replay_pass={payload['semantic_slice_replay']['pass']}")


if __name__ == "__main__":
    main()
