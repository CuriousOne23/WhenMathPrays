"""ROR Requirements-Driven Testbench (Stage A).

Derived from the approved specifications. Expected behavior is defined independently of the current implementation.
This file is the acceptance authority for the behavioral invariants. It does not execute the full experimental scenarios.
"""

import unittest
from relational_model.engine import RelationalEngine
from relational_model.objects import RelationalRecord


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
