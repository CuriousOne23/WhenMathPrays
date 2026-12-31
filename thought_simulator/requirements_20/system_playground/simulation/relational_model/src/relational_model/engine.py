"""Generic relational composition engine."""

from typing import Dict, List, Optional, Any, Set
from .objects import RelationalRecord, make_content_id
from .registry import get_property


class RelationalEngine:
    def __init__(self):
        self.records: Dict[str, RelationalRecord] = {}
        self.next_id = 1
        self.seq = 0
        self.trace: List[Dict[str, Any]] = []
        self.refusals: List[Dict[str, Any]] = []

    def _next_record_id(self) -> str:
        rid = f"R{self.next_id}"
        self.next_id += 1
        return rid

    def _next_seq(self) -> int:
        self.seq += 1
        return self.seq

    def add_asserted(
        self,
        participants: List[str],
        relation_type: str,
        temporal_scope: str = "current",
        modality: str = "asserted",
        polarity: str = "positive",
        provenance: str = "input",
    ) -> RelationalRecord:
        rid = self._next_record_id()
        rec = RelationalRecord(
            record_id=rid,
            participants=participants,
            relation_type=relation_type,
            temporal_scope=temporal_scope,
            modality=modality,
            polarity=polarity,
            origin="asserted",
            provenance=provenance,
        )
        self.records[rid] = rec
        self.trace.append({"event": "asserted", "seq": self._next_seq(), "record": rec.to_dict()})
        return rec

    def _depends_on(self, start_id: str, target_id: str, seen: Optional[Set[str]] = None) -> bool:
        """Return True if start_id transitively depends on target_id."""
        if seen is None:
            seen = set()
        if start_id in seen:
            return False
        seen.add(start_id)
        rec = self.records.get(start_id)
        if rec is None:
            return False
        if target_id in rec.support_ids:
            return True
        for sid in rec.support_ids:
            if self._depends_on(sid, target_id, seen):
                return True
        return False

    def _would_be_circular(self, support_ids: List[str]) -> bool:
        """Reject if any proposed support already depends on a record we are about to create,
        or if the support chain would close on itself. For first flight we also reject
        if any support is missing."""
        for sid in support_ids:
            if sid not in self.records:
                return True
        # A new record cannot be supported by something that would depend on it;
        # since the new record does not yet exist, the only cycle risk is among the supports themselves
        # or a support that already points at a content we are deriving. We treat any
        # support chain that reaches back into the proposed support set as circular.
        for sid in support_ids:
            if self._depends_on(sid, sid):  # self-loop in existing graph
                return True
            for other in support_ids:
                if sid != other and self._depends_on(sid, other) and self._depends_on(other, sid):
                    return True
        return False

    def try_compose(self, record_ids: List[str]) -> Optional[RelationalRecord]:
        if not record_ids:
            return None
        recs = [self.records[rid] for rid in record_ids if rid in self.records]
        if len(recs) != len(record_ids):
            self._refuse("missing_record", record_ids)
            return None

        # Unsupported premises cannot generate supported conclusions
        for r in recs:
            if r.record_support_status != "supported":
                self._refuse("unsupported_premise", record_ids)
                return None

        rtype = recs[0].relation_type
        prop_info = get_property(rtype)
        prop = prop_info["property"]
        arity = prop_info["arity"]

        if prop is None:
            self._refuse("missing_property", record_ids)
            return None
        if len(recs) != arity:
            self._refuse("arity_mismatch", record_ids)
            return None

        for r in recs:
            if r.modality != "asserted" or r.polarity != "positive":
                self._refuse("polarity_conflict", record_ids)
                return None
            if r.temporal_scope != recs[0].temporal_scope:
                self._refuse("temporal_mismatch", record_ids)
                return None

        if prop == "transitive" and arity == 2:
            if recs[0].participants[1] != recs[1].participants[0]:
                self._refuse("identity_mismatch", record_ids)
                return None
            new_participants = [recs[0].participants[0], recs[1].participants[1]]
            new_rtype = recs[0].relation_type
        elif prop == "symmetric" and arity == 1:
            new_participants = list(reversed(recs[0].participants))
            new_rtype = recs[0].relation_type
        else:
            self._refuse("missing_property", record_ids)
            return None

        new_content = make_content_id(
            new_participants, new_rtype, recs[0].temporal_scope, "asserted", "positive"
        )

        if self._would_be_circular(record_ids):
            self._refuse("circular_support", record_ids)
            return None

        for existing in self.records.values():
            if (
                existing.content_id == new_content
                and set(existing.support_ids) == set(record_ids)
                and existing.composition_property == prop
            ):
                self._refuse("duplicate_derivation", record_ids)
                return None

        if prop == "symmetric":
            for existing in self.records.values():
                if existing.content_id == new_content:
                    self._refuse("symmetry_content_exists", record_ids)
                    return None

        rid = self._next_record_id()
        derived = RelationalRecord(
            record_id=rid,
            participants=new_participants,
            relation_type=new_rtype,
            temporal_scope=recs[0].temporal_scope,
            modality="asserted",
            polarity="positive",
            origin="derived",
            support_ids=list(record_ids),
            composition_property=prop,
            provenance="derived",
        )
        self.records[rid] = derived
        self.trace.append(
            {
                "event": "derived",
                "seq": self._next_seq(),
                "record": derived.to_dict(),
                "from": record_ids,
            }
        )
        return derived

    def _refuse(self, reason: str, record_ids: List[str]):
        entry = {"event": "refusal", "seq": self._next_seq(), "reason": reason, "inputs": list(record_ids)}
        self.refusals.append(entry)
        self.trace.append(entry)

    def withdraw(self, record_id: str):
        if record_id not in self.records:
            return
        rec = self.records[record_id]
        rec.record_support_status = "unsupported"
        rec.revision_history.append({"seq": self._next_seq(), "reason": "withdrawn"})
        self.trace.append({"event": "withdrawn", "seq": self.seq, "record_id": record_id})
        self._propagate(record_id)

    def _propagate(self, withdrawn_id: str, seen: Optional[Set[str]] = None):
        if seen is None:
            seen = set()
        if withdrawn_id in seen:
            return
        seen.add(withdrawn_id)
        dependents = sorted(
            [r for r in self.records.values() if withdrawn_id in r.support_ids],
            key=lambda r: r.record_id,
        )
        for dep in dependents:
            if dep.record_support_status == "unsupported":
                continue
            still_supported = all(
                sid in self.records and self.records[sid].record_support_status == "supported"
                for sid in dep.support_ids
            )
            if not still_supported:
                dep.record_support_status = "unsupported"
                dep.revision_history.append(
                    {"seq": self._next_seq(), "reason": f"support_lost:{withdrawn_id}"}
                )
                self.trace.append(
                    {
                        "event": "propagated_unsupported",
                        "seq": self.seq,
                        "record_id": dep.record_id,
                    }
                )
                self._propagate(dep.record_id, seen)

    def content_supported(self, content_id: str) -> bool:
        return any(
            r.content_id == content_id and r.record_support_status == "supported"
            for r in self.records.values()
        )

    def evaluate_objective(self, content_id: str) -> Dict[str, Any]:
        # Cite every record with this content_id, whether currently supported or not.
        # The supported flag reflects current content-level support.
        citing = [r.record_id for r in self.records.values() if r.content_id == content_id]
        supported_now = any(
            r.record_support_status == "supported"
            for r in self.records.values()
            if r.content_id == content_id
        )
        result = {
            "objective_content": content_id,
            "supported": supported_now,
            "citing": citing,
            "seq": self._next_seq(),
        }
        self.trace.append({"event": "objective", **result})
        return result
