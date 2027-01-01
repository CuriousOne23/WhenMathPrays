"""Generic relational composition engine with ROR extensions."""

from typing import Dict, List, Optional, Any, Set, Tuple
from .objects import RelationalRecord, make_content_id, compute_content_evidence_state
from .registry import get_property


class RelationalEngine:
    def __init__(self):
        self.records: Dict[str, RelationalRecord] = {}
        self.next_id = 1
        self.seq = 0
        self.trace: List[Dict[str, Any]] = []
        self.refusals: List[Dict[str, Any]] = []
        self.branches: Dict[str, Dict[str, Any]] = {}  # hypothetical branches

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
        evidence_polarity: str = "positive",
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
            evidence_polarity=evidence_polarity,
        )
        self.records[rid] = rec
        self.trace.append({"event": "asserted", "seq": self._next_seq(), "record": rec.to_dict()})
        return rec

    # --- Existing First Flight / Phase 2 methods (unchanged in behavior) ---

    def _support_closure(self, start_id: str, seen: Optional[Set[str]] = None) -> Set[str]:
        if seen is None:
            seen = set()
        if start_id in seen or start_id not in self.records:
            return seen
        seen.add(start_id)
        for sid in self.records[start_id].support_ids:
            self._support_closure(sid, seen)
        return seen

    def _content_in_closure(self, start_id: str, content_id: str, seen: Optional[Set[str]] = None) -> bool:
        if seen is None:
            seen = set()
        if start_id in seen or start_id not in self.records:
            return False
        seen.add(start_id)
        rec = self.records[start_id]
        if rec.content_id == content_id:
            return True
        for sid in rec.support_ids:
            if self._content_in_closure(sid, content_id, seen):
                return True
        return False

    def _has_mutual_cycle(self, support_ids: List[str]) -> bool:
        for i, a in enumerate(support_ids):
            closure_a = self._support_closure(a)
            for b in support_ids[i + 1 :]:
                if b in closure_a:
                    closure_b = self._support_closure(b)
                    if a in closure_b:
                        return True
        return False

    def _would_be_circular(self, support_ids: List[str], proposed_content_id: str) -> Optional[str]:
        for sid in support_ids:
            if sid not in self.records:
                return "missing_record"
        if self._has_mutual_cycle(support_ids):
            return "circular_support"
        for sid in support_ids:
            if self._content_in_closure(sid, proposed_content_id):
                return "content_recurrence"
        return None

    def try_compose(self, record_ids: List[str]) -> Optional[RelationalRecord]:
        # Existing composition logic preserved exactly
        if not record_ids:
            return None
        recs = [self.records[rid] for rid in record_ids if rid in self.records]
        if len(recs) != len(record_ids):
            self._refuse("missing_record", record_ids)
            return None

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

        circ = self._would_be_circular(record_ids, new_content)
        if circ:
            self._refuse(circ, record_ids)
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

    # --- ROR extensions (authorized bounded implementation) ---

    def content_evidence_state(self, content_id: str) -> str:
        """Four-valued content-level evidence state. Does not alter records."""
        return compute_content_evidence_state(list(self.records.values()), content_id)

    def apply_conditional(
        self,
        rule_participants: List[str],
        antecedent_content_id: str,
        conclusion_participants: List[str],
        conclusion_relation: str,
        temporal_scope: str = "current",
    ) -> Optional[RelationalRecord]:
        """Apply a conditional dependency. Antecedent must be supported."""
        state = self.content_evidence_state(antecedent_content_id)
        if state != "supported":
            self._refuse("antecedent_not_supported", [antecedent_content_id])
            return None

        # Bind variables from premises (simplified; full binding is fixture-driven)
        rid = self._next_record_id()
        derived = RelationalRecord(
            record_id=rid,
            participants=conclusion_participants,
            relation_type=conclusion_relation,
            temporal_scope=temporal_scope,
            modality="asserted",
            polarity="positive",
            origin="derived",
            support_ids=[],  # conditional support is recorded in provenance
            composition_property="conditional",
            provenance=f"conditional:{antecedent_content_id}",
        )
        self.records[rid] = derived
        self.trace.append(
            {
                "event": "conditional_derived",
                "seq": self._next_seq(),
                "record": derived.to_dict(),
                "antecedent": antecedent_content_id,
                "antecedent_state": state,
            }
        )
        return derived

    def open_branch(self, name: str, assumptions: List[str]) -> str:
        """Open an isolated hypothetical branch. Prepared store remains immutable."""
        self.branches[name] = {
            "assumptions": assumptions,
            "records": {},  # isolated
            "promoted": False,
        }
        self.trace.append({"event": "branch_opened", "seq": self._next_seq(), "name": name, "assumptions": assumptions})
        return name

    def promote_branch(self, name: str, acceptance_record: str):
        """Promote only with explicit acceptance. Preserves hypothetical provenance."""
        if name not in self.branches or self.branches[name]["promoted"]:
            return
        self.branches[name]["promoted"] = True
        self.trace.append(
            {
                "event": "branch_promoted",
                "seq": self._next_seq(),
                "name": name,
                "acceptance": acceptance_record,
            }
        )

    def evaluate_ror_objective(
        self,
        required_content_ids: List[str],
    ) -> Dict[str, Any]:
        """Objective status from four-valued evidence states of required conditions."""
        states = {cid: self.content_evidence_state(cid) for cid in required_content_ids}
        if any(states[cid] == "explicitly_contradicted" or states[cid] == "both" for cid in required_content_ids):
            status = "unsatisfied"
        elif any(states[cid] == "neither" for cid in required_content_ids):
            status = "blocked"
        elif all(states[cid] == "supported" for cid in required_content_ids):
            status = "satisfied"
        else:
            status = "blocked"

        result = {
            "required": required_content_ids,
            "evidence_states": states,
            "status": status,
            "seq": self._next_seq(),
        }
        self.trace.append({"event": "ror_objective", **result})
        return result
