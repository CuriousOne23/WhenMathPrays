"""Track A selectivity harness — protocol components added.

Authoritative: docs/ror_selectivity_scaling_proposal.md and authorization.
Preserves R1–R5 and isolation.
Adds: shared-key fixtures, per-hop counts, per-record provenance,
stopping conditions, evidence recording, secondary timings.
Tiny-fixture verification only. No Dimension A/B execution.
"""

import sys
import time
import tracemalloc
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

_SRC = Path(__file__).resolve().parents[2] / "src" if "experiments" in str(Path(__file__)) else Path("src")
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from relational_model.engine import RelationalEngine
from relational_model.prepared import PreparedStore


def build_chain_fixture(depth: int = 3, n_distractors: int = 0, share_keys: bool = False) -> Dict[str, Any]:
    """Fixture + oracle. share_keys=True places distractors under chain participant keys."""
    engine = RelationalEngine()
    chain_ids: List[str] = []
    for i in range(depth):
        rec = engine.add_asserted([f"n{i}", f"n{i+1}"], "containment")
        chain_ids.append(rec.record_id)
    distractor_ids: List[str] = []
    for j in range(n_distractors):
        if share_keys:
            # Share a chain participant key so the index bucket is non-unique
            p = f"n{j % max(depth, 1)}"
            d = engine.add_asserted([p, f"dx{j}"], "containment")
        else:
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
        "share_keys": share_keys,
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
    """Returns totals and per-hop counts."""
    counts = {
        "index_entries_inspected": 0,
        "records_returned": 0,
        "candidates_evaluated": 0,
        "records_used": 0,
        "pair_evaluations": 0,
    }
    per_hop: List[Dict[str, int]] = []
    truncated_any = False
    hops = 0
    derived_support_ids: Set[str] = set()
    eligible: Set[str] = set()
    current_keys: Set[Tuple[str, str]] = set()
    current_keys.add(("by_relation", objective_relation))
    for p in objective_participants:
        current_keys.add(("by_participant", p))
    seen_keys: Set[Tuple[str, str]] = set()
    t_retrieve = 0.0
    t_engine_derivation = 0.0
    t_online_reasoning = 0.0

    while hops < hop_limit and current_keys:
        hops += 1
        hop_counts = {"index_entries_inspected": 0, "records_returned": 0,
                      "candidates_evaluated": 0, "pair_evaluations": 0,
                      "records_used": 0}
        hop_supports: Set[str] = set()
        next_keys: Set[Tuple[str, str]] = set()
        for index_name, key in list(current_keys):
            if (index_name, key) in seen_keys:
                continue
            seen_keys.add((index_name, key))
            t0 = time.perf_counter()
            q = instrumented_query(store, index_name, key, retrieval_bound)
            t_retrieve += time.perf_counter() - t0
            hop_counts["index_entries_inspected"] += q["entries_inspected"]
            hop_counts["records_returned"] += len(q["record_ids"])
            counts["index_entries_inspected"] += q["entries_inspected"]
            counts["records_returned"] += len(q["record_ids"])
            if q["truncated"]:
                truncated_any = True
            for rid in q["record_ids"]:
                hop_counts["candidates_evaluated"] += 1
                counts["candidates_evaluated"] += 1
                eligible.add(rid)
                rec = engine.records.get(rid)
                if rec is None or rec.relation_type != "containment":
                    continue
                for other_id in list(eligible):
                    if other_id == rid:
                        continue
                    t_pair = time.perf_counter()
                    hop_counts["pair_evaluations"] += 1
                    counts["pair_evaluations"] += 1
                    other = engine.records.get(other_id)
                    if other is None or other.relation_type != "containment":
                        t_online_reasoning += time.perf_counter() - t_pair
                        continue
                    if other.participants[1] == rec.participants[0]:
                        t1 = time.perf_counter()
                        derived = engine.apply_conditional("trans_containment", [other_id, rid])
                        t_engine_derivation += time.perf_counter() - t1
                        if derived is not None:
                            derived_support_ids.update(derived.support_ids)
                            hop_supports.update(derived.support_ids)
                            eligible.add(derived.record_id)
                            for p in derived.participants:
                                next_keys.add(("by_participant", p))
                            next_keys.add(("by_relation", derived.relation_type))
                    t_online_reasoning += time.perf_counter() - t_pair
        hop_counts["records_used"] = len(hop_supports)
        per_hop.append(hop_counts)
        current_keys = next_keys

    counts["records_used"] = len(derived_support_ids)
    return {
        "counts": counts,
        "per_hop": per_hop,
        "truncated": truncated_any,
        "hops": hops,
        "derived_support_ids": sorted(derived_support_ids),
        "eligible_count": len(eligible),
        "derived_records": [r.to_dict() for r in engine.records.values() if r.origin == "derived"],
        "timings": {
            "retrieval_s": t_retrieve,
            "engine_derivation_s": t_engine_derivation,
            "online_reasoning_s": t_online_reasoning,
        },
    }


def full_store_reasoning(
    engine: RelationalEngine,
    store: PreparedStore,
    objective_participants: List[str],
    bound: int = 100000,
) -> Dict[str, Any]:
    all_ids = list(store._records.keys())
    returned = all_ids[:bound]
    truncated = len(all_ids) > bound
    eligible: Set[str] = set(returned)
    pair_evaluations = 0
    derived_count = 0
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


def per_record_provenance(
    engine: RelationalEngine,
    expected_asserted: Set[str],
    objective_record_ids: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """Verify derived records in the objective's support closure.
    Side derivations from distractors are not treated as objective failures.
    """
    results = []
    all_ok = True
    targets = set(objective_record_ids or [])
    if not targets:
        # Fall back to all derived only when no objective is identified
        targets = {r.record_id for r in engine.records.values() if r.origin == "derived"}
    # Include the support closure of the targets
    to_check = set(targets)
    for tid in list(targets):
        if tid in engine.records:
            to_check |= support_closure(engine, list(engine.records[tid].support_ids))
    for rid in to_check:
        r = engine.records.get(rid)
        if r is None or r.origin != "derived":
            continue
        closure = support_closure(engine, list(r.support_ids))
        asserted = {sid for sid in closure if engine.records[sid].origin == "asserted"}
        unexpected = asserted - expected_asserted
        ok = not unexpected
        if not ok:
            all_ok = False
        results.append({
            "record_id": r.record_id,
            "participants": list(r.participants),
            "asserted_closure": sorted(asserted),
            "unexpected": sorted(unexpected),
            "ok": ok,
        })
    return {"all_ok": all_ok, "records": results}


def check_oracle(engine: RelationalEngine, oracle: Dict[str, Any], walk_result: Dict[str, Any]) -> Dict[str, Any]:
    expected_parts = oracle["expected_derived_participants"]
    matching = [
        r for r in engine.records.values()
        if r.origin == "derived" and list(r.participants) == expected_parts
        and r.record_support_status == "supported"
    ]
    actual_status = "satisfied" if matching else "blocked"
    status_ok = actual_status == oracle["expected_objective_status"]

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

    # Per-record provenance of the objective and its support chain only
    obj_ids = [r.record_id for r in matching]
    pr = per_record_provenance(engine, expected_supports, objective_record_ids=obj_ids)
    per_record_ok = pr["all_ok"]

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

    passed = status_ok and support_ok and withdrawal_ok and missing_ok and per_record_ok
    return {
        "objective_status_ok": status_ok,
        "actual_objective_status": actual_status,
        "support_ids_ok": support_ok,
        "actual_support_ids": sorted(asserted_in_closure),
        "per_record_ok": per_record_ok,
        "per_record_detail": pr["records"],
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
        "isolated_initial_state": True,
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


def store_snapshot(store: PreparedStore) -> Dict[str, Any]:
    """Capture record ids, content signatures, and index state for immutability checks."""
    content = {}
    for rid, rec in store._records.items():
        content[rid] = (tuple(rec.participants), rec.relation_type, tuple(rec.support_ids))
    indexes = {}
    for name, payload in getattr(store, "_indexes", {}).items():
        # PreparedStore stores {"index": {key: [ids]}, ...}
        inner = payload.get("index", payload) if isinstance(payload, dict) else payload
        snap = {}
        if isinstance(inner, dict):
            for k, v in inner.items():
                if isinstance(v, list):
                    snap[k] = tuple(v)
                else:
                    snap[k] = (str(v),)
        indexes[name] = snap
    return {"ids": set(content.keys()), "content": content, "indexes": indexes}


def store_is_mutated(before: Dict[str, Any], after: Dict[str, Any]) -> bool:
    """Detect additions, removals, content changes, and index changes."""
    if before["ids"] != after["ids"]:
        return True
    if before["content"] != after["content"]:
        return True
    if before["indexes"] != after["indexes"]:
        return True
    return False


def evaluate_stopping_conditions(
    store_size: int,
    relevant_size: int,
    bound: int,
    truncated: bool,
    oracle_passed: bool,
    store_mutated: bool,
) -> Dict[str, Any]:
    """Enforce proposal stopping conditions. Returns stop flag and reason."""
    reasons = []
    if store_size == 0:
        reasons.append("store_unpublishable")
    if truncated and bound < relevant_size:
        reasons.append("systematic_truncation_below_relevant")
    if not oracle_passed:
        reasons.append("oracle_engine_disagreement")
    if store_mutated:
        reasons.append("store_mutation")
    return {"stop": bool(reasons), "reasons": reasons}


def record_evidence(config: Dict[str, Any], result: Dict[str, Any]) -> Dict[str, Any]:
    """Structured evidence record. Does not write to disk in verification mode.
    Support counting: per-hop records_used is hop-local unique supports introduced
    in that hop; aggregate records_used is the global unique set across all hops.
    Per-hop values are not necessarily additive.
    """
    return {
        "config": config,
        "counts": result.get("counts"),
        "per_hop": result.get("per_hop"),
        "support_counting": {
            "per_hop": "hop-local unique supports introduced in that hop",
            "aggregate": "global unique supports across all hops",
            "additive": False,
        },
        "truncated": result.get("truncated"),
        "hops": result.get("hops"),
        "oracle_passed": result.get("oracle", {}).get("oracle_passed"),
        "timings": result.get("timings"),
        "peak_memory_kb": result.get("peak_memory_kb"),
        "stopping": result.get("stopping"),
    }


def run_tiny_characterization(
    depth: int = 3,
    n_distractors: int = 5,
    bound: int = 50,
    share_keys: bool = False,
) -> Dict[str, Any]:
    tracemalloc.start()
    t_offline = time.perf_counter()
    fix = build_chain_fixture(depth=depth, n_distractors=n_distractors, share_keys=share_keys)
    store = PreparedStore()
    store.publish(list(fix["engine"].records.values()))
    store.build_index("by_relation", lambda r: r.relation_type)
    store.build_index("by_participant", lambda r: r.participants[0] if r.participants else "")
    offline_s = time.perf_counter() - t_offline

    before = store_snapshot(store)
    walk = selective_walk_with_derivation(
        fix["engine"], store,
        fix["objective_participants"], fix["objective_relation"],
        retrieval_bound=bound,
    )
    after = store_snapshot(store)
    store_mutated = store_is_mutated(before, after)
    oracle_result = check_oracle(fix["engine"], fix["oracle"], walk)

    stopping = evaluate_stopping_conditions(
        store_size=len(store._records),
        relevant_size=len(fix["chain_ids"]),
        bound=bound,
        truncated=walk["truncated"],
        oracle_passed=oracle_result["oracle_passed"],
        store_mutated=store_mutated,
    )
    # Enforce: decide stop BEFORE any control execution
    if stopping["stop"]:
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        result = {
            "counts": walk["counts"],
            "per_hop": walk["per_hop"],
            "truncated": walk["truncated"],
            "hops": walk["hops"],
            "derived_support_ids": walk["derived_support_ids"],
            "eligible_count": walk["eligible_count"],
            "oracle": oracle_result,
            "nonselective_control": None,
            "assertion_only_control": None,
            "controls_invoked": False,
            "timings": {
                "offline_s": offline_s,
                "retrieval_s": walk["timings"]["retrieval_s"],
                "engine_derivation_s": walk["timings"]["engine_derivation_s"],
                "online_reasoning_s": walk["timings"]["online_reasoning_s"],
            },
            "peak_memory_kb": peak / 1024.0,
            "stopping": stopping,
            "share_keys": share_keys,
            "stopped_early": True,
        }
        result["evidence"] = record_evidence(
            {"depth": depth, "n_distractors": n_distractors, "bound": bound, "share_keys": share_keys},
            result,
        )
        return result

    # Controls run only if stop was not triggered
    fix_ns = build_chain_fixture(depth=depth, n_distractors=n_distractors, share_keys=share_keys)
    store_ns = PreparedStore()
    store_ns.publish(list(fix_ns["engine"].records.values()))
    ns = nonselective_control(
        fix_ns["engine"], store_ns,
        fix_ns["objective_participants"], fix_ns["objective_relation"],
    )
    ao = assertion_only_control(fix)
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    result = {
        "counts": walk["counts"],
        "per_hop": walk["per_hop"],
        "truncated": walk["truncated"],
        "hops": walk["hops"],
        "derived_support_ids": walk["derived_support_ids"],
        "eligible_count": walk["eligible_count"],
        "oracle": oracle_result,
        "nonselective_control": ns,
        "assertion_only_control": ao,
        "controls_invoked": True,
        "timings": {
            "offline_s": offline_s,
            "retrieval_s": walk["timings"]["retrieval_s"],
            "engine_derivation_s": walk["timings"]["engine_derivation_s"],
            "online_reasoning_s": walk["timings"]["online_reasoning_s"],
        },
        "peak_memory_kb": peak / 1024.0,
        "stopping": stopping,
        "share_keys": share_keys,
    }
    result["evidence"] = record_evidence(
        {"depth": depth, "n_distractors": n_distractors, "bound": bound, "share_keys": share_keys},
        result,
    )
    return result




def build_dimension_a_configs(
    distractor_steps=None,
    depth=3,
    bound=50,
    share_keys=True,
):
    """Approved Dimension A: fixed relevant core, stepped distractors.
    Defaults are tiny verification sizes, not the authorized 10^2-10^5 steps.
    """
    steps = distractor_steps if distractor_steps is not None else [0, 2, 4]
    return [
        {"dimension": "A", "depth": depth, "n_distractors": n, "bound": bound, "share_keys": share_keys}
        for n in steps
    ]


def build_dimension_b_configs(
    relevant_steps=None,
    total_store=10,
    bound=None,
    share_keys=True,
):
    """Approved Dimension B: fixed total store, increasing relevant complexity.
    Bound defaults to at least the relevant size.
    Defaults are tiny verification sizes.
    """
    steps = relevant_steps if relevant_steps is not None else [2, 3]
    configs = []
    for depth in steps:
        distractors = max(0, total_store - depth)
        cfg_bound = bound if bound is not None else max(depth, 1)
        configs.append({
            "dimension": "B",
            "depth": depth,
            "n_distractors": distractors,
            "bound": cfg_bound,
            "share_keys": share_keys,
            "total_store": total_store,
        })
    return configs


def validate_dimension_configs(configs):
    """Validate approved protocol constraints without executing."""
    errors = []
    if not configs:
        return {"valid": False, "errors": ["empty"]}
    dim = configs[0].get("dimension")
    if dim == "A":
        depths = {c["depth"] for c in configs}
        if len(depths) != 1:
            errors.append("dimension_a_depth_not_fixed")
    elif dim == "B":
        totals = {c.get("total_store", c["depth"] + c["n_distractors"]) for c in configs}
        if len(totals) != 1:
            errors.append("dimension_b_total_not_fixed")
        for c in configs:
            if c["bound"] < c["depth"]:
                errors.append("dimension_b_bound_below_relevant:%s" % c["depth"])
    else:
        errors.append("unknown_dimension")
    return {"valid": not errors, "errors": errors, "dimension": dim}


def run_stepped_protocol(configurations, max_steps=5):
    """Bounded stepped protocol runner.
    Status is one of: completed, stopped, capped.
    Tiny fixtures only. Does not execute Dimension A/B scaling.
    """
    requested = len(configurations)
    capped = requested > max_steps
    to_run = configurations[:max_steps]
    evidence = []
    stopped_at = None
    for i, cfg in enumerate(to_run):
        result = run_tiny_characterization(
            depth=cfg.get("depth", 3),
            n_distractors=cfg.get("n_distractors", 0),
            bound=cfg.get("bound", 50),
            share_keys=cfg.get("share_keys", False),
        )
        evidence.append(result["evidence"])
        if result["stopping"]["stop"]:
            stopped_at = i
            break
    if stopped_at is not None:
        status = "stopped"
    elif capped:
        status = "capped"
    else:
        status = "completed"
    return {
        "steps_executed": len(evidence),
        "steps_requested": requested,
        "stopped_at": stopped_at,
        "evidence": evidence,
        "status": status,
        "completed": status == "completed",
    }
