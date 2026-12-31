# Relational Model Architecture

**Status:** Descriptive of the implemented first-flight baseline (Revision 5). Not a normative redesign.  
**Date:** 2026-12-31  
**Scope:** Standalone relational model. Independent of Path A.

## Purpose

This document describes the architecture that was implemented and characterized. It records how the components interact and what the machine currently does. It does not authorize new capabilities or claim cognitive validity.

## Core Components

| Component | Location | Responsibility |
|-----------|----------|----------------|
| Relational objects | `src/relational_model/objects.py` | Content identity vs. record identity; canonical `content_id`; record fields |
| Composition registry | `src/relational_model/registry.py` | Explicit properties (`transitive`, `symmetric`, `none`) per relation type |
| Engine | `src/relational_model/engine.py` | Assertion, composition evaluation, support propagation, objective evaluation, trace |
| First-flight demo | `examples/first_flight_demo.py` | Deterministic cases A–I |
| Phase 2 runner | `experiments/phase2/run_characterization.py` | Repeated runs, hard timeout, aggregation, measurement JSON |

## Interaction Flow

1. **Assertion**  
   `add_asserted` mints a new record with `origin=asserted`, empty `support_ids`, and `record_support_status=supported`. Content identity is computed from participants, relation type, temporal scope, modality, and polarity.

2. **Composition**  
   `try_compose` consults the registry. If the property and preconditions match, it performs circular-support, duplicate, and symmetry-termination checks, then mints a derived record whose `support_ids` reference the input records. Refusal reasons are recorded in the trace.

3. **Support and revision**  
   `withdraw` marks a record unsupported and propagates through dependents in deterministic order. Historical records are retained. Content-level support is recomputed from remaining supported records with the same `content_id`. No negation is asserted.

4. **Objective evaluation**  
   `evaluate_objective` returns the content support status and the list of citing record IDs. After withdrawal it continues to cite the derived record while reporting `supported=false`.

5. **Trace**  
   Every assertion, derivation, refusal, and revision appends an event with a logical sequence number.

## Boundaries

- No imports from `pathA_short_sim` or any other Thought Simulator code.
- No category dictionaries, cue membership, or licensed-tuple machinery.
- No claim that relational objects represent cognition.
- Composition is limited to the registered properties in the Revision 5 specification.
- Temporal composition is restricted to identical `temporal_scope` values.

## What the Architecture Currently Supports

- Registered transitive and symmetric composition with inspectable provenance.
- Dependency-sensitive support revision without negation.
- Independent derivations of the same content.
- Structural refusals for missing properties, unsupported premises, and circular support.
- Objective contribution that tracks support status.
- Measurement harness with hard timeout and confirmed worker cleanup.

## What It Does Not Support

- Discovery of new composition properties.
- Broad objective-directed reasoning beyond citing a derived record.
- General relational understanding or cognitive claims.
- Path A integration.
- A characterized capacity limit (depth 20 is a measured point, not a limit).

## Evidence

- First Flight (CLOSED): `experiments/first_flight/results/first_flight_evidence.md`
- Phase 2 Stages 2–3 (COMPLETE): `experiments/phase2/results/phase2_characterization_evidence.md`

A3 remains paused. A4 remains unauthorized. Stage 4 engineering of this model is not authorized by the current evidence.
