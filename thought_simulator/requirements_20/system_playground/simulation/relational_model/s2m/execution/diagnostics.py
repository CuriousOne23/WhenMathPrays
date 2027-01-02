"""Execution visibility: turn summaries and event logs."""

import json
from dataclasses import asdict
from typing import Dict, List

from ..models import TurnSummary
from .budgets import BrecBudgets


class DiagnosticsRecorder:
    def __init__(self):
        self.events: List[Dict[str, object]] = []

    def record_event(self, budgets: BrecBudgets, turn_id: int, event_type: str, payload: Dict[str, object]) -> bool:
        allowed = budgets.consume_diagnostic(1)
        if not allowed:
            return False
        self.events.append({"turn_id": turn_id, "event_type": event_type, "payload": payload})
        return True

    def build_summary(self, summary: TurnSummary, budgets: BrecBudgets) -> Dict[str, object]:
        summary.budget_compliant = budgets.budget_compliant()
        if not summary.budget_compliant:
            summary.exhaustion_flags = [k for k, v in budgets.exhausted_flags.items() if v]
        summary.budget_counters = {
            "candidate_peak": budgets.active_peak,
            "index_probes_used": budgets.index_probes_used,
            "specialties_resident": budgets.specialties_resident,
            "inference_operations": budgets.execution_operations_used,
            "diagnostic_events": budgets.diagnostic_events_used,
        }
        return asdict(summary)

    def to_jsonl(self) -> str:
        lines: List[str] = []
        for event in self.events:
            lines.append(json.dumps(event, sort_keys=True))
        return "\n".join(lines)
