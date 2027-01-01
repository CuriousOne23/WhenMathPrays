# Category Selection Document Family Index

**Document:** notes/program/category_selection_index.md  
**Status:** Navigation/governance index (non-normative).  
**Purpose:** Decide which category-selection document(s) to open for a specific question.

## How to use this index

Use this page to route questions by document role and authority.

- Open **normative requirements** for authoritative behavior/ownership/path rules.
- Open **program/research/reference docs** for category-selection design, implementation scope, and characterization method.
- Open **observation docs** for empirical records and experiment outcomes.
- Open **executable programs** below for the operator entry and characterization library. Operator how-to for `run_examples.py` lives in [../../user_guide.md](../../user_guide.md); this index does not repeat it.

This index is intentionally brief and does not duplicate technical detail from the linked documents.

**Downstream S2M traversal:** Questions about IdOB traversal, evidence-to-candidate correspondence, or the mechanical chain from structure through legal candidates to directional discrimination are now owned by the S2M family. Open [s2m_index.md](s2m_index.md) and [s2m_idob_traversal_proposal.md](s2m_idob_traversal_proposal.md). Category Selection remains the characterization and cue-source family; it is not the traversal mechanism.

## Governance rule

This is the authoritative navigation index for the category-selection document family.

Each family document should declare:

- what it is (role),
- authority/status,
- when it should be consulted,
- direct dependencies/successors.

New category-selection/characterization documents should be registered here.

## Finding-routing rule

Route findings by information type and document authority:

- Characterization-method or verification lessons → [category_selection_characterization_reference.md](category_selection_characterization_reference.md)
- Empirical category-selection findings → [category_selection_observation.md](category_selection_observation.md)
- Category-supported admission baseline findings/qualification outcomes → [category_supported_admission_characterization.md](category_supported_admission_characterization.md)
- New research questions or proposed investigations → [category_selection_research_plan.md](category_selection_research_plan.md)
- Stage 1 readiness / capability map → [category_selection_characterization_readiness_audit.md](category_selection_characterization_readiness_audit.md)
- Stage 2 axis and coverage decisions → [category_selection_stage2_axis_and_coverage_reference.md](category_selection_stage2_axis_and_coverage_reference.md)
- Controlled experimental palette design → [category_selection_controlled_palette_v1.md](category_selection_controlled_palette_v1.md)
- Stage 7 formal campaign specification → [category_selection_stage7_batch1_4a_campaign.md](category_selection_stage7_batch1_4a_campaign.md)
- Palette v1 characterization closeout → [category_selection_characterization_palette_v1_closeout.md](category_selection_characterization_palette_v1_closeout.md)
- Category-supported admission characterization → [category_supported_admission_characterization.md](category_supported_admission_characterization.md)
- Category Selection characterization program closeout → [category_selection_characterization_program_closeout.md](category_selection_characterization_program_closeout.md)
- Program-level measure of progress / thinking leverage criterion → [ts_program_principle.md](ts_program_principle.md)
- Durable realization/software contract conclusions → applicable program reference (for example [category_selection_program_reference.md](category_selection_program_reference.md))
- Path A entropy routing → [20.705_patha_pathb_flow.md](../../../../../20.705_patha_pathb_flow.md) (Path A entropy meaning/base and process-level ownership), [20.45_ts_isc_scoring.md](../../../../../20.45_ts_isc_scoring.md) (ISc entropy/ΔH mathematics), [category_selection_program_reference.md](category_selection_program_reference.md) (Category Selection realization/conformance status), then characterization/observation references in this index for measurement availability and empirical records
- IdOB traversal / evidence-to-candidate correspondence / directional discrimination → [s2m_idob_traversal_proposal.md](s2m_idob_traversal_proposal.md) via [s2m_index.md](s2m_index.md)
- Category Signal Preservation Phase A (A1 evidence / A2 interpretation / A3 design) → [category_signal_preservation_phase_a_a1_evidence_ledger.md](category_signal_preservation_phase_a_a1_evidence_ledger.md), [category_signal_preservation_phase_a_a2_interpretation.md](category_signal_preservation_phase_a_a2_interpretation.md), [category_signal_preservation_phase_a_a3_d1_scientific_proposal.md](category_signal_preservation_phase_a_a3_d1_scientific_proposal.md), [category_signal_preservation_phase_a_a3_d2_experimental_protocol.md](category_signal_preservation_phase_a_a3_d2_experimental_protocol.md), [category_signal_preservation_phase_a_a3_d3_instrumentation.md](category_signal_preservation_phase_a_a3_d3_instrumentation.md), [category_signal_preservation_phase_a_a3_d4_structural_characterization.md](category_signal_preservation_phase_a_a3_d4_structural_characterization.md), and [category_signal_preservation_phase_a_a3_d5_a4_execution_plan.md](category_signal_preservation_phase_a_a3_d5_a4_execution_plan.md)

Record each finding in the document that owns that information type. Do not duplicate the same finding across the family merely for convenience.

## Document family by role

### Architectural proposal

- [category_selection_proposal.md](category_selection_proposal.md)  
  **What it is:** Category-selection architecture proposal.  
  **Status/authority:** Draft/discussion design context (non-normative).  
  **Open when:** You need architectural intent, boundaries, and category-selection path framing.  
  **Relationship:** Conceptual predecessor to research/reference docs; aligned with S2M context and normative requirements.

### Research

- [category_selection_research_plan.md](category_selection_research_plan.md)  
  **What it is:** Research/experimental plan for the current cycle.  
  **Status/authority:** Non-normative research discipline.  
  **Open when:** You need characterization questions, experimental principles, or confidence/closeout criteria.  
  **Relationship:** Successor to prior observation cycle; upstream of implementation and observation recording.

- [category_selection_qualification_v1_checkpoint.md](category_selection_qualification_v1_checkpoint.md)  
  **What it is:** Qualification v1 research-status checkpoint and restart record.  
  **Status/authority:** Non-normative research checkpoint (not closeout).  
  **Open when:** You need the current Qualification v1 stopping point, open items, and exact restart question before further predicate research.  
  **Relationship:** Downstream of the current qualification mapping/observability sequence; companion to program reference and realization map. Not an architectural prerequisite for IdOB traversal.

- [category_selection_characterization_readiness_audit.md](category_selection_characterization_readiness_audit.md)  
  **What it is:** Factual Stage 1 capability map of the current realization (probe, control, measurement, and controlled-evolution readiness).  
  **Status/authority:** Non-normative inspection evidence.  
  **Open when:** You need the Stage 1 readiness verdict, the local source-support axis, or measurement qualification before formalizing experimental axes.  
  **Relationship:** Downstream of the research plan (8A/8B/13); owns the capability map; upstream of Stage 2 axis formalization.

- [category_selection_stage2_axis_and_coverage_reference.md](category_selection_stage2_axis_and_coverage_reference.md)  
  **What it is:** Stage 2 research-design record of candidate dimensions, classifications, minimum meaningful coverage, palette requirements, and coverage-gap conclusion.  
  **Status/authority:** Non-normative research-design record.  
  **Open when:** You need the minimum coverage set or the rationale for what the Stage 4 palette must express.  
  **Relationship:** Downstream of the readiness audit; upstream of Stage 4 palette construction; does not own empirical observations.

- [category_selection_controlled_palette_v1.md](category_selection_controlled_palette_v1.md)  
  **What it is:** Design record for the first-generation controlled experimental palette (canonical probes, source-composition contract, construction families, controls, and competition cases).  
  **Status/authority:** Implemented, configuration-verified, locally calibrated, and formally characterized through accepted Stage 7 Batches 1–4A; controlled palette design/reference remains non-normative.  
  **Open when:** You need the approved Palette v1 specification or the distinction between design and current implementation state.  
  **Relationship:** Downstream of Stage 2; upstream of Stage 7 formal campaign; does not own empirical observations.

- [category_selection_stage7_batch1_4a_campaign.md](category_selection_stage7_batch1_4a_campaign.md)  
  **What it is:** Frozen Stage 7 formal characterization campaign specification (Batches 1–4A execution matrix, stop conditions, measurement limits, and batch-by-batch authorization rule).  
  **Status/authority:** Non-normative campaign specification. Batches 1–4A accepted. Batch 4B and inventory composition deferred.  
  **Open when:** You need the exact cases, stop conditions, or authorization status for the first formal Palette v1 characterization campaign.  
  **Relationship:** Downstream of Palette v1 and Stage 2; upstream of formal Agent execution and observation recording; does not own empirical results.

- [category_selection_characterization_palette_v1_closeout.md](category_selection_characterization_palette_v1_closeout.md)  
  **What it is:** Campaign-level structural-confidence closeout after accepted Stage 7 Batches 1–4A. Records Section 13 decision B and the progression statement for continued downstream TS development.  
  **Status/authority:** Non-normative closeout record.  
  **Open when:** You need the structural-confidence conclusion, deferred-work list, or return conditions for Category Selection after Palette v1 characterization.  
  **Relationship:** Downstream of the Stage 7 campaign and observation record; owns the progression decision; does not alter historical experimental records.

- [category_supported_admission_characterization.md](category_supported_admission_characterization.md)  
  **What it is:** Agreed working specification for observational characterization of the existing category-supported admission mechanism.  
  **Status/authority:** Non-normative observational specification with recorded qualified four-case baseline execution and bounded local-adequacy closeout claim.  
  **Open when:** You need execution-qualification rules, bound baseline fixtures/artifacts, local-adequacy closeout scope, or the explicit non-claim on broader S2M adequacy.  
  **Relationship:** Downstream of Palette v1 closeout and the discovery that category-supported admission already exists in the realization; owns this baseline's qualification discipline and recorded results; does not redesign the mechanism.

- [category_selection_characterization_program_closeout.md](category_selection_characterization_program_closeout.md)  
  **What it is:** Program-level synthesis and closeout of the Category Selection characterization cycle.  
  **Status/authority:** Non-normative program closeout. Present cycle closed to HOLD at the characterized boundary.  
  **Open when:** You need the single consolidated record of what the characterization program established, what it did not establish, the S2M repercussion, why active work is on hold, and the demand-driven reopening conditions.  
  **Relationship:** Downstream of Palette v1 closeout and the admission characterization; owns the program-level status and scalability handoff; does not redesign mechanisms or claim global completeness.

### Current-realization mapping

- [category_selection_stage1_modification_map.md](category_selection_stage1_modification_map.md)  
  **What it is:** Stage-1 factual map of current software realization.  
  **Status/authority:** Non-normative implementation evidence map.  
  **Open when:** You need current code-path touchpoints, boundaries, or “what exists now” before edits.  
  **Relationship:** Bridge from research plan to software-reference contracts.

- [category_selection_framework_v1_realization_map.md](category_selection_framework_v1_realization_map.md)  
  **What it is:** Factual mapping of Framework v1 stages onto the current bounded Category Selection implementation.  
  **Status/authority:** Non-normative implementation evidence map.  
  **Open when:** You need stage-by-stage realization status (implemented/partial/absent/open) and first framework hole evidence without redefining behavior.  
  **Relationship:** Companion to the program reference. Program reference defines framework/realization contract boundaries; this map records factual current implementation mapping.

### Software references

- [category_selection_program_reference.md](category_selection_program_reference.md)  
  **What it is:** Bounded software-realization contract for category selection.  
  **Status/authority:** Draft implementation contract (realization-side).  
  **Open when:** You are implementing/reviewing category-selection mechanism behavior and realization outputs.  
  **Relationship:** Coordinated sibling of characterization reference; realization path only.

- [category_selection_characterization_reference.md](category_selection_characterization_reference.md)  
  **What it is:** Bounded software-reference contract for characterization infrastructure.  
  **Status/authority:** Draft implementation contract (characterization-side).  
  **Open when:** You are implementing/reviewing characterization invocation, dispatch, sessions, or artifact discipline.  
  **Relationship:** Coordinated sibling of program reference; observes/exercises realization, does not define meaning policy.

### Milestone closeout

- [category_selection_characterization_milestone1_closeout.md](category_selection_characterization_milestone1_closeout.md)  
  **What it is:** Verification/closeout record for Characterization Infrastructure Milestone 1.  
  **Status/authority:** Non-normative implementation evidence and milestone closeout.  
  **Open when:** You need to determine what characterization infrastructure was actually implemented and verified at Milestone 1.  
  **Relationship:** Downstream of the characterization/program references and upstream of substantive category-selection characterization experiments.

### Experiment execution control

- [category_selection_characterization_experiment_plan.md](category_selection_characterization_experiment_plan.md)  
  **What it is:** Controlled execution plan for characterization experiments with mandatory per-experiment review gates.  
  **Status/authority:** Non-normative campaign-execution control document.  
  **Open when:** You need to run characterization experiments sequentially without auto-advancing across experiment boundaries.  
  **Relationship:** Downstream of Milestone-1 closeout and upstream of experiment execution artifacts and observation reporting.

### Observation

- [category_selection_observation.md](category_selection_observation.md)  
  **What it is:** Category-selection empirical observation record containing accepted experimental outcomes and bounded observational interpretations.  
  **Status/authority:** Active observation record (non-normative).  
  **Open when:** You need recorded category-selection experiment outcomes and observational interpretations.  
  **Relationship:** Receives evidence from characterization runs/artifacts.

### Historical predecessor

- [category_structure_observation.md](category_structure_observation.md)  
  **What it is:** Completed prior observational cycle.  
  **Status/authority:** Historical observational record (non-normative).  
  **Open when:** You need prior-cycle findings that motivated the current category-selection program.  
  **Relationship:** Predecessor context for the current research plan.

### Related S2M authority/context

- [s2m_index.md](s2m_index.md)  
  **What it is:** Navigation index for the S2M document family.  
  **Status/authority:** Non-normative navigation.  
  **Open when:** You need to locate S2M conceptual or traversal research documents.  
  **Relationship:** Sibling index; owns traversal and relational-model navigation.

- [s2m_relational_proposal.md](s2m_relational_proposal.md)  
  **What it is:** Conceptual S2M model proposal. Now also contains the working formulation of meaning (research hypothesis): meaning is the contextually resolved relational structure that the current utterance, its qualifiers, available relational knowledge, applicable categories, and context make relevant.  
  **Status/authority:** Conceptual authority/context (non-normative requirements).  
  **Open when:** You need S2M conceptual terms/stage boundaries used by category-selection docs, or the present working formulation of M.  
  **Relationship:** Conceptual context for category-selection architecture framing. Refined by the IdOB traversal proposal.

- [s2m_idob_traversal_proposal.md](s2m_idob_traversal_proposal.md)  
  **What it is:** Research proposal for bounded IdOB traversal.  
  **Status/authority:** Research proposal (non-normative).  
  **Open when:** You need the mechanical chain from structure through legal candidates, correspondence, and directional discrimination.  
  **Relationship:** Downstream research authority for traversal. Category Selection supplies a possible cue source; it is not the traversal mechanism.

- [s2m_program_reference.md](s2m_program_reference.md)  
  **What it is:** S2M implementation contract/context.  
  **Status/authority:** Program reference for S2M realization boundaries.  
  **Open when:** You need S2M execution/contract context that category-selection work must respect.  
  **Relationship:** Program-context companion to the S2M relational proposal.

### Cross-program workflow guidance

- [ai_agent_workflow_guide.md](ai_agent_workflow_guide.md)  
  **What it is:** Reusable TS workflow guidance for dividing exploratory/research work and formal GitHub Agent execution work.  
  **Status/authority:** Active workflow guide (non-normative).  
  **Open when:** You need token-efficient execution contracts, escalation discipline, or division-of-labor guidance across TS work beyond Category Selection.  
  **Relationship:** Cross-program companion document; not a Category Selection empirical or mechanism authority.

- [ts_program_principle.md](ts_program_principle.md)  
  **What it is:** Program-level principle stating that TS progress is measured by demonstrated, identifiable, bounded thinking leverage.  
  **Status/authority:** Active program-level principle (non-normative).  
  **Open when:** You need the governing criterion for what counts as progress, how to bound claims, or how to decide whether a next step is justified.  
  **Relationship:** Cross-program companion; governs the research loop used by Category Selection, S2M, and later work; does not define mechanism behavior.

### Normative requirements

- [20.45_ts_isc_scoring.md](../../../../../20.45_ts_isc_scoring.md)  
  **Authority:** Normative ISc scoring behavior.  
  **Open when:** Question is about category-result scoring behavior/rules.  
  **Relationship:** Scoring authority used by category-selection realization.

- [20.105_tp_requirements.md](../../../../../20.105_tp_requirements.md)  
  **Authority:** Normative TP behavior/ownership.  
  **Open when:** Question is about TP envelope behavior, ownership, or commit boundaries.  
  **Relationship:** Defines TP behavioral constraints category-selection must follow.

- [20.116.010_tp_envelope_index.md](../../../../../20.116.010_tp_envelope_index.md)  
  **Authority:** Normative canonical TP path/index + root writer ownership.  
  **Open when:** Question is about canonical paths, envelope owners, or name separations.  
  **Relationship:** Index authority for TP field placement.

- [20.40.050_idob_prim.md](../../../../../20.40.050_idob_prim.md)  
  **Authority:** Normative IdOB behavior.  
  **Open when:** Question is about IdOB-side behavior and constraints.  
  **Relationship:** IdOB behavior authority used by downstream consumption boundaries.

### Phase A: Category Signal Preservation (current research)

- [category_signal_preservation_phase_a_protocol.md](category_signal_preservation_phase_a_protocol.md)  
  **What it is:** Governing protocol for Phase A A1/A2 (H1/H2/H3 definitions, gates, and boundaries).  
  **Status/authority:** Agreed research protocol (non-normative). A1 authorized read-only (A1 CLOSED); A2 interpretation CLOSED 2026-12-31 (H3; see A2 section 9); A3/A4 not authorized.  
  **Open when:** You need the research questions, epistemic separations, or authorization boundaries for Category Signal Preservation.  
  **Relationship:** Upstream of the A1 ledger and A2 interpretation.

- [category_signal_preservation_phase_a_a1_evidence_ledger.md](category_signal_preservation_phase_a_a1_evidence_ledger.md)  
  **What it is:** Authoritative A1 evidence ledger with formal closeout language and supplementary path verification.  
  **Status/authority:** A1 closed (bounded preservation-versus-participation finding). Non-normative evidence record.  
  **Open when:** You need the closed A1 observations, competing explanations, or claim limits before A2.  
  **Relationship:** Downstream of the protocol; upstream of A2 interpretation.

- [category_signal_preservation_phase_a_a2_interpretation.md](category_signal_preservation_phase_a_a2_interpretation.md)  
  **What it is:** A2 interpretation record evaluating closed A1 evidence against H1/H2/H3.  
  **Status/authority:** CLOSED 2026-12-31 — H3, insufficient discrimination at broader Phase A scope (formal closeout in section 9, which supersedes the earlier DRAFT FOR REVIEW status). Non-normative interpretation.  
  **Open when:** You need the draft H1/H2/H3 assessment, residual uncertainties, or reviewer questions.  
  **Relationship:** Downstream of the A1 ledger and protocol. Formal closeout recorded in section 9 (2026-12-31).

- A diagnostic non-top admission variant is not authorized. If later approved, it can characterize a modified realization only, not retrospectively establish existing behavior. November Category Selection HOLD remains unchanged. A3/A4 not authorized.

## Conceptual progression (consult sequence)

Typical progression for a new cycle:

`category_selection_proposal.md`  
→ `category_selection_research_plan.md`  
→ `category_selection_characterization_readiness_audit.md`  
→ `category_selection_stage2_axis_and_coverage_reference.md`  
→ `category_selection_controlled_palette_v1.md`  
→ `category_selection_stage7_batch1_4a_campaign.md`  
→ `category_selection_characterization_palette_v1_closeout.md`  
→ `category_supported_admission_characterization.md`  
→ `category_selection_characterization_program_closeout.md`  
→ `category_selection_stage1_modification_map.md`  
→ coordinated software references  
(`category_selection_program_reference.md` + `category_selection_characterization_reference.md`)  
→ Milestone-1 characterization implementation  
→ `category_selection_characterization_milestone1_closeout.md`  
→ `category_selection_characterization_experiment_plan.md`  
→ characterization runs  
→ `category_selection_observation.md`

At any step, open normative requirements for authoritative behavior/path/ownership questions. Open `ts_program_principle.md` when judging whether a step counts as progress. Open the program closeout for the consolidated status of the present characterization cycle. For IdOB traversal questions, open the S2M index.

## Characterization and experimentation programs

These are the executable surfaces that implement or exercise Category Selection characterization. They are not a second operator guide.

### Operator entry

- [run_examples.py](../../run_examples.py)  
  **What it is:** Operator entry for Path A short-sim examples, default category-selection observation cases, and opt-in characterization of one TS execution.  
  **Status/authority:** Live runner on `main`. `--enable-category-selection` is opt-in for the selected execution case. S2M blocks and observation cases are on by default (disable with `--no-s2m-seed` and `--no-category-observations`). `--execution-case` currently accepts only `sky_blue`. Milestone-1 characterization type is `infra_smoke`.  
  **Open when:** You need to run the simulator, the observation cases, or a characterization invocation.  
  **How to run:** [../../user_guide.md](../../user_guide.md) section 1, including the Characterization subsection. Do not treat this index as a command reference.

- [pathA_dbug.py](../../pathA_dbug.py)  
  **What it is:** Debugger, training, and teaching tool. Reads a `run.log` produced by `run_examples.py` and writes `debug_out.md`. It does not interpret `.tschar.json` characterization artifacts.  
  **Open when:** You need a teaching document from a logged run.  
  **How to run:** [../../user_guide.md](../../user_guide.md) section 1.

### Characterization package

Milestone-1 library used by `run_examples.py --characterize`. The dispatcher registry currently has one type: `infra_smoke` @ `1.0`.

- [characterization/__init__.py](../../characterization/__init__.py)  
  **What it is:** Package surface and `CharacterizationError` raised after CLI validation.

- [characterization/dispatcher.py](../../characterization/dispatcher.py)  
  **What it is:** Resolves a characterization type and requested version to a params resolver and runner.

- [characterization/infra_smoke.py](../../characterization/infra_smoke.py)  
  **What it is:** Milestone-1 `infra_smoke` collector. Records runtime observations from a normal TS result (`truth_relation`, primitive sequence, and present S2M/category fields) and marks `entropy` and `top_vs_second_margin` as `unavailable`. It is infrastructure/sanity characterization, not a substantive category-selection experiment.

- [characterization/artifacts.py](../../characterization/artifacts.py)  
  **What it is:** Success-only artifact envelope (`schema_id` `ts.characterization.run`) and persistence under `local_characterization/sessions/<session_id>/runs/<run_index>__<type>__<version>.tschar.json`. Canonical identity is `(session_id, run_index)`; a successful identity is not overwritten.

### Related replay checks

- [support/tools/characterization_artifact_replay.py](../../support/tools/characterization_artifact_replay.py)  
  **What it is:** Batch 3A verification of characterization artifact persistence (envelope, path formatting, identity conflict, and local-output boundary).

- [support/tools/s2m_category_selection_replay.py](../../support/tools/s2m_category_selection_replay.py)  
  **What it is:** Replay for category-cue scoring and S2M selection boundaries. Also reused as a scalability regression check when `run_scalability.py --run-regression` is set. Also listed under the S2M index.

## Extensibility

This family is extensible. Register new category-selection/characterization documents here. Traversal research is registered under the S2M index.

## Phase A A2 final status (2026-12-31; supersedes earlier DRAFT notes)

- [A2 interpretation and formal closeout](category_signal_preservation_phase_a_a2_interpretation.md), section 9: **CLOSED - H3, INSUFFICIENT DISCRIMINATION AT BROADER PHASE A SCOPE.** H1 not established; broader H2 not established; bounded inspected-path top/cue reduction retained. This is evidence-limited interpretation, not a new experiment.
- A1 remains CLOSED. A3/A4 and diagnostic variants remain NOT AUTHORIZED; November Category Selection HOLD unchanged.

- [category_signal_preservation_phase_a_a3_d1_scientific_proposal.md](category_signal_preservation_phase_a_a3_d1_scientific_proposal.md)  
  **What it is:** A3-D1 scientific proposal for M0/M1 diagnostic comparison (M2 feasibility gate).  
  **Status/authority:** DRAFT FOR REVIEW. Design only. A4 not authorized. Non-normative.  
  **Open when:** You need the scientific questions, competing explanations, or outcome-class information value for the proposed diagnostic comparison.  
  **Relationship:** Downstream of closed A1/A2; upstream of A3-D2 protocol.

- [category_signal_preservation_phase_a_a3_d2_experimental_protocol.md](category_signal_preservation_phase_a_a3_d2_experimental_protocol.md)  
  **What it is:** A3-D2 controlled experimental protocol for M0/M1 (fixed-space and mechanism-mediated contrasts; M2 feasibility gate).  
  **Status/authority:** DRAFT FOR REVIEW. Design only. A4 not authorized. Non-normative.  
  **Open when:** You need the exact fixture, control, mechanism, measurement, and outcome requirements for the proposed diagnostic comparison.  
  **Relationship:** Downstream of A3-D1; upstream of A3-D3–D5. A4 remains unauthorized.

## Phase A A3 design status (2026-12-31)

- A3-D1 and A3-D2 are DRAFT FOR REVIEW. Design only.  
- M0 and M1 are the executable arms under consideration. M2 is a conditional feasibility item, not an executable arm.  
- A4 remains NOT AUTHORIZED. November Category Selection HOLD remains unchanged. No simulator code or experiments have been changed.

- [category_signal_preservation_phase_a_a3_d3_instrumentation.md](category_signal_preservation_phase_a_a3_d3_instrumentation.md)  
  **What it is:** A3-D3 instrumentation specification (fields, evidence levels, direct vs mediated distinction).  
  **Status/authority:** DRAFT FOR REVIEW. Design only. A4 not authorized. Non-normative.  
  **Open when:** You need the exact evidence A4 must collect to distinguish retention, consumption, influence, and causal attribution.  
  **Relationship:** Downstream of D2; upstream of D4/D5.

- [category_signal_preservation_phase_a_a3_d4_structural_characterization.md](category_signal_preservation_phase_a_a3_d4_structural_characterization.md)  
  **What it is:** A3-D4 structural characterization framework (outcome-class interpretation; M2 deferred).  
  **Status/authority:** DRAFT FOR REVIEW. Design only. A4 not authorized. Non-normative.  
  **Open when:** You need how A4 results inform category-structure understanding without treating unfavorable results as structure identification.  
  **Relationship:** Downstream of D3; upstream of D5.

- [category_signal_preservation_phase_a_a3_d5_a4_execution_plan.md](category_signal_preservation_phase_a_a3_d5_a4_execution_plan.md)  
  **What it is:** A3-D5 A4 execution plan (fixtures, provisional M1 rule, OPEN decisions exposed).  
  **Status/authority:** DRAFT FOR REVIEW. Design only. A4 not authorized. Non-normative.  
  **Open when:** You need the execution plan that would allow A4 to run without inventing policy, once separately authorized.  
  **Relationship:** Downstream of D1–D4. A4 remains unauthorized.

## Phase A A3 design status (updated 2026-12-31, post-correction)

- A3-D1 through A3-D5 are DRAFT FOR REVIEW. Design only. Targeted corrections applied (independent legitimacy, M1 structural-block test, tightened causal attribution, significance/transferability gate).  
- M0 and M1 are the executable arms under consideration. M2 is deferred (feasibility conditions not met).  
- OPEN items that prevent A4 execution are labeled in D5 (proposed fixtures including held-out configurations, M1 threshold calibration, independent reference judgments). A significance and transferability gate must also be satisfied.  
- A4 remains NOT AUTHORIZED. November Category Selection HOLD remains unchanged. No simulator code or experiments have been changed.
