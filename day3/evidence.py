"""Grade preset evidence after inference. Nothing here selects, edits or retries a call."""
import re

# Independent checks for the original ten-row fixture, never sent to a provider.
CASES = {
    "1": ("get_group_data", {"group": "A"}, {"count": 5}),
    "2": ("calculate_learning_gain", {"group": "B"}, {"mean_gain": 7.8}),
    "3": ("compare_groups", {"group_a": "A", "group_b": "B"},
          {"mean_gain_a": 22.0, "mean_gain_b": 7.8, "difference": 14.2}),
    "4": ("compare_groups", {"group_a": "B", "group_b": "A"},
          {"mean_gain_a": 7.8, "mean_gain_b": 22.0, "difference": -14.2}),
}


def mismatch(key, report, *, original=False):
    """Return a reason on failure. Numeric checks do not grade the meaning of prose."""
    if report.get("error") or not report.get("answer"):
        return "Missing final answer or model error."
    calls = report["calls"]
    if key == "0":
        if report["with_tools"] or calls or report["evidence_status"] != "no_tool_call":
            return "Expected a baseline without MCP."
        return None
    if report["evidence_status"] != "tool_backed" or len(calls) != 1 or calls[0]["status"] != "success":
        return "Expected exactly one successful model-selected call."
    name, args, fixture = CASES[key]
    call = calls[0]
    if call["name"] != name or call["arguments"] != args:
        return f"Expected {name} with {args}. Check group order."
    data = call["result"]
    if not isinstance(data, dict) or any(data.get(k) != v for k, v in args.items()):
        return "Returned groups differ from the request."
    if original and any(data.get(k) != v for k, v in fixture.items()):
        return "CP4 differs from the original exercise. Run Check data."
    text = report["answer"].replace("−", "-")
    numbers = {float(x) for x in re.findall(r"[-+]?\d+(?:\.\d+)?", text)}
    if key == "1":
        rows = data.get("records")
        if not isinstance(rows, list) or len(rows) != data.get("count") or not rows:
            return "Record count mismatch."
        if any(not isinstance(row, dict) or row.get("group") != data["group"] for row in rows):
            return "Unexpected group in records."
        if data["count"] not in numbers:
            return "The model answer does not contain the record count as a number."
        return None
    if data.get("unit") != "score points":
        return "Unexpected MCP unit."
    if any(type(data.get(k)) not in (int, float) or data[k] not in numbers for k in fixture):
        return "The answer is missing a returned value or has the wrong sign."
    diff = data.get("difference")
    if diff and -diff in numbers and -diff not in (data["mean_gain_a"], data["mean_gain_b"]):
        return "Both signs appear in the answer. Check the direction."
    return None
