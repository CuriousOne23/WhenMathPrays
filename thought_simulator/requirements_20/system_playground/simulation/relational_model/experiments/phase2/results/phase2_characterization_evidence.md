# Phase 2 Characterization Evidence Record

**Status:** COMPLETE — Stages 2–3 executed against unmodified baseline (functional + measurement-compliant, with reliable hard timeout)  
**Date:** 2026-12-31  
**Engine:** unmodified first-flight baseline (commit `e155a659ba608abf1151b6009b932d5ee953abbe`)  
**Runner (final):** commit `96d78d8f331cc97d1330d4b3912616f5c6cf52d2`  
**Fixture specification revision:** `ea86fbb17867c1ee21f053bad44616af64588701`  
**Measurement procedure revision:** `6266558c65b5946639825093813af43a14e05490`  
**Execution environment:** Python 3 (local clone of main)  

## Distinction of Runs

- **Original functional characterization** (runner commit `fd10ebc7ff1b14e6bc0719c6bb5cb9d4ead1cfc6`): single-pass functional validation. All fixtures passed.
- **Intermediate measurement runs** (commits `11629ba433ccb46502ea724c05ce6d9756132574` and `cb34156db357638bde119de881f59f33071ff5d1`): timing and PASS-logic corrections; join-before-get ordering present in the latter.
- **Final measurement run** (runner commit `96d78d8f331cc97d1330d4b3912616f5c6cf52d2`): parent polls the queue concurrently with process supervision, eliminating the join-before-get deadlock on large traces. Hard 60-second timeout remains. `functional_pass` requires three complete passing runs. Results: `characterization_measurements.json`, SHA-256 `e5906cf87a3b385f4578168f4b83329fb83d8bde68205efdb85a2331c0bd02eb`.

Functional findings remain unchanged. The final runner satisfies the timeout reliability requirement.

## 1. Summary (final measurement-compliant run)

All 13 fixtures produced three complete passing runs. Median times remain well under 2 ms. No incomplete runs, no timeouts, no resource failures.

**all_functional_pass:** true

## 2. Utility Result (F8)

- Assertion-only baseline satisfied objective: no
- Full engine satisfied objective: yes
- Derived record responsible for difference: present and cited
- Utility requirement met: yes
- Interpretation boundary: benefit of derivation over direct assertion lookup only; not general objective-directed reasoning.

## 3. Memory Measurement

- Method: `resource.getrusage(resource.RUSAGE_SELF).ru_maxrss` (process-level cumulative high-water mark).
- Limitation retained: not reliably attributable to an individual fixture.
- No resource failure observed.

## 4. Trace and Artifact References

- Final measurement results: `characterization_measurements.json`, SHA-256 `e5906cf87a3b385f4578168f4b83329fb83d8bde68205efdb85a2331c0bd02eb`

## 5. Deviations and Classifications

No functional deviations. No implementation failures. No resource failures. No timeouts.

## 6. Limitations Observed

- Memory measurement is process-level cumulative high-water, not per-fixture attributable.
- Record snapshots embedded in traces are not immutable historical copies.
- No capacity limit is claimed; depth 20 remains a characterization point.

## 7. Claims Supported

The unmodified first-flight baseline under the final runner:

- Reproduces all functional results with three complete runs per fixture.
- Completes every fixture with median wall-clock times well under 2 ms.
- Enforces a hard 60-second timeout via a supervised worker whose result collection cannot deadlock on large traces.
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

No measured resource limitation or implementation defect was observed. Stage 4 engineering proposals are not justified by the present evidence.

## 10. Boundaries Confirmed

- Engine was not modified: yes
- No new relation types or registry changes: yes
- A3 remains paused: yes
- A4 remains unauthorized: yes
- No Path A changes: yes

This record completes Stages 2–3 with functional results and measurement-procedure compliance, including reliable hard-timeout handling. Further stages require separate authorization.
