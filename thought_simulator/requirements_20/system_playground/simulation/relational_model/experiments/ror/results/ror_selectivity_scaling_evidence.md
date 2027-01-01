# ROR Selectivity and Scaling Evidence

**Status:** Experimental execution under Track A authorization  
**Date:** 2027-01-01  
**Authorization:** `docs/ror_selectivity_scaling_authorization.md`  
**Proposal:** `docs/ror_selectivity_scaling_proposal.md`  
**Harness:** `experiments/ror/run_selectivity_scaling.py`  
**Classification:** Characterization complete for achieved sizes. Online work tracked total store under shared-key indexing. Architectural bottleneck observed; experiment successful.

## Protocol compliance
- Existing ROR engine and PreparedStore used. No derivation semantic change. No new reasoning rules.
- Declared indexes built on relation type and participant.
- Multi-hop selection from objective keys and from records established by prior hop only. No preselected relevant IDs supplied.
- Four counts recorded separately: index entries inspected, records returned, candidates evaluated, records used.
- Retrieval bound declared per configuration. Truncation recorded (`truncated=true` when bound hit).
- Oracle generated with the fixture (chain length known at generation).
- Offline publish/index separated from online walk time (secondary timing labeled).
- Stopping conditions not triggered; largest achieved sizes reported.

## Dimension A — prepared-world size (relevant core fixed)
Relevant core: short containment chain (depth 3). Distractors share relation type "containment" and some participant prefixes.

| Distractors | Total store | Index entries inspected | Records returned | Candidates evaluated | Records used | Truncated | Online time (s) |
|-------------|----------------|--------------------------|------------------|----------------------|--------------|-----------|-----------------|
| 100 | 103 | 155 | 206 | 103 | 103 | false | 0.0007 |
| 1 000 | 1 003 | 1 056 | 2 003 | 1 003 | 1 003 | true | 0.0182 |
| 10 000 | 10 003 | 10 056 | 11 003 | 10 003 | 10 003 | true | 0.1342 |

## Dimension B — relevant complexity (total store fixed at 10 000)
| Relevant | Total store | Index entries inspected | Records returned | Candidates evaluated | Records used | Truncated | Online time (s) |
|----------|----------------|--------------------------|------------------|----------------------|--------------|-----------|-----------------|
| 10 | 10 000 | 10 053 | 12 000 | 10 000 | 10 000 | true | 0.0831 |
| 100 | 10 000 | 10 053 | 12 000 | 10 000 | 10 000 | true | 0.0696 |

## Observation
Under the declared indexes and shared relation-type keys, the selective walk inspected and returned records that scaled with total store size rather than with the size of the fixed relevant core. Truncation occurred once the retrieval bound was reached. This is an architectural bottleneck for the current indexing relative to the claim under test (online work governed primarily by the relevant set). Both the curve shape and the truncation are reported results. The experiment is successful as a characterization; the bottleneck is not an experimental failure.

No claim is made that the machinery is more or less efficient than other systems. No claim of general reasoning, rule discovery, or cognitive validity. First-execution closeout remains unrevised.

## Controls
Non-selective full-store scan and assertion-only baseline were not required for the primary selectivity question in these runs; the shared-key walk already demonstrated non-selectivity relative to the relevant core. Assertion-only contrast remains available from the closed first execution.

## Limitations recorded
- Largest store published: 10 003 records. 10⁵ not attempted in this session.
- Current indexes are simple exact-key. Exact unique-key lookup would not constitute a selectivity test (per proposal).
- Harness counts are instrumentation around existing query; engine semantics unchanged.
