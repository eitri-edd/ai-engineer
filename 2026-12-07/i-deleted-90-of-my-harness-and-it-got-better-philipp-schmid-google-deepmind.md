---
title: I deleted 90% of my harness (And It Got Better) — Philipp Schmid, Google DeepMind
video_id: AnUH-wLTizU
url: https://www.youtube.com/watch?v=AnUH-wLTizU
published_at: '2026-12-07T20:00:00+00:00'
published_date: '2026-12-07'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Philipp Schmid (Google DeepMind)
tags:
- coding-agents
- context-engineering
- evals
- mcp
- tool-use
tldr: As AI models become more capable, sophisticated agent harnesses with numerous specialized tools
  often become an impediment rather than an asset. By simplifying agent architectures to use minimal,
  powerful tools like bash, developers can achieve equivalent task accuracy while significantly reducing
  token consumption and latency.
learning_points_preview:
- Models outperform complex harnesses by chaining bash commands
- Accuracy metrics hide cost-inefficiency in complex agent harnesses
- Replacing fine-grained tools with general-purpose shell access
- Leveraging bash for long-running processes and logging
concepts_and_tools:
- Gemini 4 Carbon
- Gemini Decision 1
- Gemini Decisions API
- Cursor Bench
- Perplexity Benchmark
- DeepSVE
- Model Context Protocol (MCP)
thumbnail: https://i.ytimg.com/vi/AnUH-wLTizU/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2026-12-29T08:24:33.288691+00:00'
---

# I deleted 90% of my harness (And It Got Better) — Philipp Schmid, Google DeepMind

> **Watch on YouTube:** [https://www.youtube.com/watch?v=AnUH-wLTizU](https://www.youtube.com/watch?v=AnUH-wLTizU)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-12-07
> **Speakers:** Philipp Schmid (Google DeepMind)

## TL;DR

As AI models become more capable, sophisticated agent harnesses with numerous specialized tools often become an impediment rather than an asset. By simplifying agent architectures to use minimal, powerful tools like bash, developers can achieve equivalent task accuracy while significantly reducing token consumption and latency.

## Key Learning Points

### 1. Models outperform complex harnesses by chaining bash commands `[11:10]`

Advanced models like Gemini 4 Carbon demonstrate the ability to chain multiple logical operations (like read, search, and edit) into a single bash execution. This replaces the need for turn-by-turn tool calls, resulting in up to 3x fewer tokens for the same task.

### 2. Accuracy metrics hide cost-inefficiency in complex agent harnesses `[08:10]`

When benchmarking agent harnesses, success rates often appear identical across designs. However, more complex harnesses with 10-20 specialized tools frequently consume significantly more tokens and dollars than a bash-only approach, despite yielding similar final outputs.

### 3. Replacing fine-grained tools with general-purpose shell access `[04:10]`

Instead of creating dedicated tools for file manipulation, planning, or logging, providing a single bash tool allows the model to leverage its reasoning capabilities to manage the file system and even invoke itself, simplifying the control flow significantly.

### 4. Leveraging bash for long-running processes and logging `[05:00]`

A bash-only agent can manage background processes by utilizing file descriptors. The model writes logs to files and polls them, removing the need for custom agent-side memory or task-management primitives.

### 5. The evolution of system prompt and context bloat `[05:50]`

Early agent designs relied heavily on verbose system prompts and rigid instructions to guide tool usage. As models have improved, these instructions have been internalized, allowing for significantly leaner system prompts and reduced context overhead.

### 6. Future-proofing via structured output and security proxies `[14:20]`

While bash is powerful, future agent design is trending toward using Model Context Protocol (MCP) servers with structured output. This provides an abstraction layer that enables both safer execution monitoring and more complex, programmatically defined actions.

## Technical Concepts & Tools Mentioned

- Gemini 4 Carbon
- Gemini Decision 1
- Gemini Decisions API
- Cursor Bench
- Perplexity Benchmark
- DeepSVE
- Model Context Protocol (MCP)

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:00` | **Gemini Decisions API** | Announcement of the new decision-making model API capable of handling multimodal inputs and 1,000 questions in a single request. |
| `02:00` | **Agent Post-training** | Explanation of how models learn to use tools based on reward feedback from a verifier rather than explicit instruction. |
| `04:10` | **The One-Tool Agent Experiment** | Demonstration of a coding agent equipped with only a bash tool, proving that complex tool sets are often unnecessary. |
| `08:00` | **Benchmarking Efficiency** | Comparison of different agent harnesses showing how accuracy remains flat while cost and token usage vary drastically. |
| `14:00` | **The Future of Tool Use** | Discussion on moving toward structured outputs (like TypeScript/Python via MCP) to improve safety and control over raw bash. |

## Actionable Takeaways for AI Engineers

- Evaluate agent harnesses based on token efficiency and cost-per-task, not just task success rate.
- Try stripping your agent harness down to a single powerful tool (like bash) to see if the model can synthesize complex actions more efficiently.
- Avoid over-engineering system prompts; test if your current model can achieve the same task with less 'instructional' overhead.
- Adopt MCP (Model Context Protocol) to bridge the gap between powerful shell access and the need for secure, structured execution.

## Transcript Review Notes

This is a high-signal technical talk/presentation focused on architectural simplicity in AI agent design, delivered by a principal engineer at Google DeepMind.
