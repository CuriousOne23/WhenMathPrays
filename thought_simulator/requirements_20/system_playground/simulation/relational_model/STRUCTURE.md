# Relational Model Structure

## Location

```
thought_simulator/requirements_20/system_playground/simulation/relational_model/
```

Sibling of `pathA_short_sim`. Not a subdirectory of it.

## Directory Ownership

| Path | Responsibility |
|------|----------------|
| `README.md` | Purpose, status, relationship to TS, how to run |
| `STRUCTURE.md` | This file: ownership, boundaries, module map |
| `docs/` | Authoritative specifications and architectural decisions |
| `src/relational_model/` | Standalone Python implementation |
| `tests/` | Deterministic checks of identity, composition, refusal, revision, objectives |
| `experiments/first_flight/` | Controlled protocol, fixtures, and results for the first-flight demonstration |
| `experiments/phase2/` | Phase 2 fixture specification, measurement procedure, runner, and evidence |
| `examples/` | Human-readable demonstrations |

## Architectural Boundaries

The model must not:

- Import from `pathA_short_sim` or any other TS simulation code.
- Use TS category dictionaries, cue membership, or licensed-tuple tables.
- Treat its outputs as evidence about existing Path A behavior.
- Claim cognitive fidelity.

Integration with Path A, if ever considered, occurs only after independent characterization of this model.

## Implemented Modules

| Module | Responsibility |
|--------|----------------|
| `objects.py` | Relational object representation (content identity vs. record identity) |
| `registry.py` | Explicit composition-property registry |
| `engine.py` | Generic evaluator, composition, support propagation, objective evaluation |
| `examples/first_flight_demo.py` | Deterministic first-flight demonstrations A–I |
| `experiments/phase2/run_characterization.py` | Phase 2 measurement runner (hard timeout, repeated runs, aggregation) |

## Current Artifacts

- First-flight specification: `docs/first_flight_specification.md` (Revision 5)
- Phase 2 proposal: `docs/phase2_boundary_characterization_proposal.md`
- Phase 2 fixtures: `experiments/phase2/fixture_specification.md`
- Phase 2 measurement procedure: `experiments/phase2/measurement_and_classification.md`
- Phase 2 evidence: `experiments/phase2/results/phase2_characterization_evidence.md`
- Phase 2 measurements: `experiments/phase2/results/characterization_measurements.json`

First Flight is CLOSED. Phase 2 Stages 2–3 are COMPLETE. Stage 4 engineering is not authorized.
