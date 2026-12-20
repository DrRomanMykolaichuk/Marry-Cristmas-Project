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
| 82–90 | 11 | “Choose one starter today. Build your server and agent on Day 4. Show them on Day 5.” | One of the three CP4 downloads and START-HERE.md. |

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
