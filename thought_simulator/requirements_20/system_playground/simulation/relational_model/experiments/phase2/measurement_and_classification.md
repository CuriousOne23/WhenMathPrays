# Phase 2 Measurement and Classification Procedure

**Status:** DRAFT FOR REVIEW — NOT AUTHORIZED FOR EXECUTION  
**Date:** 2026-12-31  
**Governing document:** `docs/phase2_boundary_characterization_proposal.md`  
**Companion:** `experiments/phase2/fixture_specification.md`  
**Boundaries:** No engine changes. No characterization runs authorized. A3 paused. A4 unauthorized.

## 1. Purpose

Fix the measurement boundaries and outcome-classification rules before any Phase 2 execution so that results are comparable and interpretable.

## 2. Timing Boundaries

- **Clock:** Wall-clock time from `time.perf_counter()` (or equivalent monotonic high-resolution clock) in the same process that runs the engine.
- **Start event:** The first call to `add_asserted` that belongs to the fixture under measurement.
- **End event:** The last objective evaluation, final refusal, or final propagation step of that fixture, whichever occurs latest.
- Fixture construction that occurs before the first measured `add_asserted` is excluded from the timed interval and reported separately if material.
- At least three independent complete runs are performed for each timed fixture. Report median and full range of the complete runs only.

## 3. Memory Measurement

- **Primary method:** Peak resident set size of the process during the timed interval, obtained via `resource.getrusage(resource.RUSAGE_SELF).ru_maxrss` (or platform equivalent) sampled at the end event. Record the platform and units.
- **Proxy method (only if resident set size is unavailable):** Count of `RelationalRecord` objects plus length of the trace list at the end of the fixture. Explicitly label the result as a proxy count, not measured memory.
- Memory is measured on the same three complete runs used for timing; report median and range of the complete runs.

## 4. Aggregation, Timeouts, and Incomplete Runs

- Timing and memory medians and ranges are computed only from complete runs.
- A run is incomplete if it is interrupted, raises an unhandled exception, or exceeds a hard per-run timeout of 60 seconds.
- An incomplete run is preserved with its partial trace, marked `incomplete`, and excluded from the median. It is not treated as a successful characterization of that fixture.
- A resource-failure classification based on the 30-second median bound may be assigned only when at least three complete runs exist and their median exceeds 30 seconds. A single incomplete run cannot establish that median.
- If fewer than three complete runs are obtained for a fixture, the fixture is recorded as incompletely characterized; no median is reported.
- Trace completeness is assessed by checking that every expected derivation, refusal, withdrawal, and objective event appears in the recorded trace with the expected reason and record identifiers.

## 5. Outcome Classification Criteria

Every fixture outcome is assigned exactly one primary classification:

| Classification | Criterion |
|----------------|-----------|
| Expected refusal | The engine returns the refusal reason required by the current contract for an unsupported operation (e.g., `missing_property`, `unsupported_premise`, `circular_support`, `content_recurrence`, `duplicate_derivation`, `symmetry_content_exists`). |
| Implementation failure | The engine produces a derivation, support status, history entry, or trace event that contradicts the Revision 5 operating contract (incorrect content identity, missing support_ids, support not propagated, history destroyed, unbounded record growth on repeated symmetry, objective fails to cite a relevant record, etc.). |
| Representational limitation | The fixture requests a distinction that cannot be expressed with the existing fields, registry, or composition properties (for example, a non-registered relation type, a modality or temporal scope the contract does not handle, or a cycle that the contract does not detect). The engine behaves consistently with its contract; the limitation is in the contract. |
| Resource failure | At least three complete runs exist and their median wall-clock time exceeds 30 seconds, or memory growth prevents completion of three runs, while the engine otherwise conforms to the contract. |

A correct expected refusal is not an experimental failure. An implementation failure is a defect relative to the existing contract. A representational limitation is recorded but does not authorize an extension within Phase 2. A resource failure is recorded as a scaling observation.

## 6. Utility Measurement

For the utility fixture (F8):

- Run the assertion-only baseline (composition refused or not invoked) and record whether the objective can be satisfied.
- Run the full engine and record whether the objective can be satisfied and which derived record supplies the missing content.
- The utility difference is established only if the assertion-only baseline cannot satisfy the objective and the full engine can, with the derived record cited.
- Report the record identifier and content identity responsible for the difference.
- Record the interpretation boundary: the result shows benefit of derivation over direct assertion lookup for this objective; it does not establish general objective-directed reasoning.

## 7. What Is Not Measured

- Cognitive validity or meaning-theoretic claims.
- Performance of any modified engine (none is authorized).
- Integration with Path A.

## 8. Authorization

This procedure defines measurement and classification only. No characterization run is authorized by its creation. A3 remains paused. A4 remains unauthorized.
