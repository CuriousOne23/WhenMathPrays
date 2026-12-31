# Phase 2 Characterization Evidence Record

**Status:** COMPLETE — Stages 2–3 executed against unmodified baseline (functional + measurement-compliant)  
**Date:** 2026-12-31  
**Engine:** unmodified first-flight baseline (commit `e155a659ba608abf1151b6009b932d5ee953abbe`)  
**Runner (measurement-compliant):** commit `11629ba433ccb46502ea724c05ce6d9756132574`  
**Fixture specification revision:** `ea86fbb17867c1ee21f053bad44616af64588701`  
**Measurement procedure revision:** `6266558c65b5946639825093813af43a14e05490`  
**Execution environment:** Python 3 (local clone of main)  

## Distinction of Runs

- **Original functional characterization** (runner commit `fd10ebc7ff1b14e6bc0719c6bb5cb9d4ead1cfc6`): single-pass functional validation. Trace: `characterization_trace.json`, SHA-256 `c9dd16e4c0060d898e8cf293e5be82367041245c4c0eeb9122a09ea49e1852b9`. All fixtures passed. No per-fixture timing or memory aggregates were recorded.
- **Measurement-compliant execution** (runner commit `11629ba433ccb46502ea724c05ce6d9756132574`): three independent complete runs per fixture with `time.perf_counter()` timing and process-level `ru_maxrss` sampling. Results: `characterization_measurements.json`, SHA-256 `e5bdd02020e3023447413ac5d2912eb85ee1ddc3af96e6dfff379b4bbe9c86dc`. Functional outcomes reproduced; no incomplete runs.

The functional findings are preserved. The measurement run supplies the missing protocol-required statistics.

## 1. Summary (measurement-compliant run)

| Fixture | Functional result | Complete runs | Median time (s) | Resource failure | Classification |
|---------|-------------------|---------------|-----------------|------------------|----------------|
| F1 depth 2 | PASS | 3 | 0.000031 | no | Expected behavior |
| F1 depth 5 | PASS | 3 | 0.000080 | no | Expected behavior |
| F1 depth 10 | PASS | 3 | 0.000256 | no | Expected behavior |
| F1 depth 20 | PASS | 3 | 0.000979 | no | Expected behavior |
| F2a | PASS | 3 | 0.000045 | no | Expected behavior |
| F2b | PASS | 3 | 0.000035 | no | Expected behavior |
| F3 | PASS | 3 | 0.000059 | no | Expected behavior |
| F4a | PASS | 3 | 0.000015 | no | Expected refusal |
| F4b | PASS | 3 | 0.000017 | no | Expected behavior |
| F5 | PASS | 3 | 0.000009 | no | Expected refusal |
| F6 | PASS | 3 | 0.000033 | no | Expected behavior |
| F7 | PASS | 3 | 0.000046 | no | Expected behavior |
| F8 (utility) | PASS | 3 | 0.000037 | no | Expected behavior |

**all_functional_pass:** true  
No incomplete runs. All medians far below the 30-second resource-failure threshold.

## 2. Utility Result (F8)

- Assertion-only baseline satisfied objective: no
- Full engine satisfied objective: yes
- Derived record responsible for difference: present and cited
- Utility requirement met: yes
- Interpretation boundary: benefit of derivation over direct assertion lookup only; not general objective-directed reasoning.

## 3. Memory Measurement

- Method: `resource.getrusage(resource.RUSAGE_SELF).ru_maxrss` (process-level cumulative high-water mark).
- Units: platform-dependent (KB on Linux).
- Important limitation: the high-water mark is process-cumulative and is not reliably attributable to an individual fixture. Per-fixture memory deltas were not established. Proxy object counts were not substituted for measured memory.
- No resource failure observed.

## 4. Trace and Artifact References

- Functional trace: `characterization_trace.json`, SHA-256 `c9dd16e4c0060d898e8cf293e5be82367041245c4c0eeb9122a09ea49e1852b9`
- Measurement results: `characterization_measurements.json`, SHA-256 `e5bdd02020e3023447413ac5d2912eb85ee1ddc3af96e6dfff379b4bbe9c86dc`
- Representative traces are embedded in the measurement JSON. All expected events for each fixture are present in the functional sense.

## 5. Deviations and Classifications

No functional deviations from the fixture specification. All outcomes matched expected behavior or expected refusal. No implementation failures. No resource failures.

## 6. Limitations Observed

- Memory measurement is process-level cumulative high-water, not per-fixture attributable.
- Record snapshots embedded in traces are not immutable historical copies.
- No capacity limit is claimed; depth 20 remains a characterization point.
- No implementation defects relative to the Revision 5 contract on these fixtures.

## 7. Claims Supported

The unmodified first-flight baseline, under measurement-compliant execution:

- Reproduces the functional results of the original characterization (all fixtures pass).
- Completes every fixture in three independent runs with median wall-clock times well under 1 ms on the test environment.
- Produces no incomplete runs and no resource failures under the approved 30-second median rule.
- Satisfies the minimum utility requirement for the narrow assertion-only baseline (F8).

## 8. Claims Not Supported

- No theory of meaning or cognition.
- No capacity limit beyond the measured points.
- No Path A integration.
- No general objective-directed reasoning from F8.
- No per-fixture memory attribution.
- No authorization for engine changes or Stage 4 engineering.

## 9. Engineering-Readiness Recommendation

No measured resource limitation or implementation defect was observed on these fixtures. Stage 4 engineering proposals are not justified by the present evidence. Further work requires separate authorization.

## 10. Boundaries Confirmed

- Engine was not modified: yes
- No new relation types or registry changes: yes
- A3 remains paused: yes
- A4 remains unauthorized: yes
- No Path A changes: yes

This record completes Stages 2–3 with both functional and measurement-compliant evidence. Further stages require separate authorization.
