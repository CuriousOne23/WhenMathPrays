"""Phase 2 characterization runner (Stages 2-3).

Executes predefined fixtures against the unmodified first-flight baseline.
Run from the relational_model directory:
    python -m experiments.phase2.run_characterization
"""

import json
import sys
import time
import hashlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from relational_model.engine import RelationalEngine
from relational_model.objects import make_content_id


def run_f1(depth: int):
    eng = RelationalEngine()
    ids = []
    prev = "p0"
    for i in range(depth):
        curr = f"p{i+1}"
        rec = eng.add_asserted([prev, curr], "contained_within")
        ids.append(rec.record_id)
        prev = curr
    # successive composition
    derived = None
    for i in range(len(ids) - 1):
        left = derived.record_id if derived else ids[0]
        right = ids[i + 1]
        derived = eng.try_compose([left, right])
        if derived is None:
            break
    final_ok = (
        derived is not None
        and derived.participants == ["p0", f"p{depth}"]
        and eng.content_supported(derived.content_id)
    )
    return {
        "depth": depth,
        "final_derived": derived.record_id if derived else None,
        "final_ok": final_ok,
        "trace_len": len(eng.trace),
        "pass": final_ok,
    }, eng.trace


def run_f2a():
    eng = RelationalEngine()
    r1 = eng.add_asserted(["shared", "mid"], "contained_within")
    r2 = eng.add_asserted(["mid", "end1"], "contained_within")
    r3 = eng.add_asserted(["mid", "end2"], "contained_within")
    d1 = eng.try_compose([r1.record_id, r2.record_id])
    d2 = eng.try_compose([r1.record_id, r3.record_id])
    eng.withdraw(r1.record_id)
    both_unsupported = (
        d1 and eng.records[d1.record_id].record_support_status == "unsupported"
        and d2 and eng.records[d2.record_id].record_support_status == "unsupported"
    )
    return {"both_unsupported": both_unsupported, "pass": both_unsupported}, eng.trace


def run_f2b():
    eng = RelationalEngine()
    # Path 1
    a1 = eng.add_asserted(["A", "B"], "contained_within")
    b1 = eng.add_asserted(["B", "C"], "contained_within")
    d1 = eng.try_compose([a1.record_id, b1.record_id])
    # Path 2
    a2 = eng.add_asserted(["A", "D"], "contained_within")
    d2p = eng.add_asserted(["D", "C"], "contained_within")
    d2 = eng.try_compose([a2.record_id, d2p.record_id])
    same_content = d1 and d2 and d1.content_id == d2.content_id
    return {
        "same_content": same_content,
        "records": [d1.record_id if d1 else None, d2.record_id if d2 else None],
        "pass": same_content,
    }, eng.trace


def run_f3():
    eng = RelationalEngine()
    a1 = eng.add_asserted(["A", "B"], "contained_within")
    b1 = eng.add_asserted(["B", "C"], "contained_within")
    d1 = eng.try_compose([a1.record_id, b1.record_id])
    a2 = eng.add_asserted(["A", "D"], "contained_within")
    d2p = eng.add_asserted(["D", "C"], "contained_within")
    d2 = eng.try_compose([a2.record_id, d2p.record_id])
    # withdraw path 1 supports
    eng.withdraw(a1.record_id)
    eng.withdraw(b1.record_id)
    content_still = d2 and eng.content_supported(d2.content_id)
    # withdraw path 2
    eng.withdraw(a2.record_id)
    eng.withdraw(d2p.record_id)
    content_gone = d2 and not eng.content_supported(d2.content_id)
    return {
        "persists_after_one": content_still,
        "unsupported_after_both": content_gone,
        "pass": content_still and content_gone,
    }, eng.trace


def run_f4a():
    eng = RelationalEngine()
    c1 = eng.add_asserted(["c1", "c2"], "contained_within")
    c2 = eng.add_asserted(["c2", "c3"], "contained_within")
    eng.records[c1.record_id].support_ids = [c2.record_id]
    eng.records[c2.record_id].support_ids = [c1.record_id]
    result = eng.try_compose([c1.record_id, c2.record_id])
    refused = result is None and any(r.get("reason") == "circular_support" for r in eng.refusals)
    return {"refused": refused, "pass": refused}, eng.trace


def run_f4b():
    eng = RelationalEngine()
    a = eng.add_asserted(["A", "B"], "contained_within")
    b = eng.add_asserted(["B", "C"], "contained_within")
    # near-cycle: no mutual
    d = eng.try_compose([a.record_id, b.record_id])
    allowed = d is not None
    return {"allowed": allowed, "pass": allowed}, eng.trace


def run_f5():
    eng = RelationalEngine()
    r = eng.add_asserted(["X", "Y"], "beside")
    eng.records[r.record_id].record_support_status = "unsupported"
    result = eng.try_compose([r.record_id])  # will fail arity or property
    # better: unsupported premise with valid type
    eng2 = RelationalEngine()
    a = eng2.add_asserted(["P", "Q"], "contained_within")
    b = eng2.add_asserted(["Q", "R"], "contained_within")
    eng2.records[a.record_id].record_support_status = "unsupported"
    res = eng2.try_compose([a.record_id, b.record_id])
    refused = res is None and any(x.get("reason") == "unsupported_premise" for x in eng2.refusals)
    return {"refused": refused, "pass": refused}, eng2.trace


def run_f6():
    eng = RelationalEngine()
    r1 = eng.add_asserted(["book", "table"], "contained_within")
    r2 = eng.add_asserted(["table", "kitchen"], "contained_within")
    d = eng.try_compose([r1.record_id, r2.record_id])
    cid = d.content_id if d else ""
    before = eng.evaluate_objective(cid)
    eng.withdraw(r2.record_id)
    after = eng.evaluate_objective(cid)
    ok = (
        before.get("supported")
        and d.record_id in before.get("citing", [])
        and not after.get("supported")
        and d.record_id in after.get("citing", [])
    )
    return {"before": before, "after": after, "pass": ok}, eng.trace


def run_f7():
    eng = RelationalEngine()
    # held-out names
    r1 = eng.add_asserted(["alpha", "beta"], "contained_within")
    r2 = eng.add_asserted(["beta", "gamma"], "contained_within")
    d = eng.try_compose([r1.record_id, r2.record_id])
    r3 = eng.add_asserted(["left", "right"], "connected_to")
    s = eng.try_compose([r3.record_id])
    ok = d is not None and s is not None and s.participants == ["right", "left"]
    return {"transitive": d.record_id if d else None, "symmetric": s.participants if s else None, "pass": ok}, eng.trace


def run_f8():
    # assertion-only
    eng_base = RelationalEngine()
    eng_base.add_asserted(["book", "table"], "contained_within")
    eng_base.add_asserted(["table", "kitchen"], "contained_within")
    cid = make_content_id(["book", "kitchen"], "contained_within", "current", "asserted", "positive")
    base_obj = eng_base.evaluate_objective(cid)
    # with composition
    eng = RelationalEngine()
    r1 = eng.add_asserted(["book", "table"], "contained_within")
    r2 = eng.add_asserted(["table", "kitchen"], "contained_within")
    d = eng.try_compose([r1.record_id, r2.record_id])
    full_obj = eng.evaluate_objective(cid)
    utility = (not base_obj.get("supported")) and full_obj.get("supported") and d and d.record_id in full_obj.get("citing", [])
    return {
        "base_supported": base_obj.get("supported"),
        "full_supported": full_obj.get("supported"),
        "derived": d.record_id if d else None,
        "utility_met": utility,
        "pass": utility,
    }, eng.trace


def main():
    results = {}
    traces = {}

    for depth in (2, 5, 10, 20):
        res, tr = run_f1(depth)
        results[f"F1_depth_{depth}"] = res
        traces[f"F1_depth_{depth}"] = tr

    for name, fn in [
        ("F2a", run_f2a),
        ("F2b", run_f2b),
        ("F3", run_f3),
        ("F4a", run_f4a),
        ("F4b", run_f4b),
        ("F5", run_f5),
        ("F6", run_f6),
        ("F7", run_f7),
        ("F8", run_f8),
    ]:
        res, tr = fn()
        results[name] = res
        traces[name] = tr

    all_pass = all(v.get("pass") for v in results.values())
    report = {
        "all_pass": all_pass,
        "results": results,
        "traces": traces,
    }
    out_path = Path(__file__).resolve().parent / "results" / "characterization_trace.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(report, indent=2)
    out_path.write_text(text)
    sha = hashlib.sha256(text.encode()).hexdigest()
    print(json.dumps({"all_pass": all_pass, "sha256": sha, "path": str(out_path)}, indent=2))
    return report


if __name__ == "__main__":
    main()
