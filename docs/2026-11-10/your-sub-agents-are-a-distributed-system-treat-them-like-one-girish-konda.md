---
title: Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft
video_id: DxP5aW4VknQ
url: https://www.youtube.com/watch?v=DxP5aW4VknQ
published_at: '2026-11-10T22:00:07+00:00'
published_date: '2026-11-10'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Girish Konda (Principal Software Engineer, Microsoft)
tags:
- agents
- distributed-systems
- mcp
- reliability
- system-design
tldr: Sub-agent systems are fundamentally distributed systems prone to classic failure modes like partial
  execution, dirty reads, and unbounded concurrency. Engineers should stop treating agent calls as simple
  function calls and instead adopt consistency models that include explicit status types, fencing tokens,
  and request-level budgets.
learning_points_preview:
- Recognizing Sub-Agent Failures as Classic Distributed System Errors
- Implementing Failure Detectors vs. Timeouts
- The Hazards of Shared Context and Dirty Reads
- Adopting the 'Safe Handoff' Consistency Model
concepts_and_tools:
- MCP (Model Context Protocol)
- MCP Pacemaker
- FLP Impossibility Result
- Chandra-Toueg Failure Detectors
- Byzantine Generals Problem
- Saga Pattern
- CAP Theorem
- Fencing Tokens
thumbnail: https://i.ytimg.com/vi/DxP5aW4VknQ/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:06:54.761072+00:00'
---

# Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft

> **Watch on YouTube:** [https://www.youtube.com/watch?v=DxP5aW4VknQ](https://www.youtube.com/watch?v=DxP5aW4VknQ)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-10
> **Speakers:** Girish Konda (Principal Software Engineer, Microsoft)

## TL;DR

Sub-agent systems are fundamentally distributed systems prone to classic failure modes like partial execution, dirty reads, and unbounded concurrency. Engineers should stop treating agent calls as simple function calls and instead adopt consistency models that include explicit status types, fencing tokens, and request-level budgets.

## Key Learning Points

### 1. Recognizing Sub-Agent Failures as Classic Distributed System Errors `[01:51]`

Agent orchestration suffers from partial failures, dirty reads, and unbounded fan-out. Because LLM outputs can look like valid completions even when failing halfway or hallucinating, they introduce Byzantine-like behavior where the orchestrator cannot distinguish between a successful tool call and a partial or silent failure.

### 2. Implementing Failure Detectors vs. Timeouts `[05:11]`

Naive timeouts often mask the root cause of failures, such as confusing a slow process with a crashed one. The speaker suggests recording 'unknown' states rather than overwriting exit codes, ensuring the orchestrator maintains an honest view of the sub-agent's health instead of assuming success or failure based on text output alone.

### 3. The Hazards of Shared Context and Dirty Reads `[07:31]`

When multiple sub-agents read and write to a shared state, they often perform 'dirty reads' on unverified agent guesses. To prevent cascading hallucinations, treat facts as records with provenance (source, timestamp, revision) rather than raw text, allowing the system to reject stale or unsupported inferences.

### 4. Adopting the 'Safe Handoff' Consistency Model `[10:20]`

The speaker proposes a framework for agent reliability: Source-versioned facts, At-most-once side effects via unique identities, Fan-out budgets to prevent resource exhaustion, and Explicit outcomes (rejected, stale, unknown). This model treats agent communication as a robust protocol rather than an opaque conversation.

### 5. Managing Side Effects with Idempotency and Fencing `[14:10]`

To avoid duplicate side effects (e.g., multiple PRs for one task), assign an identity to every action and require approval. Use fencing tokens—similar to distributed locks—to ensure that a sub-agent resuming from a pause cannot execute a write that has since been invalidated or superseded.

### 6. Applying Flow Control via Fan-out Budgets `[16:40]`

Unbounded parallel execution of sub-agents leads to resource contention (e.g., race conditions on shared caches). Implementing a gatekeeper that limits concurrent cold starts or active sessions per downstream service prevents 429/503 errors from cascading and allows for graceful degradation.

## Technical Concepts & Tools Mentioned

- MCP (Model Context Protocol)
- MCP Pacemaker
- FLP Impossibility Result
- Chandra-Toueg Failure Detectors
- Byzantine Generals Problem
- Saga Pattern
- CAP Theorem
- Fencing Tokens

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `00:40` | **The Distributed Agent Architecture** | Overview of how an orchestrator interacts with concurrent sub-agents sharing mutable state. |
| `01:51` | **Failure Models** | Analyzing why sub-agents exhibit classic distributed failures like partial execution and dirty reads. |
| `10:20` | **The SAFE Consistency Model** | Defining the Source, At-most-once, Fan-out, and Explicit outcome framework. |
| `14:10` | **Idempotency and Side Effects** | Strategies for handling tool call retries and avoiding duplicate side effects. |
| `16:40` | **Fan-out Budgets** | Implementing flow control to prevent service saturation. |

## Actionable Takeaways for AI Engineers

- Treat sub-agent text output as untrusted input; enforce schema checks and verify logic in the orchestrator code.
- Tag every shared fact with provenance (source/timestamp) and reject facts older than a defined freshness threshold.
- Use unique identifiers for side-effect-prone tool calls to ensure idempotency if an orchestrator needs to retry.
- Implement gatekeepers (concurrency limits) for sub-agent startup to avoid saturating shared resources like package caches or database connections.

## Transcript Review Notes

A technical keynote/talk presented at an AI Engineering conference. It provides high-level architectural guidance grounded in established distributed systems theory.
