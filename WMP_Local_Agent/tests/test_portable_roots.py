import importlib.util
import os
from pathlib import Path
import shutil
import sys


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC = PROJECT_ROOT / "src"
sys.path.insert(0, str(SRC))

import roots


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def make_relocated_copy(tmp_path: Path) -> tuple[Path, Path]:
    relocated = tmp_path / "WMP_Local_Agent"
    relocated_src = relocated / "src"
    relocated_src.mkdir(parents=True)
    (tmp_path / ".git").mkdir()
    shutil.copy2(SRC / "roots.py", relocated_src / "roots.py")
    shutil.copy2(SRC / "agent_state.py", relocated_src / "agent_state.py")
    shutil.copy2(SRC / "command_log.py", relocated_src / "command_log.py")
    shutil.copy2(SRC / "replay.py", relocated_src / "replay.py")
    (relocated / "launch_local_agent.cmd").write_text("@echo off\n", encoding="utf-8")
    return relocated, relocated_src


def test_root_resolution_is_location_independent(tmp_path, monkeypatch):
    relocated, relocated_src = make_relocated_copy(tmp_path)
    module = load_module("relocated_roots", relocated_src / "roots.py")
    monkeypatch.chdir(tmp_path)

    resolved = module.derive_roots(relocated_src / "roots.py")

    assert resolved["LOCAL_AGENT"]["path"] == relocated.resolve()
    assert resolved["WHEN_MATH_PRAYS"]["path"] == tmp_path.resolve()


def test_named_root_escape_is_rejected(tmp_path):
    relocated, relocated_src = make_relocated_copy(tmp_path)
    module = load_module("escape_roots", relocated_src / "roots.py")

    outside = tmp_path / "outside.txt"
    try:
        module.resolve_path("LOCAL_AGENT", "../outside.txt")
    except ValueError as exc:
        assert "escapes approved root" in str(exc)
    else:
        raise AssertionError("Named-root escape was not rejected")
    assert outside.parent == tmp_path


def test_relocated_log_and_replay_paths_are_isolated(tmp_path, monkeypatch):
    relocated, relocated_src = make_relocated_copy(tmp_path)
    monkeypatch.chdir(tmp_path)
    sys.modules.pop("roots", None)
    sys.modules.pop("relocated_roots", None)
    sys.path.insert(0, str(relocated_src))
    agent_state = load_module("relocated_agent_state", relocated_src / "agent_state.py")
    command_log = load_module("relocated_command_log", relocated_src / "command_log.py")
    replay = load_module("relocated_replay", relocated_src / "replay.py")

    assert agent_state.PROJECT_ROOT == relocated.resolve()
    assert command_log.PROJECT_ROOT == relocated.resolve()
    assert replay.PROJECT_ROOT == relocated.resolve()
    assert agent_state.STATE_LOG.is_relative_to(relocated.resolve())
    assert command_log.ACTIVE_LOG.is_relative_to(relocated.resolve())
    assert replay.REPLAY_STATE_FILE.is_relative_to(relocated.resolve())
