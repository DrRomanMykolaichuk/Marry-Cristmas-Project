"""Ask a model to use the independently running Research CP4 server."""

import argparse
import asyncio
import json
import logging
import os

from app import model_chat, providers
from day3 import TOKEN_FILE, URL
from day3.evidence import mismatch
from hub.client import connect

MODEL = "llama3.2:3b"
INSTRUCTIONS = (
    "Use one available tool to answer the data question. Keep group labels exactly as requested, "
    "even for invalid inputs. In comparisons the two arguments are positional: the first group "
    "minus the second. After a result, report only the requested data, including the sign and units. "
    "Never infer statistical significance or causation. If there is an error, explain it briefly and stop."
)
BASELINE = ("You have no tools and no data. In one short sentence, state what information "
            "you need. Do not invent scores or call functions.")


def comparison(first, second):
    return (f"Compare mean learning gains. First group: {first}. Second group: {second}. "
            "Report both gains and the signed difference in score points.")


QUESTION = comparison("A", "B")
PROMPTS = {
    "1": "Show the synthetic records for group A and their count.",
    "2": "What is the mean learning gain for group B in score points?",
    "3": QUESTION,
    "4": comparison("B", "A"),
}
RECOVERY = "Choose D3 1 Server in Run Task or run python -m day3.server. Check port 8766 and the two-hour session."


def client():
    """Read at connection time so restarting terminal 1 also refreshes the token."""
    return connect(URL, TOKEN_FILE.read_text(encoding="ascii"))


def show(event, value):
    print(f"  [{event}] {json.dumps(value, ensure_ascii=False)}", flush=True)


async def direct():
    """An explicit model-free comparison. Never substitute this for a missing model call."""
    print("DIRECT MCP | no model")
    try:
        async with asyncio.timeout(20), client() as cp4:
            catalogue = [tool.name for tool in (await cp4.list_tools()).tools]
            show("tools/list", catalogue)
            if set(catalogue) != model_chat.ALLOWED:
                print("Unexpected catalogue. Check the CP4 server.")
                return False
            args = {"group_a": "A", "group_b": "B"}
            show("tools/call", {"name": "compare_groups", "arguments": args})
            reply = await cp4.call_tool("compare_groups", args)
            if reply.is_error or not reply.structured_content:
                print("CP4 comparison failed. Check the CSV in terminal 1.")
                return False
            show("result", reply.structured_content)
            return True
    except (OSError, ValueError, ExceptionGroup, TimeoutError):
        print(RECOVERY)
        return False


async def request(provider, prompt, with_tools=True):
    print(f"\n{'WITH CP4' if with_tools else 'WITHOUT TOOLS'} | {prompt}", flush=True)
    catalogue = []

    def trace(event, value):
        if event == "tools/list":
            catalogue.extend(value)
        show(event, value)

    options = {}
    if provider == "ollama":
        options = {"system_prompt": INSTRUCTIONS if with_tools else BASELINE, "ollama_temperature": 0}
    elif provider == "groq" and with_tools:
        options["system_prompt"] = (
            model_chat.SYSTEM + " Prefer a single tool that answers the whole question. "
            "For comparisons, preserve the requested group order. Report both numeric gains "
            "and the signed difference (first minus second) in score points."
        )
    report = await model_chat.run_chat(
        provider, prompt, with_tools, client_factory=client, transport="streamable-http",
        observe=trace, **options,
    )
    report["catalogue"] = catalogue
    return report


async def ask(provider, prompt, with_tools=True, *, rehearsal=False):
    report = await request(provider, prompt, with_tools)
    if report["error"]:
        print("Incomplete:", report["error"])
        if report["evidence_status"] == "connection_error":
            print(RECOVERY)
        return False
    if not with_tools:
        print("Answer:", report["answer"])
        print("Baseline only. No MCP access.")
        return not report["catalogue"] and mismatch("0", report) is None
    if report["evidence_status"] != "tool_backed":
        print("NO SUCCESSFUL MCP CALL. Model text withheld. Inspect the proposal and error above.")
        print("For comparisons, name the first and second groups explicitly or try 3 (A - B) or 4 (B - A).")
        return False
    if any(c["status"] != "success" for c in report["calls"]):
        print("A request failed in this turn. Model text withheld. Review the trace and retry.")
        return False
    for call in report["calls"]:
        if call["status"] == "success" and call["name"] == "compare_groups":
            data = call["result"]
            fields = ("group_a", "group_b", "mean_gain_a", "mean_gain_b", "difference", "unit")
            if not isinstance(data, dict) or not all(field in data for field in fields):
                print("CHECK FAILED: Incomplete comparison result.")
                return False
            print("CP4 order:", data["group_a"], "-", data["group_b"], "=",
                  data["mean_gain_a"], "-", data["mean_gain_b"], "=", data["difference"], data["unit"])
    # Inspect the model's actual choice only after the conversation has finished.
    key = next((k for k, question in PROMPTS.items() if prompt == question), None)
    if key:
        reason = mismatch(key, report, original=rehearsal)
        if set(report["catalogue"]) != model_chat.ALLOWED:
            reason = "Incomplete CP4 catalogue."
        if reason:
            print("CHECK FAILED:", reason)
            return False
        if len(report["calls"]) == 2:
            print("Verified the model's signed difference from two CP4 gains in question order.")
    print("Answer:", report["answer"])
    print("Preset evidence checked. Review the wording separately." if key else
          "Free question. Check the actual request, group order and answer yourself.")
    return True


async def run(args):
    if args.provider == "direct":
        return await direct()
    if args.provider == "ollama":
        settings = providers.settings()
        if "OLLAMA_MODEL" not in settings:
            os.environ["OLLAMA_MODEL"] = MODEL
        if "OLLAMA_THINK" not in settings:
            os.environ["OLLAMA_THINK"] = "default"
    model, _, _ = providers.configuration(args.provider)
    print(f"Research Data Analyst | {args.provider} | {model}")
    if args.live_check:
        if model != MODEL:
            print(f"Live check needs OLLAMA_MODEL={MODEL}. Check .env and the process environment.")
            return False
        passed = 0
        for key in ("0", "1", "2", "3", "4"):
            ok = await ask("ollama", PROMPTS.get(key, QUESTION), key != "0", rehearsal=True)
            print(f"Case {key} {'PASS' if ok else 'FAIL'}", flush=True)
            passed += int(ok)
        print(f"Live Ollama checks: {passed}/5. Review model wording and units separately.")
        return passed == 5
    if args.provider == "groq":
        print("Cloud mode. Only use synthetic prompts and synthetic CP4 records.")
    if args.ask:
        return await ask(args.provider, args.ask, not args.no_tools)
    print("Each question starts fresh. Enter a question or choose a shortcut.")
    print("For comparisons, state the first and second groups explicitly. Verify CP4 order.")
    print("  0  Compare without tools       Enter / 3  Compare A minus B with CP4")
    print("  1  Records for A               2  Mean gain for B      4  B minus A")
    print("  d  Direct MCP check            q  Quit")
    while True:
        try:
            choice = input("\nResearch > ").strip()
        except EOFError:
            return True
        if choice == "q":
            return True
        if choice == "d":
            await direct()
        elif choice == "0":
            await ask(args.provider, QUESTION, with_tools=False)
        else:
            await ask(args.provider, PROMPTS.get(choice, choice or QUESTION))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provider", choices=("ollama", "groq", "direct"))
    parser.add_argument("--ask", help="Ask once and exit. Otherwise open the interactive menu.")
    parser.add_argument("--no-tools", action="store_true", help="Run --ask without MCP.")
    parser.add_argument("--live-check", action="store_true", help="Rehearse all Ollama presets on original CP4 data.")
    parser.add_argument("--send-synthetic", action="store_true",
                        help="Allow sending reviewed synthetic data and prompts to Groq.")
    args = parser.parse_args()
    if args.live_check and (args.provider != "ollama" or args.ask is not None or args.no_tools or args.send_synthetic):
        parser.error("Use ollama --live-check alone.")
    if args.provider == "groq" and not args.send_synthetic:
        parser.error("Groq is a cloud service. Review the data and add --send-synthetic.")
    if args.provider == "direct" and (args.ask or args.no_tools):
        parser.error("Direct mode runs a fixed MCP check without a model.")
    if args.no_tools and not args.ask:
        parser.error("Use --no-tools with --ask or press 0 in the menu.")
    logging.getLogger().setLevel(logging.WARNING)
    try:
        return 0 if asyncio.run(run(args)) else 1
    except providers.ProviderError as error:
        print(error)
        return 1
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
