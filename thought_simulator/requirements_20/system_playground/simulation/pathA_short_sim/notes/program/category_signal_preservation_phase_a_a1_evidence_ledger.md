# Phase A A1 Evidence Ledger: Category Signal Preservation and Downstream Participation

**Status:** A1 read-only evidence record; awaiting research review. A2 not yet performed. A3/A4 not authorized.  
**Scope:** Existing Path A short simulator, qualified baseline characterization traces, current implementation and non-normative program contracts.  
**Governance:** November Category Selection HOLD preserved. No simulator, normative requirement, or experimental changes.  
**Attribution:** CuriousOne23, Copilot; for review with Grok.

## 1. Research question and claim discipline

Does independently supported non-top category evidence survive into and influence S2M admission, rather than merely remain in a stored distribution? The Phase A protocol defines H1 as independent non-top participation with an observed effect not explained by top category alone; H2 as singular reduction supported by sufficient observations excluding such effects within the tested scope; H3 as insufficient observability. A1 does **not** classify H1/H2 operationally. Mark evidence as **observed trace**, **inspected code**, **program contract**, or **unresolved**.

Authority: `notes/program/category_signal_preservation_phase_a_protocol.md`, lines 1–38; SHA-256 `9ce3865b112a16beb17bf822f08b230cbca6fc91475b8f606fc27645054908c8`.

## 2. Provenance and inventory

- Session: `local_characterization/sessions/category_supported_admission_baseline_qualified/runs/` under `thought_simulator/requirements_20/system_playground/simulation/pathA_short_sim/`.
- Four qualified artifacts, each named `00000N__infra_smoke__1.0.tschar.json` for N=1..4. Recorded schema `ts.characterization.run` version `1.0`, characterization `infra_smoke` version `1.0`; execution succeeded. LA read-only batch #48 returned 4/4 complete, no truncation.
- Existing `local_characterization/sessions/` inventory contained 27 directories; this ledger analyzes only the four qualified baseline traces and inspected code. Do **not** interpret the session count as exhaustive evidence for H1/H2.
- Baseline authority: `notes/program/category_supported_admission_characterization.md`, lines 86–125; SHA-256 `681cb67adb1815db601c47c0dad3e3048070b79634bbfe51c579fc222e04a757`.
- Source result identifiers for verification: LA #48 qualified trace batch; LA #49 contract inspection; #50 `s2m/loop.py`; #51 `s2m/legitimate.py`, `record.py`, `propose.py`; #53 `primitives_pathA_short.py`; #54 Phase A protocol and index; #55 directory inventory.

## 3. Qualified trace evidence (observed artifacts)

| Run | Fixture / baseline condition | Distribution and category fields | Downstream record | A1 limit |
|---|---|---|---|---|
| `000001` | “The book is on the table.” / expected admission | `top_category=physical`; top probability `0.26974629435004127`; seven other categories `0.1043219579499941` each | Physical candidates legitimized; extensions written | Non-top values stored, no independent effect demonstrated |
| `000002` | “Where is the book?” / non-admission | `top_category=perspectival`; top `0.31090105669062545`; seven others `0.09844270618705352` each | Mental and physical candidates `candidate_unselected` | Non-top values do not establish participation |
| `000003` | “Where is the book?” / admission followed by refusal | `top_category=perspectival`; top `0.31090105669062545`; seven others `0.09844270618705352` each | Perspectival candidate refused; no extension | Admission and legitimation are distinct |
| `000004` | “The sky is blue.” / no usable cue | `top_category=null`; eight categories `0.125` each | Candidates unselected; default-only, no extension | Uniform stored distribution is not admission evidence |

In these four traces, `entropy` and `top_vs_second_margin` were unavailable. Their absence is a measurement limitation, not evidence that category differences do not exist. Artifact-specific hashes were returned in LA #48 and should be retained with any future formal provenance export.

## 4. Field-by-field stage trace

| Stage | Field / mechanism | Retained | Received or consumed | Behaviorally influential evidence | Basis |
|---|---|---|---|---|---|
| ISc generation | Category scores, softmax distribution, cue hits | Yes, `category_weighted_distribution` | Scoring uses features and cue indicator | Distribution influences calculated `top_category` by construction; this is code logic, not evidence of independent non-top admission | `primitives_pathA_short.py` lines 635–715, LA #53 |
| ISc summary | `top_category`, `category_confidence`, rationale, provenance | Yes | Top selected from sorted distribution, nullified when no cue | Top choice is an implemented summary | Same, lines 688–716 |
| TPU commit | `TP.semantic.isc_category_result` | Full distribution, cue, top, confidence, rationale, provenance | Commit gated by `enable_category_selection` and absent existing field | No independent admission decision at this stage | Same, lines 729–755 |
| S2M proposal | Structural endpoints and association majors | Candidate proposals | `propose(seed)` | No category probability read in inspected proposal function | `s2m/propose.py` lines 6–38, LA #51 |
| S2M selection | `top_category`, `category_cue`, `selected_space` | Selected space and trace | Top preferred when it is in active space and proposal majors; otherwise cue-matching majors | **Code-level** gating uses top or cue, not non-top probabilities | `s2m/loop.py` lines 28–63, LA #50 |
| Legitimation | Selected candidates, active space, structural relation | Legitimated relations | Membership and licensed tuple checks | No direct category distribution read in inspected function | `s2m/legitimate.py` lines 21–54, LA #51 |
| S2M record | `category_result`, candidate states, meaning relations | Entire category result preserved in record | Used to construct record and cue/provenance display | Retention alone does not demonstrate a decision effect | `s2m/record.py` lines 61–85, LA #51 |

**Negative code observation:** `category_weighted_distribution` had zero textual matches in `s2m/loop.py` (complete search, LA #50). This is specific to that inspected file, not proof of absence in all possible consumers.

## 5. Contracts versus observations

- **Program contract:** `category_selection_program_reference.md` describes cue extraction, candidate categories, scoring, normalized distribution, top selection, TPU commitment, and downstream read-only S2M consumption (notably lines 339–348). It is a bounded realization contract, not a new runtime test.
- **Historical qualified baseline:** `category_supported_admission_characterization.md` records four cases and explicitly concludes **local** admission adequacy only; it does not claim broader S2M adequacy (lines 119–125).
- **Observed traces:** Show distributions and candidate outcomes in four recorded runs; they do not isolate a non-top effect while holding top and cues fixed.
- **Inspected implementation:** Shows the distribution is retained at commitment and record output while the inspected admission decision uses top/cues. This identifies a reduction boundary in current code, not an experimentally observed causal exclusion across all settings.

## 6. H1 criterion evidence matrix (A1, not A2 verdict)

| Criterion | Evidence | A1 status |
|---|---|---|
| Independently supported non-top signal | Non-top probability entries exist, but the four baseline fixtures do not independently qualify their support | **Unresolved** |
| Survival into admission input | Full distribution committed to TP and passed as `category_result` | **Retained/available**, not shown consumed for decision |
| Observed non-top admission effect | No isolated trace comparison showing such an effect | **Not observed in selected traces** |
| Effect not explained by top alone | No controlled top-held-constant contrast | **Unresolved** |
| Evidence for singular reduction | Explicit top/cue selection in inspected `loop.py`; no distribution reference there | **Implementation-boundary evidence**, not sufficient A2 operational verdict |

## 7. Competing explanations and gaps

1. The distribution is intentionally retained for observability or future consumers but currently unused by S2M admission.
2. `category_cue` can admit multiple majors in the fallback branch, but this is cue participation, not demonstrated independent participation of non-top probability values.
3. Different category distributions can affect which category becomes top upstream. That indirect top-mediated effect is not independent non-top downstream participation.
4. Existing four traces lack controlled contrasts separating non-top distribution values from top and cue values.
5. Additional consumers, replay paths, or historical runs might expose other behavior; this A1 subset does not establish their absence.
6. Replay determinism was described in program references but not independently rerun in this A1 inspection.

## 8. Questions for A2 review

- Does the current evidence warrant H3 at the operational-outcome level, while separately recording the demonstrated local code-level reduction?
- Which existing historical traces, if any, contain independently qualified non-top evidence and a comparable admission decision?
- Can a top- and cue-matched contrast be found in existing records without violating the November HOLD?
- Is the intended scope limited to S2M admission, or must any additional downstream consumer be audited before A2?

## 9. Status and boundaries

**A1 ledger prepared for review, not final closeout.** No new experiment was run, no source code or normative document changed, and no H1/H2 operational classification is claimed. A2 requires explicit review of the retained-versus-influential distinction. A3/A4 remain unauthorized. Update the category-selection navigation index only after review confirms the ledger's location and status.

## 10. Supplementary A1 code-path verification (2026-12-31)

Status: A1 remains OPEN pending provenance review and formal closeout. IdOB `idob/experimental_meaning.py` lines 6-17 delegates to `s2m.loop.apply` without reading probabilities. The complete `s2m/loop.py` (lines 20-100) reads `category_cue` and `top_category`, selects by major membership, calls legitimation, then passes the full result to the record; it does not directly read non-top probability values. `s2m/write.py` lines 4-18 writes already-legitimized relations without reading the distribution. Verified by LA reads 013-015; no inference is made about uninspected paths.

Competing explanations and controls: deliberate top/cue reduction; cue membership rather than probability; softmax mass retained without an admission threshold; licensed-tuple and candidate-inventory restrictions; or an uninspected consumer. Future contrasts must hold top category, cue membership/provenance, active/selected space, licensed tuples, seed relations, and candidate availability fixed. Verify seed `selection_cues` separately. The four traces do not isolate a non-top effect; absent entropy and margin are measurement gaps.

Interpretation boundary: Preserved distribution does not establish independent downstream consumption or influence. This is a bounded code-path finding, neither H1 nor global H2. A diagnostic variant changing admission would establish only feasibility or utility of the modified realization, not behavior of the existing instrument. No new experiment or code modification is authorized; H1/H2/H3 interpretation belongs to A2.

## 11. Formal A1 closeout (2026-12-31)

**Disposition: CLOSED - BOUNDED OBSERVATIONAL FINDING.** This closeout supersedes earlier A1 OPEN/awaiting-review status statements in this ledger, without changing their historical evidence. Grok independently reviewed the revised ledger, protocol, and index on main and found the supplementary code verification, competing explanations, controls, and claim limits consistent with the intended boundary. The recorded provenance and code references support the following bounded finding; the review is not a new trace execution.

The current Path A short-simulator realization generates and preserves multi-category evidence. Within the inspected S2M admission path (`s2m/loop.py`, `s2m/legitimate.py`, `s2m/write.py`, and `idob/experimental_meaning.py` delegation), independent consumption of non-top category probabilities has not been demonstrated. The four qualified traces do not isolate an independent non-top admission effect. This is a bounded preservation-versus-participation finding, not proof of H1 or of H2 across the complete implementation. The present evidence cannot discriminate H1 from H2 at the broader Phase A level; this **H3 evidence state is carried forward for A2 interpretation**, not declared as a completed A2 verdict. Uninspected consumers and uncontrolled comparisons remain limitations.

**Next gate:** A2 interpretation is pending as a distinct record. A3/A4 and diagnostic variants remain unauthorized; November Category Selection HOLD remains in force. No new experiment, runtime modification, or normative change is implied by A1 closeout.
