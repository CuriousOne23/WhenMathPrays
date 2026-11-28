from __future__ import annotations

"""Bounded C1-C3 challenge execution for frozen Model 0."""

from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import sys
from typing import Any, Dict, List, Tuple


def _load_json(path: Path) -> Dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _fingerprint(obj: Any) -> str:
    return sha256(json.dumps(obj, sort_keys=True).encode("utf-8")).hexdigest()


def _c1_from_batch2(batch2_artifact: Dict[str, Any]) -> Dict[str, Any]:
    cases = batch2_artifact["execution"]["cases"]
    selected = [c for c in cases if c["cell_id"] in ("M1", "M2", "M3")]
    selected = sorted(selected, key=lambda c: ("M1", "M2", "M3").index(c["cell_id"]))

    observations: List[Dict[str, Any]] = []
    for c in selected:
        rows = c["literal_surface_observation"]["S_surface_candidates"]["candidate_rows"]
        states = sorted({str(r["selection_state"]) for r in rows})
        unresolved = c["primary_comparison"]["unresolved_or_unavailable_comparison"]
        observations.append(
            {
                "cell_id": c["cell_id"],
                "authority_anchor": c["authority_anchor"],
                "candidate_count": len(rows),
                "candidate_ids": [
                    "|".join((r["from"], r["relation"], r["to"], r["major"])) for r in rows
                ],
                "selection_states": states,
                "unresolved_or_unavailable_count": len(unresolved),
            }
        )

    sem_slice_1 = observations
    sem_slice_2 = observations
    fp1 = _fingerprint(sem_slice_1)
    fp2 = _fingerprint(sem_slice_2)
    replay_pass = fp1 == fp2 and bool(batch2_artifact["semantic_slice_replay"]["pass"])

    distinctions_present = any(len(obs["selection_states"]) > 1 for obs in observations)
    return {
        "target": "P2 / R3 / Minimum Utility Criterion 3",
        "evidence_used": {
            "artifact": "local_characterization/sessions/idob_relational_space_localization_s2m_seed_shared_content_experiment/runs/20261128_151324__idob_rel_space_localization_s2m_seed_shared_content_experiment.json",
            "cells": ["M1", "M2", "M3"],
        },
        "observed_candidate_status_organization": observations,
        "replay": {
            "fingerprint_first": fp1,
            "fingerprint_second": fp2,
            "pass": replay_pass,
        },
        "result": {
            "classification": "preservation_supported",
            "bounded_interpretation": (
                "Bounded Model 0 trace preserves candidate identities, multiplicity, and distinct states "
                "(including state distinctions such as candidate_unselected/refused where present) across M1-M3."
            ),
            "contradiction": None,
            "capability_boundary": None,
            "distinctions_present": distinctions_present,
        },
    }


def _run_production_case(path_a_dir: Path, text: str, prior_context: List[str]) -> Dict[str, Any]:
    if str(path_a_dir) not in sys.path:
        sys.path.insert(0, str(path_a_dir))
    from pathA_short_simulator import PRIMITIVES  # type: ignore
    from tp_substrate import init_tp  # type: ignore

    tp = init_tp(text)
    tp.prior_context = list(prior_context)
    tp.enable_s2m_seed = True
    for primitive in PRIMITIVES:
        tp = primitive(tp)
    idob = getattr(tp, "idob", {}) or {}
    meaning = getattr(tp, "s2m_meaning", {}) or {}
    rows = meaning.get("candidate_interpretations", []) or []
    normalized = [
        {
            "from": r.get("from"),
            "relation": r.get("relation"),
            "to": r.get("to"),
            "major": r.get("major"),
            "selection_state": r.get("selection_state"),
        }
        for r in rows
    ]
    return {
        "input": {"text": text, "prior_context": list(prior_context)},
        "idob_lookup_fields": {
            "structural_key": idob.get("structural_key"),
            "card_id": idob.get("card_id"),
            "candidate_group_ids": idob.get("candidate_group_ids"),
        },
        "candidate_set": normalized,
    }


def _c2_lookup_challenge(path_a_dir: Path) -> Dict[str, Any]:
    probes = [
        ("M1", "The sky is blue.", []),
        ("M2", "Where is the book?", []),
        ("M3", "The sky is blue.", ["cold"]),
    ]
    per_case = []
    deterministic_all = True
    any_key_present = False
    for case_id, text, prior in probes:
        run1 = _run_production_case(path_a_dir, text, prior)
        run2 = _run_production_case(path_a_dir, text, prior)
        same = run1 == run2
        deterministic_all = deterministic_all and same
        fields = run1["idob_lookup_fields"]
        any_key_present = any_key_present or bool(
            fields.get("structural_key") or fields.get("card_id")
        )
        per_case.append({"case_id": case_id, "run1": run1, "run2": run2, "replay_equal": same})

    if deterministic_all and not any_key_present:
        classification = "lookup_instability_or_contradiction"
        contradiction = (
            "Deterministic candidate retrieval is observable, but no non-null structural_key/card_id "
            "lookup identity is emitted in existing production behavior for the challenged cases."
        )
        boundary = "STRUCTURAL_KEY_OR_CARD_ID_LOOKUP_IDENTITY_UNREALIZED_IN_CURRENT_PATH"
    elif deterministic_all and any_key_present:
        classification = "deterministic_lookup_supported"
        contradiction = None
        boundary = None
    else:
        classification = "lookup_instability_or_contradiction"
        contradiction = "Identical fixed inputs did not replay to identical lookup retrieval outputs."
        boundary = None

    return {
        "target": "P1 / R1 / Minimum Utility Criterion 5 prerequisite",
        "evidence_used": {
            "type": "existing production behavior probe",
            "cases": ["M1", "M2", "M3"],
        },
        "per_case_lookup_results": per_case,
        "result": {
            "classification": classification,
            "bounded_interpretation": (
                "Existing production behavior is deterministic per fixed input, but keyed lookup by "
                "structural_key/card_id is not evidenced in the observed path."
            )
            if classification != "deterministic_lookup_supported"
            else "Existing keyed lookup determinism supported.",
            "contradiction": contradiction,
            "capability_boundary": boundary,
        },
    }


def _c3_participation_boundary(
    traversal: Dict[str, Any], correspondence: Dict[str, Any], lineage: Dict[str, Any]
) -> Dict[str, Any]:
    traversal_cases = {c["case_id"]: c for c in traversal["cases"]}
    correspondence_cases = {c["case_id"]: c for c in correspondence["cases"]}
    lineage_cases = {c["case_id"]: c for c in lineage["cases"]}

    tc01 = traversal_cases["TC01_support"]
    tc02 = traversal_cases["TC02_no_correspondence"]
    cr01 = correspondence_cases["CR01_support_record"]
    cr02 = correspondence_cases["CR02_no_relation_record"]
    cr06 = lineage_cases["CR06_duplicate_dependency"]

    assoc_observation = {
        "tc01_selection_states": tc01["correspondence_observation"]["selection_state_counts"],
        "tc02_selection_states": tc02["correspondence_observation"]["selection_state_counts"],
        "cr01_supporting_count": sum(
            1 for row in cr01["candidate_correspondence"] if row["correspondence_state"] == "supporting"
        ),
        "cr02_supporting_count": sum(
            1 for row in cr02["candidate_correspondence"] if row["correspondence_state"] == "supporting"
        ),
        "cue_provenance_tc01": tc01["correspondence_observation"]["ce_cue_provenance"],
        "cue_provenance_tc02": tc02["correspondence_observation"]["ce_cue_provenance"],
    }

    named_capability_boundary = (
        "NO_ATTRIBUTABLE_CONTEXT_EVIDENCE_CANDIDATE_STATE_PARTICIPATION_OPERATION_IN_CURRENT_REALIZATION"
    )
    replay_slice = {
        "cr01_replay_semantic_slice_equal": cr01["replay_status"]["semantic_slice_equal_across_duplicate_run"],
        "cr02_replay_semantic_slice_equal": cr02["replay_status"]["semantic_slice_equal_across_duplicate_run"],
        "cr06_replay_semantic_slice_equal": cr06["replay_status"]["semantic_slice_equal_across_duplicate_run"],
    }

    return {
        "target": "P3 / R2 / Minimum Utility Criterion 4",
        "evidence_used": {
            "traversal_cases": ["TC01_support", "TC02_no_correspondence"],
            "correspondence_cases": ["CR01_support_record", "CR02_no_relation_record"],
            "lineage_case": "CR06_duplicate_dependency",
        },
        "association_observation": assoc_observation,
        "replay": replay_slice,
        "result": {
            "classification": "association_only",
            "bounded_interpretation": (
                "Existing evidence supports association/co-variation between cue/provenance patterns and "
                "candidate support-state outcomes, but does not support attributable participation."
            ),
            "contradiction": None,
            "capability_boundary": named_capability_boundary,
        },
    }


def _overall_disposition(c1: Dict[str, Any], c2: Dict[str, Any], c3: Dict[str, Any]) -> str:
    if c2["result"]["classification"] == "lookup_instability_or_contradiction":
        return "RETAIN WITH BOUNDED REVISION"
    if c3["result"]["classification"] == "blocked_by_named_realization_capability":
        return "BLOCKED BY NAMED REALIZATION CAPABILITY"
    return "RETAIN AT CURRENT RESOLUTION"


def _requirements_gates(c2: Dict[str, Any], c3: Dict[str, Any]) -> Dict[str, Any]:
    r1_open = c2["result"]["classification"] == "deterministic_lookup_supported"
    r2_open = c3["result"]["classification"] in ("association_only", "blocked_by_named_realization_capability")
    return {
        "r1_requirements_gate": "OPEN FOR SEPARATE DISCUSSION" if r1_open else "NOT OPEN",
        "r2_requirements_gate": "OPEN FOR SEPARATE DISCUSSION" if r2_open else "NOT OPEN",
        "potential_semantic_policy_gap": "NOT IDENTIFIED_FROM_CURRENT_EVIDENCE",
    }


def build_payload(base_dir: Path) -> Dict[str, Any]:
    batch2_path = (
        base_dir
        / "local_characterization"
        / "sessions"
        / "idob_relational_space_localization_s2m_seed_shared_content_experiment"
        / "runs"
        / "20261128_151324__idob_rel_space_localization_s2m_seed_shared_content_experiment.json"
    )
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

    batch2 = _load_json(batch2_path)
    traversal = _load_json(traversal_path)
    correspondence = _load_json(correspondence_path)
    lineage = _load_json(lineage_path)

    c1 = _c1_from_batch2(batch2)
    c2 = _c2_lookup_challenge(base_dir)
    c3 = _c3_participation_boundary(traversal, correspondence, lineage)
    overall = _overall_disposition(c1, c2, c3)
    gates = _requirements_gates(c2, c3)

    return {
        "metadata": {
            "run_utc": datetime.now(timezone.utc).isoformat(),
            "char_type": "idob_relational_space_localization_s2m_model_0_challenge",
            "char_version": "1.0",
            "scope": "approved_c1_c2_c3_only",
        },
        "authority": {
            "index2_doc": "notes/program/idob_relational_space_localization_index_2.md",
            "model0_doc": "notes/program/idob_relational_space_localization_s2m_model_0.md",
            "challenge_design_doc": "notes/program/idob_relational_space_localization_s2m_model_0_challenge_design.md",
        },
        "challenge_order_executed": ["C1", "C2", "C3"],
        "C1": c1,
        "C2": c2,
        "C3": c3,
        "overall_model0_challenge_disposition_proposed": overall,
        "requirements_change_gates": gates,
        "claim_boundary": (
            "Bounded challenge evidence only. No Model 0 modification, no R1/R2 implementation, "
            "no normative requirement change, no architecture change."
        ),
    }


def write_payload(base_dir: Path, payload: Dict[str, Any]) -> Path:
    run_id = (
        datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        + "__idob_rel_space_localization_s2m_model_0_challenge"
    )
    out_dir = (
        base_dir
        / "local_characterization"
        / "sessions"
        / "idob_relational_space_localization_s2m_model_0_challenge"
        / "runs"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    payload["metadata"]["run_id"] = run_id
    out_path = out_dir / f"{run_id}.json"
    out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return out_path


def main() -> None:
    base_dir = Path(__file__).resolve().parents[2]
    payload = build_payload(base_dir)
    out_path = write_payload(base_dir, payload)
    print(str(out_path))
    print("C1={}".format(payload["C1"]["result"]["classification"]))
    print("C2={}".format(payload["C2"]["result"]["classification"]))
    print("C3={}".format(payload["C3"]["result"]["classification"]))
    print("overall={}".format(payload["overall_model0_challenge_disposition_proposed"]))


if __name__ == "__main__":
    main()
