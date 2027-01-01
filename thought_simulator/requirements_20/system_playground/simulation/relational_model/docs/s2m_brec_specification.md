# S2M Bounded Relational Execution Contract (BREC)

**Status:** APPROVED — design contract accepted; no implementation authorized  
**Date:** 2027-01-01  
**Location:** `docs/s2m_brec_specification.md`  
**Scope:** Governing computational constraints for the first-order S2M conversational layer. Authoritative for resource budgets, scheduler decisions, dependency traversal, exhaustion behavior, and recovery invariants. Independent of conversational adequacy.

## 1. Purpose and authority

BREC establishes the enforceable bounds that keep ordinary conversational turns independent of total prepared store size \(N\). It is the single authority for:

- Fixed resource classes and per-turn quotas.
- Constant-time scheduler decisions and quota redistribution.
- Charging rules for dependency traversal and support-state evaluation.
- Behavior when any budget is exhausted.
- Crash-recovery and transactional inference invariants.

Execution Visibility (separate specification) owns the evidence format and replay requirements. Neither specification is the sole authority for the other’s claims. A runtime assertion such as `budget_compliant: true` is a claim; the independent testbench verifies it from recorded counters and observable state.

No implementation or experiment is authorized by this document.

## 2. Fundamental invariant

Let:

- \(N\) = total prepared relationships.
- \(B\) = maximum active relational candidates per ordinary turn.
- \(S\) = maximum resident specialty slices.
- \(K\) = maximum indexed probes per ordinary turn.
- \(D\) = maximum online relational expansion depth.

Initial engineering values (configurable, enforcement mandatory):

| Parameter | Initial value |
|-----------|---------------|
| \(B\)     | 512           |
| \(S\)     | 4             |
| \(K\)     | 32            |
| \(D\)     | 4             |

These values are starting points, not demonstrated capacities. Every expansion, probe, and propagation step consumes a finite budget. Limiting depth does not limit width; width is controlled by the candidate budget.

Provisional online complexity target (design target, not proven bound):

\[
T_{\text{turn}} = O(K \log N + B \log B)
\]

A weaker acceptable target is \(O(K \log N + B^2)\). Both require explicit data-structure justification. Language interpretation, response length, persistent-state updates, and specialty loading are accounted separately and must not conceal work outside these terms.

## 3. Resource classes and quotas

Resource classes are fixed. Each ordinary turn begins with the following candidate allocations (accounting units, not operation counts or wall-clock time):

| Activity                              | Candidate allocation |
|---------------------------------------|----------------------|
| Language interpretation               | 64                   |
| Objective and context retrieval       | 128                  |
| Relational inference                  | 192                  |
| Contradiction and alternative exploration | 64               |
| Continuity and recovery reserve       | 64                   |
| **Total**                             | **512**              |

Three independent budgets are maintained:

1. Active-relationship budget (candidate count \(\le B\)).
2. Execution-operation budget (probes, expansions, propagations).
3. Diagnostic-event budget (separate; owned jointly with Execution Visibility).

Unused candidate capacity may be redistributed only according to a predetermined, pure function of current counters and a static table. The redistribution mapping is:

- Fixed number of resource classes.
- No examination of pending requests.
- O(1) evaluation per decision.

The exact table is given in Appendix A. Its existence and purity are required by this contract.

## 4. Activation scheduler

The scheduler is the single gate for all online work. It is fixed-priority and quota-based. Policy is defined offline; the runtime executes it.

### 4.1 Request contents

Each request contains:

- Component identity.
- Requested resource type.
- Requested quantity.
- Priority class.
- Operation identifier.
- Estimated cost class.

### 4.2 Decision procedure (O(1))

1. Validate the request against schema.
2. Check the component’s residual quota.
3. Check the global residual budget.
4. Grant, refuse, or defer according to the static priority and redistribution table.
5. Record the decision (charged to the diagnostic budget).

No search among competing requests occurs during ordinary turns. Every component, including diagnostics, must obtain permission and consume the appropriate budget.

## 5. Incremental dependency architecture

Two indexes are required:

- Forward dependency index: relationships supporting a conclusion.
- Reverse dependency index: conclusions dependent on a particular relationship.

### 5.1 Invariants

- Dependency lookup is indexed.
- Every dependency edge has a persistent identity.
- Propagation consumes the inference budget.
- A relation is processed at most once per propagation episode unless its support state changes.
- Support-state recheck is charged to the inference budget and bounded by pagination.
- Cycles are detected and rejected by the authorized rule compiler unless a separately specified cycle-safe method exists.
- Incomplete propagation cannot be reported as completed revision.
- Alternative independent support must be evaluated before a conclusion is withdrawn.
- Enumeration of dependents uses bounded adjacency pagination and is resumable.

A relation may have many dependents. Locating the adjacency list is inexpensive; enumerating its contents is proportional to the number returned and is therefore paginated.

## 6. Transactional inference and crash recovery

A partially completed inference propagation must never leave persistent knowledge appearing fully reconciled.

Required behavior when the inference budget is exhausted mid-propagation:

- Preserve the original evidence change.
- Record which dependencies have been processed.
- Mark unresolved dependent conclusions as pending or potentially stale.
- Preserve the remaining propagation frontier identity.
- Resumption is idempotent and crash-recoverable.

The user may receive a qualified answer while reconciliation remains incomplete. The system must not silently treat potentially stale conclusions as fully supported.

Frontier identity and pending status are persistent. Exact storage layout is deferred to the relational storage specification, which must satisfy these invariants.

## 7. Exhaustion behavior

When any budget is exhausted:

- The exhaustion condition is recorded.
- Further expansion or detailed recording stops.
- Reserved accounting capacity continues to update cumulative counters.
- The turn summary reports the limitation (`budget_compliant: false` or equivalent, `inference_status: pending` when applicable).
- No silent discard of evidence or state occurs.

Specialty loading is transactional: prepare without altering active state, validate, then atomically activate. On failure the previous configuration remains authoritative. Eviction removes a specialty from active memory only; established identities persist.

## 8. Joint acceptance test (four-hop withdrawal)

The following fixture is the joint acceptance case for BREC and Execution Visibility.

### 8.1 Initial state

Support chain:

- R1 supports R2
- R2 supports R3
- R3 supports R4
- R4 supports R5

An independent support edge also exists: R_ind supports R3.

All five primary relations begin in supported epistemic status. Knowledge snapshot and dictionary versions are fixed and referenced.

### 8.2 Action

Withdraw R1.

### 8.3 Required results

**Correctness**

- R2 loses all support and changes to withdrawn (or equivalent unsupported status).
- R3 retains supported status because of independent support R_ind. Its effective support state does not change.
- R4 remains supported because its sole support R3 remains supported.
- R5 remains supported because its sole support R4 remains supported.
- Reverse-dependency lookup from R2 identifies R3. Because R3’s effective support state is unchanged, no support-state reevaluation is performed on R4 or R5.
- Propagation examines the reverse-dependency chain only as far as the first relation whose support state is unchanged.
- No unrelated relationships are examined.

**Boundedness**

- Scheduler grants and refusals stay within quotas.
- Index probes \(\le K\).
- Candidate peak \(\le B\).
- Dependency traversals and support rechecks are charged and bounded.
- Diagnostic events stay within the diagnostic budget.

**Visibility**

- The Relational Execution Record (RER) accurately reports activated relations, withdrawals, pending frontier (if any), budget counters, and completeness flags.
- `budget_compliant` and `replay_complete` are claims; the independent oracle verifies them from counters and observable persistent state.
- If diagnostic budget is exhausted, the summary still records the exhaustion flag and pending-frontier identity.

The testbench compares resulting persistent state against an independent expected-state oracle. The RER is evidence, not authority.

## 9. Status and next contracts

**APPROVED.** This specification is accepted as the governing computational contract for the first-order S2M layer. Design review passed. No implementation or experiment is authorized by this document.

Next (not authorized by this document):

1. Execution Visibility specification (RER schema, Turn Summary, Replay Journal, truncation semantics).
2. Relational storage and dependency specification (must satisfy the recovery and pagination invariants above).
3. Knowledge Preparation and Dictionaries specification (file inventory, formats, offline preparation, scalability, verification).
4. Review of the eight component contracts against BREC and Visibility.
5. Independent testbench.
6. Implementation authorization (separate).

Implementation remains separately authorized.

## Appendix A — Quota redistribution table

Redistribution is a pure function of residual quotas and the static tables below. No pending-request inspection occurs. Evaluation is O(1).

**Priority order** (preference when resources are contested; highest to lowest):

1. Relational inference
2. Objective and context retrieval
3. Contradiction and alternative exploration
4. Language interpretation
5. Continuity and recovery reserve

**Borrowing eligibility** (fixed donor order; any requesting class may draw unused capacity from these donors in the listed order):

1. Language interpretation
2. Objective and context retrieval
3. Contradiction and alternative exploration
4. Relational inference

The continuity/recovery reserve is never a donor. It may only be used by its own class or by explicit recovery operations. All other classes may borrow from any donor class that currently holds unused capacity, in the fixed donor order above.

**Redistribution rule** (applied once per decision):

- If the requesting component has residual quota ≥ requested quantity, grant from its own quota.
- Else borrowing is permitted only when the sum of eligible donor residual quotas, excluding the requesting class and the protected continuity/recovery reserve, is sufficient to cover the shortfall. In that case grant the shortfall by drawing from eligible donors in the fixed donor order until the shortfall is covered.
- Otherwise refuse or defer according to the component’s priority class.

Global residual capacity is not the grant condition; only eligible donor residual (excluding self and the protected reserve) is. All donor deductions and the recipient grant must be atomic. The mapping is fixed at five classes. No iteration beyond the constant number of classes is permitted. Exact residual counters are updated atomically with the grant. Highest-priority classes (including inference) may receive unused capacity from lower-priority donors; the reserve is protected from ordinary borrowing.

## Appendix B — Diagnostic-event budget interface

The diagnostic-event budget is defined jointly with the Execution Visibility specification. BREC requires only that:

- Its exhaustion is recorded in the always-written summary fields.
- Cumulative counters continue under reserved accounting capacity.
- Pending-frontier identity is among the fields written even after detailed recording stops.
