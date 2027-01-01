# S2M Relational Storage and Dependencies Specification

**Status:** APPROVED — design contract accepted; no implementation authorized  
**Date:** 2027-01-01  
**Location:** `docs/s2m_relational_storage_and_dependencies_specification.md`  
**Scope:** Persistent relational identities, forward and reverse dependency indexes, support-state management, transactional inference, crash recovery, specialty loading, and SQLite schema contracts for the first-order S2M layer. Complies with approved BREC and Execution Visibility contracts.

## 1. Purpose and authority

This specification defines the persistent storage of relational knowledge and the dependency structures that enable bounded, incremental inference. It is the single authority for:

- Persistent relational identities and their lifecycle.
- Forward and reverse dependency indexes.
- Support-state changes and alternative support via support sets.
- Transactional inference and resumable propagation.
- Crash recovery and durable commit boundaries.
- Specialty loading and unloading without loss of established knowledge.
- SQLite schema, indexes, and migration contracts.
- Interaction of the persistent structured log and recovery checkpoints with storage transactions.
- Distinction between immutable prepared knowledge snapshots and mutable conversational knowledge overlays.

BREC remains authoritative for computational bounds. Execution Visibility remains authoritative for evidence format and verification. No implementation or experiment is authorized by this document.

Implementation clarifications to be carried into later contracts:

- Support-set evaluation must remain bounded. Use indexed, paginated evaluation charged against BREC. If evaluation cannot finish within the budget, the conclusion remains pending rather than being declared supported or withdrawn.
- Snapshot and overlay consistency must be explicit. The overlay identifies its compatible prepared snapshot version. A new snapshot must not silently reinterpret existing conversational assertions or dependencies. Snapshot upgrades require a validated compatibility or migration procedure.

## 2. Persistent relational identities and lifecycle

Every relational object has a stable, immutable identity that persists across turns, specialty loads, and process restarts. Identity is independent of support status and of the specialty slice that currently holds it.

Lifecycle states include:

- Prepared: present in a published knowledge snapshot.
- Active: currently resident or referenced in the working set.
- Pending: support state under evaluation or propagation incomplete.
- Withdrawn: support withdrawn; identity retained for history and possible re-support.
- Archived: retained for audit; not eligible for ordinary activation.

Identities are never reused. Withdrawal does not delete the identity or its historical dependency records.

## 3. Forward and reverse dependency indexes

Two logical indexes are maintained. Terminology is consistent with the approved BREC contract:

- Forward dependency index: from a conclusion to its supporting relationships (the premises or support sets that justify it).
- Reverse dependency index: from a supporting relationship to the conclusions that depend on it.

The physical database may maintain both access paths for efficient lookup in either direction. Both indexes are immutable within a prepared knowledge snapshot version. Online conversational updates occur only in the transactional overlay (see Section 5) and do not alter the underlying published snapshot indexes.

Index lookups are charged against the BREC index-probe budget. Pagination is bounded. No exhaustive scan of either index is permitted during an ordinary turn.

## 4. Support-state changes, support sets, and alternative support

A conclusion is supported if and only if at least one complete, authorized support set remains valid.

A support set is a collection of required premises. All premises within a support set must currently be supported (or be direct assertions with valid evidence) for the support set to be valid. Multiple independent support sets provide alternative justifications for the same conclusion.

Direct assertions are treated as support sets of size one whose validity is determined by their associated evidence status rather than by further relational premises.

When a supporting relationship is withdrawn or its support status changes, the reverse dependency index identifies affected conclusions. For each affected conclusion the runtime evaluates its support sets:

- If at least one complete support set remains valid, the conclusion’s effective support state is unchanged and further propagation from that conclusion stops.
- If no complete support set remains valid, the conclusion is marked pending or withdrawn and propagation continues under the inference budget.

This semantics preserves multi-premise inference (a conclusion requiring both A and B is not preserved when only A remains) and alternative justification. Independent support is an ordinary alternative support set. The four-hop fixture in Execution Visibility remains the acceptance test for correct termination when an alternative support set exists.

Support-set evaluation is bounded: indexed and paginated, with work charged against BREC. Incomplete evaluation within budget leaves the conclusion pending.

## 5. Prepared snapshots and conversational overlay

Prepared knowledge consists of immutable, versioned snapshots produced offline. A snapshot contains relations, support sets, dependency indexes, and specialty manifests. It is never modified in place.

Conversational knowledge consists of transactionally updated assertions, support-state changes, dependency revisions, and inquiry records that occur during ordinary turns. These updates are stored in a persistent transactional overlay that references the underlying prepared snapshot.

The overlay identifies its compatible prepared snapshot version. A new snapshot must not silently reinterpret existing conversational assertions or dependencies. Snapshot upgrades require a validated compatibility or migration procedure.

The runtime never needs to publish a new prepared knowledge snapshot merely because a conversational assertion is corrected or a support status changes. Overlay updates are applied under the transactional rules of Section 6. Specialty loading and unloading affect only which portions of the snapshot and overlay are resident; they do not modify the published snapshot indexes.

## 6. Transactional inference and resumable propagation

Inference propagation is transactional and operates on the conversational overlay. A propagation begins with a durable pending-frontier record in the overlay. Each support-state reevaluation and each resulting epistemic transition is applied under a storage transaction that also advances the frontier.

Propagation is resumable: on restart the pending frontier is read from the overlay and processing continues from the last committed dependency. Resumption is idempotent; a dependency is reevaluated only if its effective support state may have changed since the last evaluation.

No partial propagation may leave persistent knowledge appearing fully reconciled. Conclusions that depend on an incomplete frontier remain marked pending.

## 7. Crash recovery and durable commit boundaries

Durable commit boundaries are the storage transactions that advance the pending frontier or publish a support-state change in the overlay. Recovery records required by Execution Visibility are written inside or immediately after these transactions and reference the frontier and state identities rather than copying structures.

On restart, recovery proceeds only from the last verified durable checkpoint. If a transaction failed before commit, the prior frontier remains the recovery point and no uncommitted state is treated as reconciled.

Persistence-I/O costs of recovery checkpoints and frontier updates are charged to the explicit persistence-I/O budget. Checkpoint payloads remain bounded independent of N.

## 8. Specialty loading and unloading

Specialty slices are loaded and unloaded by conversational cue under the resident-specialty budget. Loading a specialty adds its relations and dependency edges from the prepared snapshot (and any overlay entries) to the searchable working set; it does not alter established identities, the published snapshot indexes, or previously committed support states.

Unloading a specialty removes it from the resident working set but retains all identities, dependency records, and support states in the persistent store (snapshot plus overlay). Previously established knowledge is never lost by unloading.

Specialty manifests are versioned and referenced by the knowledge snapshot. Loading is charged against the specialty and index-probe budgets.

## 9. SQLite schema, indexes, and migration contracts

The persistent store consists of an immutable prepared-knowledge database (or versioned set) plus a transactional overlay database. Required tables in the prepared snapshot include:

- `relations`: identity, type, specialty, version.
- `support_sets`: support_set_id, conclusion_id, premise_ids (or equivalent normalized form).
- `forward_deps`: conclusion_id, supporter_id (or support_set_id).
- `reverse_deps`: supporter_id, conclusion_id.

The overlay contains:

- `overlay_support_status`: relation_id, current_status, turn_id, sequence.
- `pending_frontier`: turn_id, last_sequence, frontier_identity, inference_status.
- `support_history`: relation_id, from_status, to_status, turn_id, sequence.
- Conversational assertions and inquiry records as required.

Indexes exist on identity columns and on the dependency foreign keys in both stores. All ordinary-turn queries use these indexes; no full-table scans are permitted under BREC.

Schema migrations are versioned, forward-only within a snapshot lineage, and recorded in a `schema_version` table. A published knowledge snapshot is immutable; revisions produce a new snapshot version. Overlay schema changes are independent and do not require snapshot republishing.

## 10. Interaction with structured log and recovery checkpoints

The persistent structured log required by Execution Visibility records consequential decisions, resource counters, errors, and recovery evidence. Log records reference relation identities, frontier identities, and turn identifiers; they do not duplicate dependency graphs.

Recovery checkpoints and log writes that must be durable occur inside or immediately after the storage transactions that advance the frontier in the overlay. They are charged to the persistence-I/O budget and must not create unnecessary disk overhead beyond that budget. Non-durable operational status messages are not written to the structured log.

Checkpoint or log-write failure follows the persistence-failure rules of Execution Visibility: no claim of durable reconciliation, in-memory retention where possible, independent diagnostic channel, and recovery only from the last verified durable checkpoint.

## 11. Compliance

All storage operations comply with BREC resource budgets (index probes, candidate activation, specialty residency, persistence-I/O) and with Execution Visibility evidence requirements (RER references, recovery records, completeness flags). Independent verification uses the four-hop fixture and observable persistent state (snapshot plus overlay).

## 12. Status and next contracts

**APPROVED.** This specification is the third of the governing design deliverables and is now authoritative for persistent relational storage and dependency contracts. Implementation remains separately authorized.

Next (not authorized by this document):

1. Knowledge Preparation and Dictionaries specification.
2. Eight Component Contracts.
3. Independent Testbench.
4. Implementation authorization (separate).

Implementation remains separately authorized.
