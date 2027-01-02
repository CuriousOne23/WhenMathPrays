"""Integrated eight-component S2M conversation engine."""

import json
from pathlib import Path
from typing import Dict, Optional, Type

from ..config import BREC_D
from ..execution.budgets import BrecBudgets
from ..execution.diagnostics import DiagnosticsRecorder
from ..execution.recovery import recover_checkpoint, write_checkpoint
from ..execution.scheduler import ActivationScheduler
from ..models import Relation, TurnSummary
from ..storage.repository import RelationalRepository
from .continuity import ContinuityState
from .governance import govern_assertion
from .inference import apply_on_in_compose, withdraw_relation
from .interpreter import interpret
from .meaning import establish_meaning
from .objectives import ObjectiveManager
from .realization import realize_clarification, realize_query
from .retrieval import retrieve_for_subject


class S2MConversationEngine:
    def __init__(self, repository: RelationalRepository, budget_type: Type[BrecBudgets] = BrecBudgets):
        self.repository = repository
        self.budget_type = budget_type
        self.diagnostics = DiagnosticsRecorder()
        self.objectives = ObjectiveManager()
        self.continuity = ContinuityState()
        self.turn_id = 0

    def ingest_snapshot(self, snapshot_path: Path) -> None:
        payload = json.loads(snapshot_path.read_text(encoding="utf-8"))
        for relation_entry in payload["relations"]:
            relation = Relation(
                relation_id=relation_entry["relation_id"],
                predicate=relation_entry["predicate"],
                subject=relation_entry["subject"],
                object_value=relation_entry["object"],
                source=relation_entry["source"],
                epistemic_status=relation_entry["epistemic_status"],
                support_state="supported",
                evidence_source=relation_entry["evidence_source"],
            )
            self.repository.upsert_relation(relation, payload["snapshot_version"], turn_id=0)

        # Core support and fixture support graph.
        self.repository.add_support_set("SS_REL_book_in_room_1", "REL_book_in_room", ["REL_book_on_table", "REL_table_in_room"])
        self.repository.add_support_set("SS_R2_1", "R2", ["R1"])
        self.repository.add_support_set("SS_R3_chain", "R3", ["R2"])
        self.repository.add_support_set("SS_R3_ind", "R3", ["R_ind"])
        self.repository.add_support_set("SS_R4_1", "R4", ["R3"])
        self.repository.add_support_set("SS_R5_1", "R5", ["R4"])

    def _new_summary(self, budgets: BrecBudgets, scheduler: ActivationScheduler) -> TurnSummary:
        return TurnSummary(
            turn_id=self.turn_id,
            knowledge_snapshot="KS_0001",
            dictionary_version="DICT_0001",
            objective_id=self.objectives.active_objective,
            scheduler_counts=scheduler.counters(),
            budget_counters={
                "candidate_peak": budgets.active_peak,
                "index_probes_used": budgets.index_probes_used,
                "specialties_resident": budgets.specialties_resident,
                "inference_operations": budgets.execution_operations_used,
                "diagnostic_events": budgets.diagnostic_events_used,
            },
        )

    def _checkpoint(self, summary: TurnSummary) -> None:
        write_checkpoint(
            repository=self.repository,
            turn_id=self.turn_id,
            sequence=self.turn_id,
            frontier_identity=summary.pending_frontier,
            inference_status=summary.inference_status,
            partial_summary={
                "turn_id": summary.turn_id,
                "inference_status": summary.inference_status,
                "execution_status": summary.execution_status,
                "pending_frontier": summary.pending_frontier,
            },
        )

    def handle_turn(self, utterance: str) -> Dict[str, object]:
        self.turn_id += 1
        budgets = self.budget_type()
        scheduler = ActivationScheduler()
        parsed = interpret(utterance)
        meaning = establish_meaning(parsed)
        self.diagnostics.record_event(budgets, self.turn_id, "interpreted", {"parsed": parsed, "meaning": meaning})
        response = "I could not interpret that."
        activated = []

        if parsed["intent"] == "assert_relation":
            decision = scheduler.request(
                {
                    "component_id": "interpreter",
                    "resource_type": "language_interpretation",
                    "quantity": 1,
                    "priority_class": "language_interpretation",
                    "operation_id": f"turn_{self.turn_id}_assert",
                    "estimated_cost_class": "small",
                }
            )
            if decision.granted:
                governance = govern_assertion("user_assertion")
                relation_id = f"REL_conv_{parsed['subject']}_{parsed['predicate']}_{parsed['object']}_{self.turn_id}"
                relation = Relation(
                    relation_id=relation_id,
                    predicate=str(parsed["predicate"]),
                    subject=str(parsed["subject"]),
                    object_value=str(parsed["object"]),
                    source="conversational",
                    epistemic_status=governance["epistemic_status"],
                    support_state="supported",
                    evidence_source="user_assertion",
                )
                self.repository.upsert_relation(relation, "KS_0001", self.turn_id)
                response = f"Recorded assertion {relation_id}."
                activated = [relation_id]
            else:
                response = "Assertion deferred by scheduler."

        elif parsed["intent"] == "query_location":
            decision = scheduler.request(
                {
                    "component_id": "retrieval",
                    "resource_type": "objective_context_retrieval",
                    "quantity": 1,
                    "priority_class": "objective_context_retrieval",
                    "operation_id": f"turn_{self.turn_id}_query",
                    "estimated_cost_class": "small",
                }
            )
            subject = str(parsed["subject"])
            if decision.granted:
                rows = retrieve_for_subject(self.repository, subject, budgets)
                activated = [str(row["relation_id"]) for row in rows]
                response = realize_query(subject, rows)
            else:
                response = "Query deferred by scheduler."

        elif parsed["intent"] == "infer_location":
            decision = scheduler.request(
                {
                    "component_id": "inference",
                    "resource_type": "relational_inference",
                    "quantity": 1,
                    "priority_class": "relational_inference",
                    "operation_id": f"turn_{self.turn_id}_infer",
                    "estimated_cost_class": "small",
                }
            )
            if decision.granted:
                derived = apply_on_in_compose(self.repository, budgets, str(parsed["subject"]))
                if derived is None:
                    response = "No authorized TB-premise inference available."
                else:
                    response = f"Derived {derived.relation_id}."
            else:
                response = "Inference deferred by scheduler."

        elif parsed["intent"] == "withdraw":
            result = withdraw_relation(self.repository, str(parsed["relation_id"]), budgets, BREC_D)
            if result["pending_frontier"] is None:
                response = f"Withdrawal applied for {parsed['relation_id']}."
            else:
                response = f"Withdrawal pending at frontier {result['pending_frontier']}."
            self.diagnostics.record_event(
                budgets,
                self.turn_id,
                "withdrawal_result",
                {"relation_id": parsed["relation_id"], "result": result},
            )

        elif parsed["intent"] == "change_objective":
            self.objectives.set_objective(str(parsed["objective"]))
            response = f"Objective changed to {parsed['objective']}."

        elif parsed["intent"] == "clarify":
            response = realize_clarification(str(parsed["subject"]))

        continuity = self.continuity.update(parsed.get("subject"), response)
        self.diagnostics.record_event(
            budgets,
            self.turn_id,
            "response",
            {"response": response, "continuity": continuity},
        )

        summary = self._new_summary(budgets, scheduler)
        summary.activated_relations = activated
        summary.scheduler_counts = scheduler.counters()
        if budgets.exhausted_flags["operation"]:
            summary.inference_status = "pending"
            summary.execution_status = "pending"
            latest = recover_checkpoint(self.repository)
            if latest is not None:
                summary.pending_frontier = latest.get("frontier_identity")
        if budgets.exhausted_flags["diagnostic"]:
            summary.diagnostic_status = "exhausted"
        serialized_summary = self.diagnostics.build_summary(summary, budgets)
        self.repository.write_structured_event(self.turn_id, "turn_summary", serialized_summary)
        self._checkpoint(summary)
        return {"response": response, "summary": serialized_summary}

    def recover(self) -> Optional[Dict[str, object]]:
        return recover_checkpoint(self.repository)
