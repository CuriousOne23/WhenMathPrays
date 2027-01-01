"""Requirements-driven verification testbench for Track A.
Maps R1–R5 to positive and negative tests.
Expected values are calculated from the fixture definition, not from the harness under test.
Tiny fixtures only. No Dimension A/B execution.
"""

import sys
from pathlib import Path

CLONE_SRC = Path(__file__).resolve().parents[2] / "src"
if str(CLONE_SRC) not in sys.path:
    sys.path.insert(0, str(CLONE_SRC))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import run_selectivity_scaling_corrected as H


def independent_expected_support_count(depth: int) -> int:
    return depth


def independent_expected_status(depth: int) -> str:
    return "satisfied" if depth >= 2 else "blocked"


def test_r1_positive_multi_hop_from_retrieval():
    result = H.run_tiny_characterization(depth=3, n_distractors=0, bound=20)
    assert len(result["derived_support_ids"]) >= 3
    assert result["oracle"]["objective_status_ok"]
    print("PASS R1+: multi-hop retrieval produced support chain")
    return True


def test_r1_negative_no_engine_wide_search():
    result = H.run_tiny_characterization(depth=3, n_distractors=40, bound=2)
    assert result["eligible_count"] <= result["counts"]["records_returned"] + 10
    print(f"PASS R1-: eligible_count={result['eligible_count']} bounded by retrieval (truncated={result['truncated']})")
    return True


def test_r2_positive_counts_independent():
    result = H.run_tiny_characterization(depth=2, n_distractors=5, bound=100)
    c = result["counts"]
    assert c["records_used"] == len(set(result["derived_support_ids"]))
    assert c["candidates_evaluated"] <= c["records_returned"] or c["records_returned"] == 0
    assert c["index_entries_inspected"] >= 1
    print(f"PASS R2+: used={c['records_used']} returned={c['records_returned']} inspected={c['index_entries_inspected']}")
    return True


def test_r2_negative_used_not_inflated_by_distractors():
    result = H.run_tiny_characterization(depth=2, n_distractors=15, bound=100)
    used = set(result["derived_support_ids"])
    assert len(used) <= independent_expected_support_count(2) + 4
    print(f"PASS R2-: used set size {len(used)} not inflated to distractor count")
    return True


def test_r3_positive_oracle_matches_fixture():
    result = H.run_tiny_characterization(depth=3, n_distractors=0, bound=50)
    o = result["oracle"]
    assert o["oracle_passed"] is True
    assert o["actual_objective_status"] == independent_expected_status(3)
    assert o["missing_record_refused"] is True
    assert o["withdrawal_ok"] is True
    print("PASS R3+: oracle matched independent fixture expectations")
    return True


def test_r3_negative_missing_conclusion_fails():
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
    assert o["actual_objective_status"] == "blocked"
    assert o["oracle_passed"] is False
    print(f"PASS R3-: missing intermediate produced oracle_passed=False (status={o['actual_objective_status']})")
    return True


def test_r3_negative_withdrawal_changes_status():
    result = H.run_tiny_characterization(depth=3, n_distractors=0, bound=20)
    o = result["oracle"]
    assert o["withdrawal_ok"] is True
    assert o["status_after_withdrawal"] == "blocked"
    print("PASS R3-: withdrawal of required support blocked the objective")
    return True


def test_r4_positive_controls_on_same_objective():
    result = H.run_tiny_characterization(depth=3, n_distractors=2, bound=50)
    ns = result["nonselective_control"]
    ao = result["assertion_only_control"]
    assert ns["objective_participants"] == ao["objective_participants"]
    assert ns["control"] == "nonselective"
    assert ao["control"] == "assertion_only"
    assert ao["derived_count"] == 0
    assert ao["rule_application_refused"] is True
    print("PASS R4+: both controls evaluated the same objective; assertion-only refused derivation")
    return True


def test_r4_negative_assertion_only_cannot_satisfy():
    result = H.run_tiny_characterization(depth=3, n_distractors=0, bound=20)
    ao = result["assertion_only_control"]
    assert ao["objective_satisfied"] is False
    print("PASS R4-: assertion-only did not satisfy the objective")
    return True


def test_r5_no_engine_modification():
    src = Path(__file__).resolve().parent / "run_selectivity_scaling_corrected.py"
    text = src.read_text()
    forbidden = ["def apply_conditional", "def add_asserted", "class RelationalEngine", "class PreparedStore"]
    for f in forbidden:
        assert f not in text, f"harness appears to redefine engine method {f}"
    print("PASS R5: harness does not redefine engine or store classes")
    return True


def main():
    matrix = [
        ("R1", "positive multi-hop from retrieval", test_r1_positive_multi_hop_from_retrieval),
        ("R1", "negative no engine-wide search", test_r1_negative_no_engine_wide_search),
        ("R2", "positive independent counts", test_r2_positive_counts_independent),
        ("R2", "negative used not inflated", test_r2_negative_used_not_inflated_by_distractors),
        ("R3", "positive oracle matches fixture", test_r3_positive_oracle_matches_fixture),
        ("R3", "negative missing conclusion fails", test_r3_negative_missing_conclusion_fails),
        ("R3", "negative withdrawal changes status", test_r3_negative_withdrawal_changes_status),
        ("R4", "positive controls same objective", test_r4_positive_controls_on_same_objective),
        ("R4", "negative assertion-only cannot satisfy", test_r4_negative_assertion_only_cannot_satisfy),
        ("R5", "static no engine modification", test_r5_no_engine_modification),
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
    print("\n=== Requirements-to-tests matrix ===")
    print(f"{'Req':<4} {'Test':<42} {'Result'}")
    for req, name, res in results:
        print(f"{req:<4} {name:<42} {res}")
    print(f"\n{passed}/{len(matrix)} tests passed")
    return passed == len(matrix)


if __name__ == "__main__":
    ok = main()
    sys.exit(0 if ok else 1)
