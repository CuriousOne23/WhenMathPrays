# Phase 2 Characterization Evidence Record

**Status:** COMPLETE — Stages 2–3 executed against unmodified baseline (functional + measurement-compliant, with hard timeout)  
**Date:** 2026-12-31  
**Engine:** unmodified first-flight baseline (commit `e155a659ba608abf1151b6009b932d5ee953abbe`)  
**Runner (final measurement-compliant):** commit `cb34156db357638bde119de881f59f33071ff5d1`  
**Fixture specification revision:** `ea86fbb17867c1ee21f053bad44616af64588701`  
**Measurement procedure revision:** `6266558c65b5946639825093813af43a14e05490`  
**Execution environment:** Python 3 (local clone of main)  

## Distinction of Runs

- **Original functional characterization** (runner commit `fd10ebc7ff1b14e6bc0719c6bb5cb9d4ead1cfc6`): single-pass functional validation. All fixtures passed.
- **First measurement run** (runner commit `11629ba433ccb46502ea724c05ce6d9756132574`): three runs with timing; post-hoc timeout check only; `all([])` edge case present.
- **Corrected measurement run** (runner commit `cb34156db357638bde119de881f59f33071ff5d1`): hard 60-second timeout enforced by supervised `multiprocessing.Process` that is terminated on expiry; `functional_pass` requires at least three complete runs each of which passed. Results: `characterization_measurements.json`, SHA-256 `9f47894c8218ada50d4a7d8b3942c80fdd338c911e38ca57b2df78aaa7980e65`.

Functional findings remain unchanged. The final run satisfies the timeout and PASS-logic requirements of the measurement procedure.

## 1. Summary (corrected measurement-compliant run)

| Fixture | Functional result | Complete runs | Median time (s) | Resource failure | Classification |
|---------|-------------------|---------------|-----------------|------------------|----------------|
| F1 depth 2 | PASS | 3 | ~0.00026 | no | Expected behavior |
| F1 depth 5 | PASS | 3 | ~0.00034 | no | Expected behavior |
| F1 depth 10 | PASS | 3 | ~0.00057 | no | Expected behavior |
| F1 depth 20 | PASS | 3 | ~0.00131 | no | Expected behavior |
| F2a | PASS | 3 | ~0.00031 | no | Expected behavior |
| F2b | PASS | 3 | ~0.00029 | no | Expected behavior |
| F3 | PASS | 3 | ~0.00032 | no | Expected behavior |
| F4a | PASS | 3 | ~0.00024 | no | Expected refusal |
| F4b | PASS | 3 | ~0.00022 | no | Expected behavior |
| F5 | PASS | 3 | ~0.00023 | no | Expected refusal |
| F6 | PASS | 3 | ~0.00033 | no | Expected behavior |
| F7 | PASS | 3 | ~0.00042 | no | Expected behavior |
| F8 (utility) | PASS | 3 | ~0.00069 | no | Expected behavior |

**all_functional_pass:** true  
No incomplete runs. All medians far below the 30-second resource-failure threshold. Hard timeout mechanism is present and was not triggered.

## 2. Utility Result (F8)

- Assertion-only baseline satisfied objective: no
- Full engine satisfied objective: yes
- Derived record responsible for difference: present and cited
- Utility requirement met: yes
- Interpretation boundary: benefit of derivation over direct assertion lookup only; not general objective-directed reasoning.

## 3. Memory Measurement

- Method: `resource.getrusage(resource.RUSAGE_SELF).ru_maxrss` (process-level cumulative high-water mark).
- Units: platform-dependent.
- Limitation retained: the high-water mark is process-cumulative and is not reliably attributable to an individual fixture. Per-fixture memory deltas were not established.
- No resource failure observed.

## 4. Trace and Artifact References

- Final measurement results: `characterization_measurements.json`, SHA-256 `9f47894c8218ada50d4a7d8b3942c80fdd338c911e38ca57b2df78aaa7980e65`
- Representative traces are embedded in the measurement JSON.

## 5. Deviations and Classifications

No functional deviations. All outcomes matched expected behavior or expected refusal. No implementation failures. No resource failures. No timeouts.

## 6. Limitations Observed

- Memory measurement is process-level cumulative high-water, not per-fixture attributable.
- Record snapshots embedded in traces are not immutable historical copies.
- No capacity limit is claimed; depth 20 remains a characterization point.
- No implementation defects relative to the Revision 5 contract on these fixtures.

## 7. Claims Supported

The unmodified first-flight baseline, under the corrected measurement-compliant execution:

- Reproduces all functional results (all fixtures pass with three complete runs).
- Completes every fixture with median wall-clock times well under 2 ms on the test environment.
- Enforces a hard 60-second per-run timeout via a supervised worker that can be terminated.
- Reports functional PASS only when at least three complete runs each passed.
- Satisfies the minimum utility requirement for the narrow assertion-only baseline (F8).

## 8. Claims Not Supported

- No theory of meaning or cognition.
- No capacity limit beyond the measured points.
- No Path A integration.
- No general objective-directed reasoning from F8.
- No per-fixture memory attribution.
- No authorization for engine changes or Stage 4 engineering.

## 9. Engineering-Readiness Recommendation

No measured resource limitation or implementation defect was observed. Stage 4 engineering proposals are not justified by the present evidence. Further work requires separate authorization.

## 10. Boundaries Confirmed

- Engine was not modified: yes
- No new relation types or registry changes: yes
- A3 remains paused: yes
- A4 remains unauthorized: yes
- No Path A changes: yes

This record completes Stages 2–3 with functional results and measurement procedure compliance (including hard timeout and correct PASS logic). Further stages require separate authorization.
