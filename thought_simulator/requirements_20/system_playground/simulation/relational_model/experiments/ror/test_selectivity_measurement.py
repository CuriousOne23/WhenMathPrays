"""Requirements-driven verification for Track A protocol components.
Tiny fixtures only. No Dimension A/B execution.
"""

import sys
from pathlib import Path

CLONE_SRC = Path("/tmp/WhenMathPrays/thought_simulator/requirements_20/system_playground/simulation/relational_model/src")
if str(CLONE_SRC) not in sys.path:
    sys.path.insert(0, str(CLONE_SRC))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import run_selectivity_scaling_corrected as H


def independent_expected_status(depth: int) -> str:
    return "satisfied" if depth >= 2 else "blocked"


# ---------- Existing R1–R5 regression ----------

def test_r1_positive_multi_hop():
    result = H.run_tiny_characterization(depth=3, n_distractors=0, bound=20)
    assert len(result["derived_support_ids"]) >= 3
    assert result["oracle"]["objective_status_ok"]
    print("PASS R1+: multi-hop")
    return True


def test_r1_negative_bounded_eligible():
    result = H.run_tiny_characterization(depth=3, n_distractors=40, bound=2)
    assert result["eligible_count"] <= result["counts"]["records_returned"] + 10
    print("PASS R1-: eligible bounded")
    return True


def test_r2_positive_pair_count():
    result = H.run_tiny_characterization(depth=2, n_distractors=5, bound=100)
    c = result["counts"]
    assert c["pair_evaluations"] >= 1
    assert c["records_used"] == len(set(result["derived_support_ids"]))
    print(f"PASS R2+: pairs={c['pair_evaluations']}")
    return True


def test_r2_negative_pairs_visible():
    result = H.run_tiny_characterization(depth=2, n_distractors=8, bound=100)
    c = result["counts"]
    assert c["pair_evaluations"] >= c["candidates_evaluated"] or c["candidates_evaluated"] == 0
    print("PASS R2-: pairs not concealed")
    return True


def test_r3_positive_independent_closure():
    result = H.run_tiny_characterization(depth=3, n_distractors=0, bound=50)
    o = result["oracle"]
    assert o["oracle_passed"] is True
    assert o["actual_objective_status"] == independent_expected_status(3)
    assert len(o["actual_support_ids"]) >= 3
    print(f"PASS R3+: independent closure={o['actual_support_ids']}")
    return True


def test_r3_negative_unexpected_asserted_fails():
    fix = H.build_chain_fixture(depth=2, n_distractors=0)
    store = H.PreparedStore()
    store.publish(list(fix["engine"].records.values()))
    store.build_index("by_relation", lambda r: r.relation_type)
    store.build_index("by_participant", lambda r: r.participants[0] if r.participants else "")
    H.selective_walk_with_derivation(
        fix["engine"], store, fix["objective_participants"], fix["objective_relation"], retrieval_bound=20
    )
    extra = fix["engine"].add_asserted(["unexpected", "support"], "containment")
    for r in fix["engine"].records.values():
        if r.origin == "derived" and list(r.participants) == fix["objective_participants"]:
            r.support_ids.append(extra.record_id)
            break
    o = H.check_oracle(fix["engine"], fix["oracle"], {})
    assert o["support_ids_ok"] is False
    print("PASS R3-: unexpected asserted support failed oracle")
    return True


def test_r3_negative_missing_fails():
    fix = H.build_chain_fixture(depth=3, n_distractors=0)
    missing = fix["chain_ids"][1]
    del fix["engine"].records[missing]
    store = H.PreparedStore()
    store.publish(list(fix["engine"].records.values()))
    store.build_index("by_relation", lambda r: r.relation_type)
    store.build_index("by_participant", lambda r: r.participants[0] if r.participants else "")
    walk = H.selective_walk_with_derivation(
        fix["engine"], store, fix["objective_participants"], fix["objective_relation"], retrieval_bound=20
    )
    o = H.check_oracle(fix["engine"], fix["oracle"], walk)
    assert o["oracle_passed"] is False
    print("PASS R3-: missing intermediate failed")
    return True


def test_r3_negative_withdrawal():
    result = H.run_tiny_characterization(depth=3, n_distractors=0, bound=20)
    o = result["oracle"]
    assert o["withdrawal_ok"] is True
    assert o["status_after_withdrawal"] == "blocked"
    print("PASS R3-: withdrawal blocked")
    return True


def test_r4_positive_full_store_reasoning():
    result = H.run_tiny_characterization(depth=3, n_distractors=2, bound=50)
    ns = result["nonselective_control"]
    assert ns.get("full_store_reasoning") is True
    assert ns.get("isolated_initial_state") is True
    assert ns["pair_evaluations"] >= 1
    print(f"PASS R4+: full-store isolated pairs={ns['pair_evaluations']}")
    return True


def test_r4_negative_full_store_not_selective():
    fix = H.build_chain_fixture(depth=2, n_distractors=6)
    store = H.PreparedStore()
    store.publish(list(fix["engine"].records.values()))
    store.build_index("by_relation", lambda r: r.relation_type)
    store.build_index("by_participant", lambda r: r.participants[0] if r.participants else "")
    sel = H.selective_walk_with_derivation(
        fix["engine"], store, fix["objective_participants"], fix["objective_relation"], retrieval_bound=100
    )
    fix2 = H.build_chain_fixture(depth=2, n_distractors=6)
    store2 = H.PreparedStore()
    store2.publish(list(fix2["engine"].records.values()))
    full = H.full_store_reasoning(fix2["engine"], store2, fix2["objective_participants"], bound=100)
    assert full["records_returned"] == len(store2._records)
    assert full["pair_evaluations"] >= sel["counts"]["pair_evaluations"]
    print(f"PASS R4-: full-store returned {full['records_returned']} (all)")
    return True


def test_r4_positive_assertion_only_from_state():
    result = H.run_tiny_characterization(depth=3, n_distractors=0, bound=20)
    ao = result["assertion_only_control"]
    assert ao["objective_status"] == "blocked"
    assert ao["objective_satisfied"] is False
    print("PASS R4+: assertion-only from engine state")
    return True


def test_r4_boundary_same_objective():
    result = H.run_tiny_characterization(depth=2, n_distractors=1, bound=30)
    ns = result["nonselective_control"]
    ao = result["assertion_only_control"]
    assert ns["objective_participants"] == ao["objective_participants"]
    print("PASS R4 boundary: same objective")
    return True


def test_isolation_order_independent():
    fix_alone = H.build_chain_fixture(depth=3, n_distractors=2)
    store_alone = H.PreparedStore()
    store_alone.publish(list(fix_alone["engine"].records.values()))
    alone = H.nonselective_control(
        fix_alone["engine"], store_alone,
        fix_alone["objective_participants"], fix_alone["objective_relation"],
    )
    full = H.run_tiny_characterization(depth=3, n_distractors=2, bound=50)
    ns = full["nonselective_control"]
    assert alone["objective_status"] == ns["objective_status"]
    assert alone["pair_evaluations"] == ns["pair_evaluations"]
    assert alone["records_returned"] == ns["records_returned"]
    print(f"PASS isolation: order-independent status={ns['objective_status']}")
    return True


def test_r5_no_engine_mod():
    src = Path(__file__).resolve().parent / "run_selectivity_scaling_corrected.py"
    text = src.read_text()
    for f in ["def apply_conditional", "def add_asserted", "class RelationalEngine", "class PreparedStore"]:
        assert f not in text
    print("PASS R5: no engine redefinition")
    return True


# ---------- New protocol components ----------

def test_shared_key_fixture():
    """Positive: share_keys places distractors under chain participant keys."""
    fix = H.build_chain_fixture(depth=3, n_distractors=6, share_keys=True)
    chain_participants = {f"n{i}" for i in range(4)}
    shared = 0
    for rid in fix["distractor_ids"]:
        rec = fix["engine"].records[rid]
        if rec.participants[0] in chain_participants:
            shared += 1
    assert shared == 6
    print(f"PASS shared-key: {shared}/6 distractors share chain keys")
    return True


def test_shared_key_still_derives():
    """Positive: shared-key fixture still permits multi-hop derivation."""
    result = H.run_tiny_characterization(depth=3, n_distractors=4, bound=50, share_keys=True)
    assert result["oracle"]["oracle_passed"] is True
    print("PASS shared-key: derivation and oracle still pass")
    return True


def test_per_hop_counts_present():
    """Positive: per_hop list length equals hops; totals match sum."""
    result = H.run_tiny_characterization(depth=3, n_distractors=2, bound=50)
    ph = result["per_hop"]
    assert len(ph) == result["hops"]
    sum_returned = sum(h["records_returned"] for h in ph)
    assert sum_returned == result["counts"]["records_returned"]
    print(f"PASS per-hop: {len(ph)} hops, returned sum matches")
    return True


def test_per_record_provenance_ok():
    """Positive: legitimate intermediates pass per-record check."""
    result = H.run_tiny_characterization(depth=3, n_distractors=0, bound=50)
    assert result["oracle"]["per_record_ok"] is True
    assert len(result["oracle"]["per_record_detail"]) >= 1
    print("PASS per-record: all derived closures legitimate")
    return True


def test_per_record_unexpected_fails():
    """Negative: unexpected asserted support on an intermediate fails per-record check."""
    fix = H.build_chain_fixture(depth=2, n_distractors=0)
    store = H.PreparedStore()
    store.publish(list(fix["engine"].records.values()))
    store.build_index("by_relation", lambda r: r.relation_type)
    store.build_index("by_participant", lambda r: r.participants[0] if r.participants else "")
    H.selective_walk_with_derivation(
        fix["engine"], store, fix["objective_participants"], fix["objective_relation"], retrieval_bound=20
    )
    extra = fix["engine"].add_asserted(["bad", "support"], "containment")
    for r in fix["engine"].records.values():
        if r.origin == "derived":
            r.support_ids.append(extra.record_id)
            break
    o = H.check_oracle(fix["engine"], fix["oracle"], {})
    assert o["per_record_ok"] is False
    print("PASS per-record negative: unexpected support failed")
    return True


def test_stopping_truncation_below_relevant():
    """Positive: truncation with bound < relevant size triggers stop."""
    s = H.evaluate_stopping_conditions(
        store_size=10, relevant_size=5, bound=2, truncated=True,
        oracle_passed=True, store_mutated=False,
    )
    assert s["stop"] is True
    assert "systematic_truncation_below_relevant" in s["reasons"]
    print("PASS stopping: truncation below relevant triggers stop")
    return True


def test_stopping_no_false_stop():
    """Negative: clean run does not stop."""
    s = H.evaluate_stopping_conditions(
        store_size=10, relevant_size=3, bound=100, truncated=False,
        oracle_passed=True, store_mutated=False,
    )
    assert s["stop"] is False
    print("PASS stopping: clean run does not stop")
    return True


def test_evidence_record_structure():
    """Positive: evidence record contains required fields."""
    result = H.run_tiny_characterization(depth=2, n_distractors=1, bound=20)
    ev = result["evidence"]
    for key in ["config", "counts", "per_hop", "oracle_passed", "timings", "stopping"]:
        assert key in ev, f"missing {key}"
    assert "retrieval_s" in ev["timings"]
    assert "offline_s" in result["timings"]
    assert result["peak_memory_kb"] >= 0
    print("PASS evidence: structure and timings present")
    return True


def test_per_hop_records_used():
    """Positive: every hop record contains records_used; aggregate matches sum of hop supports."""
    result = H.run_tiny_characterization(depth=3, n_distractors=0, bound=50)
    ph = result["per_hop"]
    assert ph, "no hops"
    for h in ph:
        assert "records_used" in h
    # Aggregate records_used is the union size; hop sums may overlap, so aggregate <= sum
    hop_sum = sum(h["records_used"] for h in ph)
    assert result["counts"]["records_used"] <= hop_sum or hop_sum == 0
    print(f"PASS per-hop records_used: hops={len(ph)} aggregate={result['counts']['records_used']}")
    return True


def test_stopping_enforced_skips_controls():
    """Positive: stop decision precedes control invocation.
    Instruments the control functions and asserts they are not called when stop fires.
    """
    calls = {"ns": 0, "ao": 0}
    orig_ns = H.nonselective_control
    orig_ao = H.assertion_only_control
    def wrap_ns(*a, **k):
        calls["ns"] += 1
        return orig_ns(*a, **k)
    def wrap_ao(*a, **k):
        calls["ao"] += 1
        return orig_ao(*a, **k)
    H.nonselective_control = wrap_ns
    H.assertion_only_control = wrap_ao
    try:
        result = H.run_tiny_characterization(depth=4, n_distractors=20, bound=1, share_keys=True)
        if result["stopping"]["stop"]:
            assert result.get("stopped_early") is True
            assert result.get("controls_invoked") is False
            assert calls["ns"] == 0, "nonselective was invoked despite stop"
            assert calls["ao"] == 0, "assertion_only was invoked despite stop"
            print("PASS stopping enforced: controls never invoked")
        else:
            # Force a stop path by calling with a known-stopping config via direct decision
            assert False, "expected stop on this configuration"
    finally:
        H.nonselective_control = orig_ns
        H.assertion_only_control = orig_ao
    return True


def test_store_immutability_actual_check():
    """Positive: detects id changes, content changes, and index changes.
    Clean characterization reports no mutation.
    """
    fix = H.build_chain_fixture(depth=2, n_distractors=1)
    store = H.PreparedStore()
    store.publish(list(fix["engine"].records.values()))
    store.build_index("by_relation", lambda r: r.relation_type)
    before = H.store_snapshot(store)
    # Content change
    rid = next(iter(store._records))
    store._records[rid].participants = ["changed", "content"]
    after_content = H.store_snapshot(store)
    assert H.store_is_mutated(before, after_content) is True
    # Restore and change index (index maps key -> list of ids)
    store._records[rid].participants = list(before["content"][rid][0])
    store._indexes["by_relation"]["index"]["containment"].append("FAKE")
    after_index = H.store_snapshot(store)
    assert H.store_is_mutated(before, after_index) is True
    # Clean run
    result = H.run_tiny_characterization(depth=2, n_distractors=1, bound=50)
    assert "store_mutation" not in result["stopping"]["reasons"]
    print("PASS store immutability: content and index changes detected")
    return True


def test_support_counting_documented():
    """Positive: evidence identifies hop-local vs global unique supports and non-additivity."""
    result = H.run_tiny_characterization(depth=3, n_distractors=0, bound=50)
    sc = result["evidence"]["support_counting"]
    assert sc["per_hop"].startswith("hop-local")
    assert sc["aggregate"].startswith("global")
    assert sc["additive"] is False
    print("PASS support counting: distinction documented")
    return True


def test_timing_distinction():
    """Positive: engine_derivation_s and online_reasoning_s are distinct fields;
    online reasoning time is at least engine derivation time.
    """
    result = H.run_tiny_characterization(depth=3, n_distractors=2, bound=50)
    t = result["timings"]
    assert "engine_derivation_s" in t
    assert "online_reasoning_s" in t
    assert t["online_reasoning_s"] >= t["engine_derivation_s"]
    print(f"PASS timing: engine={t['engine_derivation_s']:.6f} online={t['online_reasoning_s']:.6f}")
    return True


def test_stepped_runner_completes_clean():
    """Positive: clean tiny configs complete without stop."""
    cfgs = [
        {"depth": 2, "n_distractors": 1, "bound": 50, "share_keys": False},
        {"depth": 2, "n_distractors": 2, "bound": 50, "share_keys": False},
    ]
    out = H.run_stepped_protocol(cfgs)
    assert out["completed"] is True
    assert out["steps_executed"] == 2
    assert out["stopped_at"] is None
    assert len(out["evidence"]) == 2
    print("PASS stepped: clean configs complete")
    return True


def test_stepped_runner_stops_before_next():
    """Positive: a stopping config prevents subsequent configurations from running."""
    calls = {"n": 0}
    orig = H.run_tiny_characterization
    def wrap(*a, **k):
        calls["n"] += 1
        return orig(*a, **k)
    H.run_tiny_characterization = wrap
    try:
        cfgs = [
            {"depth": 4, "n_distractors": 20, "bound": 1, "share_keys": True},  # expected stop
            {"depth": 2, "n_distractors": 1, "bound": 50, "share_keys": False},  # must not run
        ]
        out = H.run_stepped_protocol(cfgs)
        assert out["stopped_at"] == 0
        assert out["steps_executed"] == 1
        assert calls["n"] == 1, "subsequent config was invoked"
        print("PASS stepped: stop prevents next configuration")
    finally:
        H.run_tiny_characterization = orig
    return True


def test_stepped_runner_respects_max_steps():
    """Boundary: max_steps caps execution even if more configs are supplied."""
    cfgs = [{"depth": 2, "n_distractors": 0, "bound": 20} for _ in range(8)]
    out = H.run_stepped_protocol(cfgs, max_steps=3)
    assert out["steps_executed"] <= 3
    print(f"PASS stepped: max_steps respected ({out['steps_executed']})")
    return True


def test_completion_status_completed():
    cfgs = [{"depth": 2, "n_distractors": 1, "bound": 50}]
    out = H.run_stepped_protocol(cfgs)
    assert out["status"] == "completed"
    assert out["completed"] is True
    print("PASS status: completed")
    return True


def test_completion_status_stopped():
    cfgs = [
        {"depth": 4, "n_distractors": 20, "bound": 1, "share_keys": True},
        {"depth": 2, "n_distractors": 1, "bound": 50},
    ]
    out = H.run_stepped_protocol(cfgs)
    assert out["status"] == "stopped"
    assert out["completed"] is False
    assert out["stopped_at"] == 0
    print("PASS status: stopped")
    return True


def test_completion_status_capped():
    cfgs = [{"depth": 2, "n_distractors": 0, "bound": 20} for _ in range(6)]
    out = H.run_stepped_protocol(cfgs, max_steps=2)
    assert out["status"] == "capped"
    assert out["completed"] is False
    assert out["steps_executed"] == 2
    assert out["steps_requested"] == 6
    print("PASS status: capped")
    return True


def test_dimension_a_configs_valid():
    cfgs = H.build_dimension_a_configs(distractor_steps=[0, 2, 4], depth=3, bound=50)
    v = H.validate_dimension_configs(cfgs)
    assert v["valid"] is True
    assert v["dimension"] == "A"
    assert all(c["depth"] == 3 for c in cfgs)
    assert [c["n_distractors"] for c in cfgs] == [0, 2, 4]
    print("PASS dim A: fixed core, stepped distractors")
    return True


def test_dimension_a_invalid_depth():
    cfgs = H.build_dimension_a_configs(distractor_steps=[1, 2], depth=3)
    cfgs[1]["depth"] = 4
    v = H.validate_dimension_configs(cfgs)
    assert v["valid"] is False
    assert "dimension_a_depth_not_fixed" in v["errors"]
    print("PASS dim A negative: unfixed depth rejected")
    return True


def test_dimension_b_configs_valid():
    cfgs = H.build_dimension_b_configs(relevant_steps=[2, 3], total_store=10)
    v = H.validate_dimension_configs(cfgs)
    assert v["valid"] is True
    assert v["dimension"] == "B"
    assert all(c["total_store"] == 10 for c in cfgs)
    assert all(c["bound"] >= c["depth"] for c in cfgs)
    print("PASS dim B: fixed total, bound >= relevant")
    return True


def test_dimension_b_bound_below_relevant():
    cfgs = H.build_dimension_b_configs(relevant_steps=[3], total_store=10, bound=1)
    v = H.validate_dimension_configs(cfgs)
    assert v["valid"] is False
    assert any("bound_below_relevant" in e for e in v["errors"])
    print("PASS dim B negative: bound below relevant rejected")
    return True


def main():
    matrix = [
        ("R1", "positive multi-hop", test_r1_positive_multi_hop),
        ("R1", "negative bounded eligible", test_r1_negative_bounded_eligible),
        ("R2", "positive pair count", test_r2_positive_pair_count),
        ("R2", "negative pairs visible", test_r2_negative_pairs_visible),
        ("R3", "positive independent closure", test_r3_positive_independent_closure),
        ("R3", "negative unexpected asserted fails", test_r3_negative_unexpected_asserted_fails),
        ("R3", "negative missing fails", test_r3_negative_missing_fails),
        ("R3", "negative withdrawal", test_r3_negative_withdrawal),
        ("R4", "positive full-store reasoning", test_r4_positive_full_store_reasoning),
        ("R4", "negative full-store not selective", test_r4_negative_full_store_not_selective),
        ("R4", "positive assertion-only from state", test_r4_positive_assertion_only_from_state),
        ("R4", "boundary same objective", test_r4_boundary_same_objective),
        ("ISO", "order-independent control", test_isolation_order_independent),
        ("R5", "static no engine mod", test_r5_no_engine_mod),
        ("SK", "shared-key fixture", test_shared_key_fixture),
        ("SK", "shared-key still derives", test_shared_key_still_derives),
        ("PH", "per-hop counts present", test_per_hop_counts_present),
        ("PR", "per-record provenance ok", test_per_record_provenance_ok),
        ("PR", "per-record unexpected fails", test_per_record_unexpected_fails),
        ("ST", "stopping truncation below relevant", test_stopping_truncation_below_relevant),
        ("ST", "stopping no false stop", test_stopping_no_false_stop),
        ("EV", "evidence record structure", test_evidence_record_structure),
        ("PH", "per-hop records_used", test_per_hop_records_used),
        ("ST", "stopping enforced skips controls", test_stopping_enforced_skips_controls),
        ("ST", "store immutability actual check", test_store_immutability_actual_check),
        ("TM", "timing distinction", test_timing_distinction),
        ("SC", "support counting documented", test_support_counting_documented),
        ("SP", "stepped clean completes", test_stepped_runner_completes_clean),
        ("SP", "stepped stop before next", test_stepped_runner_stops_before_next),
        ("SP", "stepped max_steps boundary", test_stepped_runner_respects_max_steps),
        ("ST", "status completed", test_completion_status_completed),
        ("ST", "status stopped", test_completion_status_stopped),
        ("ST", "status capped", test_completion_status_capped),
        ("DA", "dimension A configs valid", test_dimension_a_configs_valid),
        ("DA", "dimension A invalid depth", test_dimension_a_invalid_depth),
        ("DB", "dimension B configs valid", test_dimension_b_configs_valid),
        ("DB", "dimension B bound below relevant", test_dimension_b_bound_below_relevant),
    ]
    results = []
    passed = 0
    for req, name, fn in matrix:
        try:
            fn()
            results.append((req, name, "PASS"))
            passed += 1
        except Exception as e:
            results.append((req, name, f"FAIL: {e}"))
            print(f"FAIL {req} {name}: {e}")
    print("\n=== Matrix ===")
    for req, name, res in results:
        print(f"{req:<4} {name:<42} {res}")
    print(f"\n{passed}/{len(matrix)} passed")
    return passed == len(matrix)


if __name__ == "__main__":
    ok = main()
    sys.exit(0 if ok else 1)
