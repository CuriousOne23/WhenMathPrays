"""Requirements-driven verification for Track A.
Includes control-isolation regression.
Tiny fixtures only. No Dimension A/B.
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
    assert ns["objective_status"] in ("satisfied", "blocked")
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
    """Regression: non-selective result is independent of whether selective+oracle ran first.
    Run control alone, then run full characterization (selective then control).
    Status and pair count must match.
    """
    # Control alone on fresh fixture
    fix_alone = H.build_chain_fixture(depth=3, n_distractors=2)
    store_alone = H.PreparedStore()
    store_alone.publish(list(fix_alone["engine"].records.values()))
    alone = H.nonselective_control(
        fix_alone["engine"], store_alone,
        fix_alone["objective_participants"], fix_alone["objective_relation"],
    )
    # Full characterization (selective + oracle withdrawal, then isolated control)
    full = H.run_tiny_characterization(depth=3, n_distractors=2, bound=50)
    ns = full["nonselective_control"]
    assert alone["objective_status"] == ns["objective_status"]
    assert alone["pair_evaluations"] == ns["pair_evaluations"]
    assert alone["records_returned"] == ns["records_returned"]
    print(f"PASS isolation: order-independent status={ns['objective_status']} pairs={ns['pair_evaluations']}")
    return True


def test_r5_no_engine_mod():
    src = Path(__file__).resolve().parent / "run_selectivity_scaling_corrected.py"
    text = src.read_text()
    for f in ["def apply_conditional", "def add_asserted", "class RelationalEngine", "class PreparedStore"]:
        assert f not in text
    print("PASS R5: no engine redefinition")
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
        print(f"{req:<4} {name:<40} {res}")
    print(f"\n{passed}/{len(matrix)} passed")
    return passed == len(matrix)


if __name__ == "__main__":
    ok = main()
    sys.exit(0 if ok else 1)
