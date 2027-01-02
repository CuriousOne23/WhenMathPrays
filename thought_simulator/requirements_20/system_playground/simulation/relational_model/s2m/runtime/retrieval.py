"""Bounded relational retrieval and activation component."""

from typing import Dict, List

from ..execution.budgets import BrecBudgets
from ..storage.repository import RelationalRepository


def retrieve_for_subject(
    repository: RelationalRepository,
    subject: str,
    budgets: BrecBudgets,
    limit: int = 64,
) -> List[Dict[str, object]]:
    budgets.consume_probe(1)
    rows = repository.relations_for_subject(subject=subject, limit=limit)
    budgets.update_active_peak(len(rows))
    return rows
