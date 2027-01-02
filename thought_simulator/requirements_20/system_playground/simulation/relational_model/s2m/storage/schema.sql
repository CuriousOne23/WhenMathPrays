CREATE TABLE IF NOT EXISTS relations (
    relation_id TEXT PRIMARY KEY,
    predicate TEXT NOT NULL,
    subject_name TEXT NOT NULL,
    object_name TEXT NOT NULL,
    source_type TEXT NOT NULL,
    epistemic_status TEXT NOT NULL,
    support_state TEXT NOT NULL,
    evidence_source TEXT NOT NULL,
    snapshot_version TEXT NOT NULL,
    turn_id INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS support_sets (
    support_set_id TEXT PRIMARY KEY,
    conclusion_id TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS support_premises (
    support_set_id TEXT NOT NULL,
    premise_id TEXT NOT NULL,
    PRIMARY KEY (support_set_id, premise_id)
);

CREATE TABLE IF NOT EXISTS reverse_deps (
    supporter_id TEXT NOT NULL,
    conclusion_id TEXT NOT NULL,
    PRIMARY KEY (supporter_id, conclusion_id)
);

CREATE TABLE IF NOT EXISTS checkpoints (
    turn_id INTEGER PRIMARY KEY,
    sequence_num INTEGER NOT NULL,
    frontier_identity TEXT,
    inference_status TEXT NOT NULL,
    summary_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS structured_events (
    seq_id INTEGER PRIMARY KEY AUTOINCREMENT,
    turn_id INTEGER NOT NULL,
    event_type TEXT NOT NULL,
    payload_json TEXT NOT NULL
);
