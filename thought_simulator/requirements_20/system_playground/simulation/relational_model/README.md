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
- First-flight probe completed; Phase 2 Stages 2–3 completed against the unmodified baseline.

## Current Status

**First-flight experiment: CLOSED**

- Specification: Revision 5 (`docs/first_flight_specification.md`, commit `bd48b4b12f534e1582a8792a7cfeadae72f3ef7b`)
- Prototype: `src/relational_model/`
- Demonstration: `examples/first_flight_demo.py` (cases A–I)
- Evidence: `experiments/first_flight/results/first_flight_evidence.md`

Nine deterministic cases passed under inspection. The model demonstrated construction of justified relational conclusions, provenance-preserving revision, objective contribution that tracks support status, structural refusal, symmetry termination, dependency propagation, and rejection of a tested circular configuration.

It did not establish a theory of meaning or cognition, nor any integration with Path A.

**Phase 2 (Boundary Characterization): Stages 2–3 COMPLETE**

- Proposal: `docs/phase2_boundary_characterization_proposal.md`
- Fixtures and procedure: `experiments/phase2/`
- Evidence: `experiments/phase2/results/phase2_characterization_evidence.md`
- All predefined fixtures passed against the unmodified first-flight baseline.
- Stages 4–5 (engineering proposals and validation) remain unauthorized.

A3 (Category Signal Preservation) remains paused. A4 remains unauthorized. No Path A code has been modified. No engine changes were made for Phase 2.

## How to Run

First-flight demonstration:
```bash
cd thought_simulator/requirements_20/system_playground/simulation/relational_model
python -m examples.first_flight_demo
```

Phase 2 characterization (reproduces the Stages 2–3 evidence):
```bash
python -m experiments.phase2.run_characterization
```
