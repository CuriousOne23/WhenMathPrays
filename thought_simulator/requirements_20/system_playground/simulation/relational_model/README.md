# Relational Model

Standalone experimental instrument for investigating relational construction, composition, revision, and objective contribution.

## Purpose

This directory contains a minimal, self-contained relational model whose only job is to:

- Establish identifiable relational objects from supplied descriptions.
- Compose new relational objects when an explicitly registered composition property justifies the derivation.
- Refuse compositions that lack a registered property or fail structural checks (participant identity, temporal compatibility).
- Preserve historical records while updating support status.
- Distinguish withdrawal of support from negation or falsification.
- Record objective contribution separately from relational identity.
- Emit a complete, inspectable derivation and revision trace.

The model is deliberately independent of Thought Simulator Path A. It carries no category labels, cue membership, licensed tuples, or admission machinery.

## Relationship to Thought Simulator

- Sibling of `pathA_short_sim` under `simulation/`.
- No imports from Path A code or data.
- No claim that its relational objects represent cognition.
- First-flight probe completed; further use requires new authorization.

## Current Status

**First-flight experiment: CLOSED**

- Specification: Revision 5 (`docs/first_flight_specification.md`, commit `bd48b4b12f534e1582a8792a7cfeadae72f3ef7b`)
- Prototype: `src/relational_model/`
- Demonstration: `examples/first_flight_demo.py` (cases A–I)
- Evidence: `experiments/first_flight/results/first_flight_evidence.md`

Nine deterministic cases passed under inspection. The model demonstrated construction of justified relational conclusions, provenance-preserving revision, objective contribution that tracks support status, structural refusal, symmetry termination, dependency propagation, and rejection of a tested circular configuration.

It did not establish a theory of meaning or cognition, nor any integration with Path A.

**Phase 2 (Boundary Characterization and Engineering Readiness): PROPOSED — NOT AUTHORIZED**

- Proposal: `docs/phase2_boundary_characterization_proposal.md`
- Characterization must precede any engineering changes.
- No fixtures have been created and no characterization runs have been authorized.

A3 (Category Signal Preservation) remains paused. A4 remains unauthorized. No Path A code has been modified.

## How to Run

```bash
cd thought_simulator/requirements_20/system_playground/simulation/relational_model
python -m examples.first_flight_demo
```

The script prints the full JSON report (cases, traces, refusals). The closed evidence record summarizes the successful run and its limitations.
