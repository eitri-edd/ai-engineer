---
title: Make Your AI Agents Predictable With Graph Engineering - Zachary Blumenfeld, Neo4j
video_id: g_NgCLTibiM
url: https://www.youtube.com/watch?v=g_NgCLTibiM
published_at: '2026-11-03T10:00:09+00:00'
published_date: '2026-11-03'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Zachary Blumenfeld (Neo4j)
tags:
- agentic-workflow
- graph-engineering
- knowledge-graphs
- llm-ops
- observability
tldr: Graph engineering shifts agentic workflows from non-deterministic black-box execution to explicit,
  state-managed graph architectures. By coupling procedural skills with memory-rich context graphs, engineers
  can achieve significant gains in predictability, auditability, and cost-efficiency.
learning_points_preview:
- Graph engineering as explicit agent orchestration
- Tripartite structure for graph-based agent systems
- Compiling prose to procedural graphs
- Decoupling memory via a knowledge layer
concepts_and_tools:
- Neo4j
- LangGraph
- Agent Memory Service (NAMS)
- BigQuery
- Snowflake
- Obsidian
- Hoku
thumbnail: https://i.ytimg.com/vi/g_NgCLTibiM/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:12:53.166849+00:00'
---

# Make Your AI Agents Predictable With Graph Engineering - Zachary Blumenfeld, Neo4j

> **Watch on YouTube:** [https://www.youtube.com/watch?v=g_NgCLTibiM](https://www.youtube.com/watch?v=g_NgCLTibiM)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-03
> **Speakers:** Zachary Blumenfeld (Neo4j)

## TL;DR

Graph engineering shifts agentic workflows from non-deterministic black-box execution to explicit, state-managed graph architectures. By coupling procedural skills with memory-rich context graphs, engineers can achieve significant gains in predictability, auditability, and cost-efficiency.

## Key Learning Points

### 1. Graph engineering as explicit agent orchestration `[02:05]`

Graph engineering involves defining agent work as a graph where nodes represent discrete tasks or decision points and edges govern state routing. This design transforms agent behavior from open-ended prompting into a constrained, predictable flow that is easier to debug.

### 2. Tripartite structure for graph-based agent systems `[02:30]`

Effective agent systems leverage three types of graphs: execution graphs for workflow logic, context graphs for storing decision traces and domain relationships, and procedural graphs for codifying repeatable skills into deterministic execution scripts.

### 3. Compiling prose to procedural graphs `[06:15]`

Procedural knowledge, such as standard operating procedures or policy documentation, can be compiled into a graph structure containing specific scripts and decision nodes. Forcing agents to follow these pre-compiled paths significantly improves task performance and reduces reliance on expensive reasoning models.

### 4. Decoupling memory via a knowledge layer `[05:10]`

Placing a knowledge layer between data sources (SQL, docs) and the agent runtime allows for portable memory. By storing conversation history, entities, and decision traces in a graph database, you enable agents to perform long-term reasoning while maintaining provenance for audits.

### 5. Performance and cost optimization through constraint `[12:50]`

Moving routing logic from LLM-driven decision making into deterministic graph execution reduces wall-clock time and token usage. In loan processing experiments, this approach reduced execution time by approximately 70% and enabled the use of smaller, cheaper models like Hoku without losing performance.

## Technical Concepts & Tools Mentioned

- Neo4j
- LangGraph
- Agent Memory Service (NAMS)
- BigQuery
- Snowflake
- Obsidian
- Hoku

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:05` | **Defining Graph Engineering** | The speaker defines graph engineering as the practice of designing agent work as an explicit graph. |
| `05:10` | **The Knowledge Layer** | Introduction to the architecture where Neo4j serves as a knowledge layer between raw data sources and AI agents. |
| `07:30` | **Compiling Skills to Graphs** | Explanation of the research project on compiling written skills into a graph-based procedural structure. |
| `09:45` | **Demo: Loan Approval Process** | A practical walkthrough of an automated loan approval workflow using graph-based routing. |
| `12:50` | **Performance Benchmarks** | The speaker highlights significant cost and speed improvements achieved by replacing LLM-routing with graph-based execution. |

## Actionable Takeaways for AI Engineers

- Identify non-deterministic decision paths in your agent logic and re-implement them as explicit graph nodes to improve stability.
- Store decision traces and intermediate tool outputs in a graph database to facilitate auditability and long-term memory retrieval.
- Compile standard operating procedures (SOPs) into portable graph-skill artifacts to reduce LLM reasoning overhead and latency.
- Evaluate your agent's performance drift by monitoring graph traversal paths over time rather than relying solely on end-to-end output metrics.

## Transcript Review Notes

A technical demonstration and architectural overview of applying graph structures to agent orchestration, delivered by a practitioner from Neo4j.
