"""ROR Requirements-Driven Testbench (Stage A).

Derived from the approved specifications. Expected behavior is defined independently of the current implementation.
This file is the acceptance authority for the behavioral invariants. It does not execute the full experimental scenarios.
"""

import unittest
from relational_model.engine import RelationalEngine
from relational_model.objects import RelationalRecord
from relational_model.prepared import PreparedStore


class RORRequirementsTestbench(unittest.TestCase):
    """Requirements-to-tests matrix for ROR-01 through ROR-20."""

    def setUp(self):
        self.engine = RelationalEngine()

    def test_ror01_content_id_distinct_from_record_id(self):
        rec = self.engine.add_asserted(["a", "b"], "rel")
        self.assertNotEqual(rec.record_id, rec.content_id)
        self.assertIn("|", rec.content_id)

    def test_ror02_support_and_polarity_independent(self):
        rec = self.engine.add_asserted(["a", "b"], "rel", evidence_polarity="contradictory")
        self.assertEqual(rec.record_support_status, "supported")
        self.assertEqual(rec.evidence_polarity, "contradictory")
        self.engine.withdraw(rec.record_id)
        self.assertEqual(rec.record_support_status, "unsupported")
        self.assertEqual(rec.evidence_polarity, "contradictory")

    def test_ror03_four_valued_states(self):
        pos = self.engine.add_asserted(["a", "b"], "rel")
        self.assertEqual(self.engine.content_evidence_state(pos.content_id), "supported")
        neg = self.engine.add_asserted(["a", "b"], "rel", evidence_polarity="contradictory")
        self.assertEqual(self.engine.content_evidence_state(pos.content_id), "both")
        self.engine.withdraw(pos.record_id)
        self.engine.withdraw(neg.record_id)
        self.assertEqual(self.engine.content_evidence_state(pos.content_id), "neither")

    def test_ror04_conditional_requires_antecedent(self):
        self.engine.register_conditional_rule(
            "r1", {"relation": "ant", "participants": ["?X", "?Y"]}, {"relation": "conc", "participants": ["?X"]}
        )
        result = self.engine.apply_conditional("r1", [])
        self.assertIsNone(result)

    def test_ror05_bindings_unify(self):
        ant = self.engine.add_asserted(["book", "bag"], "containment")
        self.engine.register_conditional_rule(
            "r2", {"relation": "containment", "participants": ["?X", "?Y"]}, {"relation": "location", "participants": ["?X", "home"]}
        )
        derived = self.engine.apply_conditional("r2", [ant.record_id])
        self.assertIsNotNone(derived)
        self.assertEqual(derived.participants[0], "book")

    def test_ror06_unrelated_cannot_justify(self):
        unrelated = self.engine.add_asserted(["other", "thing"], "unrelated")
        self.engine.register_conditional_rule(
            "r3", {"relation": "containment", "participants": ["?X", "?Y"]}, {"relation": "location", "participants": ["?X"]}
        )
        result = self.engine.apply_conditional("r3", [unrelated.record_id])
        self.assertIsNone(result)

    def test_ror07_provenance_preserved(self):
        ant = self.engine.add_asserted(["a", "b"], "ant")
        self.engine.register_conditional_rule(
            "r4", {"relation": "ant", "participants": ["?X", "?Y"]}, {"relation": "conc", "participants": ["?X"]}
        )
        derived = self.engine.apply_conditional("r4", [ant.record_id])
        self.assertIn(ant.record_id, derived.support_ids)
        self.assertIn("r4", derived.provenance)

    def test_ror08_withdrawal_propagates(self):
        ant = self.engine.add_asserted(["a", "b"], "ant")
        self.engine.register_conditional_rule(
            "r5", {"relation": "ant", "participants": ["?X", "?Y"]}, {"relation": "conc", "participants": ["?X"]}
        )
        derived = self.engine.apply_conditional("r5", [ant.record_id])
        self.engine.withdraw(ant.record_id)
        self.assertEqual(derived.record_support_status, "unsupported")

    def test_ror09_temporal_requires_evidence(self):
        base = self.engine.add_asserted(["item"], "loc")
        result = self.engine.apply_temporal(base.record_id, "before 15:00", "missing")
        self.assertIsNone(result)
        evidence = self.engine.add_asserted(["item"], "loc", temporal_scope="before 15:00")
        result = self.engine.apply_temporal(base.record_id, "before 15:00", evidence.record_id)
        self.assertIsNotNone(result)

    def test_ror10_branch_isolation(self):
        rec = self.engine.add_asserted(["a", "b"], "rel")
        self.engine.open_branch("hyp", [])
        self.engine.branch_withdraw("hyp", rec.record_id)
        self.assertEqual(self.engine.records[rec.record_id].record_support_status, "supported")

    def test_ror11_branch_propagation(self):
        ant = self.engine.add_asserted(["a", "b"], "ant")
        self.engine.register_conditional_rule(
            "r6", {"relation": "ant", "participants": ["?X", "?Y"]}, {"relation": "conc", "participants": ["?X"]}
        )
        derived = self.engine.apply_conditional("r6", [ant.record_id])
        self.engine.open_branch("hyp2", [])
        self.engine.branch_withdraw("hyp2", ant.record_id)
        snap = self.engine.branches["hyp2"]["snapshot"]
        self.assertEqual(snap[derived.record_id].record_support_status, "unsupported")

    def test_ror12_promotion_requires_acceptance(self):
        self.engine.open_branch("hyp3", [])
        self.engine.promote_branch("hyp3", "")
        self.assertFalse(self.engine.branches["hyp3"]["promoted"])

    def test_ror13_promoted_retains_provenance(self):
        ant = self.engine.add_asserted(["a", "b"], "ant")
        self.engine.register_conditional_rule(
            "r8", {"relation": "ant", "participants": ["?X", "?Y"]}, {"relation": "conc", "participants": ["?X"]}
        )
        preexisting = self.engine.apply_conditional("r8", [ant.record_id])
        preexisting_prov = preexisting.provenance
        ant_prov = ant.provenance
        self.engine.open_branch("hyp4", [])
        branch_derived = self.engine.apply_conditional_in_branch("hyp4", "r8", [ant.record_id])
        self.assertIsNotNone(branch_derived)
        self.assertNotIn(branch_derived.record_id, self.engine.records)
        self.engine.promote_branch("hyp4", "accepted")
        transferred = self.engine.records[branch_derived.record_id]
        self.assertTrue(transferred.provenance.startswith("promoted:hyp4:"))
        self.assertIn("rule:r8", transferred.provenance)
        self.assertEqual(self.engine.records[preexisting.record_id].provenance, preexisting_prov)
        self.assertEqual(self.engine.records[ant.record_id].provenance, ant_prov)

    def test_ror13_refuses_invalid_promotion_without_base_mutation(self):
        ant = self.engine.add_asserted(["a", "b"], "ant")
        self.engine.register_conditional_rule(
            "r9", {"relation": "ant", "participants": ["?X", "?Y"]}, {"relation": "conc", "participants": ["?X"]}
        )
        preexisting = self.engine.apply_conditional("r9", [ant.record_id])
        preexisting_prov = preexisting.provenance
        base_ids = set(self.engine.records)
        self.engine.open_branch("hyp5", [])
        branch_derived = self.engine.apply_conditional_in_branch("hyp5", "r9", [ant.record_id])
        self.engine.branch_withdraw("hyp5", ant.record_id)
        self.engine.promote_branch("hyp5", "accepted")
        self.assertFalse(self.engine.branches["hyp5"]["promoted"])
        self.assertEqual(set(self.engine.records), base_ids)
        self.assertNotIn(branch_derived.record_id, self.engine.records)
        self.assertEqual(self.engine.records[preexisting.record_id].provenance, preexisting_prov)
        self.assertEqual(self.engine.records[ant.record_id].record_support_status, "supported")

    def test_ror13_snapshot_withdrawal_blocks_promotion_even_if_candidate_supported(self):
        """Dependency check must consult the snapshot, not only the still-supported base copy.

        Propagation is deliberately bypassed so a still-supported candidate cannot hide the defect.
        """
        ant = self.engine.add_asserted(["a", "b"], "ant")
        self.engine.register_conditional_rule(
            "r10", {"relation": "ant", "participants": ["?X", "?Y"]}, {"relation": "conc", "participants": ["?X"]}
        )
        self.engine.open_branch("hyp6", [])
        branch_derived = self.engine.apply_conditional_in_branch("hyp6", "r10", [ant.record_id])
        snap = self.engine.branches["hyp6"]["snapshot"]
        # Withdraw only the snapshot copy. Do not propagate, so the candidate stays supported.
        snap[ant.record_id].record_support_status = "unsupported"
        self.assertEqual(snap[branch_derived.record_id].record_support_status, "supported")
        self.assertEqual(self.engine.records[ant.record_id].record_support_status, "supported")
        base_ids = set(self.engine.records)
        self.engine.promote_branch("hyp6", "accepted")
        self.assertFalse(self.engine.branches["hyp6"]["promoted"])
        self.assertEqual(set(self.engine.records), base_ids)
        self.assertNotIn(branch_derived.record_id, self.engine.records)
        self.assertEqual(self.engine.records[ant.record_id].record_support_status, "supported")

    def test_ror14_indexed_retrieval(self):
        self.engine.add_asserted(["a", "b"], "rel")
        self.engine.register_index("by_type", lambda r: r.relation_type, coverage_evidence="verified")
        result = self.engine.retrieve("by_type", "rel")
        self.assertEqual(len(result["records"]), 1)

    def test_ror15_completeness_requires_evidence(self):
        self.engine.add_asserted(["a", "b"], "rel")
        self.engine.register_index("by_type2", lambda r: r.relation_type, coverage_evidence="unverified")
        result = self.engine.retrieve("by_type2", "rel")
        self.assertEqual(result["completeness_under_selection"], "incomplete_under_selection")

    def test_ror16_incomplete_cannot_claim_complete_scope(self):
        self.engine.add_asserted(["a", "b"], "rel")
        self.engine.register_index("by_type3", lambda r: r.relation_type, coverage_evidence="unverified")
        result = self.engine.retrieve("by_type3", "rel")
        self.assertNotEqual(result.get("completeness_under_selection"), "UNSUPPORTED_WITHIN_DECLARED_COMPLETE_SCOPE")
        self.assertEqual(result["completeness_under_selection"], "incomplete_under_selection")

    def test_ror17_objective_status(self):
        rec = self.engine.add_asserted(["a", "b"], "req")
        result = self.engine.evaluate_ror_objective([rec.content_id])
        self.assertEqual(result["status"], "satisfied")

    def test_ror18_empty_objective_refused(self):
        result = self.engine.evaluate_ror_objective([])
        self.assertEqual(result.get("status"), "refused")

    def test_ror19_causal_reuse(self):
        ant = self.engine.add_asserted(["a", "b"], "ant")
        self.engine.register_conditional_rule(
            "r7", {"relation": "ant", "participants": ["?X", "?Y"]}, {"relation": "needed", "participants": ["?X"]}
        )
        derived = self.engine.apply_conditional("r7", [ant.record_id])
        status1 = self.engine.evaluate_ror_objective([derived.content_id])
        self.assertEqual(status1["status"], "satisfied")
        self.engine.withdraw(ant.record_id)
        status2 = self.engine.evaluate_ror_objective([derived.content_id])
        self.assertNotEqual(status2["status"], "satisfied")

    def test_ror20_existing_compose_unchanged(self):
        r1 = self.engine.add_asserted(["a", "b"], "transitive_rel")
        r2 = self.engine.add_asserted(["b", "c"], "transitive_rel")
        result = self.engine.try_compose([r1.record_id, r2.record_id])
        self.assertTrue(result is None or isinstance(result, RelationalRecord))

    def test_ror21_multi_premise_unifies_distinct_patterns(self):
        c1 = self.engine.add_asserted(["book", "bag"], "containment")
        c2 = self.engine.add_asserted(["bag", "car"], "containment")
        self.engine.register_conditional_rule(
            "trans",
            [
                {"relation": "containment", "participants": ["?X", "?Y"]},
                {"relation": "containment", "participants": ["?Y", "?Z"]},
            ],
            {"relation": "containment", "participants": ["?X", "?Z"]},
        )
        derived = self.engine.apply_conditional("trans", [c2.record_id, c1.record_id])
        self.assertIsNotNone(derived)
        self.assertEqual(derived.participants, ["book", "car"])
        self.assertEqual(set(derived.support_ids), {c1.record_id, c2.record_id})

    def test_ror22_multi_premise_refuses_unmatched_pattern(self):
        c1 = self.engine.add_asserted(["book", "bag"], "containment")
        loc = self.engine.add_asserted(["home"], "location")
        self.engine.register_conditional_rule(
            "locrule",
            [
                {"relation": "containment", "participants": ["?X", "?Y"]},
                {"relation": "location", "participants": ["?Y", "?L"]},
            ],
            {"relation": "location", "participants": ["?X", "?L"]},
        )
        result = self.engine.apply_conditional("locrule", [c1.record_id, loc.record_id])
        self.assertIsNone(result)

    def test_ror23_conclusion_temporal_from_binding(self):
        present = self.engine.add_asserted(["book", "car"], "present_in")
        event = self.engine.add_asserted(["meeting", "office", "15:00"], "event")
        self.engine.register_conditional_rule(
            "arrive",
            [
                {"relation": "present_in", "participants": ["?item", "?vehicle"]},
                {"relation": "event", "participants": ["?event_id", "?destination", "?required_time"]},
            ],
            {"relation": "location", "participants": ["?item", "?destination"], "temporal_scope": "?required_time"},
        )
        derived = self.engine.apply_conditional("arrive", [present.record_id, event.record_id])
        self.assertIsNotNone(derived)
        self.assertEqual(derived.participants, ["book", "office"])
        self.assertEqual(derived.temporal_scope, "15:00")

    def test_ror24_temporal_form_required(self):
        base = self.engine.add_asserted(["item"], "loc")
        evidence = self.engine.add_asserted(["item"], "loc", temporal_scope="at 15:00")
        result = self.engine.apply_temporal(base.record_id, "at 15:00", evidence.record_id)
        self.assertIsNone(result)

    def test_ror25_discard_leaves_base_unchanged(self):
        rec = self.engine.add_asserted(["a", "b"], "rel")
        self.engine.open_branch("gone", [])
        self.engine.branch_withdraw("gone", rec.record_id)
        base_status = self.engine.records[rec.record_id].record_support_status
        self.engine.discard_branch("gone")
        self.assertNotIn("gone", self.engine.branches)
        self.assertEqual(self.engine.records[rec.record_id].record_support_status, base_status)
        self.assertTrue(any(e.get("event") == "branch_discarded" for e in self.engine.trace))

    def test_ror26_remedy_reports_four_elements_without_minimality(self):
        missing = self.engine.add_asserted(["task", "agent"], "assigned", evidence_polarity="contradictory")
        self.engine.withdraw(missing.record_id)
        result = self.engine.propose_remedy(
            [missing.content_id],
            missing.content_id,
            [missing.record_id],
            ["restore assignment"],
        )
        self.assertEqual(result["condition"], missing.content_id)
        self.assertEqual(result["dependency"], [missing.record_id])
        self.assertEqual(result["assumptions"], ["restore assignment"])
        self.assertIn("would_satisfy", result)
        self.assertFalse(result["minimality_claimed"])
        self.assertTrue(any(e.get("event") == "remedy_proposed" for e in self.engine.trace))

    def test_ror31_legacy_label_cannot_justify_complete_scope(self):
        rec = self.engine.add_asserted(["a", "b"], "rel")
        self.engine.register_index("legacy", lambda r: r.relation_type, coverage_evidence="verified")
        result = self.engine.retrieve("legacy", "rel", objective_population=[rec.record_id])
        self.assertIsNone(result.get("scope_claim"))
        self.assertFalse(result["covers_objective_population"])
        self.assertEqual(result["completeness_under_selection"], "incomplete_under_selection")

    def test_ror32_derived_coverage_can_justify_complete_scope(self):
        rec = self.engine.add_asserted(["a", "b"], "rel")
        self.engine.register_index(
            "derived",
            lambda r: r.relation_type,
            declared_population=[rec.record_id],
        )
        result = self.engine.retrieve("derived", "rel", objective_population=[rec.record_id])
        self.assertEqual(result["coverage_evidence"], "verified")
        self.assertTrue(result["covers_objective_population"])
        self.assertEqual(result.get("scope_claim"), "UNSUPPORTED_WITHIN_DECLARED_COMPLETE_SCOPE")

    def test_ror33_prepared_store_unchanged_by_online_operations(self):
        source = RelationalEngine()
        rec = source.add_asserted(["a", "b"], "rel")
        store = PreparedStore()
        store.publish([rec])
        store.build_index("by_type", lambda r: r.relation_type, declared_population=[rec.record_id])
        before = store.query("by_type", "rel")
        online = RelationalEngine()
        online.attach_prepared_store(store)
        online.add_asserted(["c", "d"], "rel")
        online.open_branch("hyp", [])
        online.discard_branch("hyp")
        online.retrieve_prepared("by_type", "rel", objective_population=[rec.record_id])
        after = store.query("by_type", "rel")
        self.assertEqual(before, after)
        self.assertTrue(store.frozen)

    def test_ror28_index_coverage_derived_from_declared_population(self):

        present = self.engine.add_asserted(["a", "b"], "rel")
        self.engine.register_index(
            "by_type5",
            lambda r: r.relation_type,
            declared_population=[present.record_id, "missing"],
            coverage_evidence="verified",
        )
        result = self.engine.retrieve("by_type5", "rel")
        self.assertEqual(result["coverage_evidence"], "unverified")
        self.assertEqual(result["completeness_under_selection"], "incomplete_under_selection")

    def test_ror29_prepared_store_derives_coverage_and_is_immutable(self):
        source = RelationalEngine()
        rec = source.add_asserted(["book", "bag"], "containment")
        store = PreparedStore()
        store.publish([rec])
        try:
            store.publish([rec])
            self.fail("second publish must be refused")
        except RuntimeError:
            pass
        store.build_index("by_type", lambda r: r.relation_type, declared_population=[rec.record_id])
        queried = store.query("by_type", "containment")
        self.assertEqual(queried["coverage_evidence"], "verified")
        self.assertEqual(len(queried["records"]), 1)
        # Missing declared member cannot be labeled verified.
        store2 = PreparedStore()
        store2.publish([rec])
        store2.build_index("by_type", lambda r: r.relation_type, declared_population=[rec.record_id, "absent"])
        self.assertEqual(store2.query("by_type", "containment")["coverage_evidence"], "unverified")

    def test_ror30_online_query_uses_prepared_store_without_reconstruction(self):
        source = RelationalEngine()
        rec = source.add_asserted(["a", "b"], "rel")
        store = PreparedStore()
        store.publish([rec])
        store.build_index("by_type", lambda r: r.relation_type, declared_population=[rec.record_id])
        online = RelationalEngine()
        self.assertEqual(len(online.records), 0)
        online.attach_prepared_store(store)
        result = online.retrieve_prepared("by_type", "rel", objective_population=[rec.record_id])
        self.assertEqual(result["source"], "prepared_store")
        self.assertEqual(result["coverage_evidence"], "verified")
        self.assertEqual(len(result["records"]), 1)
        self.assertEqual(len(online.records), 0)

    def test_ror27_scope_claim_requires_population_coverage(self):
        self.engine.add_asserted(["a", "b"], "rel")
        self.engine.register_index("by_type4", lambda r: r.relation_type, coverage_evidence="verified")
        incomplete = self.engine.retrieve("by_type4", "rel", objective_population=["not-present"])
        self.assertFalse(incomplete["covers_objective_population"])
        self.assertIsNone(incomplete.get("scope_claim"))
        covered = self.engine.retrieve("by_type4", "rel", objective_population=[])
        self.assertFalse(covered["covers_objective_population"])


class FaultInjectionTests(unittest.TestCase):
    """Mandatory Stage A checks. These must fail against the current single-antecedent engine."""

    def test_fault_unrelated_antecedent_detected(self):
        engine = RelationalEngine()
        unrelated = engine.add_asserted(["x", "y"], "other")
        engine.register_conditional_rule(
            "bad", {"relation": "containment", "participants": ["?X", "?Y"]}, {"relation": "conc", "participants": ["?X"]}
        )
        result = engine.apply_conditional("bad", [unrelated.record_id])
        self.assertIsNone(result, "Must reject unrelated antecedent")

    def test_fault_branch_isolation_detected(self):
        engine = RelationalEngine()
        rec = engine.add_asserted(["a", "b"], "rel")
        engine.open_branch("b", [])
        engine.branch_withdraw("b", rec.record_id)
        self.assertEqual(engine.records[rec.record_id].record_support_status, "supported")

    def test_fault_missing_second_antecedent(self):
        """Multi-antecedent rule must reject when only one of two required premises is supplied."""
        engine = RelationalEngine()
        a1 = engine.add_asserted(["book", "bag"], "containment")
        engine.register_conditional_rule(
            "multi",
            {"relation": "containment", "participants": ["?X", "?Y"], "min_antecedents": 2},
            {"relation": "containment", "participants": ["?X", "car"]},
        )
        result = engine.apply_conditional("multi", [a1.record_id])
        self.assertIsNone(result, "Must reject missing second antecedent")

    def test_fault_inconsistent_shared_variable(self):
        """Bindings for the same variable must be consistent across antecedents."""
        engine = RelationalEngine()
        a1 = engine.add_asserted(["book", "bag"], "containment")
        a2 = engine.add_asserted(["table", "car"], "containment")
        engine.register_conditional_rule(
            "multi2",
            {"relation": "containment", "participants": ["?X", "?Y"], "min_antecedents": 2},
            {"relation": "location", "participants": ["?X"]},
        )
        result = engine.apply_conditional("multi2", [a1.record_id, a2.record_id])
        self.assertIsNone(result, "Must reject inconsistent variable binding")


if __name__ == "__main__":
    unittest.main(verbosity=2)
