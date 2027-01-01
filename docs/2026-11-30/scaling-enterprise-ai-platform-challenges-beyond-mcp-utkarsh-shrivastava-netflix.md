---
title: 'Scaling Enterprise AI: Platform Challenges Beyond MCP — Utkarsh Shrivastava, Netflix'
video_id: CPFzXqnxIfk
url: https://www.youtube.com/watch?v=CPFzXqnxIfk
published_at: '2026-11-30T20:00:08+00:00'
published_date: '2026-11-30'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Utkarsh Shrivastava (Netflix)
tags:
- agent-architecture
- enterprise-ai
- evals
- mcp
- observability
tldr: Scaling enterprise AI requires moving beyond simply connecting tools via MCPs to managing the semantic
  collision and authority conflicts that arise when multiple data sources provide overlapping but contextually
  different answers. The talk highlights that no single model solves these issues; instead, engineering
  teams must build 'courts'—evaluation suites and routing logic—to mediate between competing data domains.
learning_points_preview:
- The semantic collision of overlapping data sources
- Implementing an evaluation suite for automated regression
- The three judges framework for routing decisions
- Platform vs. Domain Ownership responsibilities
concepts_and_tools:
- MCP (Model Context Protocol)
- OLAP vs. OLTP
- RBAC
- CI/CD
- Regression Testing
- Anthropoc (Anthropic)
- OpenAI
- XAI
thumbnail: https://i.ytimg.com/vi/CPFzXqnxIfk/hqdefault.jpg
reading_time_minutes: 4
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:04:04.089178+00:00'
---

# Scaling Enterprise AI: Platform Challenges Beyond MCP — Utkarsh Shrivastava, Netflix

> **Watch on YouTube:** [https://www.youtube.com/watch?v=CPFzXqnxIfk](https://www.youtube.com/watch?v=CPFzXqnxIfk)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-30
> **Speakers:** Utkarsh Shrivastava (Netflix)

## TL;DR

Scaling enterprise AI requires moving beyond simply connecting tools via MCPs to managing the semantic collision and authority conflicts that arise when multiple data sources provide overlapping but contextually different answers. The talk highlights that no single model solves these issues; instead, engineering teams must build 'courts'—evaluation suites and routing logic—to mediate between competing data domains.

## Key Learning Points

### 1. The semantic collision of overlapping data sources `[04:30]`

Adding multiple connectors (MCPs) creates situations where agents receive conflicting, yet technically accurate, answers. For example, a transaction-based system and an analytical system might provide different viewership counts depending on whether they measure peak traffic or average engagement, requiring a move from single-answer agents to context-aware routing.

### 2. Implementing an evaluation suite for automated regression `[08:15]`

Without a dedicated evaluation suite, adding a new connector often introduces silent regressions. Teams should curate 20–50 core test cases based on historical failure modes and integrate them into CI pipelines, ensuring that every commit or model upgrade is validated against known ground-truth scenarios.

### 3. The three judges framework for routing decisions `[10:20]`

To resolve agent routing conflicts, use three metrics: 1) Evaluation Checks (hard rules via CI), 2) Evidence (ranking sources by historical accuracy rather than recency bias), and 3) Intuition (contextual filtering based on the user's role and intent, e.g., on-call engineers needing live data vs. business users needing aggregated reporting).

### 4. Platform vs. Domain Ownership responsibilities `[12:10]`

While domain teams own the individual skills and connectors, the platform team must own the 'thin layer' of cross-domain regression tests. This prevents situations where cross-functional entities (like finance-relevant talent data) remain orphaned or fall into conflicting routing paths.

### 5. Managing high-stakes operations with observability `[13:30]`

The risk profile of agents scales from read-only tasks to reversible writes, and finally to irreversible actions (like sending automated emails or updating public financial dashboards). For high-stakes operations, robust observability is mandatory to trace data lineage and support rollbacks in cases of agent hallucination.

## Technical Concepts & Tools Mentioned

- MCP (Model Context Protocol)
- OLAP vs. OLTP
- RBAC
- CI/CD
- Regression Testing
- Anthropoc (Anthropic)
- OpenAI
- XAI

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:15` | **The Enterprise Iceberg** | Distinguishes between volatile model choices (tip of the iceberg) and stable enterprise architecture (MCPs, human-in-the-loop, and internal skills). |
| `04:30` | **The Viewership Data Conflict** | A real-world example of how two technically correct metrics (average vs. peak) caused confusion in the internal agent suite. |
| `09:45` | **The Three Judges Framework** | Introduces Evaluation, Evidence, and Intuition as mechanisms to decide which data source an agent should trust. |
| `13:30` | **Stakes of Automation** | Categorizes enterprise AI risk into read operations, reversible writes, and irreversible actions. |
| `17:00` | **Connector Lifecycle Management** | Discusses the challenge of retiring legacy connectors versus the ease of creating new ones. |

## Actionable Takeaways for AI Engineers

- Start by building a 20-50 case evaluation suite derived from past production errors to catch future agent regressions.
- Implement RBAC at the platform level first as a defensive measure before attempting to unify disparate domain data.
- Shift the responsibility of conflict resolution from 'crowning a winner' (one source) to building a 'court' (routing logic that can surface multiple valid viewpoints).
- Prioritize a lifecycle strategy for connectors; if you do not have a defined process to retire them, your agent will eventually struggle with decision collisions.

## Transcript Review Notes

This is a detailed technical talk/workshop delivered at an AI Engineering event. The speaker focuses on organizational and architectural patterns for deploying agents at scale, emphasizing that technical tools are secondary to the governance and evaluation frameworks required for enterprise reliability.
