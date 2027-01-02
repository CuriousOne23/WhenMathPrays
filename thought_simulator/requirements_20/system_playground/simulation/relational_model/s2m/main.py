"""S2M entry point."""

from pathlib import Path
from typing import Dict

from .preparation.compiler import compile_snapshot
from .runtime.conversation_engine import S2MConversationEngine
from .storage.repository import RelationalRepository


def build_engine(work_dir: Path) -> S2MConversationEngine:
    work_dir.mkdir(parents=True, exist_ok=True)
    prework_root = Path(__file__).parent / "prework"
    snapshot_path = work_dir / "prepared_snapshot.json"
    compile_snapshot(prework_root, snapshot_path)
    repository = RelationalRepository(work_dir / "s2m.sqlite3")
    engine = S2MConversationEngine(repository)
    engine.ingest_snapshot(snapshot_path)
    return engine


def resume_engine(work_dir: Path) -> S2MConversationEngine:
    repository = RelationalRepository(work_dir / "s2m.sqlite3")
    return S2MConversationEngine(repository)


def run_once(work_dir: Path, utterance: str) -> Dict[str, object]:
    engine = build_engine(work_dir)
    return engine.handle_turn(utterance)
