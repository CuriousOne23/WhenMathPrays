"""Generic relational composition engine with ROR extensions."""

from typing import Dict, List, Optional, Any, Set, Tuple
from copy import deepcopy
from .objects import RelationalRecord, make_content_id, compute_content_evidence_state
from .registry import get_property
from .prepared import PreparedStore


class RelationalEngine:
    def __init__(self):
        self.records: Dict[str, RelationalRecord] = {}
        self.next_id = 1
        self.seq = 0
        self.trace: List[Dict[str, Any]] = []
        self.refusals: List[Dict[str, Any]] = []
        self.branches: Dict[str, Dict[str, Any]] = {}
        self.prepared_indexes: Dict[str, Dict[str, Any]] = {}
        self.prepared_store: Optional[PreparedStore] = None
        self.conditional_rules: Dict[str, Dict[str, Any]] = {}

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

    # --- ROR extensions ---

    def content_evidence_state(self, content_id: str) -> str:
        return compute_content_evidence_state(list(self.records.values()), content_id)

    def register_conditional_rule(
        self,
        rule_id: str,
        antecedent_pattern,
        conclusion_pattern: Dict[str, Any],
    ):
        """Register a conditional rule.

        antecedent_pattern is one pattern dict, or a list of distinct premise patterns.
        A list is a multi-premise rule: each pattern must match a distinct antecedent.
        """
        if isinstance(antecedent_pattern, dict):
            patterns = [antecedent_pattern]
        else:
            patterns = list(antecedent_pattern)
        self.conditional_rules[rule_id] = {
            "antecedent": patterns[0] if len(patterns) == 1 else None,
            "antecedents": patterns,
            "conclusion": conclusion_pattern,
        }

    def _antecedent_patterns(self, rule: Dict[str, Any]) -> List[Dict[str, Any]]:
        if rule.get("antecedents"):
            return list(rule["antecedents"])
        return [rule["antecedent"]]

    def _match_antecedents(
        self,
        patterns: List[Dict[str, Any]],
        records: List[RelationalRecord],
    ) -> Optional[Dict[str, str]]:
        """Match each pattern to a distinct record. Bindings must unify across premises."""
        if len(records) < len(patterns):
            return None
        used: Set[int] = set()
        bindings: Dict[str, str] = {}

        def search(i: int) -> Optional[Dict[str, str]]:
            if i == len(patterns):
                return dict(bindings)
            pattern = patterns[i]
            for idx, rec in enumerate(records):
                if idx in used:
                    continue
                got = self._match_pattern(pattern, rec)
                if got is None:
                    continue
                if any(var in bindings and bindings[var] != val for var, val in got.items()):
                    continue
                used.add(idx)
                added = []
                for var, val in got.items():
                    if var not in bindings:
                        bindings[var] = val
                        added.append(var)
                found = search(i + 1)
                if found is not None:
                    return found
                for var in added:
                    del bindings[var]
                used.remove(idx)
            return None

        return search(0)

    def _instantiate_conclusion(
        self,
        pattern: Dict[str, Any],
        bindings: Dict[str, str],
    ) -> Optional[Tuple[List[str], str, str]]:
        participants = []
        for part in pattern.get("participants", []):
            if isinstance(part, str) and part.startswith("?"):
                if part[1:] not in bindings:
                    return None
                participants.append(bindings[part[1:]])
            else:
                participants.append(part)
        temporal = pattern.get("temporal_scope", "current")
        if isinstance(temporal, str) and temporal.startswith("?"):
            if temporal[1:] not in bindings:
                return None
            temporal = bindings[temporal[1:]]
        return participants, pattern.get("relation", "unknown"), temporal

    def _match_pattern(self, pattern: Dict[str, Any], rec: RelationalRecord) -> Optional[Dict[str, str]]:
        if pattern.get("relation") and pattern["relation"] != rec.relation_type:
            return None
        pats = pattern.get("participants", [])
        if len(pats) != len(rec.participants):
            return None
        bindings: Dict[str, str] = {}
        for p, actual in zip(pats, rec.participants):
            if p.startswith("?"):
                var = p[1:]
                if var in bindings and bindings[var] != actual:
                    return None
                bindings[var] = actual
            elif p != actual:
                return None
        return bindings

    def apply_conditional(
        self,
        rule_id: str,
        antecedent_record_ids: List[str],
    ) -> Optional[RelationalRecord]:
        """Apply a registered conditional rule.

        Single-pattern rules keep the prior contract.
        Multi-premise rules match each distinct pattern to a distinct record and unify bindings.
        """
        if rule_id not in self.conditional_rules:
            self._refuse("missing_rule", [rule_id])
            return None

        rule = self.conditional_rules[rule_id]
        patterns = self._antecedent_patterns(rule)
        min_antecedents = max(len(patterns), patterns[0].get("min_antecedents", 1) if patterns else 1)

        if not antecedent_record_ids or len(antecedent_record_ids) < min_antecedents:
            self._refuse("missing_antecedent", antecedent_record_ids)
            return None

        records = []
        for rid in antecedent_record_ids:
            if rid not in self.records:
                self._refuse("missing_record", antecedent_record_ids)
                return None
            rec = self.records[rid]
            if rec.record_support_status != "supported":
                self._refuse("antecedent_not_supported", antecedent_record_ids)
                return None
            if self.content_evidence_state(rec.content_id) != "supported":
                self._refuse("antecedent_not_supported", antecedent_record_ids)
                return None
            records.append(rec)

        if len(patterns) == 1 and len(records) > 1:
            # A reused single pattern must match every supplied record and unify bindings.
            combined_bindings = {}
            for rec in records:
                got = self._match_pattern(patterns[0], rec)
                if got is None:
                    self._refuse("pattern_mismatch", antecedent_record_ids)
                    return None
                for var, val in got.items():
                    if var in combined_bindings and combined_bindings[var] != val:
                        self._refuse("inconsistent_binding", antecedent_record_ids)
                        return None
                    combined_bindings[var] = val
        else:
            combined_bindings = self._match_antecedents(patterns, records)
            if combined_bindings is None:
                self._refuse("pattern_mismatch", antecedent_record_ids)
                return None

        instantiated = self._instantiate_conclusion(rule["conclusion"], combined_bindings)
        if instantiated is None:
            self._refuse("unbound_variable", antecedent_record_ids)
            return None
        participants, relation, temporal = instantiated

        rid = self._next_record_id()
        derived = RelationalRecord(
            record_id=rid,
            participants=participants,
            relation_type=relation,
            temporal_scope=temporal,
            modality="asserted",
            polarity="positive",
            origin="derived",
            support_ids=list(antecedent_record_ids),
            composition_property="conditional",
            provenance=f"rule:{rule_id}",
        )
        self.records[rid] = derived
        self.trace.append(
            {
                "event": "conditional_derived",
                "seq": self._next_seq(),
                "record": derived.to_dict(),
                "rule_id": rule_id,
                "antecedents": antecedent_record_ids,
                "bindings": combined_bindings,
            }
        )
        return derived

    def register_index(self, index_name: str, key_fn, declared_population: Optional[List[str]] = None, coverage_evidence: Optional[str] = None):
        index: Dict[str, List[str]] = {}
        for rid, rec in self.records.items():
            key = key_fn(rec)
            index.setdefault(key, []).append(rid)
        declared = list(declared_population or [])
        # A declared population derives coverage. A supplied label cannot override it
        # and cannot authorize a complete-scope claim.
        if declared:
            evidence = "verified" if set(declared) <= set(self.records) else "unverified"
            derived = True
        else:
            evidence = coverage_evidence or "unverified"
            derived = False
        self.prepared_indexes[index_name] = {
            "index": index,
            "declared_population": declared,
            "coverage_evidence": evidence,
            "coverage_derived": derived,
        }

    def attach_prepared_store(self, store: PreparedStore):
        """Attach an already-published store. The engine does not rebuild its indexes."""
        self.prepared_store = store

    def retrieve_prepared(
        self,
        index_name: str,
        selection_key: str,
        objective_population: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        """Query the attached prepared store. Does not scan or rebuild from working records."""
        if self.prepared_store is None:
            self._refuse("missing_prepared_store", [index_name])
            return {"records": [], "completeness_under_selection": "incomplete_under_selection"}
        queried = self.prepared_store.query(index_name, selection_key)
        if queried is None:
            self._refuse("missing_index", [index_name])
            return {"records": [], "completeness_under_selection": "incomplete_under_selection"}
        record_ids = queried["record_ids"]
        evidence = queried["coverage_evidence"]
        covers = (
            objective_population is not None
            and bool(objective_population)
            and set(record_ids) >= set(objective_population)
            and evidence == "verified"
        )
        completeness = "complete_under_selection" if evidence == "verified" and record_ids else "incomplete_under_selection"
        result = {
            "index": index_name,
            "selection_key": selection_key,
            "records": queried["records"],
            "completeness_under_selection": completeness,
            "covers_objective_population": covers,
            "declared_population": queried["declared_population"],
            "coverage_evidence": evidence,
            "population_identity": objective_population,
            "scope_claim": "UNSUPPORTED_WITHIN_DECLARED_COMPLETE_SCOPE" if covers else None,
            "source": "prepared_store",
        }
        self.trace.append({"event": "retrieval", "seq": self._next_seq(), **result})
        return result

    def retrieve(
        self,
        index_name: str,
        selection_key: str,
        objective_population: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        if index_name not in self.prepared_indexes:
            self._refuse("missing_index", [index_name])
            return {"records": [], "completeness_under_selection": "incomplete_under_selection"}

        idx = self.prepared_indexes[index_name]
        record_ids = idx["index"].get(selection_key, [])
        records = [self.records[rid].to_dict() for rid in record_ids if rid in self.records]
        declared = set(idx["declared_population"])
        derived = bool(idx.get("coverage_derived"))
        covers = (
            derived
            and idx["coverage_evidence"] == "verified"
            and objective_population is not None
            and bool(objective_population)
            and set(record_ids) >= set(objective_population)
        )
        completeness = "complete_under_selection" if derived and idx["coverage_evidence"] == "verified" and record_ids else "incomplete_under_selection"
        # A supplied label alone cannot produce a complete-scope conclusion.
        scope_claim = "UNSUPPORTED_WITHIN_DECLARED_COMPLETE_SCOPE" if covers else None
        result = {
            "index": index_name,
            "selection_key": selection_key,
            "records": records,
            "completeness_under_selection": completeness,
            "covers_objective_population": covers,
            "declared_population": list(declared),
            "coverage_evidence": idx["coverage_evidence"],
            "population_identity": objective_population,
            "scope_claim": scope_claim,
        }
        self.trace.append({"event": "retrieval", "seq": self._next_seq(), **result})
        return result

    def apply_temporal(self, record_id: str, interval: str, temporal_evidence_id: str) -> Optional[RelationalRecord]:
        if record_id not in self.records or temporal_evidence_id not in self.records:
            self._refuse("missing_record", [record_id, temporal_evidence_id])
            return None
        form = interval.split()[0] if interval else ""
        if form not in ("before", "after", "during"):
            self._refuse("temporal_form_invalid", [interval])
            return None
        evidence = self.records[temporal_evidence_id]
        if evidence.record_support_status != "supported" or evidence.temporal_scope != interval:
            self._refuse("temporal_evidence_insufficient", [temporal_evidence_id])
            return None
        base = self.records[record_id]
        rid = self._next_record_id()
        temporal = RelationalRecord(
            record_id=rid,
            participants=list(base.participants),
            relation_type=base.relation_type,
            temporal_scope=interval,
            modality=base.modality,
            polarity=base.polarity,
            origin="derived",
            support_ids=[record_id, temporal_evidence_id],
            composition_property="temporal",
            provenance=f"temporal:{interval}",
        )
        self.records[rid] = temporal
        self.trace.append({"event": "temporal_qualified", "seq": self._next_seq(), "record": temporal.to_dict()})
        return temporal

    def open_branch(self, name: str, assumptions: List[str]) -> str:
        snapshot = deepcopy(self.records)
        self.branches[name] = {
            "assumptions": assumptions,
            "snapshot": snapshot,
            "promoted": False,
        }
        self.trace.append({"event": "branch_opened", "seq": self._next_seq(), "name": name, "assumptions": assumptions})
        return name

    def _propagate_in_snapshot(self, snapshot: Dict[str, RelationalRecord], withdrawn_id: str, seen: Optional[Set[str]] = None):
        if seen is None:
            seen = set()
        if withdrawn_id in seen:
            return
        seen.add(withdrawn_id)
        dependents = [r for r in snapshot.values() if withdrawn_id in r.support_ids]
        for dep in dependents:
            if dep.record_support_status == "unsupported":
                continue
            still_supported = all(
                sid in snapshot and snapshot[sid].record_support_status == "supported"
                for sid in dep.support_ids
            )
            if not still_supported:
                dep.record_support_status = "unsupported"
                self._propagate_in_snapshot(snapshot, dep.record_id, seen)

    def branch_withdraw(self, name: str, record_id: str):
        if name not in self.branches:
            self._refuse("missing_branch", [name])
            return
        snap = self.branches[name]["snapshot"]
        if record_id not in snap:
            return
        snap[record_id].record_support_status = "unsupported"
        self._propagate_in_snapshot(snap, record_id)
        self.trace.append({"event": "branch_withdrawn", "seq": self._next_seq(), "branch": name, "record_id": record_id})

    def evaluate_in_branch(self, name: str, required_content_ids: List[str]) -> Dict[str, Any]:
        if name not in self.branches:
            self._refuse("missing_branch", [name])
            return {}
        branch_records = list(self.branches[name]["snapshot"].values())
        states = {
            cid: compute_content_evidence_state(branch_records, cid)
            for cid in required_content_ids
        }
        if any(s in ("explicitly_contradicted", "both") for s in states.values()):
            status = "unsatisfied"
        elif any(s == "neither" for s in states.values()):
            status = "blocked"
        elif all(s == "supported" for s in states.values()):
            status = "satisfied"
        else:
            status = "blocked"
        result = {"branch": name, "required": required_content_ids, "evidence_states": states, "status": status}
        self.trace.append({"event": "branch_objective", "seq": self._next_seq(), **result})
        return result

    def apply_conditional_in_branch(
        self,
        name: str,
        rule_id: str,
        antecedent_record_ids: List[str],
    ) -> Optional[RelationalRecord]:
        """Derive inside an isolated branch snapshot. Base records are not modified."""
        if name not in self.branches:
            self._refuse("missing_branch", [name])
            return None
        snap = self.branches[name]["snapshot"]
        if rule_id not in self.conditional_rules:
            self._refuse("missing_rule", [rule_id])
            return None

        rule = self.conditional_rules[rule_id]
        patterns = self._antecedent_patterns(rule)
        min_antecedents = max(len(patterns), patterns[0].get("min_antecedents", 1) if patterns else 1)
        if not antecedent_record_ids or len(antecedent_record_ids) < min_antecedents:
            self._refuse("missing_antecedent", antecedent_record_ids)
            return None

        snap_records = list(snap.values())
        records = []
        for rid in antecedent_record_ids:
            if rid not in snap:
                self._refuse("missing_record", antecedent_record_ids)
                return None
            rec = snap[rid]
            if rec.record_support_status != "supported":
                self._refuse("antecedent_not_supported", antecedent_record_ids)
                return None
            if compute_content_evidence_state(snap_records, rec.content_id) != "supported":
                self._refuse("antecedent_not_supported", antecedent_record_ids)
                return None
            records.append(rec)

        combined_bindings = self._match_antecedents(patterns, records)
        if combined_bindings is None:
            self._refuse("pattern_mismatch", antecedent_record_ids)
            return None
        instantiated = self._instantiate_conclusion(rule["conclusion"], combined_bindings)
        if instantiated is None:
            self._refuse("unbound_variable", antecedent_record_ids)
            return None
        participants, relation, temporal = instantiated

        rid = self._next_record_id()
        derived = RelationalRecord(
            record_id=rid,
            participants=participants,
            relation_type=relation,
            temporal_scope=temporal,
            modality="asserted",
            polarity="positive",
            origin="derived",
            support_ids=list(antecedent_record_ids),
            composition_property="conditional",
            provenance=f"rule:{rule_id}",
        )
        snap[rid] = derived
        self.trace.append(
            {
                "event": "branch_conditional_derived",
                "seq": self._next_seq(),
                "branch": name,
                "record": derived.to_dict(),
                "rule_id": rule_id,
                "antecedents": antecedent_record_ids,
                "bindings": combined_bindings,
            }
        )
        return derived

    def promote_branch(self, name: str, acceptance_record: str):
        """Transfer only records created inside the branch.

        Pre-existing records keep their original provenance.
        Validation completes before any base-state write. A refusal leaves the base unchanged.
        """
        if name not in self.branches or self.branches[name]["promoted"]:
            return
        if not acceptance_record:
            self._refuse("missing_acceptance", [name])
            return
        snap = self.branches[name]["snapshot"]
        new_ids = [rid for rid in snap if rid not in self.records]
        for rid in new_ids:
            rec = snap[rid]
            if rec.origin != "derived" or rec.record_support_status != "supported":
                self._refuse("invalid_promotion", [rid])
                return
            for sid in rec.support_ids:
                in_snap = sid in snap
                in_base = sid in self.records
                if not in_snap and not in_base:
                    self._refuse("missing_dependency", [rid])
                    return
                # Branch view first: a snapshot withdrawal must block promotion
                # even when the base copy of the same record remains supported.
                if in_snap and snap[sid].record_support_status != "supported":
                    self._refuse("unsupported_dependency", [rid])
                    return
                # Base view second: a dependency that must survive into the base
                # must still be supported there.
                if in_base and self.records[sid].record_support_status != "supported":
                    self._refuse("unsupported_dependency", [rid])
                    return
        for rid in new_ids:
            transferred = deepcopy(snap[rid])
            transferred.provenance = f"promoted:{name}:{transferred.provenance}"
            self.records[rid] = transferred
        self.branches[name]["promoted"] = True
        self.trace.append(
            {
                "event": "branch_promoted",
                "seq": self._next_seq(),
                "name": name,
                "acceptance": acceptance_record,
                "transferred": list(new_ids),
            }
        )

    def discard_branch(self, name: str):
        """Discard a hypothetical. The base working layer is not modified."""
        if name not in self.branches:
            self._refuse("missing_branch", [name])
            return
        base_ids = set(self.records)
        del self.branches[name]
        if set(self.records) != base_ids:
            raise RuntimeError("discard mutated base records")
        self.trace.append({"event": "branch_discarded", "seq": self._next_seq(), "name": name})

    def propose_remedy(
        self,
        required_content_ids: List[str],
        condition_to_restore: str,
        dependency_ids: List[str],
        assumptions: List[str],
    ) -> Dict[str, Any]:
        """Propose a justified candidate remedy. Does not claim minimality.

        Reports the four required evidence elements:
        condition, dependency, assumptions, and whether the objective would be satisfied.
        """
        states = {cid: self.content_evidence_state(cid) for cid in required_content_ids}
        hypothetical = dict(states)
        hypothetical[condition_to_restore] = "supported"
        if any(hypothetical.get(cid) in ("explicitly_contradicted", "both") for cid in required_content_ids):
            would_satisfy = False
        elif all(hypothetical.get(cid) == "supported" for cid in required_content_ids):
            would_satisfy = True
        else:
            would_satisfy = False
        result = {
            "condition": condition_to_restore,
            "dependency": list(dependency_ids),
            "assumptions": list(assumptions),
            "would_satisfy": would_satisfy,
            "minimality_claimed": False,
        }
        self.trace.append({"event": "remedy_proposed", "seq": self._next_seq(), **result})
        return result

    def evaluate_ror_objective(
        self,
        required_content_ids: List[str],
    ) -> Dict[str, Any]:
        if not required_content_ids:
            self._refuse("empty_objective", [])
            return {"status": "refused", "reason": "empty_objective"}

        states = {cid: self.content_evidence_state(cid) for cid in required_content_ids}
        if any(states[cid] in ("explicitly_contradicted", "both") for cid in required_content_ids):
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
