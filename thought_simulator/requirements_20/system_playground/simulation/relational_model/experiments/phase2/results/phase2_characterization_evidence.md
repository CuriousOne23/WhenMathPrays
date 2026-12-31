# Phase 2 Characterization Evidence Record

**Status:** COMPLETE — Stages 2–3 executed against unmodified baseline (final harness)  
**Date:** 2026-12-31  
**Engine:** unmodified first-flight baseline (commit `e155a659ba608abf1151b6009b932d5ee953abbe`)  
**Runner (final):** commit `5d0574bae4cfe164264833fc4d65af09aa5fe7e7`  
**Fixture specification revision:** `ea86fbb17867c1ee21f053bad44616af64588701`  
**Measurement procedure revision:** `6266558c65b5946639825093813af43a14e05490`  
**Execution environment:** Python 3 (local clone of main)  

## Final Measurement Harness

- Bounded `q.get(timeout=...)` with `queue.Empty` only (no broad exception swallow).
- Result is accepted only if the worker is subsequently confirmed dead.
- If cleanup fails, the run is classified incomplete with `worker_cleanup_failed` even when a result was received.
- Reasons distinguished: `timeout`, `worker_exited_no_result`, `worker_cleanup_failed`.
- Functional PASS requires three complete passing runs.

**Final measurement results:** `characterization_measurements.json`, SHA-256 `a84b3f9942b16185feda85dc670cb9f47067a9aac730726331b3dbf58e0540b8`

## Summary

All 13 fixtures produced three complete passing runs (39 total). No incomplete runs, no timeouts, no resource failures, no cleanup failures. Median times remain well under 2 ms on the test environment.

**all_functional_pass:** true

## Utility (F8)

Assertion-only baseline cannot satisfy the objective; the derived record can and is cited. Utility requirement met within the narrow interpretation boundary (benefit of derivation over direct assertion lookup only; not general objective-directed reasoning).

## Memory

Process-level `ru_maxrss` cumulative high-water mark. Not per-fixture attributable. No resource failure.

## Demonstrated

- Registered relational composition (transitivity of `contained_within`, symmetry of `connected_to`).
- Dependency-sensitive support revision without asserting negation.
- Independent derivation support persistence (content remains supported when one of two independent derivations is withdrawn).
- Structural refusals (`missing_property`, `unsupported_premise`, `circular_support`).
- Narrow objective utility over an assertion-only baseline.
- Functional correctness across tested dependency structures (linear chains to depth 20, branching, convergence, selective withdrawal).
- Reliable measurement harness with hard timeout and confirmed worker cleanup.

## Not Demonstrated

- General relational understanding.
- Discovery of new composition properties.
- Broad objective-directed reasoning.
- A capacity limit (depth 20 is a characterization point, not an established limit).
- General cognitive validity.
- Path A integration.
- Per-fixture memory attribution.

## Boundaries Confirmed

- Engine unmodified: yes
- No new relation types: yes
- A3 paused: yes
- A4 unauthorized: yes
- No Path A changes: yes

This record completes Stages 2–3. The measurement harness satisfies the reliability requirements for timeout handling and worker cleanup. Stage 4 engineering is not authorized by these results. Further stages require separate authorization.
