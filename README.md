# Merry Christmas Project

## Model Context Protocol (MCP) for Science & Education

An international hands-on bootcamp for doctoral students, researchers, university teachers and instructors. Build your own verified academic tools for artificial intelligence (AI).

**Status:** v1.0.0-rc.6 technical release candidate; pilot authorization NOT MADE. Revision MCP 3. All repository content and instruction are in English.

- 6–8 participants; one instructor; individual projects.
- Three 90-minute live BigBlueButton sessions (Day 1, Day 3, Day 5).
- Day 2 and Day 4 are independent sessions. Allow about 40 minutes each with a prepared environment and extra time for the extended path. Preserve Day 2 work when adapting a CP4 project.
- Essential: 340–360 minutes; extended opportunity: 630 minutes (10.5 hours). Day 0 browser check: five additional minutes.
- Final submission within seven calendar days after Day 5.
- Day 3 connects a Python function to a model-selected MCP tool. On Day 4 complete the [Essential course](web/day4-mcp.html) and [final assessment](web/day4-test.html) in English, 20 minutes each. On Day 5 demonstrate your own server and agent.
- The participant agent uses local Ollama with llama3.2:3b. No paid service or API key is required.

The sequence is independent of weekdays. Live dates: 18, 21 and 23 December 2026. Time zone, meeting times, links and participant readiness remain pending.

The instructor plan uses two independent products: a static GitHub Pages learning site with a clearly labelled simulator, and a local Python application with a real MCP client and server. The simulator is not evidence of real protocol execution. S11A–B explicitly retain a separate instructor Streamable HTTP server, VS Code port forwarding and participant connections, subject to secure external verification.

[Learning portal source](web/index.html) · [Portal guide](web/README.md) · [Interactive Playground](web/playground.html). [Live learning portal](https://romanmykolaichuk.github.io/Marry-Cristmas-Project/): instructor reported general site operation on 12 December; exact version and detailed physical checks remain unverified.

For current teaching use [S16](docs/instructor/s16.md) and the [current runbooks](docs/instructor/s13.md); MCP 2 is archived. Start with the [instructor dashboard](docs/instructor/START-HERE.md) and [release gates](docs/instructor/s15.md). See the [day-by-day instructor plan](docs/instructor/plan.md), [the roadmap](docs/instructor/roadmap.md), [decision log](docs/decisions.md), [programme configuration](docs/workshop.json) and [invitation](invitation-en.md). Do not publish credentials, participant records or confidential material.

## Current implementation: S16, documentation correction rc.5

The S1 environment and [S2 real MCP server](docs/instructor/evidence/s2.md) passed automated verification on Windows and Ubuntu. Sprint S3 adds the [local web client](app/README.md) with real tool discovery, structured results and execution traces.

From the repository root, install the updated locks using `bash scripts/run.sh --setup` (Ubuntu) or `.\scripts\run.ps1 -Setup` (Windows), then launch using `bash scripts/start_web.sh` or `.\scripts\start_web.ps1`. Open http://127.0.0.1:8000. See [S3 acceptance](docs/instructor/s3.md) and [GitHub Actions](https://github.com/RomanMykolaichuk/Marry-Cristmas-Project/actions). S3 automated checks passed on Windows and Ubuntu; the instructor reported 12/12 physical functional checks passed on Windows/Chrome. [Physical acceptance report](docs/instructor/evidence/s3-physical.md): exact tested commit not recorded; local dependency installation defect S3-DEP-01 remains open. Full deployment acceptance is pending. The dataset preview passed automated checks and received instructor approval. S4 adds [optional Ollama and Groq model chat](docs/instructor/s4.md), with a no-tools baseline and real MCP tool-call evidence. Live provider verification is pending.

### Simplified local setup

Windows: double-click `start_windows.cmd` or run `py -3.12 scripts/setup_and_start.py` from the project directory. Ubuntu: `bash start_ubuntu.sh`. The launcher installs the locked libraries, checks the environment and performs a real MCP smoke test before opening the local host. Use `--check-only` with the Python script or Ubuntu wrapper to verify without starting the host. Local clean-install acceptance remains open (S3-DEP-01).


### Diagnostics and regression checks

Use **Run checks** in the Local diagnostics panel for a real reference verification with no provider requests. For a shareable environment report, run `.venv\Scripts\python.exe -m scripts.diagnose` (Windows) or `.venv/bin/python -m scripts.diagnose` (Ubuntu). See [S5 instructor guide](docs/instructor/s5.md). Hosted tests are distinct from clean physical installation and live model checks.

### Instructor demonstration

**Day 3.** [Open the interactive slides](web/day3-live.html) and the [90-minute instructor guide](docs/instructor/rehearsal/day3.md). Start in the local repository, compare CP0 and CP4, read the server, agent and VS Code tasks, then run the demonstration. Six optional A/B/C questions are built into the slides. Keep video files on the YouTube playlist. Close the local .env before screen sharing.

**[VS Code menu](day3/README.md)**. Enable the five [Day 3 keyboard shortcuts](day3/README.md#keyboard-shortcuts) (**Ctrl+Alt+0** through **Ctrl+Alt+4**) once in your VS Code profile. Prepare the repository once. Use Terminal → Run Task… → D3 1 Server, then D3 2 Agent → Ollama / Ask freely. Keep checks and installation off screen. The [CP4 downloads](web/starter-lab.html#projects) have their own separate tasks, agent.py and START-HERE.md.

Open http://127.0.0.1:8000/demo after local launch. See [S8 guide](docs/instructor/s8.md). Actual direct evidence can be captured without any model. Live model traces and rehearsal timing remain pending.

### Participant learning materials
[Full daily missions](web/missions.html) · [Three academic cases](web/cases.html) · [Individual worksheet](web/worksheet.txt). S9 retains browser-first Essential and optional Advanced requirements; literature and planning have standalone implemented S11C servers; they are not part of the central research toolbox.

### Offline learning and support
[Help centre](web/help.html) · [Printable activities](web/fallback.html). Generate a public-only portal and offline ZIP with `python -m scripts.package_portal --output _site` in a new or empty directory. Pages publishes the resulting archive and SHA-256 checksum. The offline package does not contain any server, credentials or actual model evidence.

### Instructor Academic MCP Hub — Streamable HTTP
Separate temporary authenticated service on loopback port 8765; see [S11A instructor guide](docs/instructor/s11a.md). Start with `.\scripts\start_hub.ps1` or `bash scripts/start_hub.sh` after setup. Test with `python -m scripts.probe_hub --clients 8` inside the virtual environment. VS Code port forwarding must be configured and physically verified by the instructor; never forward the toolbox port. No model credentials needed. Remote acceptance remains pending.

### VS Code integration kit
[Participant lab](web/vscode-lab.html) · [Instructor S11B guide](docs/instructor/s11b.md). Generate a machine-specific Copilot Global stdio entry with `python -m scripts.vscode_config stdio` in the virtual environment. Remote and loopback HTTP examples contain environment references only. No active configuration or credentials are installed. Actual VS Code host and tunnel acceptance remain pending.

### Participant Python Starter Lab
[Starter lab](web/starter-lab.html) · Build the public portal and the 15 deterministic starter archives with `python -m scripts.package_portal --output _site`. CP0 needs Python only. CP1–CP4 use the pinned MCP SDK. CP4 downloads include a separate agent that uses local Ollama.

### Participant journey verification
See [S12 guide](docs/instructor/s12.md). The dedicated workflow checks real browser interaction, downloaded offline files, no-JavaScript fallback, and fresh standalone starter setup. Automated results are not a substitute for human novice timing, real VS Code access, or meeting readiness.

### Instructor delivery kit
[Instructor rehearsal dashboard](docs/instructor/s13.md) · [Quick cue sheet](docs/instructor/rehearsal/cue-sheet.md). Detailed English 90-minute live runbooks for Days 1, 3 and 5, independent missions, demonstration prompts, recovery choices and a rehearsal record template. Physical rehearsals are deferred at the instructor's request; no unperformed test is marked PASS.

### Participant readiness
[Five-minute Get Ready page](web/get-ready.html) · [Instructor S14 guide](docs/instructor/s14.md) · [Communication drafts](docs/instructor/readiness/messages.md). The portal collects no readiness data. Copy the blank roster into private/ for local aggregate reporting; never publish completed records. Actual readiness, meeting arrangements and physical gates remain open.

### Release candidate
[Version manifest](release.json) · [Changelog](CHANGELOG.md) · [S15 release instructions](docs/instructor/s15.md). The Release candidate verification workflow produces four versioned ZIP archives, exact commit provenance and SHA-256 checksums. It does not publish a GitHub Release, approve delivery or substitute for the deferred physical gates. Freeze features; use reviewed fixes and a new candidate version for changes after freeze.

### Day 1 conceptual presentation
[Web presentation](web/day1-presentation.html) · [English speaker notes](docs/instructor/rehearsal/day1-speaker-notes.md). Ten slides, 30 minutes after the opening challenge, within the 90-minute Day 1 session. Offline and print support. Physical rehearsal remains deferred.

### Complete course presentation sequence (rc.3)
Five English browser decks with separate instructor notes, 33 slides and 75 planned minutes total. Days 2 and 4 are self-guided five-minute introductions within the existing independent missions. Use the [instructor dashboard](docs/instructor/START-HERE.md) or the Day 1–5 cards in the learning portal. All slides work offline; print to PDF from the browser.
- Day 1: [deck](web/day1-presentation.html) · [speaker notes](docs/instructor/rehearsal/day1-speaker-notes.md)
- Day 2: [deck](web/day2-presentation.html) · [speaker notes](docs/instructor/rehearsal/day2-speaker-notes.md)
- Day 3 · [live slides](web/day3-live.html) · [printable recap](web/day3-presentation.html) · [speaker notes](docs/instructor/rehearsal/day3-speaker-notes.md)
- Day 4 · [Essential mission](web/missions.html#mission4) · [separate CP4 build guide](web/day4-presentation.html) · [speaker notes](docs/instructor/rehearsal/day4-speaker-notes.md)
- Day 5: [deck](web/day5-presentation.html) · [speaker notes](docs/instructor/rehearsal/day5-speaker-notes.md)

### S16 — Parallel Advanced path (rc.4)
[Advanced learning path](web/advanced.html) · [Guided Vibe Coding](web/vibe-coding.html) · [Instructor guide](docs/instructor/s16.md). Keep Day 2 changes and use the CP4 agent as a reference. Each starter contains AGENTS.md and case prompts.
