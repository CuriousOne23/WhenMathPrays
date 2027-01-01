# Relational Model

Standalone experimental instrument for investigating relational construction, composition, revision, objective contribution, computational scalability, and conversational meaning.

## Project Purpose

This directory contains a minimal, self-contained relational model whose job is to:

- Establish identifiable relational objects from supplied descriptions.
- Compose new relational objects when an explicitly registered composition property justifies the derivation.
- Refuse compositions that lack a registered property or fail structural checks (participant identity, temporal compatibility).
- Preserve historical records while updating support status.
- Distinguish withdrawal of support from negation or falsification.
- Record objective contribution separately from relational identity.
- Emit a complete, inspectable derivation and revision trace.
- Support investigation of scalable, useful relational reasoning and objective-directed conversation.

The model is deliberately independent of Thought Simulator Path A. It carries no category labels, cue membership, licensed tuples, or admission machinery. It is a sibling of `pathA_short_sim` under `simulation/`. No imports from Path A code or data. No claim that its relational objects represent cognition.

## Research Areas

- **ROR (Relational Objective Resolution):** Relational inference, evidence, provenance, and revision. First bounded execution is closed and accepted.
- **Track A:** Computational efficiency and scalability. Partial characterization closed; full proposed range not achieved.
- **S2M:** Relationally grounded, objective-directed conversation. First-order architecture under design; BREC accepted as the governing computational contract.

These descriptions remain valid as individual experiments change.

## Research Approach

The project uses:

- Explicit architectural requirements and contracts.
- Independent testbenches.
- Controlled experiments with measured computational performance.
- Evidence-based conclusions and documented limitations.

Completed experimental evidence (First Flight, Phase 2 Stages 2–3, ROR first execution, Track A partial characterization) is preserved. Path A separation is maintained. Stage 4 optimization, Path A integration, A3, and A4 remain unauthorized. No new software project is implied by design proposals.

## Current Research and Experiment Status

This directory contains experimental research into relational reasoning, computational scalability, and conversational meaning. Research progresses through separately documented proposals, specifications, implementations, experiments, and closeouts.

For the current experiments, their objectives, authorization status, results, limitations, and supporting evidence, consult [`docs/experiment_index.md`](docs/experiment_index.md).

## Directory Navigation

- `docs/` — proposals, specifications, closeouts, and the experiment index.
- `src/relational_model/` — prototype implementation.
- `examples/` — demonstration scripts.
- `experiments/` — fixtures, runners, and evidence.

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

## Maintenance

Update this README only when the project's purpose, major research areas, or directory organization changes. New experiments, revised specifications, implementation progress, and experimental closeouts should ordinarily update `docs/experiment_index.md` or their respective authoritative documents, not this README.
