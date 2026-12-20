"""Build deterministic, standalone participant recovery archives (no secrets)."""
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "starters"
CASES = json.loads((SOURCE / "cases.json").read_text(encoding="utf-8"))
STAGES = ("ready", "one-tool", "two-tools", "ai-demo", "final-template")


def archive_names():
    return [f"downloads/starters/{case}-cp{i}-{stage}.zip"
            for case in CASES for i, stage in enumerate(STAGES)]


def online_paths():
    names = archive_names()
    return set(names + [name + ".sha256" for name in names])


def content(case, stage):
    spec = CASES[case]
    tools = spec["tools"]
    active = tools[:min(stage, 3)]
    checks = active if stage else tools
    result = {
        "functions.py": (SOURCE / case / "functions.py").read_bytes(),
        "schemas.py": (SOURCE / case / "schemas.py").read_bytes(),
        "data/" + spec["data"]: (ROOT / "web/data" / (spec["csv"] + ".csv")).read_bytes(),
        "requirements.txt": b"mcp==2.3.0\n" if stage else b"# CP0: Python standard library only\n",
        "expected.json": (json.dumps({"case":case,"checkpoint":stage,"checks":checks}, indent=2)+"\n").encode(),
    }
    for name in ("probe.py", "prepare.py", ".gitignore", "AGENTS.md", "fresh_imports.py"):
        result[name] = (SOURCE / "common" / name).read_bytes()
    result["PROMPTS.md"] = (SOURCE / case / "PROMPTS.md").read_bytes()
    for name in ("windows-py312.txt", "ubuntu-py312.txt"):
        result["locks/" + name] = (ROOT / "locks" / name).read_bytes()
    if stage:
        result["describe_tools.py"] = (SOURCE / "common" / "describe_tools.py").read_bytes()
        lines = ['"""Register only the tools for this checkpoint."""',
                 "from mcp.server import MCPServer",
                 "from mcp.server.mcpserver.exceptions import ToolError",
                 "from fresh_imports import refresh_project_modules",
                 "refresh_project_modules()",
                 "import functions", "from schemas import " + ", ".join(t["schema"] for t in active),
                 "", f'mcp = MCPServer("{spec["title"]}")', ""]
        for t in active:
            lines.extend(["@mcp.tool(structured_output=True)",
                          f'def {t["name"]}({t["signature"]}) -> {t["schema"]}:',
                          f'    """{t["description"]}"""', "    try:",
                          f'        return functions.{t["name"]}({t["args"]})',
                          "    except ValueError as error:", "        raise ToolError(str(error)) from None", "", ""])
        lines += ['if __name__ == "__main__":', '    mcp.run(transport="stdio")', ""]
        result["server.py"] = "\n".join(lines).encode()
    mission = [
        "Read the CSV and predict the result of each ordinary Python function. Inspect functions.py; run the plain checks. No MCP server is present yet.",
        "Read the first decorated function in server.py. Explain the argument, schema and output. Change its description and run the real probe again.",
        "Compare the two registered tools. Explain retrieval versus processing. In a separate working copy, try registering the third function before opening CP3.",
        "Check all three real tools. Optionally use VS Code with a local stdio entry pointing to this folder's virtual-environment interpreter and server.py. A model call is optional and must be observed separately.",
        "Personalise this project for your own academic question. Change permitted data or logic, independently predict results, add or update positive and negative tests, and document your own changes."
    ][stage]
    active_text = ", ".join(t["name"] for t in active) or "None (ordinary Python only)"
    setup_text = ("CP0 runs the standard-library probe directly, without creating a virtual environment or installing anything. "
                  "Repeat with py -3.12 probe.py (Windows) or python3.12 probe.py (Ubuntu)." if stage == 0 else
                  "The script creates .venv, installs the pinned MCP package with the verified constraints, checks dependencies and runs the probe. "
                  "Repeat with .venv/Scripts/python.exe probe.py (Windows) or .venv/bin/python probe.py (Ubuntu).")
    readme = f"""# {spec['title']} — CP{stage} {STAGES[stage]}

## Why
Turn an academic question into a small read-only, verifiable tool.
{spec['limit']}

## Start here
Extract this ZIP into a new folder (never overwrite your own work). Open that folder in VS Code if desired. Python 3.12 is required. CP0 needs no packages or network after extraction; CP1–CP4 require initial dependency access. No AI account, API key, GitHub login or port forwarding is needed to run the probe.

Windows PowerShell: `py -3.12 prepare.py`
Ubuntu: `python3.12 prepare.py`

{setup_text}

## What to do
{mission}

Registered MCP tools: {active_text}.
Inspect expected.json only after predicting the valid and invalid results. CP0 verifies ordinary functions; CP1–CP4 execute actual MCP standard input/output (stdio) requests through the SDK. A passing probe is not evidence of a model call.

## Files
- data/: synthetic data; use no sensitive data.
- functions.py: ordinary Python logic.
- schemas.py: output contracts.
- server.py (CP1+): MCP registration.
- expected.json and probe.py: repeatable checks, invalid input and recovery.
- describe_tools.py (CP1+): actual discovered tool names and descriptions.
- fresh_imports.py: clears only the two local generated module caches before loading current source; rapid edits cannot silently reuse stale bytecode.

## Guided development
Read AGENTS.md and PROMPTS.md for optional AI assistance. Day 2: adapt two tools in a personal CP2 copy. Day 4: continue that copy and register the third using CP3/CP4 as separate recovery references. No AI account required. Review each change and predict tests independently.

## Personal adaptation
{spec['adapt']}
Keep the supplied checkpoint unchanged as a backup. Make your own copy. Do not change tests simply to hide an incorrect result.

## Recovery and submission
If stuck, save your personal files and extract the matching checkpoint into a separate folder. Run prepare.py. Use Essential browser exercises if setup blocks learning. Submit your own source, permitted data, test evidence and run instructions privately; exclude .venv, secrets and logs. No remote publishing is required.
"""
    result["README.md"] = readme.encode("utf-8")
    if stage == 4:
        result["PROJECT-NOTES.md"] = b"""# My academic MCP project
- Academic question and intended user:
- Public/synthetic data and fields:
- Three read-only tool names, inputs and outputs:
- Personal changes from the starter:
- Independently predicted valid result:
- Invalid input and expected rejection:
- Actual probe result and version:
- Limitation:
- Reproducible setup and test commands:
- Optional model/remote evidence (only if observed):
"""
    return result


# The class demonstration uses its own Research agent. Each participant archive
# needs a local agent that discovers the tools of the chosen project instead.
PROJECTS = {
    "research": (
        "Help a course leader compare learning gains for groups A and B in score points.",
        "Compare mean learning gains. First group A. Second group B. What is the difference?",
        "A = 22.0, B = 7.8 and A minus B = +14.2 score points.",
        "Create a new synthetic cohort. How would a different set of scores affect your decision?",
    ),
    "literature": (
        "Help an editor shortlist fictional records. Topics are education and research, years 2023 to 2026.",
        "Which education records are from 2025 or later?",
        "Two fictional records, L2 and L5.",
        "Curate a new fictional shortlist. Which records should a reviewer read first?",
    ),
    "planner": (
        "Help a project lead estimate work. Use Design, Experiment, Reporting or All for the whole project.",
        "How many planned hours remain across All phases?",
        "20 planned hours remain across all phases.",
        "Revise pending tasks for a different project. Which phase needs more time than you have?",
    ),
}


def project_files(case):
    role, question, answer, change = PROJECTS[case]
    code = (SOURCE / "common/agent.py").read_text(encoding="utf-8")
    for name, value in (("ROLE", role), ("QUESTION", question), ("LIMIT", CASES[case]["limit"])):
        code = code.replace(f'"__{name}__"', json.dumps(value))
    tasks = {"version": "2.0.0", "tasks": [
        {"label": "1 Prepare project", "type": "process", "command": "python3.12",
         "args": ["prepare.py"], "windows": {"command": "py", "args": ["-3.12", "prepare.py"]},
         "problemMatcher": [], "presentation": {"reveal": "silent", "echo": False}},
        {"label": "2 Ask my agent", "type": "process", "command": "${workspaceFolder}/.venv/bin/python",
         "windows": {"command": r"${workspaceFolder}\.venv\Scripts\python.exe"},
         "args": ["agent.py"], "problemMatcher": [],
         "presentation": {"focus": True, "clear": True, "echo": False}},
    ]}
    brief = f"""# Day 5 · {CASES[case]['title']}

## First run
Use only synthetic examples. Extract the whole ZIP in a new folder. Keep your Day 2 work.
Use a computer with Python 3.12, VS Code and Ollama running with llama3.2:3b.
In Ollama, download the model once if needed. No API key is used.

1. Open the extracted folder with File → Open Folder. Review the project.
2. Terminal → Run Task… → 1 Prepare project. Allow time for the first online installation.
3. Terminal → Run Task… → 2 Ask my agent. Press Enter for “{question}”
   The agent starts server.py for this question. A new task starts a fresh session.
4. Compare the tool and input the model chose with your question. The original data imply
   {answer} If the model chose poorly, make the question more specific and try again.
   The printed values come from the server. You explain them.

## Make your own version
- Choose a user, a decision and one question. {change}
- Server · Adapt one tool description in server.py to your situation. Change the synthetic
  data in data/ or the calculation in functions.py. Keep the column names and supported inputs.
  Save your edits. If you already have Day 2 work, bring your changes into a separate copy.
- Agent · In agent.py rewrite ROLE, QUESTION and LIMIT for that user. Ask a natural question
  without naming the tool. Never put the expected number in the question or instructions.
- Predict what will change. Run 2 Ask my agent again and compare. Adjust the question if needed.
  The supplied checks describe the original example. If your answers change, update your
  independent expectations in expected.json before repeating the full preparation.
- For Day 5, show your change, ask the question, point to the selected tool and result, and explain
  what you would do. Name one limit. Allow 90 seconds. Invite a peer to change one input.

A planning note helps you rehearse. A working server and agent are the demonstration.
Never share a secret, personal record or private project. No public upload is required.
"""
    return {"agent.py": code.encode(), ".vscode/tasks.json": (json.dumps(tasks, indent=2)+"\n").encode(),
            "START-HERE.md": brief.encode()}



def build_starters(output):
    output = Path(output)
    for case in CASES:
        for stage, name in enumerate(STAGES):
            path = output / f"downloads/starters/{case}-cp{stage}-{name}.zip"
            path.parent.mkdir(parents=True, exist_ok=True)
            with ZipFile(path, "w") as archive:
                files = content(case, stage)
                if stage == 4:
                    files.update(project_files(case))
                    files["TECHNICAL.md"] = files["README.md"]
                    files["README.md"] = files["START-HERE.md"] + b"\nSee TECHNICAL.md for optional details.\n"
                    files["AGENTS.md"] += (
                        b"\n## Current CP4 project\n"
                        b"- Use START-HERE.md for this assignment. Preserve earlier work.\n"
                        b"- This separate copy is editable. Adapt the server and the local agent.\n"
                        b"- Keep the read-only tools, synthetic data and local Ollama endpoint.\n"
                    )
                for filename, data in sorted(files.items()):
                    info = ZipInfo(filename, date_time=(2026,12,12,0,0,0))
                    info.compress_type = ZIP_DEFLATED
                    info.external_attr = 0o644 << 16
                    archive.writestr(info, data)
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            path.with_suffix(".zip.sha256").write_text(digest+"  "+path.name+"\n", encoding="ascii")
