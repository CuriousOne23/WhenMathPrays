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

Prototype implemented against Revision 5 of `docs/first_flight_specification.md`.

- Core engine: `src/relational_model/`
- Demonstration: `examples/first_flight_demo.py` (cases A–H)
- Specification: approved baseline

A3 (Category Signal Preservation) remains paused. A4 remains unauthorized. No Path A code has been modified.

## How to Run

```bash
cd thought_simulator/requirements_20/system_playground/simulation/relational_model
python -m examples.first_flight_demo
```

The script prints a JSON summary of the eight cases and relies on the engine’s internal trace for full inspectability.
