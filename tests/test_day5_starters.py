"""Exercise the downloadable CP4 projects with real MCP and scripted model choices."""
import asyncio
import importlib.util
import json
from zipfile import ZipFile

import pytest

from scripts.package_starters import build_starters


@pytest.mark.parametrize("case,tool,args,expected", [
    ("research", "compare_groups", {"group_a": "A", "group_b": "B"}, {"difference": 14.2}),
    ("literature", "filter_references", {"topic": "education", "min_year": 2025}, {"ids": ["L2", "L5"]}),
    ("planner", "calculate_remaining_hours", {"phase": "All"}, {"remaining_hours": 20}),
])
def test_participant_agent(tmp_path, case, tool, args, expected, capsys):
    build_starters(tmp_path)
    root = tmp_path / "my project"
    with ZipFile(tmp_path / "downloads/starters" / f"{case}-cp4-final-template.zip") as archive:
        archive.extractall(root)
    assert (root / "START-HERE.md").is_file()
    tasks = json.loads((root / ".vscode/tasks.json").read_text(encoding="utf-8"))["tasks"]
    assert [t["args"] for t in tasks] == [["prepare.py"], ["agent.py"]]
    spec = importlib.util.spec_from_file_location("participant_agent", root / "agent.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    def select(question, tools):
        assert question == module.QUESTION and "__QUESTION__" not in question
        assert len(tools) == 3
        assert tool in {t.name for t in tools}
        return [{"function": {"name": tool, "arguments": args}}]

    result = asyncio.run(module.run(module.QUESTION, select))
    assert all(result[k] == v for k, v in expected.items())
    module.show(result)
    output = capsys.readouterr().out
    assert module.LIMIT in output and "Server result" in output
    assert {"research": "+14.2", "literature": "L2, L5", "planner": "20 planned hours"}[case] in output


def test_no_invented_call(tmp_path):
    build_starters(tmp_path)
    with ZipFile(tmp_path / "downloads/starters/research-cp4-final-template.zip") as archive:
        archive.extractall(tmp_path)
    spec = importlib.util.spec_from_file_location("local_agent", tmp_path / "agent.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for calls in ([], [{"function": {"name": "unlisted", "arguments": {}}}], [{}, {}]):
        assert isinstance(asyncio.run(module.run("Unsupported", lambda q, t: calls)), str)
