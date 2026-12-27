---
title: Build Your First Kiro Crew App — Arundeep Nagaraj & Dan Kiuna, AWS
video_id: 5jxA7FRxFso
url: https://www.youtube.com/watch?v=5jxA7FRxFso
published_at: '2026-12-16T14:00:25+00:00'
published_date: '2026-12-16'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Arundeep Nagaraj (Customer Success Lead for Kiro, AWS)
- Dan Kiuna (Customer Success, AWS)
tags:
- agent-ui
- coding-agents
- human-in-the-loop
- mcp
- multi-agent
- software-factory
tldr: Arundeep Nagaraj and Dan Kiuna argue that session lists and chat windows break down for high-volume,
  multi-stage agent workflows, causing polling fatigue and lost context. They demonstrate Kiro Crew—an
  open-source harness built on Kiro CLI that packages skills, MCP servers, memory, cron jobs, and custom
  web UIs into shareable apps—by walking through a live Backlog Factory app that triages issues, reproduces
  bugs via CLI, runs parallel fixer-reviewer loops, and surfaces diffs for human merge approval.
learning_points_preview:
- Replacing Chat Loops With Purpose-Built Agent Interfaces
- Kiro Crew App Architecture Beyond Standard Plugins
- Label-Driven Software Factory for High-Volume Triage
- Decoupling Bug Triage With a Dedicated Reproducer Agent
concepts_and_tools:
- Kiro Crew
- Kiro CLI
- Kiro
- Model Context Protocol (MCP)
- Agent Plugins (skills and MCP servers)
- Cron jobs / timers
- Persistent memory
- Kiro Crew harness API and CLI
- Sub-agent orchestration (reproducer, fixer, reviewer)
- React / JavaScript / HTML frontend and Python / JS backend
- App manifest and GitHub sharing
- Kanban board UI pattern
thumbnail: https://i2.ytimg.com/vi/5jxA7FRxFso/hqdefault.jpg
reading_time_minutes: 7
model: gemini-helium
method: gemini-youtube-transcript
summarized_at: '2026-12-27T16:45:27.100506+00:00'
---

# Build Your First Kiro Crew App — Arundeep Nagaraj & Dan Kiuna, AWS

> **Watch on YouTube:** [https://www.youtube.com/watch?v=5jxA7FRxFso](https://www.youtube.com/watch?v=5jxA7FRxFso)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-12-16
> **Speakers:** Arundeep Nagaraj (Customer Success Lead for Kiro, AWS), Dan Kiuna (Customer Success, AWS)

## TL;DR

Arundeep Nagaraj and Dan Kiuna argue that session lists and chat windows break down for high-volume, multi-stage agent workflows, causing polling fatigue and lost context. They demonstrate Kiro Crew—an open-source harness built on Kiro CLI that packages skills, MCP servers, memory, cron jobs, and custom web UIs into shareable apps—by walking through a live Backlog Factory app that triages issues, reproduces bugs via CLI, runs parallel fixer-reviewer loops, and surfaces diffs for human merge approval.

## Key Learning Points

### 1. Replacing Chat Loops With Purpose-Built Agent Interfaces `[02:50]`

Most agent GUIs default to a list of chat sessions, which forces engineers to repeatedly poll agents for status and buries older items as conversation context grows. Different task topologies map to distinct interfaces: laundry lists need list views, tickets need queues, multi-stage lifecycles need Kanban boards, and sequential steps need pipelines. Building a dedicated Backlog Factory board keeps issue state structured inside the harness without forcing users to bounce between chat threads and GitHub.

### 2. Kiro Crew App Architecture Beyond Standard Plugins `[04:57]`

Whereas standard agent plugins bundle skills and MCP servers, a Kiro Crew app adds scheduled cron jobs/timers, persistent memory, integration with the harness API/CLI, and a custom UI bundle (HTML/JavaScript/React frontend with a Python or JavaScript backend). The speakers compare Kiro Crew to an operating system, each Crew app to a desktop application, and the Discover view to an app store. Apps are packaged with a manifest file and can be shared by pushing to GitHub and installing via local path after trusting and enabling them.

### 3. Label-Driven Software Factory for High-Volume Triage `[06:07]`

Kiro Crew's own repository receives roughly 195 issues per day, making manual triage unsustainable for a human team. Their internal software factory routes incoming issues through label-based states starting at needs-triage: bugs automatically move through reproduction, fix generation, and PR review, while feature requests go through prioritization checks evaluating whether they solve the right problem. Any item requiring human judgment pauses in a human-review state, while remaining issues proceed autonomously.

### 4. Decoupling Bug Triage With a Dedicated Reproducer Agent `[20:57]`

In Lab 2 of the workshop, the Backlog Factory evolves beyond a single triage agent by adding a reproducer sub-agent targeting a sample CLI tool called jot. Rather than relying on vague issue descriptions, the reproducer executes real CLI commands and attaches the actual failing command and output directly to each bug card on the board. In the walkthrough end state, about 12 bugs surfaced with concrete reproduction output, giving maintainers verifiable evidence before authorizing a fix.

### 5. Running Fixer-Reviewer Sub-Agents in a Feedback Loop `[23:56]`

Once a maintainer approves an item from the Needs You pile (where they can agree, reject, or park/omit issues such as the 21 queued items shown in the demo), Lab 3 orchestrates fixer and reviewer sub-agents working in a loop until reaching a green state. The app surfaces proposed code diffs inside a Ready to Merge column so the reviewer can inspect and approve changes entirely inside Kiro Crew. By default the agent never auto-merges, keeping final code promotion behind a human decision gate.

### 6. Managing Memory Contention Across Parallel Sub-Agents `[27:38]`

The orchestrator agent spawns reproducer and fixer sub-agents in parallel so issues do not block behind serial processing. During the live demo, tight local memory caused the queued fixer sub-agent to stall waiting for resources to free up. Kiro Crew surfaces subprocess state transparently in the session view and lets engineers cancel queued subprocesses and fall back to running work sequentially in the main thread when local hardware is constrained.

### 7. Self-Modifying Apps Through Harness CLI Integration `[22:11]`

Kiro Crew coding sessions have direct access to the Kiro Crew harness CLI, enabling conversational app development where the agent updates source files, uninstalls the previous app version, and reinstalls the updated configuration after asking for user confirmation. Even the workshop's own slide deck was rendered as an HTML file generated by Kiro Crew, and the final Backlog Factory UI was built entirely through prompted iterations.

### 8. Interactive Workshop Apps as Executable Documentation `[16:50]`

Instead of distributing a static Markdown lab guide, the presenters built two Kiro Crew apps: a Backlog Factory Workshop app containing setup checklists and pre-prompted open-guide-chat triggers, and the target Backlog Factory app being constructed step by step. This pattern turns onboarding and developer workshops into self-contained, reproducible workflows that inject structured prompts directly into the agent harness.

## Technical Concepts & Tools Mentioned

- Kiro Crew
- Kiro CLI
- Kiro
- Model Context Protocol (MCP)
- Agent Plugins (skills and MCP servers)
- Cron jobs / timers
- Persistent memory
- Kiro Crew harness API and CLI
- Sub-agent orchestration (reproducer, fixer, reviewer)
- React / JavaScript / HTML frontend and Python / JS backend
- App manifest and GitHub sharing
- Kanban board UI pattern
- jot (sample CLI tool)
- kirodotdev-labs/sample-kiro-crew-app-workshop

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `00:13` | **Introduction and Kiro Crew overview** | Arundeep introduces Kiro Crew (~5K GitHub stars, open-sourced internally from Amazon on top of Kiro CLI), noting it bundles chat, agents, memory, skills, timers, and approvals into one desktop app. |
| `02:50` | **Why chat falls short for agent work** | Breaks down why session-list-plus-chat UIs cause polling overhead and context loss, mapping work patterns to lists, queues, Kanban boards, and pipelines. |
| `04:57` | **Anatomy of a Kiro Crew app** | Contrasts agent plugins (skills + MCP servers) with full Kiro Crew apps that add cron jobs, memory, harness API calls, and custom UI bundles. |
| `06:07` | **Internal software factory for 195 daily issues** | Explains how the Kiro Crew repository triages ~195 daily issues into bugs and feature requests using label-driven stages and autonomous execution with human checkpoints. |
| `13:40` | **Installing the workshop app from local path** | Dan demos cloning sample-kiro-crew-app-workshop, registering the /workshop folder via the Discover store database icon, trusting the app, and enabling it in the left navbar. |
| `20:57` | **Lab 2: Adding a bug reproducer agent** | Demonstrates launching a pre-prompted guide chat that calls the Kiro Crew CLI to reinstall the app with a reproducer sub-agent attaching real failing jot CLI commands and outputs. |
| `24:00` | **Lab 3: Reviewer loops and parallel sub-agent execution** | Adds fixer and reviewer sub-agents running in a loop to populate Ready to Merge diffs, while showing a queued fixer sub-agent paused under local memory pressure. |
| `29:13` | **Customizing, sharing, and recapping the factory** | Covers remixing lanes (e.g., good-first-issue rules), exporting apps via a GitHub manifest, and summarizes the end-to-end pipeline from 100 mocked issues to reviewed diffs. |

## Actionable Takeaways for AI Engineers

- Stop forcing multi-stage agent workflows into linear chat threads; match the UI to the workflow shape (list, queue, Kanban board, or pipeline) to preserve state and avoid context drift.
- Pair triage agents with a dedicated reproducer sub-agent that executes real commands and attaches captured failing output before asking humans to approve bug fixes.
- Keep high-risk actions like PR merges behind an explicit human-in-the-loop gate by default, surfacing diffs in a review lane while letting reproducer, fixer, and reviewer loops run autonomously up to that checkpoint.
- Design parallel sub-agent harnesses with resource observability and a fallback option to run tasks in the main thread when local memory or CPU contention stalls queued workers.
- Package reusable internal agent workflows as versioned apps (skills, MCP servers, memory, timers, manifest, and custom UI) rather than ad hoc prompt docs so teams can install, remix, and share them via Git.

## Transcript Review Notes

Hands-on 37-minute workshop recorded at AI Engineer Code Summit (November 10, 2026) combining a brief overview presentation with live step-by-step installation and lab walkthroughs. Venue Wi-Fi caused live download delays during the lab portion, and the speakers note that the workshop credits and hackathon offers mentioned in the recording have since ended. ASR transcription occasionally rendered 'Kiro Crew' as 'Kira Crew'/'Keto Crew'/'Curo Crew'/'Koku' and 'Arundeep' as 'Arun'/'Sundep'; corrected to official names from talk metadata.
