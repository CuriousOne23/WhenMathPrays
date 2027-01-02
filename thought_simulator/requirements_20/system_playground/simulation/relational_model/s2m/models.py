"""Shared model types for S2M."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass(frozen=True)
class Relation:
    relation_id: str
    predicate: str
    subject: str
    object_value: str
    source: str
    epistemic_status: str
    support_state: str
    evidence_source: str


@dataclass
class TurnSummary:
    turn_id: int
    knowledge_snapshot: str
    dictionary_version: str
    objective_id: Optional[str]
    activated_relations: List[str] = field(default_factory=list)
    budget_counters: Dict[str, int] = field(default_factory=dict)
    scheduler_counts: Dict[str, int] = field(default_factory=dict)
    inference_status: str = "complete"
    diagnostic_status: str = "complete"
    execution_status: str = "complete"
    budget_compliant: bool = True
    replay_complete: bool = False
    summary_complete: bool = True
    pending_frontier: Optional[str] = None
    exhaustion_flags: List[str] = field(default_factory=list)
    overflow_counts: Dict[str, int] = field(default_factory=dict)
