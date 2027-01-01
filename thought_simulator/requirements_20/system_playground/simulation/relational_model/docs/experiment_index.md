# Experiment Index

**Status:** Current as of 2026-12-31.

| Experiment | Status | Location |
|------------|--------|----------|
| First Flight | CLOSED | Evidence: `experiments/first_flight/results/first_flight_evidence.md`  
Specification: `docs/first_flight_specification.md` (Revision 5) |
| Phase 2 Boundary Characterization | Stages 2–3 COMPLETE (Stages 4–5 not authorized) | Evidence: `experiments/phase2/results/phase2_characterization_evidence.md`  
Proposal: `docs/phase2_boundary_characterization_proposal.md`  
Fixtures: `experiments/phase2/fixture_specification.md`  
Measurement procedure: `experiments/phase2/measurement_and_classification.md` |
| Relational Objective Resolution | DESIGN BASELINE ACCEPTED; BOUNDED IMPLEMENTATION AUTHORIZED (experimental execution not authorized) | Architecture: `docs/relational_objective_resolution_architecture_proposal.md`  
Implementation plan: `docs/ror_implementation_and_experimental_plan.md`  
Implementation specification (for review): `docs/ror_implementation_specification.md` |

First Flight is closed. Phase 2 Stages 2–3 have been executed against the unmodified first-flight baseline. All 13 fixture configurations produced three complete passing runs (39 total). No resource failures were observed. Further stages require separate authorization.

## Next Research Direction

**Relational Objective Resolution** — design baseline accepted; bounded implementation authorized.

Architecture proposal: `docs/relational_objective_resolution_architecture_proposal.md` (six gates PASS at architectural level).  
Implementation and experimental plan: `docs/ror_implementation_and_experimental_plan.md` (bounded implementation authorized; experimental execution not authorized).  
Implementation specification (for review): `docs/ror_implementation_specification.md`.

The specification defines the component interfaces and the two experimental fixture contracts under the bounded authorization. Experimental execution requires a separate decision.

Boundaries: Stage 4 optimization not authorized, Path A integration not authorized, A3 paused, A4 unauthorized. Experimental execution is not authorized.
