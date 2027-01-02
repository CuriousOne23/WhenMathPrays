"""SQLite repository for prepared and conversational S2M state."""

import json
import sqlite3
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

from ..models import Relation


class RelationalRepository:
    def __init__(self, db_path: Path):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.connection = sqlite3.connect(str(self.db_path))
        self.connection.row_factory = sqlite3.Row
        self._init_schema()

    def _init_schema(self) -> None:
        schema_path = Path(__file__).with_name("schema.sql")
        script = schema_path.read_text(encoding="utf-8")
        self.connection.executescript(script)
        self.connection.commit()

    def close(self) -> None:
        self.connection.close()

    def upsert_relation(self, relation: Relation, snapshot_version: str, turn_id: int) -> None:
        self.connection.execute(
            """
            INSERT OR REPLACE INTO relations (
                relation_id, predicate, subject_name, object_name, source_type,
                epistemic_status, support_state, evidence_source, snapshot_version, turn_id
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                relation.relation_id,
                relation.predicate,
                relation.subject,
                relation.object_value,
                relation.source,
                relation.epistemic_status,
                relation.support_state,
                relation.evidence_source,
                snapshot_version,
                turn_id,
            ),
        )
        self.connection.commit()

    def add_support_set(self, support_set_id: str, conclusion_id: str, premise_ids: Iterable[str]) -> None:
        self.connection.execute(
            "INSERT OR REPLACE INTO support_sets (support_set_id, conclusion_id) VALUES (?, ?)",
            (support_set_id, conclusion_id),
        )
        self.connection.execute("DELETE FROM support_premises WHERE support_set_id = ?", (support_set_id,))
        for premise_id in premise_ids:
            self.connection.execute(
                "INSERT OR REPLACE INTO support_premises (support_set_id, premise_id) VALUES (?, ?)",
                (support_set_id, premise_id),
            )
            self.connection.execute(
                "INSERT OR REPLACE INTO reverse_deps (supporter_id, conclusion_id) VALUES (?, ?)",
                (premise_id, conclusion_id),
            )
        self.connection.commit()

    def relation(self, relation_id: str) -> Optional[Dict[str, object]]:
        row = self.connection.execute("SELECT * FROM relations WHERE relation_id = ?", (relation_id,)).fetchone()
        if row is None:
            return None
        return dict(row)

    def set_support_state(self, relation_id: str, support_state: str) -> None:
        self.connection.execute(
            "UPDATE relations SET support_state = ? WHERE relation_id = ?",
            (support_state, relation_id),
        )
        self.connection.commit()

    def relations_for_subject(self, subject: str, limit: int = 64) -> List[Dict[str, object]]:
        rows = self.connection.execute(
            """
            SELECT * FROM relations
            WHERE subject_name = ? AND support_state = 'supported'
            ORDER BY relation_id
            LIMIT ?
            """,
            (subject, limit),
        ).fetchall()
        return [dict(row) for row in rows]

    def query_predicate(self, predicate: str, subject: Optional[str] = None) -> List[Dict[str, object]]:
        if subject is None:
            rows = self.connection.execute(
                """
                SELECT * FROM relations
                WHERE predicate = ? AND support_state = 'supported'
                ORDER BY CASE epistemic_status WHEN 'TB' THEN 0 ELSE 1 END, relation_id
                """,
                (predicate,),
            ).fetchall()
        else:
            rows = self.connection.execute(
                """
                SELECT * FROM relations
                WHERE predicate = ? AND subject_name = ? AND support_state = 'supported'
                ORDER BY CASE epistemic_status WHEN 'TB' THEN 0 ELSE 1 END, relation_id
                """,
                (predicate, subject),
            ).fetchall()
        return [dict(row) for row in rows]

    def reverse_dependents(self, supporter_id: str, limit: int, offset: int) -> List[str]:
        rows = self.connection.execute(
            """
            SELECT conclusion_id FROM reverse_deps
            WHERE supporter_id = ?
            ORDER BY conclusion_id
            LIMIT ? OFFSET ?
            """,
            (supporter_id, limit, offset),
        ).fetchall()
        return [str(row["conclusion_id"]) for row in rows]

    def support_sets_for_conclusion(self, conclusion_id: str) -> List[Tuple[str, List[str]]]:
        support_rows = self.connection.execute(
            "SELECT support_set_id FROM support_sets WHERE conclusion_id = ? ORDER BY support_set_id",
            (conclusion_id,),
        ).fetchall()
        output: List[Tuple[str, List[str]]] = []
        for support_row in support_rows:
            support_set_id = str(support_row["support_set_id"])
            premise_rows = self.connection.execute(
                "SELECT premise_id FROM support_premises WHERE support_set_id = ? ORDER BY premise_id",
                (support_set_id,),
            ).fetchall()
            premise_ids = [str(row["premise_id"]) for row in premise_rows]
            output.append((support_set_id, premise_ids))
        return output

    def evaluate_support(self, conclusion_id: str) -> bool:
        support_sets = self.support_sets_for_conclusion(conclusion_id)
        if not support_sets:
            return False
        for _, premise_ids in support_sets:
            if not premise_ids:
                continue
            all_supported = True
            for premise_id in premise_ids:
                premise = self.relation(premise_id)
                if premise is None or premise["support_state"] != "supported":
                    all_supported = False
                    break
            if all_supported:
                return True
        return False

    def withdraw_with_propagation(
        self,
        start_relation_id: str,
        max_operations: int,
        max_depth: int,
        page_size: int,
    ) -> Dict[str, object]:
        if self.relation(start_relation_id) is None:
            return {"processed": 0, "pending_frontier": None}
        self.set_support_state(start_relation_id, "withdrawn")
        queue: List[Tuple[str, int]] = [(start_relation_id, 0)]
        processed = 0
        pending_frontier: Optional[str] = None
        visited: set = set()
        while queue:
            current, depth = queue.pop(0)
            if (current, depth) in visited:
                continue
            visited.add((current, depth))
            if depth >= max_depth:
                continue
            if processed >= max_operations:
                pending_frontier = current
                break
            offset = 0
            while True:
                dependents = self.reverse_dependents(current, page_size, offset)
                if not dependents:
                    break
                for dependent_id in dependents:
                    if processed >= max_operations:
                        pending_frontier = dependent_id
                        break
                    relation = self.relation(dependent_id)
                    if relation is None:
                        continue
                    should_stay_supported = self.evaluate_support(dependent_id)
                    if should_stay_supported:
                        processed += 1
                        continue
                    if relation["support_state"] != "withdrawn":
                        self.set_support_state(dependent_id, "withdrawn")
                        queue.append((dependent_id, depth + 1))
                    processed += 1
                if pending_frontier is not None:
                    break
                offset += page_size
            if pending_frontier is not None:
                break
        return {"processed": processed, "pending_frontier": pending_frontier}

    def write_structured_event(self, turn_id: int, event_type: str, payload: Dict[str, object]) -> None:
        self.connection.execute(
            "INSERT INTO structured_events (turn_id, event_type, payload_json) VALUES (?, ?, ?)",
            (turn_id, event_type, json.dumps(payload, sort_keys=True)),
        )
        self.connection.commit()

    def structured_events_for_turn(self, turn_id: int) -> List[Dict[str, object]]:
        rows = self.connection.execute(
            "SELECT seq_id, event_type, payload_json FROM structured_events WHERE turn_id = ? ORDER BY seq_id",
            (turn_id,),
        ).fetchall()
        return [
            {"seq_id": int(row["seq_id"]), "event_type": str(row["event_type"]), "payload": json.loads(str(row["payload_json"]))}
            for row in rows
        ]

    def relation_exists(self, relation_id: str) -> bool:
        row = self.connection.execute("SELECT 1 FROM relations WHERE relation_id = ? LIMIT 1", (relation_id,)).fetchone()
        return row is not None

    def write_checkpoint(
        self,
        turn_id: int,
        sequence: int,
        frontier_identity: Optional[str],
        inference_status: str,
        summary_json: str,
    ) -> None:
        self.connection.execute(
            """
            INSERT OR REPLACE INTO checkpoints
            (turn_id, sequence_num, frontier_identity, inference_status, summary_json)
            VALUES (?, ?, ?, ?, ?)
            """,
            (turn_id, sequence, frontier_identity, inference_status, summary_json),
        )
        self.connection.commit()

    def read_latest_checkpoint(self) -> Optional[Dict[str, object]]:
        row = self.connection.execute(
            """
            SELECT turn_id, sequence_num, frontier_identity, inference_status, summary_json
            FROM checkpoints
            ORDER BY turn_id DESC
            LIMIT 1
            """
        ).fetchone()
        if row is None:
            return None
        return {
            "turn_id": int(row["turn_id"]),
            "sequence_num": int(row["sequence_num"]),
            "frontier_identity": row["frontier_identity"],
            "inference_status": str(row["inference_status"]),
            "summary": json.loads(str(row["summary_json"])),
        }
