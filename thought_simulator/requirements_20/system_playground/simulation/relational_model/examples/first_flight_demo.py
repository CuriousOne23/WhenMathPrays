"""First-flight demonstration: cases A–H.

Run from the relational_model directory:
    python -m examples.first_flight_demo
"""

import json
import sys
from pathlib import Path

# Allow running as script
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from relational_model.engine import RelationalEngine
from relational_model.objects import make_content_id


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
    }

    # Case B — Symmetry
    r4 = eng.add_asserted(["A", "B"], "connected_to")
    r5 = eng.try_compose([r4.record_id])
    results["B"] = {
        "derived": r5.record_id if r5 else None,
        "participants": r5.participants if r5 else None,
    }

    # Case C — Refusal
    r6 = eng.add_asserted(["A", "B"], "beside")
    r7 = eng.add_asserted(["B", "C"], "beside")
    refused = eng.try_compose([r6.record_id, r7.record_id])
    results["C"] = {"derived": refused, "refusals": [x for x in eng.refusals if "beside" in str(x)]}

    # Case D — Revision (withdraw R2)
    eng.withdraw(r2.record_id)
    results["D"] = {
        "r3_status": eng.records[r3.record_id].record_support_status if r3 else None,
        "r3_history_len": len(eng.records[r3.record_id].revision_history) if r3 else 0,
    }

    # Case E — Objective
    cid = r3.content_id if r3 else ""
    obj_before = None  # already withdrawn
    obj_after = eng.evaluate_objective(cid)
    results["E"] = {"after_withdrawal": obj_after}

    # Case F — Held-out
    r8 = eng.add_asserted(["cup", "saucer"], "contained_within")
    r9 = eng.add_asserted(["saucer", "tray"], "contained_within")
    r10 = eng.try_compose([r8.record_id, r9.record_id])
    results["F"] = {"derived": r10.record_id if r10 else None}

    # Case G — Symmetry non-loop
    before = len(eng.records)
    eng.try_compose([r5.record_id])  # should refuse
    eng.try_compose([r4.record_id])  # should refuse
    after = len(eng.records)
    results["G"] = {"records_before": before, "records_after": after, "bounded": before == after}

    # Case H — Dependency chain
    # Re-create a fresh chain for clarity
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
        "propagated": eng2.records[a13.record_id].record_support_status == "unsupported",
    }

    report = {
        "cases": results,
        "trace_length": len(eng.trace),
        "refusal_count": len(eng.refusals),
    }
    print(json.dumps(report, indent=2))
    return report


if __name__ == "__main__":
    run()
