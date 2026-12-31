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
    record_support_status: str = "supported"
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
            "revision_history": self.revision_history,
            "provenance": self.provenance,
        }
