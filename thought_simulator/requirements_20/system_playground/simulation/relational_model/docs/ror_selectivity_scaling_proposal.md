# ROR Selectivity and Scaling Characterization

**Status:** PROPOSED — revised for authorization decision  
**Date:** 2027-01-01  
**Track:** A — Engineering efficiency  
**Collaborators:** CuriousOne23, Copilot, Grok  
**Baseline:** ROR first execution, closed and accepted. Closeout: `docs/ror_first_execution_closeout.md`  
**Scope:** Characterize the existing ROR machine. No new reasoning capability.  
**Authorization:** Documentation only. Experimental execution is not authorized.
**Revision:** Three protocol clarifications. Counts are separated. Multi-hop selection is specified. The retrieval bound is recorded per configuration.  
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

The harness does not receive a preselected list of relevant record ids, and it does not receive the expected derivation chain.

Initial keys come from the objective’s participants and relation. The harness queries the declared indexes with those keys. Candidates for a step are the records those queries return.

### Multi-hop selection

A later hop may depend on an intermediate record whose participants do not appear in the original objective. Selection proceeds only from what the previous hop established:

1. Query with the objective’s own participants and relation.
2. For each candidate returned and used, form the next keys from that record’s participants and relation.
3. Query again. The new candidates are eligible for the next hop.
4. Stop at a declared hop limit, or when a query returns no new candidates, or when the retrieval bound truncates the query.

The harness does not insert the expected intermediate. If the chain cannot be reached by this walk, the run records the hop at which selection stopped and the oracle fails. That is a result.

### Retrieval bound

Every configuration records its declared retrieval bound before the run. The bound is a maximum number of records returned per query.

In Dimension A the bound is fixed. In Dimension B the bound is set at least as large as the relevant set for that configuration, or the run reports incomplete selection and does not treat truncation as successful scaling.

A query that meets the bound records `truncated=true` and does not scan the remainder.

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

Four counts are recorded separately. None of them is a substitute for another.

| Count | What it is |
|---|---|
| Index entries inspected | Entries the index walk touched to answer the query, including entries that yielded no returned record. |
| Records returned | Records the query handed back, after the retrieval bound. |
| Candidates evaluated | Returned records that were tested against a rule pattern. |
| Records used | Records that appear in the support ids of a derived conclusion. |

A low used-count does not imply cheap selection. Index entries inspected and candidates evaluated are the selectivity evidence.

Primary, instrumented:

- Objective status against the oracle.
- Support ids against the oracle.
- The four counts above, per hop and in total.
- Retrieval count, hop count, declared bound, and whether any query was truncated.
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
