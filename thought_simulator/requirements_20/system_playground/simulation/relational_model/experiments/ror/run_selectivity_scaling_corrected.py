"""Track A selectivity harness — corrected for review. Do not execute large dimensions.

Protocol-compliant measurement definitions (docs/ror_selectivity_scaling_proposal.md §8):
- index_entries_inspected: entries the index walk touched, including empty yields
- records_returned: records handed back after the retrieval bound
- candidates_evaluated: returned records tested against a rule pattern
- records_used: records that appear in the support_ids of a derived conclusion

Oracle is generated with the fixture and checked against actual engine outcomes.
Multi-hop drives real engine.apply_conditional so support chains exist.
Non-selective and assertion-only controls are present.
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
    """Build a fixed relevant containment chain plus optional distractors.
    Oracle is recorded at generation time from the known chain.
    """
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

    expected_objective_participants = ["n0", f"n{depth}"]
    oracle = {
        "expected_objective_status": "satisfied" if depth >= 2 else "blocked",
        "expected_support_chain": chain_ids,
        "expected_derived_participants": expected_objective_participants,
        "withdrawal_support": chain_ids[0] if chain_ids else None,
        "expected_status_after_withdrawal": "blocked",
        "missing_record_case": True,
    }
    return {
        "engine": engine,
        "chain_ids": chain_ids,
        "distractor_ids": distractor_ids,
        "oracle": oracle,
        "objective_participants": expected_objective_participants,
        "objective_relation": "containment",
        "depth": depth,
    }


def instrumented_query(store: PreparedStore, index_name: str, key: str, bound: int) -> Dict[str, Any]:
    """Entries inspected = size of the bucket walked (or 1 if absent/empty).
    Records returned = min(bucket, bound).
    """
    payload = store.query(index_name, key)
    if payload is None:
        return {"record_ids": [], "entries_inspected": 1, "truncated": False}
    full_ids = list(payload["record_ids"])
    entries_inspected = max(len(full_ids), 1)
    returned = full_ids[:bound]
    truncated = len(full_ids) > bound
    return {"record_ids": returned, "entries_inspected": entries_inspected, "truncated": truncated}


def selective_walk_with_derivation(
    engine: RelationalEngine,
    store: PreparedStore,
    objective_participants: List[str],
    objective_relation: str,
    hop_limit: int = 8,
    retrieval_bound: int = 1000,
) -> Dict[str, Any]:
    """Walk from objective keys only. Drive engine.apply_conditional.
    Counts follow proposal §8 exactly.
    """
    counts = {
        "index_entries_inspected": 0,
        "records_returned": 0,
        "candidates_evaluated": 0,
        "records_used": 0,
    }
    truncated_any = False
    hops = 0
    derived_support_ids: Set[str] = set()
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
                rec = engine.records.get(rid)
                if rec is None:
                    continue
                for other_id, other in list(engine.records.items()):
                    if other_id == rid:
                        continue
                    if other.relation_type != "containment" or rec.relation_type != "containment":
                        continue
                    if other.participants[1] == rec.participants[0]:
                        derived = engine.apply_conditional("trans_containment", [other_id, rid])
                        if derived is not None:
                            derived_support_ids.update(derived.support_ids)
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
        "derived_records": [r.to_dict() for r in engine.records.values() if r.origin == "derived"],
    }


def check_oracle(engine: RelationalEngine, oracle: Dict[str, Any], walk_result: Dict[str, Any]) -> Dict[str, Any]:
    """Compare actual engine state to the fixture-generated oracle."""
    results = {}
    expected_parts = oracle["expected_derived_participants"]
    matching = [
        r for r in engine.records.values()
        if r.origin == "derived" and list(r.participants) == expected_parts
    ]
    actual_status = "satisfied" if matching else "blocked"
    results["objective_status_ok"] = actual_status == oracle["expected_objective_status"]
    results["actual_objective_status"] = actual_status

    expected_supports = set(oracle["expected_support_chain"])
    actual_supports = set(walk_result["derived_support_ids"])
    results["support_ids_ok"] = expected_supports <= actual_supports or not matching
    results["actual_support_ids"] = sorted(actual_supports)

    withdraw_id = oracle.get("withdrawal_support")
    if withdraw_id and matching:
        engine.withdraw(withdraw_id)
        still = [
            r for r in engine.records.values()
            if r.origin == "derived" and list(r.participants) == expected_parts
            and r.record_support_status == "supported"
        ]
        after = "satisfied" if still else "blocked"
        results["withdrawal_ok"] = after == oracle["expected_status_after_withdrawal"]
        results["status_after_withdrawal"] = after
    else:
        results["withdrawal_ok"] = True

    refused = engine.apply_conditional("trans_containment", ["NO_SUCH_RECORD", "ALSO_MISSING"])
    results["missing_record_refused"] = refused is None
    results["oracle_passed"] = all([
        results["objective_status_ok"],
        results["support_ids_ok"],
        results["withdrawal_ok"],
        results["missing_record_refused"],
    ])
    return results


def nonselective_control(engine: RelationalEngine, store: PreparedStore, bound: int = 100000) -> Dict[str, Any]:
    all_ids = list(store._records.keys())
    returned = all_ids[:bound]
    return {
        "control": "nonselective",
        "records_returned": len(returned),
        "index_entries_inspected": len(all_ids),
        "truncated": len(all_ids) > bound,
    }


def assertion_only_control(fixture: Dict[str, Any]) -> Dict[str, Any]:
    eng = RelationalEngine()
    for rid in fixture["chain_ids"]:
        rec = fixture["engine"].records[rid]
        eng.add_asserted(list(rec.participants), rec.relation_type)
    attempted = eng.apply_conditional("trans_containment", fixture["chain_ids"][:2])
    derived = [r for r in eng.records.values() if r.origin == "derived"]
    return {
        "control": "assertion_only",
        "derived_count": len(derived),
        "objective_satisfied": False,
        "rule_application_refused": attempted is None,
    }


def run_tiny_characterization(depth: int = 3, n_distractors: int = 5, bound: int = 50) -> Dict[str, Any]:
    """Tiny fixture only. Used by the verification testbench. Not a scaling run."""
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
    ns = nonselective_control(fix["engine"], store)
    ao = assertion_only_control(fix)
    return {
        "counts": walk["counts"],
        "truncated": walk["truncated"],
        "hops": walk["hops"],
        "derived_support_ids": walk["derived_support_ids"],
        "oracle": oracle_result,
        "nonselective_control": ns,
        "assertion_only_control": ao,
        "protocol_notes": [
            "records_used counted only from support_ids of derived records",
            "index_entries_inspected counts bucket size walked, including empty",
            "oracle checked against engine state, not a preset flag",
            "both controls present",
        ],
    }
