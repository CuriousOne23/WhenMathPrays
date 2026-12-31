# Objective-Directed Relational Utility

**Status:** DESIGN NOTE — PROPOSAL AND DESIGN ONLY  
**Date:** 2026-12-31  
**Collaborators:** CuriousOne23, Copilot, Grok  
**Predecessor:** First Flight (CLOSED), Phase 2 Stages 2–3 (COMPLETE)  
**Scope:** Standalone relational model. No Path A changes.  
**Boundaries:** A3 remains paused. A4 remains unauthorized. Stage 4 optimization is not authorized. Path A integration is not authorized. No implementation or characterization run is authorized by this note.

## 1. Purpose

Determine whether the standalone relational model can use multiple relationships to investigate and accomplish objectives beyond the registered transitivity and symmetry already demonstrated, while remaining efficient against a large prepared relational space.

The investigation separates the construction of relational knowledge from its use during conversation.

## 2. Architectural Separation

Three components:

| Component | Responsibility | When |
|-----------|----------------|------|
| **Offline Builder** | Construct, validate, index, and version relational structures, composition properties, and indexes. | Offline |
| **Prepared Store** | Hold the validated global relational space and its indexes. Read-only during conversation. | Published artifact |
| **Conversational Engine** | Interpret an objective, retrieve a bounded working set, apply existing composition rules, maintain isolated conversation-specific state, and report results with provenance. | Online |

The global store is not modified, rebuilt, or reorganized during a conversation. Conversation-specific assertions, derivations, and support changes live in a separate working layer.

## 3. Offline Preparation

The Offline Builder may:

- Establish and validate relational structures and composition properties (the registry).
- Build structural indexes (participant, relation type, temporal scope, support status, dependency).
- Precompute reusable pathways where justified by the registry.
- Detect structural inconsistencies.
- Version and publish the resulting store.

Time-consuming work is acceptable offline. The published store is the sole source of global relational knowledge for online reasoning.

## 4. Online Conversational Engine

During a conversation the engine:

- Establishes the current objective (e.g., determine a location for a subject under a temporal context).
- Retrieves a bounded working set from the Prepared Store using the structural indexes.
- Maintains conversation-local assertions, derivations, and temporary indexes in an isolated working layer.
- Applies only the composition rules present in the published registry.
- May compose local records with offline records; the resulting derivations remain in the working layer and are distinguishable from the global store.
- Evaluates support and objective contribution.
- Reports one of: objective satisfied, objective unsupported under the available rules and retrieved set, or search incomplete (retrieval or reasoning budget exhausted).

It does not reconstruct the global relational space.

## 5. Completeness Distinctions

Two kinds of completeness are reported separately:

- **Retrieval completeness:** Whether all relationships eligible under the current retrieval plan were examined.
- **Reasoning completeness:** Whether all permitted derivations relevant to the objective (within the retrieved set and working layer) were explored.

Completing retrieval does not establish reasoning completeness. Exhausting a search budget does not establish that the objective is unsupported. Both statuses are recorded explicitly.

## 6. Retrieval Mechanisms Under Comparison

All three mechanisms operate against the same Prepared Store and the same composition rules.

| Mechanism | Behavior |
|-----------|----------|
| **M0: Bounded exhaustive** | Examine all relationships eligible under an explicit, pre-declared bound (reference, not unlimited). |
| **M1: Indexed** | Retrieve via structural indexes (participant, type, temporal scope, support status, dependency). |
| **M2: Objective-directed** | Backward search from the objective plus bounded forward expansion of promising relationships. |

M0 is the bounded exhaustive reference. Differences among M0, M1, and M2 are attributed to retrieval strategy, not to unequal knowledge.

## 7. Measurements

For each mechanism and fixture record:

- Objective completion and correctness.
- Relationships examined.
- Necessary supporting relationships recovered (including counterfactual check: temporary exclusion changes support status).
- Missed useful relationships (present in the store but not recovered).
- Runtime and memory.
- Provenance quality (citation of supporting records).
- Retrieval completeness and reasoning completeness status.
- Behavior when the search budget is exhausted.

Utility requirement: at least one fixture must show an objective satisfiable by derived relationships that an assertion-only baseline cannot satisfy, with the derived evidence cited.

## 8. Failure Conditions

- Implementation failure: violation of the declared operating contract (incorrect derivation, incorrect support, missing history, silent alteration of the global store).
- Representational limitation: required distinction cannot be expressed under the current registry and indexes.
- Resource failure: exceeds a pre-declared budget.
- Incomplete search misreported as unsupported.

Expected refusals remain successes of the refusal rules.

## 9. What This Note Does Not Authorize

- Implementation of the Builder, Store, or Conversational Engine.
- Any characterization run.
- Stage 4 optimization of the existing engine.
- Path A integration or changes.
- Learned or weighted scoring (deterministic structural relevance only until shown insufficient).
- Reopening A3 or authorizing A4.

## 10. Next Step

Independent review of this design note. If accepted, a subsequent proposal may define exact fixtures, index schemas, and the controlled comparison protocol. No code changes occur until that proposal is reviewed and authorized.

A3 remains paused. A4 remains unauthorized.
