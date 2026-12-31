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
| `src/relational_model/` | Standalone Python implementation (after approval) |
| `tests/` | Deterministic checks of identity, composition, refusal, revision, objectives |
| `experiments/first_flight/` | Controlled protocol, fixtures, and results for the first-flight demonstration |
| `examples/` | Human-readable demonstrations |

## Architectural Boundaries

The model must not:

- Import from `pathA_short_sim` or any other TS simulation code.
- Use TS category dictionaries, cue membership, or licensed-tuple tables.
- Treat its outputs as evidence about existing Path A behavior.
- Claim cognitive fidelity.

Integration with Path A, if ever considered, occurs only after independent characterization of this model.

## Initial Population

Only the following files are required before implementation:

- `README.md`
- `STRUCTURE.md`
- `docs/first_flight_specification.md`

Remaining directories may exist as placeholders. Empty module or test files are not created until the specification is approved.

## Module Responsibilities (planned)

| Module | Responsibility |
|--------|----------------|
| `objects.py` | Relational object representation (content identity vs. record identity) |
| `registry.py` | Explicit composition-property registry |
| `composition.py` | Generic evaluator that consults the registry |
| `identity.py` | Rules for minting vs. updating identities |
| `support.py` | Support status, dependency tracking, revision without negation |
| `objectives.py` | Objective evaluation that cites derived records |
| `trace.py` | Inspectable derivation and revision trace |

These modules are not yet implemented.
