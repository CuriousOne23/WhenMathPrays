# ROR Selectivity and Scaling Characterization

**Status:** PROPOSED — authorization pending  
**Date:** 2027-01-01  
**Track:** A — Engineering efficiency  
**Collaborators:** CuriousOne23, Copilot, Grok  
**Baseline:** ROR first execution, closed and accepted. Closeout: `docs/ror_first_execution_closeout.md`  
**Scope:** Characterize the existing ROR machine. No new reasoning capability.  
**Authorization:** Documentation only. Experimental execution is not authorized.  
**Boundaries:** Stage 4 optimization not authorized. Path A integration not authorized. A3 paused. A4 unauthorized. No engine optimization. No neural comparison. No phone-class hardware.

## 1. Purpose

Determine whether the computational cost of the current ROR machine tracks relevant relational knowledge or the total prepared store, and whether that cost grows with the complexity of the relevant set.

This is an efficiency characterization. It does not claim a new cognitive principle, architectural novelty, or an advantage over other systems.

## 2. Claim under test

Online work — records examined, retrieval time, and reasoning time — is governed primarily by the relevant set rather than by the size of the prepared store.

A failure of this claim identifies a bottleneck. It does not end the engineering ambition.

## 3. What this proposal does not claim

- That TS has a fundamentally different reasoning architecture.
- That earlier symbolic systems failed to provide relevance-directed reasoning.
- That ROR is more efficient than existing symbolic or neural systems.
- That a flat curve establishes AI-comparable reasoning.
- That the cost of cognition is described.

## 4. Machinery

Existing ROR engine and prepared store. The harness may build declared indexes on participant, relation type, and dependency. It may expose counters if they are absent.

It may not add reasoning rules to the engine, change derivation semantics, or optimize the engine.

## 5. Selection rule

The harness does not receive a preselected list of relevant record ids.

From the objective’s participants and relation, the harness forms selection keys and queries the declared indexes. Candidates for a conditional step are the records those queries return. The selection rule is recorded with the run.

If a query returns more than a declared bound, the run records incomplete selection and does not scan the remainder. That bound is part of the experiment.

Distractors share index keys with relevant records. An exact-key lookup over a unique key is not a selectivity test.

## 6. Workload

### Dimension A — prepared-world size

Relevant core fixed: one objective, fixed derivation depth, fixed relevant records. Distractors grow through 10², 10³, 10⁴, and 10⁵ records. Total store is the independent variable.

### Dimension B — relevant complexity

Total store fixed at the largest size Dimension A can publish on the test laptop. Relevant set grows through 10, 100, and 1,000 relationships, with increasing depth and branching. Distractors fill the remainder so the total stays constant. If 1,000 cannot be published, the largest achieved size is the result.

### Controls

- Non-selective control: same objectives, retrieval forced over the full store.
- Assertion-only control: same relevant core, no conditional rules. Utility contrast only.

## 7. Correctness oracle

Generated with the fixture, not by inspection.

For each run the oracle states: expected objective status, expected support ids for each derived record, expected status after withdrawal of one named support, and expected refusal or incompleteness when the relevant record is absent.

A run whose oracle cannot be checked is an experimental failure, not an architectural result.

## 8. Measurements

Primary, instrumented:

- Objective status against the oracle.
- Support ids against the oracle.
- Records returned, records examined, records used.
- Retrieval count and whether selection was truncated.
- Refusal and incomplete-retrieval events.

Secondary, hardware, labeled as such:

- Retrieval time and reasoning time, reported separately.
- Peak memory.
- Offline publish and index time, reported separately from online time.
- Median of repeated runs. Single-run wall time is not a result.

Energy is not metered. No energy claim is made.

## 9. Success and failure

### Successful experiment

Both dimensions produce a curve. Oracle checks pass or fail cleanly. The report states whether records-examined tracked the relevant set, the total store, or the relevant complexity. Flat and steep are both successful experiments.

### Failed experiment

Any of: oracle cannot be checked; harness supplied relevant ids; selection rule is not inspectable; offline and online costs are mixed; a complete-scope claim is emitted without derived coverage.

### Architectural bottleneck, not experimental failure

Online cost grows with the store, or stays flat only because the query could not have selected the relevant set. Both are reported as bottlenecks.

## 10. Stopping conditions

Stop and report, do not retune, if:

- The store cannot be published at the next stepped size.
- Selection truncates on every run because the declared bound is below the relevant set.
- The oracle and the engine disagree on provenance for the fixed relevant core.
- A run mutates the prepared store.

Stopping is a result. It is not grounds for an engine change inside this proposal.

## 11. Lifecycle

| Stage | Status |
|---|---|
| Proposal and scope | This document |
| Claims and evidence requirements | Sections 2, 7, 8 |
| Approval | Pending |
| Execution record | Not started. Intended path: `experiments/ror/results/` |
| Closeout | Not started |

## 12. Out of scope

Remedy search. Rule discovery. Truth Basins and Inquiry Basins. Optimization. Path A integration. A3 and A4. Neural or planner baselines. Phone-class hardware. Any claim that a bottleneck ends the ambition, or that a flat curve establishes a new principle.
