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

**Phase 2 (Boundary Characterization): Stages 2–3 COMPLETE**

- Proposal: `docs/phase2_boundary_characterization_proposal.md`
- Fixtures and procedure: `experiments/phase2/`
- Evidence: `experiments/phase2/results/phase2_characterization_evidence.md` (final runner commit `5d0574bae4cfe164264833fc4d65af09aa5fe7e7`; measurement SHA-256 `a84b3f9942b16185feda85dc670cb9f47067a9aac730726331b3dbf58e0540b8`)
- 13 fixture configurations, 39 complete passing runs, no incomplete runs, no resource failures.
- Stages 4–5 (engineering proposals and validation) remain unauthorized.

### Demonstrated

- Registered relational composition (transitivity, symmetry).
- Dependency-sensitive support revision without negation.
- Independent derivation support persistence.
- Structural refusals (missing property, unsupported premise, circular support).
- Narrow objective utility over an assertion-only baseline.
- Functional correctness across the tested dependency structures (chains to depth 20, branching, convergence).
- Median execution times under 2 ms per fixture on the test environment.

### Not Demonstrated

- General relational understanding.
- New composition-property discovery.
- Broad objective-directed reasoning.
- A capacity limit (depth 20 is a characterization point, not a limit).
- General cognitive validity.
- Path A integration.

A3 (Category Signal Preservation) remains paused. A4 remains unauthorized. No Path A code has been modified. No engine changes were made for Phase 2.

## Next Research Direction

Two tracks.

**Track A — Engineering efficiency.** PARTIAL CHARACTERIZATION CLOSED. Online cost tracked the eligible set inside shared buckets, not the fixed relevant core, over the achieved range. Full proposed range not achieved. Closeout: `docs/ror_selectivity_scaling_closeout.md`. Next unresolved question: can improved indexing or candidate-pair selection reduce online work so it tracks the relevant set, while preserving derivation semantics, provenance, and objective correctness? Not authorized.

**Track B — Architectural contribution.** Does the proposed relational lifecycle integrate known mechanisms in a way earlier systems did not adequately combine? Proposal: `docs/relational_architecture_comparative_proposal.md`. Status: PROPOSED. No implementation.

ROR's first bounded execution is closed and accepted: `docs/ror_first_execution_closeout.md`. Index: `docs/experiment_index.md`.

**Boundaries**

- First Flight: CLOSED.
- Phase 2 Stages 2–3: COMPLETE.
- ROR first execution: CLOSED.
- Stage 4 optimization: Not authorized.
- Path A integration: Not authorized.
- A3: Paused.
- A4: Unauthorized.
- Track A: PARTIAL CHARACTERIZATION CLOSED. No further execution authorized by the closeout.
- Track B: Proposed. No execution, no new project.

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

## S2M First-Order Architecture Proposal

See [S2M First-Order Relational Conversation Architecture Proposal](docs/s2m_first_order_architecture_proposal.md) for the proposed conversation-driven meaning, ROR integration, TB/IB/InB/GB governance, objective-directed relevance, laptop-scale observability, and testbench. **Design proposal only:** implementation and experiments are not yet authorized; existing ROR/Track A findings and Path A boundaries remain unchanged.
