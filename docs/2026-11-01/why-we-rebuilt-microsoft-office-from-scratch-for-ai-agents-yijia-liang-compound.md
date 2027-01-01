---
title: Why We Rebuilt Microsoft Office From Scratch for AI Agents - Yijia Liang, Compound AI
video_id: v0UkV5qS9E4
url: https://www.youtube.com/watch?v=v0UkV5qS9E4
published_at: '2026-11-01T10:00:14+00:00'
published_date: '2026-11-01'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Yijia Liang, Compound AI
tags:
- agentic-workflows
- enterprise-ai
- headless-automation
- multiplayer-agents
- rust
tldr: Compound AI replaced standard Office plugins with custom, headless engines to achieve the performance,
  reliability, and observability required for autonomous finance agents. This shift enables agents to
  handle complex, multi-stage financial workflows that are otherwise bottlenecked by the limitations of
  traditional desktop applications.
learning_points_preview:
- Limitations of VM-based or plugin-based automation
- Custom office engine via AI-driven loop development
- Implementing multi-player agent collaboration
- Handling large-scale unstructured data with agent swarms
concepts_and_tools:
- Rust
- IronCalc
- OpenPyXL
- Claude
- ChatGPT
- Agent Swarms
thumbnail: https://i.ytimg.com/vi/v0UkV5qS9E4/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:13:35.906455+00:00'
---

# Why We Rebuilt Microsoft Office From Scratch for AI Agents - Yijia Liang, Compound AI

> **Watch on YouTube:** [https://www.youtube.com/watch?v=v0UkV5qS9E4](https://www.youtube.com/watch?v=v0UkV5qS9E4)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-01
> **Speakers:** Yijia Liang, Compound AI

## TL;DR

Compound AI replaced standard Office plugins with custom, headless engines to achieve the performance, reliability, and observability required for autonomous finance agents. This shift enables agents to handle complex, multi-stage financial workflows that are otherwise bottlenecked by the limitations of traditional desktop applications.

## Key Learning Points

### 1. Limitations of VM-based or plugin-based automation `[07:40]`

Attempting to scale financial agents via desktop plugins or VMs is inefficient due to CPU binding and inherent latency. A custom headless engine allows for parallel task execution and faster recalculation of large, complex models, which is critical for agentic throughput.

### 2. Custom office engine via AI-driven loop development `[06:10]`

Compound rebuilt Office (Excel/PPT/Word) as a headless, Rust-based engine by using existing software as an 'Oracle' in a closed-loop system. They benchmarked against real-world file corpora using AI agents as both the implementers and the judges to ensure one-for-one feature parity.

### 3. Implementing multi-player agent collaboration `[03:10]`

Institutional finance requires multi-user collaboration rather than siloed 'single-player' agents. Compound models their agent experience after messaging platforms, enabling multiple stakeholders to contribute to a shared context thread, requiring granular read/write authentication.

### 4. Handling large-scale unstructured data with agent swarms `[10:00]`

For massive data rooms (15k+ files), avoid indexing everything into a vector database. Instead, use agent swarms to perform directory-level analysis using coding agents (Grep-like workflows) to identify relevant files, then ground findings with explicit source citations.

### 5. Closed-loop render, check, and fix cycle `[09:30]`

By controlling the engine, the agent has a 'render' capability, allowing it to verify formatting and data structure directly. This removes the guessing games typical of using third-party libraries (e.g., OpenPyXL) that lack visual or structural fidelity.

### 6. Human-in-the-loop design for enterprise latency `[05:10]`

To make agents feel like teammates rather than spam bots, they intentionally bake in response latency. This prevents 'acknowledgment spam' when multiple users interact with an agent in rapid succession, enhancing user trust in enterprise environments.

## Technical Concepts & Tools Mentioned

- Rust
- IronCalc
- OpenPyXL
- Claude
- ChatGPT
- Agent Swarms

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:00` | **The Finance Bottleneck** | Comparing the four-week manual process of building investment models to the potential of automated, long-running agent workflows. |
| `03:40` | **The Multiplayer Shift** | Discussing why siloed AI workflows fail in institutional teams and the necessity of shared agent threads. |
| `06:10` | **Building Headless Office** | Explaining the architecture of a custom office engine built using agent-driven loops and 800k lines of Rust. |
| `10:20` | **Context Management** | Strategies for managing depth and breadth in data, moving beyond vector search to targeted agentic file discovery. |

## Actionable Takeaways for AI Engineers

- Stop treating agents as individual copilots and start designing multi-party, shared-state agent environments for complex workflows.
- When building document-heavy agents, build a custom renderer to verify formatting rather than relying on brittle parsing of third-party libraries.
- Leverage agent swarms for file exploration instead of brute-force RAG indexing for massive document repositories.
- Design agent behavior to mimic human communication cadence, such as using variable latency to avoid overwhelming users in high-volume channels.

## Transcript Review Notes

A technical talk by the founder of Compound AI on the engineering trade-offs of building domain-specific, headless engines to enable reliable autonomous financial agents.
