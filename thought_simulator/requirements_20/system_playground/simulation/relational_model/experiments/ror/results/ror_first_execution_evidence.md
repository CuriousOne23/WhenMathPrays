# ROR First Experimental Execution Evidence

**Status:** EXECUTED under explicit authorization by CuriousOne23 and Copilot  
**Date:** 2026-12-31  
**Baseline:** Stage B closeout, commit `0946303e7862b71f115f3dce56f945d9fb3ffc61`  
**Runner:** `experiments/ror/run_first_execution.py`  
**Scope:** Fixture A and Fixture B, each run independently against an assertion-only baseline.  
**Not covered:** Stage 4 optimization, Path A integration, A3, A4.

## 1. What was authorized

- Execute approved Fixture A.
- Execute approved Fixture B.
- Assertion-only comparisons.
- Record and classify results.

A failure in one scenario would not have suppressed the other. Both produced results.

## 2. Scenario A — Resource availability

Prepared records and rules were those of Fixture A. No book-specific rule was added to the engine.

| Check | Result |
|---|---|
| Prepared store unchanged by online retrieval | Yes |
| Retrieval coverage | verified, from the declared population |
| containment(book, car) | Derived; supports R1 and R2 preserved |
| location(book, home) | Derived |
| present_in(book, car) | Derived from containment alone |
| location(book, office) @ before 15:00 | Derived; interval bound from the transport record |
| available(book, meeting) | Derived |
| Initial objective | satisfied |
| After transport withdrawal only | blocked; available became neither |
| Presence after transport withdrawal | supported |
| Arrival after transport withdrawal | unsupported |
| Base transport after branch discard | supported |
| Remedy | condition, dependency, assumptions, would_satisfy=true; minimality_claimed=false |
| Assertion-only baseline | blocked |

Classification: the ROR arm produced a justified availability derivation the baseline could not produce, and re-evaluated correctly when transport was withdrawn.

Limitations recorded, not repaired:

- The engine did not compare 15:00 against an interval. The arrival temporal scope was bound from the prepared transport record's explicit interval.
- Pattern matching does not enforce temporal scope. The runner supplied the arrival record explicitly.

## 3. Scenario B — Task completion

Prepared records and rules were those of Fixture B. The deadline record was not treated as temporal evidence.

| Check | Result |
|---|---|
| Prepared store unchanged by online retrieval | Yes |
| Retrieval coverage | verified, from the declared population |
| ready(task) | Derived from prerequisite and assignment |
| completable(task) | Derived from ready and completable_before |
| Initial objective | satisfied |
| Assignment withdrawn only | blocked; assigned and ready became neither; completable_before remained supported |
| Explicit contradiction added | unsatisfied |
| Assigned evidence after contradiction | both |
| Causal reuse | ready content used in the completable evaluation; withdrawing assignment made ready and completable unsupported and changed the objective from satisfied to blocked |
| Remedy | four evidence elements present; minimality_claimed=false |
| Assertion-only baseline | blocked |

Classification: the same machinery distinguished withdrawal from contradiction and showed causal reuse. The baseline could not derive readiness or completability.

Limitation recorded, not repaired:

- The contradictory record was added while the positive assignment remained supported, so the state is both rather than explicitly_contradicted alone. The objective was still unsatisfied, which is the required mapping.

## 4. Comparison

| Question | A | B |
|---|---|---|
| Objective unavailable to the baseline? | Yes. Baseline blocked; ROR satisfied. | Yes. Baseline blocked; ROR satisfied. |
| Conclusions justified and traceable? | Yes. Support ids preserved, including both transitive containment records. | Yes. Ready and completable retain their antecedent ids. |
| Changing conditions re-evaluated? | Transport withdrawal blocked availability; presence remained. | Withdrawal blocked; contradiction unsatisfied. |
| Causal contribution? | Arrival depended on transport and fell with it. | Ready, established for the prerequisite check, changed the later completability result when its support was withdrawn. |
| Prepared-store boundary respected? | Store unchanged. | Store unchanged. |

## 5. What this does and does not establish

This establishes that, on these two approved fixtures, the Stage B machinery can:

- derive an objective the assertion-only baseline cannot establish;
- re-evaluate under withdrawal and contradiction;
- keep hypothetical changes off the base and the prepared store;
- reuse an established relational object so that withdrawing its support changes a later objective;
- report a remedy with the four required elements and without a minimality claim.

This does not establish generality, cognitive validity, interval reasoning, remedy search, or performance. Stage 4, Path A integration, A3, and A4 remain unauthorized.
