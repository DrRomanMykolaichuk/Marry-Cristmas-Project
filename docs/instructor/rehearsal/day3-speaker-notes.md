# Day 3 · Speaker notes and answer key

[Live slides](../../../web/day3-live.html) · [Instructor guide](day3.md)

Begin in Explorer. Move between the slide and the file with the same name. Use the line numbers as landmarks. If an edit moved a line, search for the expression instead.

| Time | Slide | Say or ask | Point to |
|---|---|---|---|
| 00–08 | 1 | “Here is the local copy. These are the four folders we’ll use.” | build/day3, day3, app, .vscode |
| 08–16 | 2 | “Let’s start at the bottom. Where do A and B go?” | CP0/functions.py 97, 78, 82–90 |
| 16–21 | 3 | “The calculation is the same. Which file is new?” | Compare the two functions.py files, then open CP4/server.py. |
| 21–30 | 4 | “Here we register the tool. Here we call the existing function.” | CP4/server.py 29–33 |
| 30–36 | 5 | “Which server file do I actually start?” | day3/server.py 44–53 and 66 |
| 36–47 | 6 | “Follow the question. Where does the agent send the request?” | day3/agent.py 30, 90, 136. app/model_chat.py 74, 85–86, 137, 156. |
| 47–57 | 7 | “This text is the menu label. These arguments start the program.” | .vscode/tasks.json 32, 35, 59, 62, 151. day3/menu.py 27 and 75–81. |
| 57–69 | 8 | “First I’ll run Python directly. Now let’s do it through the agent.” | D3 3 Lab → CP0 / Calculate. D3 1 Server. D3 2 Agent → Ollama / Ask freely. Press Enter. |
| 69–74 | 9 | “Now I only need the mean gain for B.” | Ask question 6 before showing the second example. Run the B request. |
| 74–82 | 10 | “What would you like to see again?” | Reopen the requested file. |
| 82–90 | 11 | “Complete the course and final assessment on Day 4. Prepare your CP4 demonstration separately for Day 5.” | One of the three CP4 downloads and START-HERE.md. |

## Six questions

Select **Question**. Invite A, B or C in the meeting chat. If participants use their own copies, each choice stays in that browser. **Show answer** works without selecting an option. **Try again** clears the selection. Use **Next** to continue.

| Question | Slide | Answer | Short explanation |
|---|---|---|---|
| 1 | 1 | B | Setup creates working copies under build/day3/. |
| 2 | 3 | C | Editing the CP0 CSV leaves the CP4 copy unchanged. |
| 3 | 5 | A | build/day3/CP4/server.py defines the three tools. |
| 4 | 6 | B | client.call_tool(name, args) sends the request. |
| 5 | 7 | C | The label in .vscode/tasks.json controls the menu text. |
| 6 | 9 | A | calculate_learning_gain takes one group and returns its mean gain. |

## Printable recap

The [eight-slide recap](../../../web/day3-presentation.html) is a separate 20-minute reference. Use it if the interactive deck is unavailable. In that alternative schedule allow ten minutes for opening the workspace, then minutes 10–30 for this recap. It replaces the corresponding opening walkthrough. Resume with slide 5 in the main guide. Keep the practical demonstration and assignment.

## Slide 01 — Project root

**Timing:** 2 min · minutes 10–12.

**Ask:** Where are the working copies?

**Listen for:** build/day3 after setup.

**Transition:** Open the two folders.

## Slide 02 — CP0 and CP4

**Timing:** 3 min · minutes 12–15.

**Ask:** Does the calculation change?

**Listen for:** The functions match. Each folder has its own data.

**Transition:** Open the CP4 server file.

## Slide 03 — Server code

**Timing:** 3 min · minutes 15–18.

**Ask:** Where are tools registered?

**Listen for:** The decorator in CP4/server.py.

**Transition:** Find the code that requests the tool.

## Slide 04 — Agent code

**Timing:** 2 min · minutes 18–20.

**Ask:** Which line sends the request?

**Listen for:** The MCP client calls call_tool.

**Transition:** Find how the program starts.

## Slide 05 — Menu

**Timing:** 3 min · minutes 20–23.

**Ask:** What appears in Run Task?

**Listen for:** The label comes from tasks.json.

**Transition:** Locate the two actions.

## Slide 06 — Two runs

**Timing:** 2 min · minutes 23–25.

**Ask:** What would we expect to see twice?

**Listen for:** The same difference on unchanged data.

**Transition:** Find the result fields.

## Slide 07 — Results

**Timing:** 2 min · minutes 25–27.

**Ask:** What is the difference in score points?

**Listen for:** 22 minus 7.8 gives 14.2.

**Transition:** Return to questions about the files.

## Slide 08 — Day 4 project

**Timing:** 3 min · minutes 27–30.

**Ask:** What will you adapt for Day 5?

**Listen for:** A personal question, server change and a working agent.

**Transition:** Return to the live files for the practical run.

### Independent work and the Advanced option

Allow Essential 40 minutes and Advanced 180 minutes total on each independent day, plus setup time. On Day 2, Advanced participants adapt two CP2 tools and save a private checkpoint. On Day 4 they continue in the same Day 2 folder, preserve their changes, add the third tool and save a second private checkpoint. CP3/CP4 are separate recovery references for that route. Copy the matching agent and task definitions into the personal project. For a new project extract one CP4 ZIP into a fresh folder. Both routes lead to a working server and agent for Day 5.
