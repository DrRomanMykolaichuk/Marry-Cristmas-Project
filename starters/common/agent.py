"""Personalise the three lines below. Only use synthetic data with this local demo."""
import asyncio
import http.client
import json
from pathlib import Path
import sys

from mcp import Client, StdioServerParameters

ROLE = "__ROLE__"
QUESTION = "__QUESTION__"
LIMIT = "__LIMIT__"

ROOT = Path(__file__).resolve().parent
MODEL = "llama3.2:3b"


def ask_model(question, tools):
    """Ask local Ollama for a decision. Only the schema and question go to the model."""
    payload = {
        "model": MODEL, "stream": False, "options": {"temperature": 0},
        "messages": [
            {"role": "system", "content": ROLE + " Select exactly one listed tool for a supported "
             "question. Preserve names, case and order. If the question cannot be answered, "
             "request no tool. " + LIMIT},
            {"role": "user", "content": question},
        ],
        "tools": [{"type": "function", "function": {
            "name": t.name, "description": t.description, "parameters": t.input_schema,
        }} for t in tools],
    }
    conn = http.client.HTTPConnection("127.0.0.1", 11434, timeout=120)
    try:
        conn.request("POST", "/api/chat", json.dumps(payload), {"Content-Type": "application/json"})
        response = conn.getresponse()
        if response.status != 200:
            raise ValueError("Check that Ollama has the model " + MODEL + ".")
        return json.load(response)["message"].get("tool_calls") or []
    finally:
        conn.close()


async def run(question, choose=ask_model):
    """Run our local server as a separate process. Do not infer a call from text."""
    server = StdioServerParameters(command=sys.executable, args=["server.py"], cwd=str(ROOT))
    expected = json.loads((ROOT / "expected.json").read_text(encoding="utf-8"))
    allowed = {check["name"] for check in expected["checks"]}
    async with Client(server) as client:
        tools = (await client.list_tools()).tools
        if {t.name for t in tools} != allowed:
            return "The project tool list has changed. Review the server before continuing."
        try:
            calls = await asyncio.to_thread(choose, question, tools)
        except (OSError, http.client.HTTPException, KeyError, ValueError, TypeError):
            return "Check local Ollama and " + MODEL + ". No tool was called."
        if not isinstance(calls, list) or len(calls) != 1 or not isinstance(calls[0], dict):
            return "Please ask one question that a single tool can answer. No tool was called."
        call = calls[0].get("function")
        if not isinstance(call, dict) or not isinstance(call.get("name"), str) or call["name"] not in allowed:
            return "No recognised tool was selected."
        name, args = call["name"], call.get("arguments")
        schema = next(t.input_schema for t in tools if t.name == name)
        if not isinstance(args, dict) or set(args) != set(schema["properties"]):
            return "The request did not match the tool. Try specifying the input more clearly."
        print("Model selected", name, json.dumps(args, ensure_ascii=False))
        reply = await client.call_tool(name, args)
        if reply.is_error or not reply.structured_content:
            return "The server could not answer. Check the values in your question."
        return reply.structured_content


def show(result):
    """Keep the three starter questions easy to read without asking AI to rewrite numbers."""
    if isinstance(result, str):
        print(result)
        return
    print("Server result")
    values = result
    if "difference" in values:
        print(f"Mean gain for {values['group_a']} = {values['mean_gain_a']} points")
        print(f"Mean gain for {values['group_b']} = {values['mean_gain_b']} points")
        print(f"Difference = {values['difference']:+} score points")
    elif "remaining_hours" in values:
        print(f"{values['phase']} · {values['remaining_hours']} planned hours remaining")
    elif "ids" in values:
        print(f"Matching records · {values['count']}  {', '.join(values['ids'])}")
    else:
        print(json.dumps(values, ensure_ascii=False, indent=2))
    print("Remember ·", LIMIT)


if __name__ == "__main__":
    print(ROLE, "\nPress Enter to ask ·", QUESTION)
    try:
        prompt = input("Your question > ").strip() or QUESTION
        show(asyncio.run(run(prompt)))
    except (ExceptionGroup, OSError, ValueError):
        sys.exit("Could not complete this request. Check setup, the local project and Ollama.")

