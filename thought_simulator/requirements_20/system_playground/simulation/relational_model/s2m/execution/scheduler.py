"""Quota scheduler implementing BREC redistribution constraints."""

from dataclasses import dataclass
from typing import Dict

from ..config import CANDIDATE_ALLOCATIONS, DONOR_ORDER, PRIORITY_ORDER


@dataclass
class SchedulerDecision:
    granted: bool
    status: str
    granted_quantity: int


class ActivationScheduler:
    def __init__(self):
        self.quotas: Dict[str, int] = dict(CANDIDATE_ALLOCATIONS)
        self.grants = 0
        self.refusals = 0
        self.deferrals = 0

    def _valid_resource(self, resource_type: str) -> bool:
        return resource_type in self.quotas

    def request(self, request: Dict[str, object]) -> SchedulerDecision:
        required_fields = {
            "component_id",
            "resource_type",
            "quantity",
            "priority_class",
            "operation_id",
            "estimated_cost_class",
        }
        if not required_fields.issubset(set(request.keys())):
            self.refusals += 1
            return SchedulerDecision(False, "refused_invalid_request", 0)
        resource_type = str(request["resource_type"])
        quantity = int(request["quantity"])
        priority_class = str(request["priority_class"])
        if quantity <= 0 or not self._valid_resource(resource_type):
            self.refusals += 1
            return SchedulerDecision(False, "refused_invalid_request", 0)
        if priority_class not in PRIORITY_ORDER:
            self.refusals += 1
            return SchedulerDecision(False, "refused_invalid_request", 0)

        own_available = self.quotas[resource_type]
        if own_available >= quantity:
            self.quotas[resource_type] -= quantity
            self.grants += 1
            return SchedulerDecision(True, "granted", quantity)

        shortfall = quantity - own_available
        donors = [d for d in DONOR_ORDER if d != resource_type and d != "continuity_recovery"]
        donor_total = 0
        for donor in donors:
            donor_total += self.quotas[donor]
        if donor_total < shortfall:
            if priority_class == PRIORITY_ORDER[0]:
                self.deferrals += 1
                return SchedulerDecision(False, "deferred", 0)
            self.refusals += 1
            return SchedulerDecision(False, "refused", 0)

        self.quotas[resource_type] = 0
        needed = shortfall
        for donor in donors:
            if needed <= 0:
                break
            available = self.quotas[donor]
            take = min(available, needed)
            self.quotas[donor] -= take
            needed -= take
        self.grants += 1
        return SchedulerDecision(True, "granted_borrowed", quantity)

    def counters(self) -> Dict[str, int]:
        return {"grants": self.grants, "refusals": self.refusals, "deferred": self.deferrals}
