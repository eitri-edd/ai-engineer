---
title: Your AI Agent Is Hiding Its Mistakes From You - Ben Holmes, Warp
video_id: pz74r-4dGfQ
url: https://www.youtube.com/watch?v=pz74r-4dGfQ
published_at: '2026-11-06T22:00:01+00:00'
published_date: '2026-11-06'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Ben Holmes (DevX Engineering Lead at Warp)
tags:
- agent-architecture
- evals
- llm-ops
- meta-engineering
- tool-use
tldr: Building self-improving agents requires treating agent traces as a first-class engineering artifact,
  similar to logs. By implementing an automated feedback loop—where judge agents score interaction traces
  against defined rubrics—teams can programmatically identify, diagnose, and patch agent skill failures.
learning_points_preview:
- Centralizing Agent Traces for Introspection
- The Agent-as-a-Judge Pattern for Rubrics
- Detecting Hidden Tool-Use Failure Modes
- Closed-Loop Self-Improvement via Cron Jobs
concepts_and_tools:
- Warp Factories
- Skill Doctor
- Claude Code
- CodeX
- Docker Sandboxes
- MCP (Model Context Protocol)
- LLM-as-a-judge
thumbnail: https://i.ytimg.com/vi/pz74r-4dGfQ/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:10:44.201315+00:00'
---

# Your AI Agent Is Hiding Its Mistakes From You - Ben Holmes, Warp

> **Watch on YouTube:** [https://www.youtube.com/watch?v=pz74r-4dGfQ](https://www.youtube.com/watch?v=pz74r-4dGfQ)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-06
> **Speakers:** Ben Holmes (DevX Engineering Lead at Warp)

## TL;DR

Building self-improving agents requires treating agent traces as a first-class engineering artifact, similar to logs. By implementing an automated feedback loop—where judge agents score interaction traces against defined rubrics—teams can programmatically identify, diagnose, and patch agent skill failures.

## Key Learning Points

### 1. Centralizing Agent Traces for Introspection `[04:50]`

To enable meta-engineering, team-wide agent conversations must be centralized, not siloed on individual developer machines. This includes full transcripts, tool-use metadata, file system calls, and final outputs (e.g., code diffs), which provides the raw data needed for automated auditing.

### 2. The Agent-as-a-Judge Pattern for Rubrics `[09:00]`

Use a specialized judge LLM to evaluate agent performance against specific, defined rubrics like 'redundant testing' or 'verbosity'. This mimics traditional academic grading, allowing you to establish quantitative benchmarks for agent behavior that are too nuanced for simple unit tests.

### 3. Detecting Hidden Tool-Use Failure Modes `[08:10]`

Agents often fail silently by persistently retrying tool calls until they work, masking underlying environment or skill issues. Analyzing tool call history is critical to identify 'spinning wheels' or inefficient pathfinding that adds latency and token cost without surfacing errors to the user.

### 4. Closed-Loop Self-Improvement via Cron Jobs `[12:30]`

Implement a pipeline where an agent runs on a cron schedule, aggregating failed conversation reports. This 'self-improvement agent' analyzes commonalities in failures to suggest updates to the codebase or agent system prompts/skills, effectively turning the agent into its own engineer.

### 5. Inflection Point Tracking for Metric Verification `[17:10]`

Visualize performance metrics like efficiency or success rates over time. By correlating dips and spikes with merged configuration changes, you can verify that specific patches to agent skills actually result in measurable performance gains in production environments.

## Technical Concepts & Tools Mentioned

- Warp Factories
- Skill Doctor
- Claude Code
- CodeX
- Docker Sandboxes
- MCP (Model Context Protocol)
- LLM-as-a-judge

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `00:13` | **Introduction to Self-Improving Agents** | Defining the concept of agents that introspect their own work to optimize performance over time. |
| `02:40` | **The Evaluation Loop** | Breaking down the feedback cycle: review conversations, score them with rubrics, diagnose failures, and propose improvements. |
| `08:50` | **Defining Rubrics for AI Judges** | Demonstrating how to format an evaluation rubric as markdown for an agent-judge to consume. |
| `13:50` | **Skill Doctor Tool Demo** | Introducing Skill Doctor, a tool for auditing local agent conversations for hidden inefficiencies. |
| `17:30` | **Measuring Impact** | Using performance data to prove that agent-led improvements lead to real-world efficiency gains. |

## Actionable Takeaways for AI Engineers

- Centralize agent trace logs from all developer machines into a shared location like an S3 bucket to facilitate cross-team analysis.
- Define explicit grading rubrics for efficiency and verbosity; use an LLM to automatically score a sample of your agent's historical interactions.
- Review tool-use traces for 'invisible' retries—if an agent is consistently hitting high retry counts, it likely needs improved skill instructions.
- Automate the suggestion of configuration patches by prompting an agent to summarize failure patterns found in the logs.

## Transcript Review Notes

This was a technical presentation demonstrating architectural patterns for self-improving agents, including a live walkthrough of how to build an automated feedback loop for AI agent infrastructure.
