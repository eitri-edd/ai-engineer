---
title: 'AFK Engineering (Part 1): From Terminal to Remote Agents — Ivan Leo, Google DeepMind'
video_id: GURwzKssTnk
url: https://www.youtube.com/watch?v=GURwzKssTnk
published_at: '2026-12-09T14:00:00+00:00'
published_date: '2026-12-09'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Ivan Leo (Google DeepMind)
tags:
- agentic-workflows
- context-engineering
- llm-alignment
- mcp
- tool-use
tldr: The talk presents a shift from manual prompt engineering to building durable, autonomous agentic
  workflows using 'anti-gravity'. It advocates for codifying personal taste into persistent state, enabling
  agents to handle complex multi-step tasks by automating their own tool creation and testing.
learning_points_preview:
- Codifying subjective taste for model alignment
- Autonomous tool development and reverse engineering
- Verification-led development via self-testing
- Persistent agentic memory via daily dumps
concepts_and_tools:
- Gemini
- anti-gravity (internal agent platform)
- MCP (Model Context Protocol)
- Playwright
- Bash
- Worktrees
thumbnail: https://i.ytimg.com/vi/GURwzKssTnk/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2026-12-29T08:23:19.787015+00:00'
---

# AFK Engineering (Part 1): From Terminal to Remote Agents — Ivan Leo, Google DeepMind

> **Watch on YouTube:** [https://www.youtube.com/watch?v=GURwzKssTnk](https://www.youtube.com/watch?v=GURwzKssTnk)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-12-09
> **Speakers:** Ivan Leo (Google DeepMind)

## TL;DR

The talk presents a shift from manual prompt engineering to building durable, autonomous agentic workflows using 'anti-gravity'. It advocates for codifying personal taste into persistent state, enabling agents to handle complex multi-step tasks by automating their own tool creation and testing.

## Key Learning Points

### 1. Codifying subjective taste for model alignment `[06:12]`

Instead of babysitting model outputs, engineers should embed their stylistic preferences and quality definitions into a persistent 'context layer'. By feeding previous successful interactions and feedback into the agent's knowledge base, the model learns to mirror the user's specific coding style, such as formatting, naming conventions, and brevity.

### 2. Autonomous tool development and reverse engineering `[18:45]`

Modern LLMs are capable of reverse-engineering proprietary or complex web APIs by analyzing browser cookies and request patterns. Engineers can leverage this by providing raw API inputs to the agent and tasking it with constructing a wrapper or script to automate interaction, effectively 'growing' tools organically from friction points.

### 3. Verification-led development via self-testing `[08:30]`

Shift from manual verification to requiring agents to provide proof of correctness. This involves asking the model to write its own test suites, record browser interactions (pre/post-change), and perform back-testing against historical data to ensure production stability before final output.

### 4. Persistent agentic memory via daily dumps `[16:20]`

To solve context fragmentation across long-running projects, implement a daily 'transcription' or 'thought dump' routine. By appending daily summaries of blockers, progress, and goals to a dedicated markdown file, the agent gains a long-term memory that can be queried for performance reviews or complex project status updates.

### 5. Layered abstraction for agentic workflows `[14:10]`

Use a progression from low-fidelity to high-fidelity task execution. Start by having agents sketch ideas or artifacts (e.g., HTML prototypes) to align on the 'definition of good' before committing to high-fidelity implementation or large-scale code changes.

### 6. Multi-agent orchestration and delegation `[12:05]`

Complex tasks should be fanned out to swarms or specialized sub-agents. By preserving shared context across these sub-agents, the system maintains coherence while allowing individual agents to optimize for specific, isolated segments of the task workflow.

## Technical Concepts & Tools Mentioned

- Gemini
- anti-gravity (internal agent platform)
- MCP (Model Context Protocol)
- Playwright
- Bash
- Worktrees

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `00:00` | **Introduction to anti-gravity** | Overview of the anti-gravity application and the shift toward agentic harnesses. |
| `08:15` | **Shift to autonomous verification** | The importance of letting agents verify their own work using production logs and linters. |
| `10:30` | **Middle management agents** | Managing multiple sub-agents to handle long-running, real-world tasks. |
| `15:45` | **Memory and context synthesis** | Using daily thought dumps to create a longitudinal record for agents. |
| `22:10` | **Building custom browser automation** | A demo of using browser-based agent skills to navigate and automate web tasks. |

## Actionable Takeaways for AI Engineers

- Create a 'daily review' process where you feed your agent summaries of your progress and blockers to build a persistent project knowledge base.
- When an agent produces 'slop', don't just correct the output; build a linting rule or a test case that captures your specific definition of good to prevent future regressions.
- Start by automating simple recurring terminal tasks with bash scripts before trying to build complex, multi-agent orchestrations.
- Use low-fidelity artifacts (like HTML sketches or markdown outlines) to align on task requirements with the agent before triggering intensive coding jobs.

## Transcript Review Notes

A technical workshop session focusing on practical engineering patterns for managing autonomous agents, emphasizing the evolution from prompt-response to persistent agent systems.
