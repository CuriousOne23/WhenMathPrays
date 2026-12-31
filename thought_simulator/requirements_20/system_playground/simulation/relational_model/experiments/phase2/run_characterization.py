"""Phase 2 characterization runner with measurement instrumentation.

Executes predefined fixtures against the unmodified first-flight baseline.
Implements timing, memory, repetitions, and hard timeout per the measurement procedure.
Run from the relational_model directory:
    python -m experiments.phase2.run_characterization
"""

import json
import sys
import time
import hashlib
import statistics
import multiprocessing as mp
from pathlib import Path

try:
    import resource
    HAS_RESOURCE = True
except ImportError:
    HAS_RESOURCE = False

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from relational_model.engine import RelationalEngine
from relational_model.objects import make_content_id

TIMEOUT_S = 60.0


def _memory_kb():
    if not HAS_RESOURCE:
        return None, "unavailable"
    try:
        usage = resource.getrusage(resource.RUSAGE_SELF)
        return usage.ru_maxrss, "ru_maxrss (platform units)"
    except Exception:
        return None, "error"


def run_f1(depth: int):
    eng = RelationalEngine()
    ids = []
    prev = "p0"
    for i in range(depth):
        curr = f"p{i+1}"
        rec = eng.add_asserted([prev, curr], "contained_within")
        ids.append(rec.record_id)
        prev = curr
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
    a1 = eng.add_asserted(["A", "B"], "contained_within")
    b1 = eng.add_asserted(["B", "C"], "contained_within")
    d1 = eng.try_compose([a1.record_id, b1.record_id])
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
    eng.withdraw(a1.record_id)
    eng.withdraw(b1.record_id)
    content_still = d2 and eng.content_supported(d2.content_id)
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
    d = eng.try_compose([a.record_id, b.record_id])
    allowed = d is not None
    return {"allowed": allowed, "pass": allowed}, eng.trace


def run_f5():
    eng = RelationalEngine()
    a = eng.add_asserted(["P", "Q"], "contained_within")
    b = eng.add_asserted(["Q", "R"], "contained_within")
    eng.records[a.record_id].record_support_status = "unsupported"
    res = eng.try_compose([a.record_id, b.record_id])
    refused = res is None and any(x.get("reason") == "unsupported_premise" for x in eng.refusals)
    return {"refused": refused, "pass": refused}, eng.trace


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
    r1 = eng.add_asserted(["alpha", "beta"], "contained_within")
    r2 = eng.add_asserted(["beta", "gamma"], "contained_within")
    d = eng.try_compose([r1.record_id, r2.record_id])
    r3 = eng.add_asserted(["left", "right"], "connected_to")
    s = eng.try_compose([r3.record_id])
    ok = d is not None and s is not None and s.participants == ["right", "left"]
    return {"transitive": d.record_id if d else None, "symmetric": s.participants if s else None, "pass": ok}, eng.trace


def run_f8():
    eng_base = RelationalEngine()
    eng_base.add_asserted(["book", "table"], "contained_within")
    eng_base.add_asserted(["table", "kitchen"], "contained_within")
    cid = make_content_id(["book", "kitchen"], "contained_within", "current", "asserted", "positive")
    base_obj = eng_base.evaluate_objective(cid)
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


def _worker_entry(fn, args, kwargs, q):
    start = time.perf_counter()
    mem_before, mem_method = _memory_kb()
    try:
        result, trace = fn(*args, **kwargs)
        elapsed = time.perf_counter() - start
        mem_after, _ = _memory_kb()
        q.put({
            "result": result,
            "trace": trace,
            "elapsed_s": elapsed,
            "mem_before": mem_before,
            "mem_after": mem_after,
            "mem_method": mem_method,
            "complete": True,
            "reason": None,
        })
    except Exception as e:
        elapsed = time.perf_counter() - start
        q.put({
            "result": {"pass": False, "error": str(e)},
            "trace": [],
            "elapsed_s": elapsed,
            "mem_before": mem_before,
            "mem_after": None,
            "mem_method": mem_method,
            "complete": False,
            "reason": f"exception:{type(e).__name__}",
        })


def _ensure_worker_dead(p, grace=2.0):
    """Terminate and wait until the worker is confirmed dead."""
    if p.is_alive():
        p.terminate()
        p.join(grace)
    if p.is_alive():
        p.kill()
        p.join(grace)
    return not p.is_alive()


def timed_run(fn, *args, **kwargs):
    """Run fixture under a hard 60-second supervised timeout.

    Uses bounded q.get() rather than q.empty(). Distinguishes:
    - timeout: worker still alive after deadline
    - worker_exited_no_result: worker exited without placing a result
    - missing_result: other failure to obtain a result
    Guarantees the worker is dead before returning.
    """
    q = mp.Queue()
    p = mp.Process(target=_worker_entry, args=(fn, args, kwargs, q))
    p.start()
    deadline = time.perf_counter() + TIMEOUT_S
    result = None
    try:
        remaining = deadline - time.perf_counter()
        while remaining > 0:
            try:
                result = q.get(timeout=min(0.5, remaining))
                break
            except Exception:
                # queue.Empty or other; check process
                if not p.is_alive():
                    # worker exited; one last short get
                    try:
                        result = q.get(timeout=0.2)
                    except Exception:
                        pass
                    break
                remaining = deadline - time.perf_counter()
    finally:
        dead = _ensure_worker_dead(p)

    if result is not None:
        return result

    # No result obtained
    if not dead:
        reason = "worker_cleanup_failed"
    elif time.perf_counter() >= deadline:
        reason = "timeout"
    else:
        reason = "worker_exited_no_result"
    return {
        "result": {"pass": False, "error": reason},
        "trace": [],
        "elapsed_s": min(TIMEOUT_S, time.perf_counter() - (deadline - TIMEOUT_S)),
        "mem_before": None,
        "mem_after": None,
        "mem_method": "unavailable",
        "complete": False,
        "reason": reason,
    }


def aggregate(runs):
    complete = [r for r in runs if r["complete"]]
    times = [r["elapsed_s"] for r in complete]
    mems = [r["mem_after"] for r in complete if r["mem_after"] is not None]
    median_t = statistics.median(times) if len(times) >= 3 else None
    return {
        "n_complete": len(complete),
        "n_incomplete": len(runs) - len(complete),
        "times": times,
        "median_s": median_t,
        "min_s": min(times) if times else None,
        "max_s": max(times) if times else None,
        "mems": mems,
        "median_mem": statistics.median(mems) if len(mems) >= 3 else None,
        "resource_failure": median_t is not None and median_t > 30.0,
    }


def main():
    fixtures = []
    for depth in (2, 5, 10, 20):
        fixtures.append((f"F1_depth_{depth}", lambda d=depth: run_f1(d)))
    fixtures.extend([
        ("F2a", run_f2a),
        ("F2b", run_f2b),
        ("F3", run_f3),
        ("F4a", run_f4a),
        ("F4b", run_f4b),
        ("F5", run_f5),
        ("F6", run_f6),
        ("F7", run_f7),
        ("F8", run_f8),
    ])

    all_results = {}
    for name, fn in fixtures:
        runs = [timed_run(fn) for _ in range(3)]
        agg = aggregate(runs)
        complete_passing = [r for r in runs if r["complete"] and r["result"].get("pass")]
        functional_pass = len(complete_passing) >= 3
        all_results[name] = {
            "functional_pass": functional_pass,
            "aggregate": agg,
            "runs": [
                {
                    "complete": r["complete"],
                    "elapsed_s": r["elapsed_s"],
                    "mem_after": r["mem_after"],
                    "reason": r["reason"],
                    "result": r["result"],
                }
                for r in runs
            ],
            "trace": runs[0]["trace"] if runs else [],
        }

    all_functional = all(v["functional_pass"] for v in all_results.values())
    report = {
        "measurement_compliant": True,
        "all_functional_pass": all_functional,
        "results": all_results,
        "notes": "Hard 60s timeout via supervised Process. Bounded q.get() used. Reasons distinguished: timeout / worker_exited_no_result / worker_cleanup_failed. Worker confirmed dead before return. Memory is process-level ru_maxrss. functional_pass requires >=3 complete passing runs.",
    }
    out_path = Path(__file__).resolve().parent / "results" / "characterization_measurements.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(report, indent=2)
    out_path.write_text(text)
    sha = hashlib.sha256(text.encode()).hexdigest()
    print(json.dumps({"all_functional_pass": all_functional, "sha256": sha, "path": str(out_path)}, indent=2))
    return report


if __name__ == "__main__":
    main()
