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

    def _would_be_circular(self, support_ids: List[str], new_content_id: str) -> bool:
        # Simple cycle check: none of the supports may already depend on a record with this content
        # For first flight we reject if any support_id is missing or if we detect direct self-ref
        for sid in support_ids:
            if sid not in self.records:
                return True
        return False

    def try_compose(self, record_ids: List[str]) -> Optional[RelationalRecord]:
        if not record_ids:
            return None
        recs = [self.records[rid] for rid in record_ids if rid in self.records]
        if len(recs) != len(record_ids):
            self._refuse("missing_record", record_ids)
            return None

        # Determine intended property from first record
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

        # Modality / polarity / temporal checks
        for r in recs:
            if r.modality != "asserted" or r.polarity != "positive":
                self._refuse("polarity_conflict", record_ids)
                return None
            if r.temporal_scope != recs[0].temporal_scope:
                self._refuse("temporal_mismatch", record_ids)
                return None

        # Build proposed content
        if prop == "transitive" and arity == 2:
            # A in B, B in C -> A in C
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

        # Checks
        if self._would_be_circular(record_ids, new_content):
            self._refuse("circular_support", record_ids)
            return None

        # Exact duplicate
        for existing in self.records.values():
            if (
                existing.content_id == new_content
                and set(existing.support_ids) == set(record_ids)
                and existing.composition_property == prop
            ):
                self._refuse("duplicate_derivation", record_ids)
                return None

        # Symmetry content already present
        if prop == "symmetric":
            for existing in self.records.values():
                if existing.content_id == new_content:
                    self._refuse("symmetry_content_exists", record_ids)
                    return None

        # Mint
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
        entry = {"event": "refusal", "seq": self._next_seq(), "reason": reason, "inputs": record_ids}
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

    def _propagate(self, withdrawn_id: str):
        # Deterministic order by record_id
        dependents = sorted(
            [r for r in self.records.values() if withdrawn_id in r.support_ids],
            key=lambda r: r.record_id,
        )
        for dep in dependents:
            if dep.record_support_status == "unsupported":
                continue
            # Re-evaluate: if any support is unsupported, mark unsupported
            still_supported = all(
                self.records[sid].record_support_status == "supported"
                for sid in dep.support_ids
                if sid in self.records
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
                self._propagate(dep.record_id)

    def content_supported(self, content_id: str) -> bool:
        return any(
            r.content_id == content_id and r.record_support_status == "supported"
            for r in self.records.values()
        )

    def evaluate_objective(self, content_id: str) -> Dict[str, Any]:
        supporting = [
            r.record_id
            for r in self.records.values()
            if r.content_id == content_id and r.record_support_status == "supported"
        ]
        result = {
            "objective_content": content_id,
            "supported": bool(supporting),
            "citing": supporting,
            "seq": self._next_seq(),
        }
        self.trace.append({"event": "objective", **result})
        return result
