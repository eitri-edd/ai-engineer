---
title: How We Mapped a 35-Million-Line Mainframe in 4 Days - Stephen Chin, Neo4j & Neeraj Deshmukh, Blitzy
video_id: oWqsBuhRRZ4
url: https://www.youtube.com/watch?v=oWqsBuhRRZ4
published_at: '2026-11-06T20:00:10+00:00'
published_date: '2026-11-06'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Stephen Chin (Neo4j)
- Neeraj Deshmukh (Blitzy)
tags:
- agentic-workflows
- context-engineering
- knowledge-graphs
- legacy-modernization
- testing-strategies
tldr: Modernizing legacy codebases with LLMs requires moving beyond simple RAG by using a knowledge graph
  to maintain the structural and dependency context of the software. This approach enables byte-for-byte
  parity by treating code as a graph of interconnected business rules, workflows, and data contracts rather
  than isolated text snippets.
learning_points_preview:
- Context windows vs. relational graph structures
- Maintaining identity and state in code graphs
- Agentic action plans with human-in-the-loop
- Byte-for-byte parity via equivalent testing
concepts_and_tools:
- Neo4j
- Blitzy
- Knowledge Graphs
- AWS Card Demo
- MCP (Model Context Protocol)
- Vector Databases
thumbnail: https://i.ytimg.com/vi/oWqsBuhRRZ4/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:11:25.898599+00:00'
---

# How We Mapped a 35-Million-Line Mainframe in 4 Days - Stephen Chin, Neo4j & Neeraj Deshmukh, Blitzy

> **Watch on YouTube:** [https://www.youtube.com/watch?v=oWqsBuhRRZ4](https://www.youtube.com/watch?v=oWqsBuhRRZ4)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-06
> **Speakers:** Stephen Chin (Neo4j), Neeraj Deshmukh (Blitzy)

## TL;DR

Modernizing legacy codebases with LLMs requires moving beyond simple RAG by using a knowledge graph to maintain the structural and dependency context of the software. This approach enables byte-for-byte parity by treating code as a graph of interconnected business rules, workflows, and data contracts rather than isolated text snippets.

## Key Learning Points

### 1. Context windows vs. relational graph structures `[04:15]`

Standard context windows suffer from accuracy decay as more data is injected, with effective recall often limited to 20-30%. Knowledge graphs solve this by providing multi-hop, accurate context that preserves the relationships between programs, copybooks, and batch jobs that vector search alone cannot capture.

### 2. Maintaining identity and state in code graphs `[06:10]`

Each node in a code graph must retain its origin, repository revision, and symbol metadata. By updating the graph on every commit, the system keeps the software state fresh, allowing agents to navigate complex legacy interdependencies accurately during the transformation process.

### 3. Agentic action plans with human-in-the-loop `[08:15]`

Instead of autonomous execution, effective modernization requires an 'Agent Action Plan' that defines scope and constraints. This plan is reviewed and approved by a human, ensuring the AI operates within strict business logic boundaries before generating code.

### 4. Byte-for-byte parity via equivalent testing `[12:30]`

When migrating between languages (e.g., COBOL to Java), logic often breaks due to subtle runtime differences like rounding behaviors in Big Decimal. Parity testing at every step ensures that the new system's output is identical to the main-frame baseline for both happy paths and edge-case errors.

### 5. The importance of compute-intensive validation `[10:15]`

Reliable transformation at scale requires spending more compute on testing than on code generation. By baking unit, integration, and end-to-end testing into every generated module, organizations can ensure production safety for critical financial infrastructure.

## Technical Concepts & Tools Mentioned

- Neo4j
- Blitzy
- Knowledge Graphs
- AWS Card Demo
- MCP (Model Context Protocol)
- Vector Databases

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:40` | **The Failure Mode of AI Modernization** | AI often fails because it finds the formula but ignores the 14 other dependencies (batch jobs, data contracts) associated with that logic. |
| `05:00` | **Graph vs Vector Context** | Comparing the limitations of similarity searches with the multi-hop accuracy offered by knowledge graphs. |
| `07:45` | **The Modernization Workflow** | A structured approach from reverse engineering the state to generating an action plan and human-validated code. |
| `14:15` | **Case Studies** | Blitzy demonstrates success with a Fortune 100 insurance firm and a 35-million-line mainframe migration. |

## Actionable Takeaways for AI Engineers

- Shift from RAG to Graph-RAG for projects where structural dependencies and multi-hop relationships are critical to output accuracy.
- Prioritize parity testing over code generation volume; if your AI output is not byte-for-byte consistent with the baseline, your automation will fail in production.
- Implement an explicit 'Action Plan' phase for all AI-assisted refactoring to define scope and constraints before any code is generated.
- Use knowledge graphs to map the business domain, not just the code, to identify and track business rules that extend beyond software boundaries.

## Transcript Review Notes

Keynote presentation at AI Engineer Summit; high-level overview of using knowledge graphs as the 'source of truth' for automated enterprise code modernization.
