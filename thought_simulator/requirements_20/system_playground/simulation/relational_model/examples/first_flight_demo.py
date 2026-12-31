"""First-flight demonstration: cases A–I.

Run from the relational_model directory:
    python -m examples.first_flight_demo
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from relational_model.engine import RelationalEngine


def run():
    eng = RelationalEngine()
    results = {}

    # Case A — Transitivity
    r1 = eng.add_asserted(["book", "table"], "contained_within")
    r2 = eng.add_asserted(["table", "kitchen"], "contained_within")
    r3 = eng.try_compose([r1.record_id, r2.record_id])
    results["A"] = {
        "derived": r3.record_id if r3 else None,
        "content": r3.content_id if r3 else None,
        "property": r3.composition_property if r3 else None,
        "pass": r3 is not None and r3.composition_property == "transitive",
    }

    # Case B — Symmetry
    r4 = eng.add_asserted(["A", "B"], "connected_to")
    r5 = eng.try_compose([r4.record_id])
    results["B"] = {
        "derived": r5.record_id if r5 else None,
        "participants": r5.participants if r5 else None,
        "pass": r5 is not None and r5.participants == ["B", "A"],
    }

    # Case C — Refusal
    r6 = eng.add_asserted(["X", "Y"], "beside")
    r7 = eng.add_asserted(["Y", "Z"], "beside")
    refused = eng.try_compose([r6.record_id, r7.record_id])
    c_refusals = [x for x in eng.refusals if x.get("reason") == "missing_property" and set(x.get("inputs", [])) == {r6.record_id, r7.record_id}]
    results["C"] = {
        "derived": refused is not None,
        "refusal_reason": c_refusals[-1]["reason"] if c_refusals else None,
        "pass": refused is None and bool(c_refusals),
    }

    # Case E (before)
    cid = r3.content_id if r3 else ""
    obj_before = eng.evaluate_objective(cid)

    # Case D — Revision
    eng.withdraw(r2.record_id)
    results["D"] = {
        "r3_status": eng.records[r3.record_id].record_support_status if r3 else None,
        "r3_history_len": len(eng.records[r3.record_id].revision_history) if r3 else 0,
        "pass": r3 is not None and eng.records[r3.record_id].record_support_status == "unsupported",
    }

    # Case E (after)
    obj_after = eng.evaluate_objective(cid)
    results["E"] = {
        "before": obj_before,
        "after": obj_after,
        "pass": (
            obj_before.get("supported") is True
            and r3.record_id in obj_before.get("citing", [])
            and obj_after.get("supported") is False
            and r3.record_id in obj_after.get("citing", [])
        ),
    }

    # Case F — Held-out
    r8 = eng.add_asserted(["cup", "saucer"], "contained_within")
    r9 = eng.add_asserted(["saucer", "tray"], "contained_within")
    r10 = eng.try_compose([r8.record_id, r9.record_id])
    results["F"] = {
        "derived": r10.record_id if r10 else None,
        "pass": r10 is not None and r10.composition_property == "transitive",
    }

    # Case G — Symmetry non-loop
    before = len([r for r in eng.records.values() if r.relation_type == "connected_to"])
    eng.try_compose([r5.record_id])
    eng.try_compose([r4.record_id])
    after = len([r for r in eng.records.values() if r.relation_type == "connected_to"])
    results["G"] = {
        "connected_to_before": before,
        "connected_to_after": after,
        "pass": before == after == 2,
    }

    # Case H — Dependency chain
    eng2 = RelationalEngine()
    a1 = eng2.add_asserted(["book", "table"], "contained_within")
    a2 = eng2.add_asserted(["table", "kitchen"], "contained_within")
    a3 = eng2.try_compose([a1.record_id, a2.record_id])
    a12 = eng2.add_asserted(["kitchen", "house"], "contained_within")
    a13 = eng2.try_compose([a3.record_id, a12.record_id])
    eng2.withdraw(a2.record_id)
    results["H"] = {
        "r3_status": eng2.records[a3.record_id].record_support_status,
        "r13_status": eng2.records[a13.record_id].record_support_status,
        "pass": (
            eng2.records[a3.record_id].record_support_status == "unsupported"
            and eng2.records[a13.record_id].record_support_status == "unsupported"
        ),
    }

    # Case I — Circular rejection vs acyclic allowance
    eng3 = RelationalEngine()
    # Acyclic chain should succeed
    p1 = eng3.add_asserted(["p", "q"], "contained_within")
    p2 = eng3.add_asserted(["q", "r"], "contained_within")
    p3 = eng3.try_compose([p1.record_id, p2.record_id])
    acyclic_ok = p3 is not None

    # Force a mutual cycle by manually linking (for the test only)
    # Create two records that will be made to depend on each other via a third attempt
    c1 = eng3.add_asserted(["c1", "c2"], "contained_within")
    c2 = eng3.add_asserted(["c2", "c3"], "contained_within")
    # Manually set a cycle for the test
    eng3.records[c1.record_id].support_ids = [c2.record_id]
    eng3.records[c2.record_id].support_ids = [c1.record_id]
    circ_attempt = eng3.try_compose([c1.record_id, c2.record_id])
    circ_refusals = [x for x in eng3.refusals if x.get("reason") in ("circular_support", "content_recurrence")]

    results["I"] = {
        "acyclic_derived": acyclic_ok,
        "circular_rejected": circ_attempt is None and bool(circ_refusals),
        "refusal_reason": circ_refusals[-1]["reason"] if circ_refusals else None,
        "pass": acyclic_ok and circ_attempt is None and bool(circ_refusals),
    }

    all_pass = all(results[k].get("pass") for k in "ABCDEFGHI")
    report = {
        "cases": results,
        "all_pass": all_pass,
        "trace": eng.trace,
        "refusals": eng.refusals,
        "chain_trace": eng2.trace,
        "circular_trace": eng3.trace,
    }
    print(json.dumps(report, indent=2))
    return report


if __name__ == "__main__":
    run()
