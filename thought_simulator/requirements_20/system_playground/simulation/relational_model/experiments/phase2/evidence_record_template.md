# Phase 2 Evidence Record Template

**Status:** TEMPLATE — TO BE COMPLETED AFTER AUTHORIZED EXECUTION  
**Date:** 2026-12-31  
**Governing documents:**  
- `docs/phase2_boundary_characterization_proposal.md`  
- `experiments/phase2/fixture_specification.md`  
- `experiments/phase2/measurement_and_classification.md`  

**Instructions:** Copy this template into `experiments/phase2/results/` after an authorized characterization run and fill every section from the actual traces and measurements. Do not invent results. Do not treat this template as evidence.

---

## 1. Identification

- **Run date:**
- **Implementation commit(s):**
- **Fixture specification version:**
- **Engine:** unmodified first-flight baseline (confirm)
- **Executor:**

## 2. Summary

| Fixture | Expected outcome | Observed outcome | Classification | Pass/Fail |
|---------|------------------|------------------|----------------|-----------|
| F1 depth 2 | | | | |
| F1 depth 5 | | | | |
| F1 depth 10 | | | | |
| F1 depth 20 | | | | |
| F2a | | | | |
| F2b | | | | |
| F3 | | | | |
| F4a | | | | |
| F4b | | | | |
| F5 | | | | |
| F6 | | | | |
| F7 | | | | |
| F8 (utility) | | | | |

## 3. Utility Result (F8)

- Assertion-only baseline satisfied objective: yes/no
- Full engine satisfied objective: yes/no
- Derived record responsible for difference: record_id / content_id / none
- Utility requirement met: yes/no

## 4. Measurements

For each timed fixture:

- Median wall-clock time:
- Time range:
- Median memory:
- Memory range:
- Measurement method (resident set / object count):
- Number of complete runs:
- Incomplete runs (if any):

## 5. Trace References

- Location of full JSON traces:
- Confirmation that every expected derivation, refusal, withdrawal, and objective event is present or explicitly noted as missing:

## 6. Deviations and Classifications

List every deviation from the fixture specification. For each:

- Fixture:
- Expected:
- Observed:
- Classification (expected refusal / implementation failure / representational limitation / resource failure):
- Supporting trace excerpt or reference:

## 7. Limitations Observed

- Implementation defects (if any):
- Representational limitations encountered:
- Resource bounds reached:
- Instrumentation limitations (e.g., non-immutable snapshots):

## 8. Claims Supported by This Run

(State only what the traces and measurements actually establish.)

## 9. Claims Not Supported

- No theory of meaning or cognition.
- No capacity limit beyond the measured points.
- No Path A integration.
- No authorization for engine changes (unless a separate Stage 4 proposal is later approved).

## 10. Engineering-Readiness Recommendation

- Proceed to targeted engineering proposals: yes/no
- Specific limitations that justify proposals:
- Recommendation to stop or re-scope: (if applicable)

## 11. Boundaries Confirmed

- Engine was not modified: yes/no
- No new relation types or registry changes: yes/no
- A3 remains paused: yes
- A4 remains unauthorized: yes
- No Path A changes: yes

---

**Note:** This template becomes an evidence record only when completed with actual results from an authorized run and committed under `experiments/phase2/results/`.
