from pathlib import Path

from s2m.preparation.compiler import compile_snapshot


def test_preparation_compiles_required_artifacts(tmp_path: Path):
    prework_root = Path(__file__).resolve().parents[2] / "s2m" / "prework"
    output_path = tmp_path / "snapshot.json"
    result = compile_snapshot(prework_root, output_path)
    assert result["snapshot_version"] == "KS_0001"
    assert result["dictionary_version"] == "DICT_0001"
    assert result["validation"]["dictionary_count"] == 7
    assert result["snapshot_hash"]
