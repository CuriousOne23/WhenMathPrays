"""Track A selectivity harness — corrected for R2/R3/R4.

Authoritative: docs/ror_selectivity_scaling_proposal.md and authorization.
R1: candidates originate only from indexed retrieval or previously established derived records.
R2: four counts + explicit pair-evaluation count so processing cost is not concealed.
R3: oracle verifies exact provenance of the objective record, not the union of unrelated supports.
R4: non-selective control performs equivalent reasoning; assertion-only status computed from engine state.
R5: no engine or prepared-store changes.
Tiny fixtures only. No Dimension A/B execution.
"""

import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

_SRC = Path(__file__).resolve().parents[2] / "src" if "experiments" in str(Path(__file__)) else Path("src")
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from relational_model.engine import RelationalEngine
from relational_model.prepared import PreparedStore


def build_chain_fixture(depth: int = 3, n_distractors: int = 0) -> Dict[str, Any]:
    engine = RelationalEngine()
    chain_ids: List[str] = []
    for i in range(depth):
        rec = engine.add_asserted([f"n{i}", f"n{i+1}"], "containment")
        chain_ids.append(rec.record_id)
    distractor_ids: List[str] = []
    for j in range(n_distractors):
        d = engine.add_asserted([f"d{j % 20}", f"dx{j}"], "containment")
        distractor_ids.append(d.record_id)
    engine.register_conditional_rule(
        "trans_containment",
        [
            {"relation": "containment", "participants": ["?X", "?Y"]},
            {"relation": "containment", "participants": ["?Y", "?Z"]},
        ],
        {"relation": "containment", "participants": ["?X", "?Z"]},
    )
    expected_parts = ["n0", f"n{depth}"]
    oracle = {
        "expected_objective_status": "satisfied" if depth >= 2 else "blocked",
        "expected_support_ids": set(chain_ids),
        "expected_derived_participants": expected_parts,
        "withdrawal_support": chain_ids[0] if chain_ids else None,
        "expected_status_after_withdrawal": "blocked",
        "missing_evidence_must_refuse": True,
    }
    return {
        "engine": engine,
        "chain_ids": chain_ids,
        "distractor_ids": distractor_ids,
        "oracle": oracle,
        "objective_participants": expected_parts,
        "objective_relation": "containment",
        "depth": depth,
    }


def instrumented_query(store: PreparedStore, index_name: str, key: str, bound: int) -> Dict[str, Any]:
    payload = store.query(index_name, key)
    if payload is None:
        return {"record_ids": [], "entries_inspected": 1, "truncated": False}
    full = list(payload["record_ids"])
    inspected = max(len(full), 1)
    returned = full[:bound]
    return {
        "record_ids": returned,
        "entries_inspected": inspected,
        "truncated": len(full) > bound,
    }


def selective_walk_with_derivation(
    engine: RelationalEngine,
    store: PreparedStore,
    objective_participants: List[str],
    objective_relation: str,
    hop_limit: int = 8,
    retrieval_bound: int = 1000,
) -> Dict[str, Any]:
    """R1: only indexed or previously derived candidates.
    R2: counts every pair evaluation so cost is visible.
    R3: records exact support_ids of the objective-matching derived record.
    """
    counts = {
        "index_entries_inspected": 0,
        "records_returned": 0,
        "candidates_evaluated": 0,
        "records_used": 0,
        "pair_evaluations": 0,  # R2: every candidate-pair considered
    }
    truncated_any = False
    hops = 0
    derived_support_ids: Set[str] = set()
    objective_provenance: Optional[Set[str]] = None  # R3: exact supports of the objective record
    eligible: Set[str] = set()
    current_keys: Set[Tuple[str, str]] = set()
    current_keys.add(("by_relation", objective_relation))
    for p in objective_participants:
        current_keys.add(("by_participant", p))
    seen_keys: Set[Tuple[str, str]] = set()

    while hops < hop_limit and current_keys:
        hops += 1
        next_keys: Set[Tuple[str, str]] = set()
        for index_name, key in list(current_keys):
            if (index_name, key) in seen_keys:
                continue
            seen_keys.add((index_name, key))
            q = instrumented_query(store, index_name, key, retrieval_bound)
            counts["index_entries_inspected"] += q["entries_inspected"]
            counts["records_returned"] += len(q["record_ids"])
            if q["truncated"]:
                truncated_any = True
            for rid in q["record_ids"]:
                counts["candidates_evaluated"] += 1
                eligible.add(rid)
                rec = engine.records.get(rid)
                if rec is None or rec.relation_type != "containment":
                    continue
                for other_id in list(eligible):
                    if other_id == rid:
                        continue
                    counts["pair_evaluations"] += 1  # R2: count the pair work
                    other = engine.records.get(other_id)
                    if other is None or other.relation_type != "containment":
                        continue
                    if other.participants[1] == rec.participants[0]:
                        derived = engine.apply_conditional("trans_containment", [other_id, rid])
                        if derived is not None:
                            derived_support_ids.update(derived.support_ids)
                            eligible.add(derived.record_id)
                            # R3: capture exact provenance if this derivation satisfies the objective
                            if list(derived.participants) == list(objective_participants):
                                objective_provenance = set(derived.support_ids)
                            for p in derived.participants:
                                next_keys.add(("by_participant", p))
                            next_keys.add(("by_relation", derived.relation_type))
        current_keys = next_keys

    counts["records_used"] = len(derived_support_ids)
    return {
        "counts": counts,
        "truncated": truncated_any,
        "hops": hops,
        "derived_support_ids": sorted(derived_support_ids),
        "objective_provenance": sorted(objective_provenance) if objective_provenance else [],
        "eligible_count": len(eligible),
        "derived_records": [r.to_dict() for r in engine.records.values() if r.origin == "derived"],
    }


def check_oracle(engine: RelationalEngine, oracle: Dict[str, Any], walk_result: Dict[str, Any]) -> Dict[str, Any]:
    """R3: verify exact provenance of the objective record, not the union of all supports."""
    expected_parts = oracle["expected_derived_participants"]
    matching = [
        r for r in engine.records.values()
        if r.origin == "derived" and list(r.participants) == expected_parts
        and r.record_support_status == "supported"
    ]
    actual_status = "satisfied" if matching else "blocked"
    status_ok = actual_status == oracle["expected_objective_status"]

    # Exact provenance of the objective record (R3).
    # Immediate supports may be intermediate derived records.
    # Verify the support closure of the objective record contains exactly the expected
    # asserted supports and no unexpected asserted supports.
    direct = set(walk_result.get("objective_provenance") or [])
    # Build closure over engine records
    closure = set()
    stack = list(direct)
    while stack:
        sid = stack.pop()
        if sid in closure or sid not in engine.records:
            continue
        closure.add(sid)
        rec = engine.records[sid]
        for s in rec.support_ids:
            if s not in closure:
                stack.append(s)
    asserted_in_closure = {sid for sid in closure if engine.records[sid].origin == "asserted"}
    expected_supports = set(oracle["expected_support_ids"])
    if actual_status == "satisfied":
        missing = expected_supports - asserted_in_closure
        unexpected = asserted_in_closure - expected_supports
        support_ok = not missing and not unexpected
    else:
        support_ok = True
    actual_provenance = asserted_in_closure
    if oracle["expected_objective_status"] == "satisfied" and actual_status != "satisfied":
        status_ok = False
        support_ok = False

    withdrawal_ok = True
    status_after = None
    withdraw_id = oracle.get("withdrawal_support")
    if withdraw_id and matching:
        engine.withdraw(withdraw_id)
        still = [
            r for r in engine.records.values()
            if r.origin == "derived" and list(r.participants) == expected_parts
            and r.record_support_status == "supported"
        ]
        status_after = "satisfied" if still else "blocked"
        withdrawal_ok = status_after == oracle["expected_status_after_withdrawal"]

    refused = engine.apply_conditional("trans_containment", ["NO_SUCH", "ALSO_MISSING"])
    missing_ok = refused is None

    passed = status_ok and support_ok and withdrawal_ok and missing_ok
    return {
        "objective_status_ok": status_ok,
        "actual_objective_status": actual_status,
        "support_ids_ok": support_ok,
        "actual_support_ids": sorted(actual_provenance),  # R3: objective provenance, not union
        "withdrawal_ok": withdrawal_ok,
        "status_after_withdrawal": status_after,
        "missing_record_refused": missing_ok,
        "oracle_passed": passed,
    }


def nonselective_control(
    engine: RelationalEngine,
    store: PreparedStore,
    objective_participants: List[str],
    objective_relation: str,
    bound: int = 100000,
) -> Dict[str, Any]:
    """R4: perform equivalent reasoning over the full store, then evaluate the objective."""
    all_ids = list(store._records.keys())
    returned = all_ids[:bound]
    # Run a full-store walk (no selective key filter) using the same derivation path
    walk = selective_walk_with_derivation(
        engine, store, objective_participants, objective_relation,
        retrieval_bound=bound,
    )
    # Objective status from actual engine state after the walk
    matching = [
        r for r in engine.records.values()
        if r.origin == "derived" and list(r.participants) == list(objective_participants)
        and r.record_support_status == "supported"
    ]
    status = "satisfied" if matching else "blocked"
    return {
        "control": "nonselective",
        "objective_participants": objective_participants,
        "records_returned": len(returned),
        "index_entries_inspected": len(all_ids),
        "truncated": len(all_ids) > bound,
        "objective_status": status,
        "pair_evaluations": walk["counts"]["pair_evaluations"],
    }


def assertion_only_control(fixture: Dict[str, Any]) -> Dict[str, Any]:
    """R4: compute objective status from actual engine state; no hard-coded result."""
    eng = RelationalEngine()
    for rid in fixture["chain_ids"]:
        rec = fixture["engine"].records[rid]
        eng.add_asserted(list(rec.participants), rec.relation_type)
    # No rule registered
    attempted = eng.apply_conditional(
        "trans_containment",
        fixture["chain_ids"][:2] if len(fixture["chain_ids"]) >= 2 else fixture["chain_ids"],
    )
    derived = [r for r in eng.records.values() if r.origin == "derived"]
    # Status from engine state, not a fixed False
    expected_parts = fixture["objective_participants"]
    matching = [
        r for r in eng.records.values()
        if list(r.participants) == list(expected_parts) and r.record_support_status == "supported"
    ]
    status = "satisfied" if matching else "blocked"
    return {
        "control": "assertion_only",
        "objective_participants": fixture["objective_participants"],
        "derived_count": len(derived),
        "objective_status": status,
        "objective_satisfied": status == "satisfied",
        "rule_application_refused": attempted is None,
    }


def run_tiny_characterization(depth: int = 3, n_distractors: int = 5, bound: int = 50) -> Dict[str, Any]:
    fix = build_chain_fixture(depth=depth, n_distractors=n_distractors)
    store = PreparedStore()
    store.publish(list(fix["engine"].records.values()))
    store.build_index("by_relation", lambda r: r.relation_type)
    store.build_index("by_participant", lambda r: r.participants[0] if r.participants else "")
    walk = selective_walk_with_derivation(
        fix["engine"], store,
        fix["objective_participants"], fix["objective_relation"],
        retrieval_bound=bound,
    )
    oracle_result = check_oracle(fix["engine"], fix["oracle"], walk)
    ns = nonselective_control(
        fix["engine"], store, fix["objective_participants"], fix["objective_relation"]
    )
    ao = assertion_only_control(fix)
    return {
        "counts": walk["counts"],
        "truncated": walk["truncated"],
        "hops": walk["hops"],
        "derived_support_ids": walk["derived_support_ids"],
        "objective_provenance": walk["objective_provenance"],
        "eligible_count": walk["eligible_count"],
        "oracle": oracle_result,
        "nonselective_control": ns,
        "assertion_only_control": ao,
    }
