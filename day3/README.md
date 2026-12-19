# Research Data Analyst in two VS Code terminals

Open the **repository root** in VS Code. Show a working comparison first. Then open the Python source and find the smallest change that made the same operation available to a model.

## Before the session

Use Python 3.12. From PowerShell run `py -3.12 scripts/setup_and_start.py --check-only` once with internet access. On Ubuntu use `python3.12 scripts/setup_and_start.py --check-only` and replace `.\.venv\Scripts\python.exe` below with `.venv/bin/python`. The setup smoke test exercises the existing reference server. Check the separate Day 3 server with the direct command below.

- **Ollama**. Start Ollama locally, run `ollama pull llama3.2:3b` and verify `tools` in `ollama show llama3.2:3b`. With no settings the agent selects this example and omits the optional thinking flag. An existing root `.env` or process environment takes precedence. For this example set `OLLAMA_MODEL=llama3.2:3b` and `OLLAMA_THINK=default` if you have other settings.
- **Groq**. Before screen sharing, set `GROQ_MODEL` to an available model supporting local tool calls and `GROQ_API_KEY` to your own key in the ignored root `.env`. Close that file. Groq receives the prompt and, when enabled, tool definitions and returned data. Only use the synthetic example. Never put a key in a terminal command, screenshot, issue or commit.
- If a SOCKS proxy causes an import error mentioning `socksio`, install `socksio==1.0.0` with the project interpreter and repeat the check. No paid account is required for the direct route.

## Terminal 1 · Server

```powershell
.\.venv\Scripts\python.exe -m day3.server
```

Leave this process running. It creates missing Research examples under `build/day3/CP0` through `CP4` from the [same generator](../scripts/package_starters.py) used for the course ZIPs. It loads the exact CP4 `server.py`, functions, schemas and synthetic CSV. Only the launcher chooses a different transport. Running the checkpoint on its own still uses stdio.

The server listens on `http://127.0.0.1:8766/mcp` for two hours of authenticated access. The agent reads the temporary token from the ignored `private/day3.token`. Keep this file private and port forwarding off. Leave the separate instructor hub and web app closed for this exercise.

## Terminal 2 · Agent

First rehearse a **direct MCP call**. It needs no model.

```powershell
.\.venv\Scripts\python.exe -m day3.agent direct
```

Choose one interactive agent command. The second command explicitly allows cloud transmission.

```powershell
.\.venv\Scripts\python.exe -m day3.agent ollama
```

```powershell
.\.venv\Scripts\python.exe -m day3.agent groq --send-synthetic
```

Type any question or use a shortcut. Each turn starts fresh. Use `--ask "What is the mean learning gain for group B?"` for a single run, optionally with `--no-tools` for a baseline. A run with tools enabled exits with a failure status if no MCP call succeeds.

## Open with the finished system

| Input | What to ask the room | Evidence to inspect |
| --- | --- | --- |
| `0` | Can the model know our ten scores? | Baseline answer. No call should reach terminal 1. |
| Enter | Which tool and which argument order would you choose? | Same question. Look for `tools/list`, the model's native `message.tool_calls`, the actual `tools/call` and the CP4 result. |
| `d` | Does the model's answer agree with the server? | Independent direct comparison. The original A and B gains are 22.0 and 7.8 points. A minus B is 14.2. |
| `4` | Did the data change? | B minus A should be −14.2. Check what the model actually requested. |
| `1`, then `2` | How does retrieval differ from calculation? | Five A records versus the mean gain for B. |

Ask someone to pick the next check. Either reverse the order or change ID 1 from `1,A,45,68` to `1,A,45,73` in **build/day3/CP4/data/research_data.csv**. Save and press Enter, then `d`. Only the server reads this CSV. The changed comparison should give 23.0, 7.8 and 15.2. Restore 68 and repeat. Edits survive a restart. Keep all examples synthetic.

A successful call proves execution. Check relevance, direction and units separately. These descriptive gains cannot establish causation. If the model skips the call, reports a different number or is offline, keep that observation and use `d`. No text is parsed into an invented tool request.

## Rewind to CP0 · 60-minute teaching route

| Minutes | Instructor action in VS Code | Participant action |
| --- | --- | --- |
| 00–10 | Run the finished system above. Leave both terminals visible. | Predict the call and check the answer against the returned fields. |
| 10–20 | Open CP0 data, functions, schemas, expected checks and probe. Run `functions.py` directly. | Find the three operations. Explain why the same 14.2 can appear without MCP. |
| 20–28 | Compare CP0 and CP1. Show the new `server.py` and run CP1 discovery. | Predict the catalogue size and distinguish listing from execution. |
| 28–38 | Compare CP1 and CP2 registrations and checks. In CP2 only, edit 68 to 73 and rerun the probe and functions. Restore 68. | Explain why PASS can survive the edit. CP2 checks the A count and the B mean. Propose a separate A mean check. |
| 38–48 | Before opening CP3, ask for a third registration. Compare CP2 and CP3, then CP3 and CP4. | Identify the new two-argument call and the project notes. Count three tools in both CP3 and CP4. |
| 48–56 | Return to the agent. Try the other audience choice. | Each participant records the tool, arguments, numeric result and a limitation. Exchange and correct one explanation. |
| 56–60 | Ask what would distinguish a reversed comparison from a bad score. Allow time to reset the CSV. | Propose one test for the personal Day 4 project. |

Use **Select for Compare** on the earlier file and **Compare with Selected** on the next one. In a spare terminal, stay at the repository root and reuse its interpreter.

```powershell
.\.venv\Scripts\python.exe build/day3/CP0/functions.py
.\.venv\Scripts\python.exe build/day3/CP1/describe_tools.py
.\.venv\Scripts\python.exe build/day3/CP2/probe.py
.\.venv\Scripts\python.exe build/day3/CP2/functions.py
.\.venv\Scripts\python.exe build/day3/CP3/probe.py
```

The checkpoint probes launch their own temporary stdio servers. Only the Day 3 agent talks to terminal 1. Continue the personal Day 2 folder for homework. Keep the generated copies separate.

## Stop and recover

- Enter `q` in the agent and press Ctrl+C in terminal 1. After expiry restart terminal 1. If port 8766 is busy, stop the earlier Day 3 process.
- Keep edited Python files in a separate project. To restore the demo, move the generated CP4 folder aside and restart. The launcher preserves existing files and refuses modified CP4 Python sources.
- Run `.\.venv\Scripts\python.exe -m pytest -q tests/test_day3_agent.py` for the offline tests. They use a real loopback server with simulated provider responses. Rehearse a live provider separately before class.
