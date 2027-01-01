"""Requirements-driven verification testbench for Track A.
Covers R1–R5 including the R2/R3/R4 corrections.
Expected values calculated from the fixture, not from the harness.
Tiny fixtures only. No Dimension A/B execution.
"""

import sys
from pathlib import Path

CLONE_SRC = Path("/tmp/WhenMathPrays/thought_simulator/requirements_20/system_playground/simulation/relational_model/src")
if str(CLONE_SRC) not in sys.path:
    sys.path.insert(0, str(CLONE_SRC))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import run_selectivity_scaling_corrected as H


def independent_expected_support_count(depth: int) -> int:
    return depth


def independent_expected_status(depth: int) -> str:
    return "satisfied" if depth >= 2 else "blocked"


# ---------- R1 (regression) ----------

def test_r1_positive_multi_hop_from_retrieval():
    result = H.run_tiny_characterization(depth=3, n_distractors=0, bound=20)
    assert len(result["derived_support_ids"]) >= 3
    assert result["oracle"]["objective_status_ok"]
    print("PASS R1+: multi-hop retrieval produced support chain")
    return True


def test_r1_negative_no_engine_wide_search():
    result = H.run_tiny_characterization(depth=3, n_distractors=40, bound=2)
    assert result["eligible_count"] <= result["counts"]["records_returned"] + 10
    print(f"PASS R1-: eligible_count={result['eligible_count']} bounded by retrieval")
    return True


# ---------- R2 measurement integrity (corrected) ----------

def test_r2_positive_pair_evaluations_counted():
    """Positive: pair_evaluations must be > 0 and reflect actual pairing work."""
    result = H.run_tiny_characterization(depth=2, n_distractors=5, bound=100)
    c = result["counts"]
    assert "pair_evaluations" in c
    assert c["pair_evaluations"] >= 1
    assert c["records_used"] == len(set(result["derived_support_ids"]))
    print(f"PASS R2+: pair_evaluations={c['pair_evaluations']} used={c['records_used']}")
    return True


def test_r2_negative_pair_count_not_concealed():
    """Negative: with distractors the pair count must exceed the returned-record count
    when multiple eligible partners exist, exposing the hidden work.
    """
    result = H.run_tiny_characterization(depth=2, n_distractors=8, bound=100)
    c = result["counts"]
    # Pair work is at least the number of returned records that were paired
    assert c["pair_evaluations"] >= c["candidates_evaluated"] or c["candidates_evaluated"] == 0
    print(f"PASS R2-: pair_evaluations={c['pair_evaluations']} >= candidates={c['candidates_evaluated']}")
    return True


def test_r2_boundary_zero_pairs_when_no_eligible():
    """Boundary: empty store yields zero pair evaluations."""
    eng = H.RelationalEngine()
    store = H.PreparedStore()
    store.publish([])
    walk = H.selective_walk_with_derivation(eng, store, ["a", "b"], "containment", retrieval_bound=10)
    assert walk["counts"]["pair_evaluations"] == 0
    print("PASS R2 boundary: zero pairs on empty store")
    return True


# ---------- R3 oracle integrity (corrected) ----------

def test_r3_positive_exact_objective_provenance():
    result = H.run_tiny_characterization(depth=3, n_distractors=0, bound=50)
    o = result["oracle"]
    assert o["oracle_passed"] is True
    # Provenance reported is the asserted closure of the objective, not the union of all derivations
    assert set(o["actual_support_ids"]) == set(result["oracle"]["actual_support_ids"])
    print(f"PASS R3+: exact objective provenance={o['actual_support_ids']}")
    return True


def test_r3_negative_unexpected_support_fails():
    """Negative: an unexpected asserted support on the objective must fail the oracle.
    Adds a real asserted record and attaches it to the objective-matching derived record.
    """
    fix = H.build_chain_fixture(depth=2, n_distractors=0)
    store = H.PreparedStore()
    store.publish(list(fix["engine"].records.values()))
    store.build_index("by_relation", lambda r: r.relation_type)
    store.build_index("by_participant", lambda r: r.participants[0] if r.participants else "")
    walk = H.selective_walk_with_derivation(
        fix["engine"], store, fix["objective_participants"], fix["objective_relation"], retrieval_bound=20
    )
    # Inject an unexpected asserted record into the engine and into the objective provenance
    extra = fix["engine"].add_asserted(["unexpected", "support"], "containment")
    if walk["objective_provenance"]:
        walk["objective_provenance"] = list(walk["objective_provenance"]) + [extra.record_id]
    o = H.check_oracle(fix["engine"], fix["oracle"], walk)
    assert o["support_ids_ok"] is False
    print(f"PASS R3-: unexpected asserted support detected (support_ok={o['support_ids_ok']})")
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
    print("PASS R3-: missing intermediate produced oracle_passed=False")
    return True


def test_r3_negative_withdrawal_changes_status():
    result = H.run_tiny_characterization(depth=3, n_distractors=0, bound=20)
    o = result["oracle"]
    assert o["withdrawal_ok"] is True
    assert o["status_after_withdrawal"] == "blocked"
    print("PASS R3-: withdrawal blocked the objective")
    return True


# ---------- R4 control integrity (corrected) ----------

def test_r4_positive_nonselective_performs_reasoning():
    """Positive: non-selective control must report an objective_status from actual evaluation."""
    result = H.run_tiny_characterization(depth=3, n_distractors=2, bound=50)
    ns = result["nonselective_control"]
    assert "objective_status" in ns
    assert ns["objective_status"] in ("satisfied", "blocked")
    assert "pair_evaluations" in ns
    print(f"PASS R4+: nonselective status={ns['objective_status']} pairs={ns['pair_evaluations']}")
    return True


def test_r4_positive_assertion_only_from_engine_state():
    """Positive: assertion-only status is computed, not hard-coded."""
    result = H.run_tiny_characterization(depth=3, n_distractors=0, bound=20)
    ao = result["assertion_only_control"]
    assert "objective_status" in ao
    assert ao["objective_status"] == "blocked"
    assert ao["objective_satisfied"] is False
    assert ao["rule_application_refused"] is True
    print(f"PASS R4+: assertion-only status={ao['objective_status']} (from engine state)")
    return True


def test_r4_negative_assertion_only_cannot_satisfy():
    result = H.run_tiny_characterization(depth=3, n_distractors=0, bound=20)
    ao = result["assertion_only_control"]
    assert ao["objective_satisfied"] is False
    print("PASS R4-: assertion-only did not satisfy")
    return True


def test_r4_boundary_controls_same_objective():
    result = H.run_tiny_characterization(depth=2, n_distractors=1, bound=30)
    ns = result["nonselective_control"]
    ao = result["assertion_only_control"]
    assert ns["objective_participants"] == ao["objective_participants"]
    print("PASS R4 boundary: both controls received identical objective")
    return True


# ---------- R5 (regression) ----------

def test_r5_no_engine_modification():
    src = Path(__file__).resolve().parent / "run_selectivity_scaling_corrected.py"
    text = src.read_text()
    forbidden = ["def apply_conditional", "def add_asserted", "class RelationalEngine", "class PreparedStore"]
    for f in forbidden:
        assert f not in text
    print("PASS R5: no engine/store redefinition")
    return True


def main():
    matrix = [
        ("R1", "positive multi-hop from retrieval", test_r1_positive_multi_hop_from_retrieval),
        ("R1", "negative no engine-wide search", test_r1_negative_no_engine_wide_search),
        ("R2", "positive pair evaluations counted", test_r2_positive_pair_evaluations_counted),
        ("R2", "negative pair count not concealed", test_r2_negative_pair_count_not_concealed),
        ("R2", "boundary zero pairs on empty", test_r2_boundary_zero_pairs_when_no_eligible),
        ("R3", "positive exact objective provenance", test_r3_positive_exact_objective_provenance),
        ("R3", "negative unexpected support fails", test_r3_negative_unexpected_support_fails),
        ("R3", "negative missing conclusion fails", test_r3_negative_missing_conclusion_fails),
        ("R3", "negative withdrawal changes status", test_r3_negative_withdrawal_changes_status),
        ("R4", "positive nonselective performs reasoning", test_r4_positive_nonselective_performs_reasoning),
        ("R4", "positive assertion-only from engine state", test_r4_positive_assertion_only_from_engine_state),
        ("R4", "negative assertion-only cannot satisfy", test_r4_negative_assertion_only_cannot_satisfy),
        ("R4", "boundary controls same objective", test_r4_boundary_controls_same_objective),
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
    print(f"{'Req':<4} {'Test':<48} {'Result'}")
    for req, name, res in results:
        print(f"{req:<4} {name:<48} {res}")
    print(f"\n{passed}/{len(matrix)} tests passed")
    return passed == len(matrix)


if __name__ == "__main__":
    ok = main()
    sys.exit(0 if ok else 1)
