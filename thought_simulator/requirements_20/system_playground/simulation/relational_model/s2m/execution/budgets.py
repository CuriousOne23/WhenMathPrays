"""BREC budget accounting."""

from dataclasses import dataclass, field
from typing import Dict

from ..config import (
    BREC_B,
    BREC_K,
    BREC_S,
    DIAGNOSTIC_EVENT_BUDGET,
    EXECUTION_OPERATION_BUDGET,
)


@dataclass
class BrecBudgets:
    active_relationship_limit: int = BREC_B
    index_probe_limit: int = BREC_K
    specialty_limit: int = BREC_S
    execution_operation_limit: int = EXECUTION_OPERATION_BUDGET
    diagnostic_event_limit: int = DIAGNOSTIC_EVENT_BUDGET
    active_peak: int = 0
    index_probes_used: int = 0
    specialties_resident: int = 0
    execution_operations_used: int = 0
    diagnostic_events_used: int = 0
    exhausted_flags: Dict[str, bool] = field(
        default_factory=lambda: {"active": False, "probe": False, "operation": False, "diagnostic": False}
    )

    def update_active_peak(self, active_count: int) -> bool:
        self.active_peak = max(self.active_peak, active_count)
        if self.active_peak > self.active_relationship_limit:
            self.exhausted_flags["active"] = True
            return False
        return True

    def consume_probe(self, amount: int = 1) -> bool:
        self.index_probes_used += amount
        if self.index_probes_used > self.index_probe_limit:
            self.exhausted_flags["probe"] = True
            return False
        return True

    def consume_operation(self, amount: int = 1) -> bool:
        self.execution_operations_used += amount
        if self.execution_operations_used > self.execution_operation_limit:
            self.exhausted_flags["operation"] = True
            return False
        return True

    def consume_diagnostic(self, amount: int = 1) -> bool:
        self.diagnostic_events_used += amount
        if self.diagnostic_events_used > self.diagnostic_event_limit:
            self.exhausted_flags["diagnostic"] = True
            return False
        return True

    def budget_compliant(self) -> bool:
        return not any(self.exhausted_flags.values())
