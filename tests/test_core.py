import tempfile
from pathlib import Path

from scriptjaviercmst_kit.core import ScriptjaviercmstTool


def test_plan_empty_dir():
    with tempfile.TemporaryDirectory() as tmp:
        assert ScriptjaviercmstTool(tmp).plan() == []


def test_category_of_known_and_unknown():
    sorter = ScriptjaviercmstTool(".")
    assert sorter.category_of("a.png") == "images"
    assert sorter.category_of("a.unknown") == "other"


def test_apply_moves_files():
    with tempfile.TemporaryDirectory() as tmp:
        Path(tmp, "note.md").write_text("hi", encoding="utf-8")
        moved = ScriptjaviercmstTool(tmp).apply()
        assert moved == [("note.md", "docs")]
        assert Path(tmp, "docs", "note.md").is_file()
