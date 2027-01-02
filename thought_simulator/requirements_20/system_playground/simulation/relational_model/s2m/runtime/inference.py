"""Authorized relational inference component."""

from typing import Dict, Optional

from ..execution.budgets import BrecBudgets
from ..models import Relation
from ..storage.repository import RelationalRepository


def apply_on_in_compose(
    repository: RelationalRepository,
    budgets: BrecBudgets,
    subject: str,
) -> Optional[Relation]:
    candidates_on = repository.query_predicate("on", subject=subject)
    on_relation = None
    for candidate in candidates_on:
        if candidate["epistemic_status"] == "TB":
            on_relation = candidate
            break
    if on_relation is None:
        return None
    table_name = str(on_relation["object_name"])
    candidates_in = repository.query_predicate("in", subject=table_name)
    in_relation = None
    for candidate in candidates_in:
        if candidate["epistemic_status"] == "TB":
            in_relation = candidate
            break
    if in_relation is None:
        return None
    derived_id = f"REL_{subject}_in_{in_relation['object_name']}"
    if repository.relation_exists(derived_id):
        existing = repository.relation(derived_id)
        if existing is not None and existing["support_state"] == "supported":
            return Relation(
                relation_id=str(existing["relation_id"]),
                predicate=str(existing["predicate"]),
                subject=str(existing["subject_name"]),
                object_value=str(existing["object_name"]),
                source=str(existing["source_type"]),
                epistemic_status=str(existing["epistemic_status"]),
                support_state=str(existing["support_state"]),
                evidence_source=str(existing["evidence_source"]),
            )
    derived = Relation(
        relation_id=derived_id,
        predicate="in",
        subject=subject,
        object_value=str(in_relation["object_name"]),
        source="derived",
        epistemic_status="TB",
        support_state="supported",
        evidence_source="derived",
    )
    repository.upsert_relation(derived, snapshot_version="KS_0001", turn_id=0)
    repository.add_support_set(
        support_set_id=f"SS_{derived_id}_1",
        conclusion_id=derived_id,
        premise_ids=[str(on_relation["relation_id"]), str(in_relation["relation_id"])],
    )
    budgets.consume_operation(1)
    return derived


def withdraw_relation(
    repository: RelationalRepository,
    relation_id: str,
    budgets: BrecBudgets,
    depth_limit: int,
) -> Dict[str, object]:
    result = repository.withdraw_with_propagation(
        start_relation_id=relation_id,
        max_operations=budgets.execution_operation_limit - budgets.execution_operations_used,
        max_depth=depth_limit,
        page_size=16,
    )
    budgets.consume_operation(int(result["processed"]))
    if result["pending_frontier"] is not None:
        budgets.exhausted_flags["operation"] = True
    return result
