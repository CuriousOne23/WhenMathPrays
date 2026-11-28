from __future__ import annotations

"""Frozen across-retained-surfaces contrast characterization (authorized unit only)."""

from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
from typing import Dict, List, Optional, Tuple


CASE_ORDER = ("M1", "M2", "M3", "M4", "M5")


def _load_json(path: Path) -> Dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def _index_cases(payload: Dict[str, object]) -> Dict[str, Dict[str, object]]:
    return {str(c["case_id"]): c for c in payload["cases"]}


def _norm_prior_context(value: object) -> List[str]:
    if value is None:
        return []
    return [str(v) for v in value]


def _candidate_key(item: Dict[str, object]) -> str:
    return "|".join(
        (
            str(item["from"]),
            str(item["relation"]),
            str(item["to"]),
            str(item["major"]),
        )
    )


def _candidate_key_from_corr(item: Dict[str, object]) -> str:
    c = item["candidate"]
    return "|".join((str(c["from"]), str(c["relation"]), str(c["to"]), str(c["major"])))


def _count_by_key(rows: List[Dict[str, object]], key: str) -> Dict[str, int]:
    out: Dict[str, int] = {}
    for r in rows:
        k = str(r[key])
        out[k] = out.get(k, 0) + 1
    return out


def _lineage_has_candidate_rows(lineage: Optional[Dict[str, object]]) -> bool:
    if not lineage or "records" not in lineage:
        return False
    for row in lineage["records"]:
        if str(row.get("candidate_id")) != "UNAVAILABLE" and "candidate_reference" in row:
            return True
    return False


def _load_authority(base_dir: Path) -> Dict[str, Dict[str, Dict[str, object]]]:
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
    lineage_path = (
        base_dir
        / "local_characterization"
        / "sessions"
        / "s2m_idob_lineage_opposition_exp"
        / "runs"
        / "20261125_085112__s2m_idob_lineage_opposition_exp.json"
    )
    return {
        "traversal": _index_cases(_load_json(traversal_path)),
        "correspondence": _index_cases(_load_json(correspondence_path)),
        "lineage": _index_cases(_load_json(lineage_path)),
        "paths": {
            "traversal": str(traversal_path.relative_to(base_dir)).replace("\\", "/"),
            "correspondence": str(correspondence_path.relative_to(base_dir)).replace("\\", "/"),
            "lineage": str(lineage_path.relative_to(base_dir)).replace("\\", "/"),
        },
    }


def _frozen_matrix() -> List[Dict[str, object]]:
    return [
        {
            "cell_id": "M1",
            "condition_class": "cue_absent_sentence_only_candidate_available",
            "traversal_case_id": "TC02_no_correspondence",
            "support_case_id": "CR02_no_relation_record",
            "lineage_case_id": None,
        },
        {
            "cell_id": "M2",
            "condition_class": "cue_present_sentence_only_candidate_available",
            "traversal_case_id": "TC10_multi_candidate",
            "support_case_id": None,
            "lineage_case_id": None,
        },
        {
            "cell_id": "M3",
            "condition_class": "cue_present_prior_single_source_candidate_available",
            "traversal_case_id": "TC01_support",
            "support_case_id": "CR01_support_record",
            "lineage_case_id": None,
        },
        {
            "cell_id": "M4",
            "condition_class": "cue_present_prior_repeated_evidence_candidate_available",
            "traversal_case_id": None,
            "support_case_id": None,
            "lineage_case_id": "CR06_duplicate_dependency",
        },
        {
            "cell_id": "M5",
            "condition_class": "cue_present_prior_mixed_source_candidate_available",
            "traversal_case_id": None,
            "support_case_id": None,
            "lineage_case_id": "CR08_independence_unavailable",
        },
    ]


def _evaluate_eligibility(
    cell: Dict[str, object], cases: Dict[str, Dict[str, Dict[str, object]]]
) -> Dict[str, object]:
    traversal_id = cell["traversal_case_id"]
    support_id = cell["support_case_id"]
    lineage_id = cell["lineage_case_id"]

    traversal = cases["traversal"].get(str(traversal_id)) if traversal_id else None
    support = cases["correspondence"].get(str(support_id)) if support_id else None
    lineage = cases["lineage"].get(str(lineage_id)) if lineage_id else None

    reasons: List[str] = []

    seed_available = bool(
        traversal and "door_result" in traversal and "written_relations_count" in traversal["door_result"]
    )
    seed_source = "traversal_case" if seed_available else None
    if not seed_available:
        reasons.append("S_surface_seed_not_represented_in_authority_records")

    candidates_available = bool(
        traversal and "C_t_observation" in traversal and "candidate_keys" in traversal["C_t_observation"]
    )
    candidates_source = "traversal_case" if candidates_available else None
    if not candidates_available and _lineage_has_candidate_rows(lineage):
        candidates_available = True
        candidates_source = "lineage_case"
    if not candidates_available:
        reasons.append("S_surface_candidates_not_represented_in_authority_records")

    support_available = False
    support_source = None
    if support and "candidate_correspondence" in support:
        support_available = True
        support_source = "correspondence_case"
    elif traversal and "correspondence_observation" in traversal:
        support_available = True
        support_source = "traversal_case"
    elif lineage and "records" in lineage:
        support_available = True
        support_source = "lineage_case"

    if not support_available:
        reasons.append("S_surface_support_not_represented_in_authority_records")

    condition_identity_pass = True
    condition_identity_detail: Dict[str, object] = {"checked": False}

    if seed_available and candidates_available and support_available:
        condition_identity_detail["checked"] = True
        traversal_input = traversal["input"]
        t_sentence = str(traversal_input["sentence"])
        t_prior = _norm_prior_context(traversal_input.get("prior_context"))
        refs = [
            {
                "source": "traversal",
                "case_id": traversal["case_id"],
                "sentence": t_sentence,
                "prior_context": t_prior,
            }
        ]

        if support_source == "correspondence_case" and support is not None:
            s_input = support["input"]
            refs.append(
                {
                    "source": "correspondence",
                    "case_id": support["case_id"],
                    "sentence": str(s_input["sentence"]),
                    "prior_context": _norm_prior_context(s_input.get("prior_context")),
                }
            )
        elif support_source == "lineage_case" and lineage is not None:
            s_input = lineage["input"]
            refs.append(
                {
                    "source": "lineage",
                    "case_id": lineage["case_id"],
                    "sentence": str(s_input["sentence"]),
                    "prior_context": _norm_prior_context(s_input.get("prior_context")),
                }
            )

        baseline = refs[0]
        for ref in refs[1:]:
            if ref["sentence"] != baseline["sentence"] or ref["prior_context"] != baseline["prior_context"]:
                condition_identity_pass = False
                break

        condition_identity_detail["references"] = refs
        condition_identity_detail["pass"] = condition_identity_pass
        condition_identity_detail["support_surface_source"] = support_source

    if not condition_identity_pass:
        reasons.append("condition_identity_or_anchor_integrity_failed")

    eligible = seed_available and candidates_available and support_available and condition_identity_pass
    return {
        "cell_id": cell["cell_id"],
        "condition_class": cell["condition_class"],
        "anchor": {
            "traversal_case_id": traversal_id,
            "support_case_id": support_id,
            "lineage_case_id": lineage_id,
        },
        "surface_presence": {
            "S_surface_seed": seed_available,
            "S_surface_seed_source": seed_source,
            "S_surface_candidates": candidates_available,
            "S_surface_candidates_source": candidates_source,
            "S_surface_support": support_available,
            "support_surface_source": support_source,
        },
        "condition_identity_anchor_integrity": condition_identity_detail,
        "eligible": eligible,
        "ineligible_reasons": reasons,
    }


def _extract_semantic_slice(
    selected: Dict[str, object], cases: Dict[str, Dict[str, Dict[str, object]]]
) -> Dict[str, object]:
    traversal = cases["traversal"][str(selected["anchor"]["traversal_case_id"])]
    support_case_id = selected["anchor"]["support_case_id"]
    support_source = selected["surface_presence"]["support_surface_source"]
    support = cases["correspondence"].get(str(support_case_id)) if support_case_id else None

    seed_surface = {
        "authority_case_id": traversal["case_id"],
        "input": {
            "sentence": traversal["input"]["sentence"],
            "prior_context": traversal["input"]["prior_context"],
        },
        "written_relations_count": traversal["door_result"]["written_relations_count"],
        "crossing_fields": traversal["door_result"]["crossing_fields"],
    }

    candidate_rows = list(traversal["C_t_observation"]["candidate_keys"])
    candidates_surface = {
        "authority_case_id": traversal["case_id"],
        "candidate_count": traversal["C_t_observation"]["candidate_count"],
        "candidate_rows": candidate_rows,
        "selection_state_counts": _count_by_key(candidate_rows, "selection_state"),
    }

    if support_source == "correspondence_case" and support is not None:
        corr_rows = list(support["candidate_correspondence"])
        support_rows = []
        for row in corr_rows:
            support_rows.append(
                {
                    "candidate": row["candidate"],
                    "correspondence_state": row["correspondence_state"],
                    "correspondence_basis": row["correspondence_basis"],
                    "opposition_status": row["opposition_status"],
                }
            )
        support_surface = {
            "authority_case_id": support["case_id"],
            "input": support["input"],
            "cue_values": support["available_evidence_provenance"]["ce_output"]["category_cue"],
            "cue_provenance": support["available_evidence_provenance"]["ce_output"]["cue_provenance"],
            "support_rows": support_rows,
            "support_state_counts": _count_by_key(support_rows, "correspondence_state"),
        }
    else:
        corr_obs = traversal["correspondence_observation"]
        support_surface = {
            "authority_case_id": traversal["case_id"],
            "input": traversal["input"],
            "cue_values": corr_obs["ce_category_cue"],
            "cue_provenance": corr_obs["ce_cue_provenance"],
            "support_rows": [],
            "support_state_counts": {},
        }

    candidate_by_id = {_candidate_key(r): r for r in candidate_rows}
    support_by_id = {
        _candidate_key_from_corr(r): r for r in support_surface["support_rows"] if "candidate" in r
    }

    shared_ids = sorted(set(candidate_by_id.keys()) & set(support_by_id.keys()))
    shared_identifiers_or_relations = []
    for sid in shared_ids:
        shared_identifiers_or_relations.append(
            {
                "shared_identifier": sid,
                "candidate_selection_state": candidate_by_id[sid]["selection_state"],
                "support_correspondence_state": support_by_id[sid]["correspondence_state"],
                "authorized_basis": "explicit_same_from_relation_to_major_identity_present_in_both_surfaces",
            }
        )

    candidate_only = sorted(set(candidate_by_id.keys()) - set(support_by_id.keys()))
    support_only = sorted(set(support_by_id.keys()) - set(candidate_by_id.keys()))

    unavailable_or_unresolved = []
    if not support_surface["support_rows"]:
        unavailable_or_unresolved.append(
            {
                "comparison": "candidate_identifier_to_support_state_pairing",
                "status": "UNAVAILABLE_NO_DEFENSIBLE_COMMON_BASIS",
                "reason": "support surface in selected anchor has aggregate cue/state fields only, without candidate-level support rows",
            }
        )

    return {
        "selected_condition": {
            "cell_id": selected["cell_id"],
            "condition_class": selected["condition_class"],
            "authority_anchor": selected["anchor"],
            "support_surface_source": selected["surface_presence"]["support_surface_source"],
            "condition_identity_anchor_integrity": selected["condition_identity_anchor_integrity"],
        },
        "literal_surface_observation": {
            "S_surface_seed": seed_surface,
            "S_surface_candidates": candidates_surface,
            "S_surface_support": support_surface,
        },
        "admissible_comparison_record": {
            "shared_identifiers_or_relations": shared_identifiers_or_relations,
            "shared_identifier_presence": {
                "count": len(shared_identifiers_or_relations),
                "present": len(shared_identifiers_or_relations) > 0,
            },
            "surface_specific_information": {
                "seed_only": {
                    "written_relations_count": seed_surface["written_relations_count"],
                    "crossing_fields": seed_surface["crossing_fields"],
                },
                "candidates_only": {
                    "selection_state_counts": candidates_surface["selection_state_counts"],
                    "candidate_only_identifiers": candidate_only,
                },
                "support_only": {
                    "cue_values": support_surface["cue_values"],
                    "cue_provenance": support_surface["cue_provenance"],
                    "support_state_counts": support_surface["support_state_counts"],
                    "support_only_identifiers": support_only,
                },
            },
            "unavailable_or_unresolved_comparison": unavailable_or_unresolved,
            "no_inferred_equivalence_rule": (
                "No equivalence or sameness was inferred from wording, position, apparent role, or intuition. "
                "Only explicit shared authorized identifiers were treated as shared."
            ),
        },
    }


def _semantic_slice_for_replay(result: Dict[str, object]) -> Dict[str, object]:
    return {
        "selected_condition": result["selected_condition"],
        "literal_surface_observation": {
            "S_surface_seed": {
                "authority_case_id": result["literal_surface_observation"]["S_surface_seed"]["authority_case_id"],
                "input": result["literal_surface_observation"]["S_surface_seed"]["input"],
                "written_relations_count": result["literal_surface_observation"]["S_surface_seed"][
                    "written_relations_count"
                ],
                "crossing_fields": result["literal_surface_observation"]["S_surface_seed"]["crossing_fields"],
            },
            "S_surface_candidates": {
                "authority_case_id": result["literal_surface_observation"]["S_surface_candidates"][
                    "authority_case_id"
                ],
                "candidate_count": result["literal_surface_observation"]["S_surface_candidates"]["candidate_count"],
                "candidate_rows": result["literal_surface_observation"]["S_surface_candidates"]["candidate_rows"],
                "selection_state_counts": result["literal_surface_observation"]["S_surface_candidates"][
                    "selection_state_counts"
                ],
            },
            "S_surface_support": {
                "authority_case_id": result["literal_surface_observation"]["S_surface_support"]["authority_case_id"],
                "input": result["literal_surface_observation"]["S_surface_support"]["input"],
                "cue_values": result["literal_surface_observation"]["S_surface_support"]["cue_values"],
                "cue_provenance": result["literal_surface_observation"]["S_surface_support"]["cue_provenance"],
                "support_rows": result["literal_surface_observation"]["S_surface_support"]["support_rows"],
                "support_state_counts": result["literal_surface_observation"]["S_surface_support"][
                    "support_state_counts"
                ],
            },
        },
        "admissible_comparison_record": result["admissible_comparison_record"],
    }


def _build_payload() -> Dict[str, object]:
    base_dir = Path(__file__).resolve().parents[2]
    loaded = _load_authority(base_dir)
    cases = {
        "traversal": loaded["traversal"],
        "correspondence": loaded["correspondence"],
        "lineage": loaded["lineage"],
    }
    matrix = _frozen_matrix()
    eligibility = [_evaluate_eligibility(cell, cases) for cell in matrix]
    eligible_in_order = [row["cell_id"] for row in eligibility if row["eligible"]]

    selected_cell = next((row for row in eligibility if row["eligible"]), None)

    if selected_cell is None:
        return {
            "metadata": {
                "run_utc": datetime.now(timezone.utc).isoformat(),
                "char_type": "idob_relational_space_localization_s2m_across_retained_surfaces_contrast",
                "char_version": "1.0",
                "scope": "authorized_unit_only",
                "status": "HOLD",
            },
            "authority": {
                "proposal_doc": "notes/program/idob_relational_space_localization_s2m_across_retained_surfaces_contrast_proposal.md",
                "design_doc": "notes/program/idob_relational_space_localization_s2m_across_retained_surfaces_contrast_design.md",
                "source_artifacts": loaded["paths"],
            },
            "deterministic_selection": {
                "authoritative_order": list(CASE_ORDER),
                "eligibility_evaluation": eligibility,
                "eligible_cells_in_order": eligible_in_order,
                "selection_rule_application": "No eligible cell found; HOLD per frozen design.",
                "selected_cell": None,
            },
            "outcome": "HOLD_NO_ELIGIBLE_CONDITION",
            "claim_boundary": "No comparison performed; HOLD returned without introducing new authority, surfaces, or architecture.",
        }

    extracted_1 = _extract_semantic_slice(selected_cell, cases)
    extracted_2 = _extract_semantic_slice(selected_cell, cases)
    semantic_1 = _semantic_slice_for_replay(extracted_1)
    semantic_2 = _semantic_slice_for_replay(extracted_2)
    fp_1 = sha256(json.dumps(semantic_1, sort_keys=True).encode("utf-8")).hexdigest()
    fp_2 = sha256(json.dumps(semantic_2, sort_keys=True).encode("utf-8")).hexdigest()
    replay_pass = fp_1 == fp_2

    return {
        "metadata": {
            "run_utc": datetime.now(timezone.utc).isoformat(),
            "char_type": "idob_relational_space_localization_s2m_across_retained_surfaces_contrast",
            "char_version": "1.0",
            "scope": "authorized_unit_only",
            "status": "EXECUTED_PENDING_REVIEW",
        },
        "authority": {
            "proposal_doc": "notes/program/idob_relational_space_localization_s2m_across_retained_surfaces_contrast_proposal.md",
            "design_doc": "notes/program/idob_relational_space_localization_s2m_across_retained_surfaces_contrast_design.md",
            "source_artifacts": loaded["paths"],
        },
        "deterministic_selection": {
            "authoritative_order": list(CASE_ORDER),
            "eligibility_evaluation": eligibility,
            "eligible_cells_in_order": eligible_in_order,
            "selection_rule_application": (
                "Selected earliest eligible cell in authoritative order. "
                "Eligible cells={} -> selected={}".format(eligible_in_order, selected_cell["cell_id"])
            ),
            "selected_cell": selected_cell["cell_id"],
        },
        "selected_condition_record": extracted_1["selected_condition"],
        "literal_surface_observation": extracted_1["literal_surface_observation"],
        "admissible_comparison_record": extracted_1["admissible_comparison_record"],
        "semantic_slice_replay": {
            "semantic_slice_fingerprint_first": fp_1,
            "semantic_slice_fingerprint_second": fp_2,
            "pass": replay_pass,
            "policy_reference": "semantic-slice policy from closed S2M structure-observation-surface design",
        },
        "claim_boundary": (
            "Case-bounded observation only for selected condition; no claim of surface independence, coherence, "
            "common underlying structure, dimensions/geometry, localization source/representation, basis, monotonic narrowing, "
            "HOW-2, Gate C, or architecture requirement."
        ),
    }


def _write_artifact(payload: Dict[str, object]) -> Path:
    run_id = (
        datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        + "__idob_rel_space_localization_s2m_across_retained_surfaces_contrast"
    )
    runs_dir = (
        Path(__file__).resolve().parents[2]
        / "local_characterization"
        / "sessions"
        / "idob_relational_space_localization_s2m_across_retained_surfaces_contrast"
        / "runs"
    )
    runs_dir.mkdir(parents=True, exist_ok=True)
    payload["metadata"]["run_id"] = run_id
    out = runs_dir / "{}.json".format(run_id)
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return out


def main() -> None:
    payload = _build_payload()
    out = _write_artifact(payload)
    print(str(out))
    print("status={}".format(payload["metadata"]["status"]))
    print(
        "selected_cell={}".format(
            payload.get("deterministic_selection", {}).get("selected_cell", "NONE")
        )
    )
    print(
        "replay_pass={}".format(
            payload.get("semantic_slice_replay", {}).get("pass", "N/A")
        )
    )


if __name__ == "__main__":
    main()
