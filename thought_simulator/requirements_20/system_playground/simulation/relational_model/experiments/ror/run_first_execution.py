"""First bounded ROR experimental execution.

Runs Fixture A and Fixture B independently against an assertion-only baseline.
Does not modify the engine. All rules are prepared knowledge.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from relational_model.engine import RelationalEngine
from relational_model.prepared import PreparedStore


def publish_and_retrieve(engine, population_ids):
    store = PreparedStore()
    store.publish(list(engine.records.values()))
    store.build_index(
        "by_relation",
        lambda r: r.relation_type,
        declared_population=population_ids,
    )
    before = {
        key: store.query("by_relation", key)
        for key in ("containment", "location", "event", "transport", "access",
                    "prerequisite", "assigned", "deadline", "completable_before")
    }
    engine.attach_prepared_store(store)
    retrievals = []
    for key, payload in before.items():
        if payload and payload["records"]:
            retrievals.append(
                engine.retrieve_prepared(
                    "by_relation",
                    key,
                    objective_population=population_ids,
                )
            )
    after = {
        key: store.query("by_relation", key)
        for key in before
    }
    return store, retrievals, before == after


def baseline_status(records, required_content_ids):
    """Assertion-only: no conditional rules, no derived records."""
    engine = RelationalEngine()
    for rec in records:
        engine.add_asserted(
            list(rec.participants),
            rec.relation_type,
            temporal_scope=rec.temporal_scope,
            evidence_polarity=rec.evidence_polarity,
        )
    return engine.evaluate_ror_objective(required_content_ids)


def run_fixture_a():
    engine = RelationalEngine()
    book_bag = engine.add_asserted(["book", "bag"], "containment")
    bag_car = engine.add_asserted(["bag", "car"], "containment")
    car_home = engine.add_asserted(["car", "home"], "location")
    event = engine.add_asserted(["meeting", "office", "15:00"], "event")
    transport = engine.add_asserted(
        ["car", "home", "office", "before 15:00"], "transport"
    )
    access = engine.add_asserted(["office", "authorized"], "access")
    population = [r.record_id for r in engine.records.values()]
    store, retrievals, store_unchanged = publish_and_retrieve(engine, population)

    engine.register_conditional_rule(
        "trans_containment",
        [
            {"relation": "containment", "participants": ["?X", "?Y"]},
            {"relation": "containment", "participants": ["?Y", "?Z"]},
        ],
        {"relation": "containment", "participants": ["?X", "?Z"]},
    )
    engine.register_conditional_rule(
        "containment_location",
        [
            {"relation": "containment", "participants": ["?X", "?Y"]},
            {"relation": "location", "participants": ["?Y", "?L"]},
        ],
        {"relation": "location", "participants": ["?X", "?L"]},
    )
    engine.register_conditional_rule(
        "presence",
        [{"relation": "containment", "participants": ["?item", "?vehicle"]}],
        {"relation": "present_in", "participants": ["?item", "?vehicle"]},
    )
    engine.register_conditional_rule(
        "arrival",
        [
            {"relation": "present_in", "participants": ["?item", "?vehicle"]},
            {"relation": "transport", "participants": ["?vehicle", "?origin", "?destination", "?interval"]},
            {"relation": "event", "participants": ["?event_id", "?destination", "?required_time"]},
        ],
        {
            "relation": "location",
            "participants": ["?item", "?destination"],
            "temporal_scope": "?interval",
        },
    )
    engine.register_conditional_rule(
        "availability",
        [
            {"relation": "location", "participants": ["?item", "?destination"]},
            {"relation": "access", "participants": ["?destination", "?auth"]},
            {"relation": "event", "participants": ["?event_id", "?destination", "?required_time"]},
        ],
        {"relation": "available", "participants": ["?item", "?event_id"]},
    )

    containment = engine.apply_conditional(
        "trans_containment", [book_bag.record_id, bag_car.record_id]
    )
    location_home = engine.apply_conditional(
        "containment_location",
        [containment.record_id, car_home.record_id] if containment else [],
    )
    present = engine.apply_conditional(
        "presence", [containment.record_id] if containment else []
    )
    arrival = engine.apply_conditional(
        "arrival",
        [present.record_id, transport.record_id, event.record_id] if present else [],
    )
    available = engine.apply_conditional(
        "availability",
        [arrival.record_id, access.record_id, event.record_id] if arrival else [],
    )
    required = [available.content_id] if available else ["missing-available"]
    initial = engine.evaluate_ror_objective(required)

    engine.open_branch("transport_failure", ["withdraw transport"])
    engine.branch_withdraw("transport_failure", transport.record_id)
    snap = engine.branches["transport_failure"]["snapshot"]
    branch_eval = engine.evaluate_in_branch("transport_failure", required)
    present_state = (
        snap[present.record_id].record_support_status if present and present.record_id in snap else None
    )
    arrival_state = (
        snap[arrival.record_id].record_support_status if arrival and arrival.record_id in snap else None
    )
    engine.discard_branch("transport_failure")
    after_discard = engine.records[transport.record_id].record_support_status
    remedy = engine.propose_remedy(
        required,
        transport.content_id,
        [transport.record_id],
        ["restore transport(car, home, office, before 15:00)"],
    )
    baseline = baseline_status(list(store._records.values()), required)
    return {
        "scenario": "A",
        "store_unchanged": store_unchanged,
        "retrieval_count": len(retrievals),
        "retrieval_coverage": sorted({r.get("coverage_evidence") for r in retrievals}),
        "derivations": {
            "containment_book_car": None if not containment else containment.participants,
            "containment_supports": None if not containment else list(containment.support_ids),
            "location_home": None if not location_home else location_home.participants,
            "present_in": None if not present else present.participants,
            "arrival": None if not arrival else [arrival.participants, arrival.temporal_scope],
            "available": None if not available else available.participants,
        },
        "initial_status": initial.get("status"),
        "branch_status": branch_eval.get("status"),
        "branch_states": branch_eval.get("evidence_states"),
        "present_after_transport_withdrawal": present_state,
        "arrival_after_transport_withdrawal": arrival_state,
        "base_transport_after_discard": after_discard,
        "remedy": remedy,
        "baseline_status": baseline.get("status"),
        "limitations": [
            "Arrival interval is bound from the prepared transport record. The engine does not compare 15:00 values or construct a before-interval.",
            "Pattern matching does not enforce temporal_scope. The correct arrival record was supplied explicitly.",
        ],
    }


def run_fixture_b():
    engine = RelationalEngine()
    prereq = engine.add_asserted(["task", "resource_X"], "prerequisite")
    assigned = engine.add_asserted(["resource_X", "agent"], "assigned")
    deadline = engine.add_asserted(["task", "17:00"], "deadline")
    before = engine.add_asserted(["task", "17:00"], "completable_before")
    population = [r.record_id for r in engine.records.values()]
    store, retrievals, store_unchanged = publish_and_retrieve(engine, population)

    engine.register_conditional_rule(
        "ready_rule",
        [
            {"relation": "prerequisite", "participants": ["?T", "?R"]},
            {"relation": "assigned", "participants": ["?R", "?A"]},
        ],
        {"relation": "ready", "participants": ["?T"]},
    )
    engine.register_conditional_rule(
        "completable_rule",
        [
            {"relation": "ready", "participants": ["?T"]},
            {"relation": "completable_before", "participants": ["?T", "?deadline"]},
        ],
        {"relation": "completable", "participants": ["?T"]},
    )
    ready = engine.apply_conditional("ready_rule", [prereq.record_id, assigned.record_id])
    completable = engine.apply_conditional(
        "completable_rule",
        [ready.record_id, before.record_id] if ready else [],
    )
    required = [
        assigned.content_id,
        ready.content_id if ready else "missing-ready",
        before.content_id,
    ]
    initial = engine.evaluate_ror_objective(required)

    engine.open_branch("withdraw_assignment", ["withdraw assignment only"])
    engine.branch_withdraw("withdraw_assignment", assigned.record_id)
    withdrawal_eval = engine.evaluate_in_branch("withdraw_assignment", required)
    engine.discard_branch("withdraw_assignment")

    contradictory = engine.add_asserted(
        ["resource_X", "agent"], "assigned", evidence_polarity="contradictory"
    )
    contradiction_eval = engine.evaluate_ror_objective(required)
    assigned_state = engine.content_evidence_state(assigned.content_id)

    # Causal reuse on a fresh sequence: ready used in completable, then assignment withdrawn.
    reuse = RelationalEngine()
    p2 = reuse.add_asserted(["task", "resource_X"], "prerequisite")
    a2 = reuse.add_asserted(["resource_X", "agent"], "assigned")
    b2 = reuse.add_asserted(["task", "17:00"], "completable_before")
    reuse.register_conditional_rule(
        "ready_rule",
        [
            {"relation": "prerequisite", "participants": ["?T", "?R"]},
            {"relation": "assigned", "participants": ["?R", "?A"]},
        ],
        {"relation": "ready", "participants": ["?T"]},
    )
    reuse.register_conditional_rule(
        "completable_rule",
        [
            {"relation": "ready", "participants": ["?T"]},
            {"relation": "completable_before", "participants": ["?T", "?deadline"]},
        ],
        {"relation": "completable", "participants": ["?T"]},
    )
    ready2 = reuse.apply_conditional("ready_rule", [p2.record_id, a2.record_id])
    comp2 = reuse.apply_conditional("completable_rule", [ready2.record_id, b2.record_id])
    before_withdraw = reuse.evaluate_ror_objective(
        [a2.content_id, ready2.content_id, b2.content_id]
    )
    ready_id = ready2.content_id
    reuse.withdraw(a2.record_id)
    after_withdraw = reuse.evaluate_ror_objective(
        [a2.content_id, ready2.content_id, b2.content_id]
    )
    remedy = engine.propose_remedy(
        required,
        assigned.content_id,
        [assigned.record_id],
        ["restore assigned(resource_X, agent) and remove contradictory evidence"],
    )
    baseline = baseline_status(
        [prereq, assigned, deadline, before],
        required,
    )
    return {
        "scenario": "B",
        "store_unchanged": store_unchanged,
        "retrieval_count": len(retrievals),
        "retrieval_coverage": sorted({r.get("coverage_evidence") for r in retrievals}),
        "derivations": {
            "ready": None if not ready else ready.participants,
            "ready_supports": None if not ready else list(ready.support_ids),
            "completable": None if not completable else completable.participants,
            "completable_supports": None if not completable else list(completable.support_ids),
        },
        "initial_status": initial.get("status"),
        "withdrawal_only_status": withdrawal_eval.get("status"),
        "withdrawal_states": withdrawal_eval.get("evidence_states"),
        "contradiction_status": contradiction_eval.get("status"),
        "assigned_evidence_after_contradiction": assigned_state,
        "causal_reuse": {
            "ready_content": ready_id,
            "before": before_withdraw.get("status"),
            "after_assignment_withdrawal": after_withdraw.get("status"),
            "ready_support_after": ready2.record_support_status,
            "completable_support_after": comp2.record_support_status,
        },
        "remedy": remedy,
        "baseline_status": baseline.get("status"),
        "deadline_used_as_temporal_evidence": False,
        "limitations": [
            "Contradiction was added while the positive assignment remained supported, so the evidence state is both, not explicitly_contradicted alone.",
            "The deadline record was not used to infer temporal satisfaction. completable_before was the explicit temporal evidence.",
        ],
    }


def main():
    results = {"A": run_fixture_a(), "B": run_fixture_b()}
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
