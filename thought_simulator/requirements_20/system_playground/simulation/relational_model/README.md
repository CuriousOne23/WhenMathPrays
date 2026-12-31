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
- Intended as a first-flight probe: either the machinery produces the required trace or the failure is visible and informative.

## Current Status

Stage 1: Specification. Implementation is not authorized until the first-flight specification is written, reviewed, and approved.

A3 (Category Signal Preservation) remains paused. A4 remains unauthorized.

## How to Run

Not yet implemented. After approval of `docs/first_flight_specification.md`, a minimal Python prototype will live under `src/relational_model/` and will be exercised by the tests and the `experiments/first_flight/` protocol.
