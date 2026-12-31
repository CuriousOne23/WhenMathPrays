# Phase A: Category Signal Preservation and Downstream Participation

**Status:** Agreed research protocol; A1 authorized for read-only characterization. A2 interpretation pending evidence. A3/A4 experimental progression not authorized by this document.
**Scope:** Existing TS Path A realization and recorded characterization artifacts. Non-normative research record.
**Decision:** CuriousOne23, Grok, and Copilot agreed to this protocol with the recorded-artifacts-first clarification. November Category Selection HOLD remains in force.

## Purpose and epistemic separation
Study whether evidence supporting more than one category survives downstream processing and participates in admission decisions. Keep distinct: the phenomenon under inquiry, the TS instrument, its current Path A model, and any proposed explanation. A result about Path A is not a claim about cognition.

## Questions and outcomes
- **H1: Independent non-top participation.** A non-top category signal must be independently supported, survive into the admission decision, and produce an observed effect that cannot be explained by the top category alone.
- **H2: Singular reduction.** Recorded evidence supports reduction to the dominant category for downstream decisions, with sufficient observation to exclude independent non-top effects within the tested scope.
- **H3: Insufficient observability.** Existing records cannot distinguish H1 and H2. Missing evidence is not evidence of absence.

For every finding classify separately: **observed**, **inferred under explicit assumptions**, or **unresolved**. Do not convert a source-code possibility into an observed runtime effect.

## A1: Read-only artifact-first trace (authorized)
1. Inventory existing `.tschar.json` traces and their provenance, selected run IDs, schema/version, and replay evidence. Do not fabricate or alter traces.
2. Inspect recorded proposal and `selection_state` fields, category distributions, `top_category`, admission results, and documented handoffs where present.
3. At each stage distinguish **retained**, **received/consumed**, and **behaviorally influential** information; identify where the record ends.
4. Read normative and program contracts to establish intended fields and ownership. Mark contract claims separately from observed trace claims.
5. Inspect code only to locate the implementation boundary, understand field production/consumption, and generate testable questions. Code-path existence does **not** establish operational participation.
6. Produce a source-linked evidence ledger including file/run identifiers, exact fields, relevant values, negative observations, gaps, and competing explanations.

## Mandatory A1-to-A2 gate
Do not evaluate H1/H2 as operational outcomes until recorded artifacts and contracts have been assessed for evidence distinguishing **stored information** from **downstream participation**. If the distinction is unobservable, carry H3 forward. A static code path or a retained distribution alone cannot pass this gate.

## A2: Evidence classification (not yet performed)
Assess H1/H2/H3 using the strengthened H1 criterion. For each candidate observation document independent non-top support, survival into admission, observed non-top effect, and the top-category-only alternative. Classify each as observed/inferred/unresolved and record contradictions. Write an explicit bounded outcome and limitations before deciding progression.

## A3/A4: Future progression gate
Only after A2 is written and reviewed may Jeff, Grok, and Copilot decide whether a substantial controlled experiment is warranted. H3 may motivate a reviewed proposal but authorizes no implementation. Preserve the November HOLD.

## Exclusions
No simulator or normative-requirement changes; no new fields or encodings; no entropy revisions; no composition mechanism; no new experiment execution; no fabricated outcomes; no cognition-level claims; no WMP review/release process for TS documents.

## Trace output
Create a separate A1 evidence ledger with: artifact/run provenance; field-by-field stage trace; contract/code distinction; H1 criterion evidence matrix; observability gaps; and questions for A2. Record both positive and negative results, without premature closeout.

## Existing-versus-diagnostic realization boundary (clarification, 2026-12-31)
A1 must verify the existing instrument using recorded artifacts and inspected source, distinguishing retention, direct consumption, decision effect, and causal attribution. A diagnostic variant that changes admission based on non-top probability would show only feasibility or utility of the modified realization, not that the existing short simulator already uses non-top mass. Such a contrast requires its own reviewed proposal, controlled protocol, and authorization after A2; it is not authorized by this clarification. Controls should include top category, cue membership/provenance, selected space, licensed inventory, seed relations, and candidate availability. A1 remains open until ledger provenance and path findings are reviewed; A2 alone classifies H1/H2/H3. November HOLD remains unchanged.
