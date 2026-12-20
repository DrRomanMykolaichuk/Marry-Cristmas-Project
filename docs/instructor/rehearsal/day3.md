# Day 3 · The local MCP project in VS Code

90 minutes for researchers and instructors who attended Day 1. Use [11 slides and six questions](../../../web/day3-live.html) alongside Explorer. The [printable recap](../../../web/day3-presentation.html) and [YouTube code tour](https://www.youtube.com/watch?v=oRXNAkgkKmw&list=PLE7TjGu3Sh18&index=37) are for later reference.

By the end, participants can locate the calculation and tool registration, trace an agent call, start the example in VS Code and describe what to adapt for the Day 5 demonstration.

## Before sharing

Open the repository root in desktop VS Code. Follow [Prepare privately](../../../day3/README.md#prepare-privately) and close the rehearsal tasks. Keep .env, private files and install logs off screen. Enlarge the editor. Open the files described below in advance. Show the project and slides side by side if readable, or switch between them.

Use **Question** on slides 1, 3, 5, 6, 7 and 9. Give 15 seconds to choose A, B or C. Each participant can use their own copy. Choices remain local. For shared answers use the meeting chat. Select **Show answer** after the responses, then **Next**. Each question is included in the timing. [Answer key and prompts](day3-speaker-notes.md).

## 00–08 — 1 · Local repository

**Screen/action:** “Let’s open the project and find the files we’ll use today.”

In Explorer show build/day3 (local working copies), day3 (programs), app (shared code) and .vscode (Run Task entries). The course templates are in starters. **D3 0 Setup** creates the working folders because build is excluded from Git. Stop at these folders. Question 1.

- **Say:** “Which folders appeared after setup?”
- **Participant action:** Locate CP0 and CP4 in Explorer.
- **Expected:** Participants distinguish build/day3 from day3.
- **Fallback:** Show the folder table on slide 1.

## 08–21 — 2–3 · CP0 and CP4

**Screen/action:** Open build/day3/CP0/data/research_data.csv and point to the group and two scores in a single row. In CP0/functions.py start at the bottom with compare_groups("A", "B"). Follow the function up to the two mean gains and subtraction. CP0 is ordinary Python.

In Explorer right-click CP0/functions.py → **Select for Compare**. Right-click CP4/functions.py → **Compare with Selected**. The starter functions are identical. The folders have separate CSVs. Open CP4/server.py to find the change. Give the intermediate versions one sentence. CP1 exposes records, CP2 adds the mean gain and CP3 adds comparison. Question 2.

- **Say:** “What changes if the function files are identical?”
- **Participant action:** Compare the two files and locate the project-specific CSV.
- **Expected:** The calculation is unchanged. CP4 adds the server wrapper.
- **Fallback:** Use the selected lines on slides 2 and 3.

## 21–36 — 4–5 · Two server files

**Screen/action:** In build/day3/CP4/server.py point to the tool decorator immediately above compare_groups, its two group names, the description and the call to functions.compare_groups. This exposes the existing calculation.

Open day3/server.py. Find load_cp4, then server = load_cp4(LAB / "CP4"). The launcher loads the object named mcp and keeps the server running on this computer. Show the printed CP4 result in show_request only if asked. Run the launcher once during the demonstration. Question 3.

- **Say:** “Which file registers the tool and which one starts the server?”
- **Participant action:** Find the decorator and the call to load_cp4.
- **Expected:** The CP4 file owns the tools. The Day 3 file starts them.
- **Fallback:** Compare the file paths at the top of slides 4 and 5.

## 36–47 — 6 · Agent

**Screen/action:** Use both tabs on slide 6. In day3/agent.py find QUESTION, model_chat.run_chat and the final Answer. In app/model_chat.py point to list_tools, providers.complete, message.get("tool_calls", []) and client.call_tool(name, args). The model proposes the tool name and arguments. The client checks and sends them. The result goes into the conversation so the model can answer. Question 4.

- **Say:** “Where is the proposed call actually sent?”
- **Participant action:** Identify the client call in the second tab.
- **Expected:** The model proposes a name and inputs. The client sends them through call_tool.
- **Fallback:** Use the second example on slide 6.

## 47–57 — 7 · VS Code commands

**Screen/action:** In .vscode/tasks.json find the label D3 1 Server and its args. They start day3.server. D3 2 Agent starts day3.menu with the selected option. Find the value free for Ollama / Ask freely. In day3/menu.py find AGENT["free"] and agent_args. They lead to day3.agent with Ollama. Point to **Terminal → Run Task…**. Question 5.

- **Say:** “Which part of this entry appears in the menu?”
- **Participant action:** Match label and args to the menu and Python module.
- **Expected:** D3 1 Server runs day3.server and D3 2 Agent opens the provider choices.
- **Fallback:** Use the three tabs on slide 7.

## 57–74 — 8–9 · Live demonstration

**Screen/action:** Use **Terminal → Run Task…** for each selection.

1. **D3 3 Lab → CP0 / Calculate**. Point to 14.2 in the Python output. Close the completed task’s terminal.
2. **D3 1 Server**. Wait for the CP4 startup message. Leave the terminal open.
3. **D3 2 Agent → Ollama / Ask freely**. At Research > press Enter. The default question asks for both gains and A minus B. It names no tool.
4. Point to the selected tool in the agent terminal and its matching call and result in the server terminal. Show the answer. The original data give 22.0 and 7.8, a difference of +14.2 score points. The CP4 server runs the same calculation you saw in CP0.
5. Open slide 9 and use Question 6 before opening the second example. Ask “What is the mean learning gain for group B in score points?” in the same agent terminal. Look for calculate_learning_gain and 7.8. Type q to finish.

Explain what actually happened. With two gain calls, the server supplied two means and the model supplied the difference. With compare_groups, Python returned the difference. If Ollama is unavailable, **Direct / A - B** in D3 2 Agent uses MCP without a model. Slide 9 contains prepared examples only. Avoid live troubleshooting.

- **Say:** “Let’s see the direct result, then ask the agent the same question.”
- **Participant action:** Name the tool and compare its result to CP0.
- **Expected:** The reference difference is +14.2 score points. The B gain is 7.8.
- **Fallback:** Use slide 9 as a clearly labelled illustration if the programs cannot run.

## 74–82 — 10 · Questions

**Screen/action:** “Which file or command would you like to see again?” Reopen just that file. If nobody asks, give the time back to the demonstration. Use **Terminal → Terminate Task…** for D3 1 Server when finished.

- **Say:** “Which file would you like me to reopen?”
- **Participant action:** Name a file or ask a question.
- **Expected:** One concrete point is clarified.
- **Fallback:** Use the three links on slide 10 to revisit the code.

## 82–90 — 11 · Day 4 assignment

**Screen/action:** Open [Day 4 Essential](../../../web/missions.html#mission4). “Take the MCP course, then the final assessment. Allow 20 minutes for each and keep both results. Separately, prepare a short CP4 demonstration for Day 5 using synthetic data.”

Choose [Research, Literature or Planner](../../../web/starter-lab.html#projects). Extract one CP4 ZIP to a new folder and keep previous work. The downloaded project has its own agent.py and .vscode/tasks.json. Read START-HERE.md. With Python 3.12 and local Ollama running llama3.2:3b use **1 Prepare project** once. Change the synthetic data or calculation and the tool description in server.py. Adapt ROLE, QUESTION and LIMIT in agent.py. Use **2 Ask my agent**. This agent starts its own server, lets the model select a tool and prints the server’s result directly.

On Day 5 allow about 90 seconds per person for the question, personal changes, selected tool, server result and interpretation. No public upload is required.

- **Say:** “Use one of these three starters for your own server and agent.”
- **Participant action:** Choose Research, Literature or Planner and identify a personal change.
- **Expected:** Participants know what to build and show.
- **Fallback:** Provide the matching ZIP from the self-contained deck if the portal is offline.

### Independent work and the Advanced option

Allow Essential 40 minutes and Advanced 180 minutes total on each independent day, plus setup time. On Day 2, Advanced participants adapt two CP2 tools and save a private checkpoint. On Day 4 they continue in the same Day 2 folder, preserve their changes, add the third tool and save a second private checkpoint. CP3/CP4 are separate recovery references for that route. Copy the matching agent and task definitions into the personal project. For a new project extract one CP4 ZIP into a fresh folder. Both routes lead to a working server and agent for Day 5.
