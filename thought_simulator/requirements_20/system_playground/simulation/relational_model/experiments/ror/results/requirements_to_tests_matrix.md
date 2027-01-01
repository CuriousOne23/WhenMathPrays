# Track A Requirements-to-Tests Matrix

**Verification command:** `python experiments/ror/test_selectivity_measurement.py`  
**Scope:** tiny fixtures only. No Dimension A/B execution.

| Req | Test | Expected | Actual | Result |
|-----|------|----------|--------|--------|
| R1 | positive multi-hop from retrieval | support chain ≥ 3, objective ok | derived_support_ids present, status ok | PASS |
| R1 | negative no engine-wide search | eligible ≤ returned + derived | eligible_count=7 under bound=2 | PASS |
| R2 | positive independent counts | used == \|support_ids\|, candidates ≤ returned | used=2 returned=8 inspected=9 | PASS |
| R2 | negative used not inflated | used ≪ distractor count | used size 2 vs 15 distractors | PASS |
| R3 | positive oracle matches fixture | status=satisfied, withdrawal blocked, missing refused | all clauses true, oracle_passed=True | PASS |
| R3 | negative missing conclusion fails | oracle_passed=False when intermediate removed | status=blocked, oracle_passed=False | PASS |
| R3 | negative withdrawal changes status | after withdrawal status=blocked | status_after_withdrawal=blocked | PASS |
| R4 | positive controls same objective | both controls receive identical objective_participants | matched; assertion-only refused | PASS |
| R4 | negative assertion-only cannot satisfy | objective_satisfied=False | False | PASS |
| R5 | static no engine modification | harness contains no engine/store class defs | none found | PASS |

**10/10 PASS.**  
No scaling experiments were executed.
