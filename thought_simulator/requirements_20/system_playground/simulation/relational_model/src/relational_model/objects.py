"""Relational records and content identity."""

from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any


def make_content_id(
    participants: List[str],
    relation_type: str,
    temporal_scope: str,
    modality: str,
    polarity: str,
) -> str:
    """Canonical content identity. Participants in supplied order."""
    joined = "|".join(participants)
    return f"{joined}|{relation_type}|{temporal_scope}|{modality}|{polarity}"


@dataclass
class RelationalRecord:
    record_id: str
    participants: List[str]
    relation_type: str
    temporal_scope: str
    modality: str
    polarity: str
    origin: str  # asserted | derived
    support_ids: List[str] = field(default_factory=list)
    composition_property: Optional[str] = None
    assumptions: List[str] = field(default_factory=list)
    record_support_status: str = "supported"  # supported | unsupported (record-level; preserved)
    evidence_polarity: str = "positive"  # positive | contradictory (separate from support status)
    revision_history: List[Dict[str, Any]] = field(default_factory=list)
    provenance: str = ""

    @property
    def content_id(self) -> str:
        return make_content_id(
            self.participants,
            self.relation_type,
            self.temporal_scope,
            self.modality,
            self.polarity,
        )

    def to_dict(self) -> Dict[str, Any]:
        return {
            "record_id": self.record_id,
            "content_id": self.content_id,
            "participants": self.participants,
            "relation_type": self.relation_type,
            "temporal_scope": self.temporal_scope,
            "modality": self.modality,
            "polarity": self.polarity,
            "origin": self.origin,
            "support_ids": self.support_ids,
            "composition_property": self.composition_property,
            "assumptions": self.assumptions,
            "record_support_status": self.record_support_status,
            "evidence_polarity": self.evidence_polarity,
            "revision_history": self.revision_history,
            "provenance": self.provenance,
        }


def compute_content_evidence_state(records: List[RelationalRecord], content_id: str) -> str:
    """Derive four-valued content-level evidence state from applicable records.

    Does not alter record-level support status.
    Returns one of: supported, explicitly_contradicted, both, neither.
    """
    applicable = [r for r in records if r.content_id == content_id and r.record_support_status == "supported"]
    has_positive = any(r.evidence_polarity == "positive" for r in applicable)
    has_contradictory = any(r.evidence_polarity == "contradictory" for r in applicable)
    if has_positive and has_contradictory:
        return "both"
    if has_positive:
        return "supported"
    if has_contradictory:
        return "explicitly_contradicted"
    return "neither"
