"""Track A selectivity harness — non-selective control and independent provenance.

Authoritative: docs/ror_selectivity_scaling_proposal.md and authorization.
R1: candidates originate only from indexed retrieval or previously established derived records.
R2: four counts + explicit pair-evaluation count.
R3: oracle independently inspects the objective record's support closure on the engine.
R4: non-selective control forces full-store retrieval and performs equivalent reasoning.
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
    counts = {
        "index_entries_inspected": 0,
        "records_returned": 0,
        "candidates_evaluated": 0,
        "records_used": 0,
        "pair_evaluations": 0,
    }
    truncated_any = False
    hops = 0
    derived_support_ids: Set[str] = set()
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
                    counts["pair_evaluations"] += 1
                    other = engine.records.get(other_id)
                    if other is None or other.relation_type != "containment":
                        continue
                    if other.participants[1] == rec.participants[0]:
                        derived = engine.apply_conditional("trans_containment", [other_id, rid])
                        if derived is not None:
                            derived_support_ids.update(derived.support_ids)
                            eligible.add(derived.record_id)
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
        "eligible_count": len(eligible),
        "derived_records": [r.to_dict() for r in engine.records.values() if r.origin == "derived"],
    }


def full_store_reasoning(
    engine: RelationalEngine,
    store: PreparedStore,
    objective_participants: List[str],
    bound: int = 100000,
) -> Dict[str, Any]:
    """R4: force retrieval of every store record, then perform equivalent derivation.
    Does not use selective keys. Eligible set is the full returned store.
    """
    all_ids = list(store._records.keys())
    returned = all_ids[:bound]
    truncated = len(all_ids) > bound
    eligible: Set[str] = set(returned)
    pair_evaluations = 0
    derived_count = 0
    # Equivalent reasoning: pair every returned containment against every other eligible
    for rid in returned:
        rec = engine.records.get(rid)
        if rec is None or rec.relation_type != "containment":
            continue
        for other_id in list(eligible):
            if other_id == rid:
                continue
            pair_evaluations += 1
            other = engine.records.get(other_id)
            if other is None or other.relation_type != "containment":
                continue
            if other.participants[1] == rec.participants[0]:
                derived = engine.apply_conditional("trans_containment", [other_id, rid])
                if derived is not None:
                    derived_count += 1
                    eligible.add(derived.record_id)
    matching = [
        r for r in engine.records.values()
        if r.origin == "derived" and list(r.participants) == list(objective_participants)
        and r.record_support_status == "supported"
    ]
    status = "satisfied" if matching else "blocked"
    return {
        "records_returned": len(returned),
        "index_entries_inspected": len(all_ids),
        "truncated": truncated,
        "pair_evaluations": pair_evaluations,
        "derived_count": derived_count,
        "objective_status": status,
    }


def support_closure(engine: RelationalEngine, start_ids: List[str]) -> Set[str]:
    """Independent walk of support_ids on the engine. Does not trust walk reports."""
    closure: Set[str] = set()
    stack = list(start_ids)
    while stack:
        sid = stack.pop()
        if sid in closure or sid not in engine.records:
            continue
        closure.add(sid)
        for s in engine.records[sid].support_ids:
            if s not in closure:
                stack.append(s)
    return closure


def check_oracle(engine: RelationalEngine, oracle: Dict[str, Any], walk_result: Dict[str, Any]) -> Dict[str, Any]:
    """R3: independently inspect the objective record's support closure on the engine."""
    expected_parts = oracle["expected_derived_participants"]
    matching = [
        r for r in engine.records.values()
        if r.origin == "derived" and list(r.participants) == expected_parts
        and r.record_support_status == "supported"
    ]
    actual_status = "satisfied" if matching else "blocked"
    status_ok = actual_status == oracle["expected_objective_status"]

    # Independent inspection: start from the objective record's own support_ids
    if matching:
        direct = list(matching[0].support_ids)
        closure = support_closure(engine, direct)
        asserted_in_closure = {sid for sid in closure if engine.records[sid].origin == "asserted"}
    else:
        asserted_in_closure = set()
    expected_supports = set(oracle["expected_support_ids"])
    if actual_status == "satisfied":
        missing = expected_supports - asserted_in_closure
        unexpected = asserted_in_closure - expected_supports
        support_ok = not missing and not unexpected
    else:
        support_ok = True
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
        "actual_support_ids": sorted(asserted_in_closure),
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
    """R4: full-store retrieval and equivalent reasoning, then objective evaluation."""
    result = full_store_reasoning(engine, store, objective_participants, bound=bound)
    return {
        "control": "nonselective",
        "objective_participants": objective_participants,
        "records_returned": result["records_returned"],
        "index_entries_inspected": result["index_entries_inspected"],
        "truncated": result["truncated"],
        "pair_evaluations": result["pair_evaluations"],
        "derived_count": result["derived_count"],
        "objective_status": result["objective_status"],
        "full_store_reasoning": True,
    }


def assertion_only_control(fixture: Dict[str, Any]) -> Dict[str, Any]:
    eng = RelationalEngine()
    for rid in fixture["chain_ids"]:
        rec = fixture["engine"].records[rid]
        eng.add_asserted(list(rec.participants), rec.relation_type)
    attempted = eng.apply_conditional(
        "trans_containment",
        fixture["chain_ids"][:2] if len(fixture["chain_ids"]) >= 2 else fixture["chain_ids"],
    )
    derived = [r for r in eng.records.values() if r.origin == "derived"]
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
        "eligible_count": walk["eligible_count"],
        "oracle": oracle_result,
        "nonselective_control": ns,
        "assertion_only_control": ao,
    }
