"""Independent CP4 process and real HTTP MCP. Only provider replies are simulated."""

import asyncio
import json
from pathlib import Path
import socket
import subprocess
import sys
import time

import httpx
import ollama
import pytest

from app import providers
from day3 import agent, menu, server
from day3.evidence import mismatch
from scripts.package_starters import content


def test_checkpoints_match_course_and_edits_survive(tmp_path):
    server.prepare_lab(tmp_path)
    for stage in range(5):
        for name, payload in content("research", stage).items():
            assert (tmp_path / f"CP{stage}" / name).read_bytes() == payload
    data = tmp_path / "CP4/data/research_data.csv"
    data.write_text("student edit")
    server.prepare_lab(tmp_path)
    assert data.read_text() == "student edit"
    code = tmp_path / "CP4/server.py"
    code.write_text("changed")
    with pytest.raises(ValueError, match="differs"):
        server.prepare_lab(tmp_path)
    assert code.read_text() == "changed"


@pytest.fixture(scope="module")
def running(tmp_path_factory):
    folder = tmp_path_factory.mktemp("day3")
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    url = f"http://127.0.0.1:{port}/mcp"
    # Isolate the generated files, credentials and port from any instructor session.
    launch = """
import sys
from pathlib import Path
from day3 import server
server.PORT = int(sys.argv[1])
server.URL = sys.argv[2]
server.LAB = Path(sys.argv[3])
server.TOKEN_FILE = server.LAB / "session.token"
server.main()
"""
    token = folder / "session.token"
    proc = subprocess.Popen([sys.executable, "-c", launch, str(port), url, str(folder)],
                            cwd=Path(__file__).resolve().parents[1])
    try:
        deadline = time.monotonic() + 20
        while time.monotonic() < deadline and proc.poll() is None:
            if token.exists():
                try:
                    with socket.create_connection(("127.0.0.1", port), timeout=.5):
                        break
                except OSError:
                    pass
            time.sleep(.05)
        else:
            pytest.fail("CP4 failed to start")
        yield url, token
    finally:
        proc.terminate()
        proc.wait(timeout=10)


@pytest.fixture
def live(running, monkeypatch):
    url, token = running
    monkeypatch.setattr(agent, "URL", url)
    monkeypatch.setattr(agent, "TOKEN_FILE", token)
    return token.parent / "CP4/data/research_data.csv"


def test_real_cp4_reads_the_live_copy_and_recovers(live, capsys):
    with httpx.Client(trust_env=False) as http:
        assert http.post(agent.URL, json={}).status_code == 401

    async def exercise():
        async with agent.client() as cp4:
            for a, b, expected in [("A", "B", 14.2), ("A", "A", None), ("B", "A", -14.2)]:
                result = await cp4.call_tool("compare_groups", {"group_a": a, "group_b": b})
                assert result.is_error == (expected is None)
                if expected is not None:
                    assert result.structured_content["difference"] == expected
    asyncio.run(exercise())
    original = live.read_bytes()
    try:
        live.write_bytes(original.replace(b"1,A,45,68", b"1,A,45,73"))
        assert asyncio.run(agent.direct())
        assert '"difference": 15.2' in capsys.readouterr().out
    finally:
        live.write_bytes(original)


@pytest.mark.parametrize("provider", ["ollama", "groq"])
def test_agent_sdk_to_cp4_and_back(provider, live, monkeypatch, capsys):
    seen = []
    def respond(request):
        payload = json.loads(request.content)
        seen.append(payload)
        message = {"role": "assistant", "content": ""}
        if len(seen) == 1:
            assert {t["function"]["name"] for t in payload["tools"]} == {
                "get_group_data", "calculate_learning_gain", "compare_groups"}
            if provider == "ollama":
                assert payload["options"]["temperature"] == 0
                assert all("14.2" not in msg["content"] for msg in payload["messages"])
            args = {"group_a": "A", "group_b": "B"}
            call = {"type": "function", "function": {"name": "compare_groups",
                    "arguments": json.dumps(args) if provider == "groq" else args}}
            if provider == "groq":
                call["id"] = "call_1"
            message["tool_calls"] = [call]
        else:
            result = payload["messages"][-1]
            assert result["role"] == "tool"
            assert json.loads(result["content"])["difference"] == 14.2
            if provider == "groq":
                assert result["tool_call_id"] == "call_1"
            else:
                assert result["tool_name"] == "compare_groups"
            message["content"] = "A minus B is 14.2 points. A gained 22.0 and B gained 7.8."
        if provider == "ollama":
            return httpx.Response(200, json={"model": "test", "done": True, "message": message})
        return httpx.Response(200, json={"id": "test", "object": "chat.completion", "created": 1,
            "model": "test", "choices": [{"index": 0, "finish_reason": "stop", "message": message}]})

    transport = httpx.MockTransport(respond)
    monkeypatch.setattr(providers, "settings", lambda: {
        "GROQ_MODEL": "test", "GROQ_API_KEY": "fake-test-key", "OLLAMA_MODEL": "test"})
    factory = providers.groq_client
    monkeypatch.setattr(providers, "groq_client", lambda key: factory(key, transport=transport))
    monkeypatch.setattr(providers, "ollama_client", lambda host, timeout: ollama.Client(
        host=host, timeout=timeout, trust_env=False, transport=transport))
    assert asyncio.run(agent.ask(provider, agent.QUESTION))
    out = capsys.readouterr().out
    assert len(seen) == 2
    assert out.index("tools/list") < out.index("message.tool_calls") < out.index("tools/call")
    assert out.index('[success]') < out.index('Answer: A minus B')
    assert "fake-test-key" not in out and agent.TOKEN_FILE.read_text() not in out


def test_text_only_is_not_mcp_evidence(live, monkeypatch, capsys):
    monkeypatch.setattr(providers, "configuration", lambda p: ("test", "", {}))
    async def text_only(*args, **kwargs):
        return "test", {"content": "14.2 points"}
    monkeypatch.setattr(providers, "complete", text_only)
    assert not asyncio.run(agent.ask("ollama", agent.QUESTION))
    out = capsys.readouterr().out
    assert "NO SUCCESSFUL MCP CALL" in out and "[tools/call]" not in out
    assert "14.2 points" not in out


def test_explicit_cloud_consent(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["day3.agent", "groq"])
    with pytest.raises(SystemExit) as exit_code:
        agent.main()
    assert exit_code.value.code == 2


@pytest.mark.parametrize("action, difference", [("g3", "+14.2"), ("g4", "−14.2")])
def test_groq_menu_two_gains_through_sdk(action, difference, live, monkeypatch, capsys):
    """Replay two model proposals, with real CP4 results in the next SDK requests."""
    seen = []

    def respond(request):
        payload = json.loads(request.content)
        seen.append(payload)
        assert payload["tool_choice"] == "auto"
        assert {t["function"]["name"] for t in payload["tools"]} == agent.model_chat.ALLOWED
        assert "14.2" not in payload["messages"][0]["content"]
        results = [m for m in payload["messages"] if m["role"] == "tool"]
        assert len(results) == len(seen) - 1
        for item, group, gain in zip(results, "AB", (22.0, 7.8)):
            assert item["tool_call_id"] == "call_" + group
            data = json.loads(item["content"])
            assert (data["group"], data["mean_gain"]) == (group, gain)
        message = {"role": "assistant", "content": ""}
        if len(results) < 2:
            group = "AB"[len(results)]  # Deliberately A first even in the B - A preset.
            message["tool_calls"] = [{"type": "function", "id": "call_" + group, "function": {
                "name": "calculate_learning_gain", "arguments": json.dumps({"group": group})}}]
        else:
            message["content"] = f"A 22.0, B 7.8. Signed difference: {difference} score points."
        return httpx.Response(200, json={"id": "test", "object": "chat.completion", "created": 1,
            "model": "openai/gpt-oss-20b", "choices": [{"index": 0, "message": message,
                "finish_reason": "tool_calls" if "tool_calls" in message else "stop"}]})

    factory = providers.groq_client
    monkeypatch.setattr(providers, "settings", lambda: {
        "GROQ_MODEL": "openai/gpt-oss-20b", "GROQ_API_KEY": "fake-test-key"})
    monkeypatch.setattr(providers, "groq_client", lambda key: factory(key, transport=httpx.MockTransport(respond)))
    monkeypatch.setattr(sys, "argv", menu.agent_args(action)[1:])
    assert agent.main() == 0
    out = capsys.readouterr().out
    assert len(seen) == 3 and out.count("[tools/call]") == 2
    assert "two CP4 gains" in out and "Answer: A 22.0" in out
    assert "CP4 order:" not in out and "DIRECT MCP" not in out


def test_two_gains_verify_the_requested_difference_and_live_data():
    def single(group, gain):
        return {"name": "calculate_learning_gain", "arguments": {"group": group}, "status": "success",
                "result": {"group": group, "mean_gain": gain, "unit": "score points"}}

    a, b = single("A", 23.0), single("B", 7.8)
    report = {"provider": "groq", "evidence_status": "tool_backed", "calls": [b, a],
              "answer": "A 23, B 7.8. Difference +15.2 points."}
    assert mismatch("3", report) is None
    assert mismatch("3", report, original=True)
    assert mismatch("4", report)
    assert mismatch("3", dict(report, provider="ollama"))
    for answer in ("A 23, B 7.8", "15.2", "23, 7.8, 14.2", "23, 7.8, −15.2", "23, 7.8, ±15.2 and -15.2"):
        assert mismatch("3", dict(report, answer=answer))
    for calls in ([a, a], [a, b, b], [a, dict(b, status="tool_error")],
                  [a, dict(b, name="get_group_data")], [a, dict(b, result=a["result"])],
                  [a, dict(b, result=dict(b["result"], unit="percent"))],
                  [a, single("B", None)], [a, single("B", True)], [a, single("B", float("nan"))]):
        assert mismatch("3", dict(report, calls=calls))
