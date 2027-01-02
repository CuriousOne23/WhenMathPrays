from s2m.config import BREC_D
from s2m.execution.scheduler import ActivationScheduler


def test_scheduler_has_constant_request_schema_and_grant():
    scheduler = ActivationScheduler()
    decision = scheduler.request(
        {
            "component_id": "retrieval",
            "resource_type": "objective_context_retrieval",
            "quantity": 10,
            "priority_class": "objective_context_retrieval",
            "operation_id": "op_1",
            "estimated_cost_class": "small",
        }
    )
    assert decision.granted
    assert decision.granted_quantity == 10
    assert BREC_D == 4


def test_scheduler_refuses_incomplete_schema():
    scheduler = ActivationScheduler()
    decision = scheduler.request({"resource_type": "objective_context_retrieval", "quantity": 1})
    assert not decision.granted
    assert decision.status == "refused_invalid_request"
