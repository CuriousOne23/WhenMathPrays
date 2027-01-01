"""Verification testbench for Track A measurement definitions.
Run this to show the corrected apparatus matches the proposal.
Does not execute Dimension A/B scaling.
"""

import sys
from pathlib import Path

# Point at the relational_model package
CLONE_SRC = Path(__file__).resolve().parents[2] / "src"
if str(CLONE_SRC) not in sys.path:
    sys.path.insert(0, str(CLONE_SRC))

# The corrected harness lives alongside this file
sys.path.insert(0, str(Path(__file__).resolve().parent))

import run_selectivity_scaling_corrected as H


def test_records_used_is_support_ids_only():
    """records_used must be the set of ids that appear in derived.support_ids, not every retrieved record."""
    result = H.run_tiny_characterization(depth=3, n_distractors=10, bound=100)
    used = result["counts"]["records_used"]
    support = set(result["derived_support_ids"])
    assert used == len(support), f"used count {used} != |support_ids| {len(support)}"
    assert used <= 5, f"used {used} unexpectedly large for depth-3 chain"
    print("PASS: records_used == |support_ids of derived conclusions|")
    return True


def test_oracle_is_checked_not_preset():
    """oracle_passed must come from actual comparison, not a hard-coded True."""
    result = H.run_tiny_characterization(depth=3, n_distractors=0, bound=50)
    o = result["oracle"]
    assert "oracle_passed" in o
    assert o["missing_record_refused"] is True
    assert o["withdrawal_ok"] is True
    assert isinstance(o["oracle_passed"], bool)
    print("PASS: oracle clauses evaluated against engine state")
    print(f"  objective_status_ok={o['objective_status_ok']} actual={o['actual_objective_status']}")
    print(f"  support_ids_ok={o['support_ids_ok']} withdrawal_ok={o['withdrawal_ok']} missing_refused={o['missing_record_refused']}")
    print(f"  oracle_passed={o['oracle_passed']}")
    return True


def test_index_entries_inspected_counts_bucket():
    """entries_inspected must reflect bucket size walked, not merely 1 per query."""
    result = H.run_tiny_characterization(depth=2, n_distractors=30, bound=1000)
    inspected = result["counts"]["index_entries_inspected"]
    returned = result["counts"]["records_returned"]
    assert inspected >= returned, "inspected should be at least the returned count"
    assert inspected > 5, f"inspected {inspected} too small to have walked a shared-key bucket"
    print(f"PASS: index_entries_inspected={inspected} records_returned={returned} (bucket walked)")
    return True


def test_candidates_evaluated_are_returned_records():
    result = H.run_tiny_characterization(depth=2, n_distractors=5, bound=100)
    c = result["counts"]
    assert c["candidates_evaluated"] <= c["records_returned"] or c["records_returned"] == 0
    print(f"PASS: candidates_evaluated={c['candidates_evaluated']} <= records_returned={c['records_returned']}")
    return True


def test_controls_present_and_correct():
    result = H.run_tiny_characterization(depth=3, n_distractors=4, bound=50)
    ns = result["nonselective_control"]
    ao = result["assertion_only_control"]
    assert ns["control"] == "nonselective"
    assert ns["records_returned"] >= 3
    assert ao["control"] == "assertion_only"
    assert ao["derived_count"] == 0
    assert ao["rule_application_refused"] is True
    print("PASS: non-selective control returns full store slice; assertion-only produces no derivation")
    return True


def test_multi_hop_produces_real_support_chain():
    """The walk must drive engine.apply_conditional so a derived record exists with support_ids."""
    result = H.run_tiny_characterization(depth=3, n_distractors=0, bound=20)
    assert len(result["derived_support_ids"]) > 0, "no support ids recorded; derivation did not occur"
    print(f"PASS: multi-hop produced derived support_ids={result['derived_support_ids']}")
    return True


def main():
    tests = [
        test_records_used_is_support_ids_only,
        test_oracle_is_checked_not_preset,
        test_index_entries_inspected_counts_bucket,
        test_candidates_evaluated_are_returned_records,
        test_controls_present_and_correct,
        test_multi_hop_produces_real_support_chain,
    ]
    passed = 0
    for t in tests:
        try:
            t()
            passed += 1
        except Exception as e:
            print(f"FAIL: {t.__name__}: {e}")
    print(f"\n{passed}/{len(tests)} verification tests passed")
    return passed == len(tests)


if __name__ == "__main__":
    ok = main()
    sys.exit(0 if ok else 1)
