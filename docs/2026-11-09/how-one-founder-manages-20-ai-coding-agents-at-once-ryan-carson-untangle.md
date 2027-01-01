---
title: How One Founder Manages 20 AI Coding Agents at Once - Ryan Carson, Untangle
video_id: BTtyguoPvBU
url: https://www.youtube.com/watch?v=BTtyguoPvBU
published_at: '2026-11-09T18:00:27+00:00'
published_date: '2026-11-09'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Ryan Carson (Founder & CEO, Untangle)
tags:
- agentic-workflow
- dev-tools
- engineering-management
- human-in-the-loop
- multi-agent-systems
tldr: Untangle manages software development by abstracting human-agent interaction into a hierarchical
  structure where 'manager agents' oversee groups of 'builder agents' using a ticket-first workflow. This
  approach emphasizes human supervision through video verification of PRs and replaces traditional hiring
  with agent-based performance evaluations.
learning_points_preview:
- Hierarchical Agent Management Pattern
- Asynchronous Manager Automations
- Video-First Agent Observability
- Agent-to-Agent Communication Protocols
concepts_and_tools:
- Devin (AI Software Engineer)
- Cursor
- Linear (Project Management)
- GitHub Merge Queues
- Loom
thumbnail: https://i.ytimg.com/vi/BTtyguoPvBU/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:08:20.564881+00:00'
---

# How One Founder Manages 20 AI Coding Agents at Once - Ryan Carson, Untangle

> **Watch on YouTube:** [https://www.youtube.com/watch?v=BTtyguoPvBU](https://www.youtube.com/watch?v=BTtyguoPvBU)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-09
> **Speakers:** Ryan Carson (Founder & CEO, Untangle)

## TL;DR

Untangle manages software development by abstracting human-agent interaction into a hierarchical structure where 'manager agents' oversee groups of 'builder agents' using a ticket-first workflow. This approach emphasizes human supervision through video verification of PRs and replaces traditional hiring with agent-based performance evaluations.

## Key Learning Points

### 1. Hierarchical Agent Management Pattern `[02:00]`

Implement a manager agent that oversees 5-25 builder agents. The manager agent pulls tasks from a linear/ticket board and maintains the state, while human supervisors interact primarily with the manager agent to avoid the overhead of individual task tracking.

### 2. Asynchronous Manager Automations `[04:20]`

Don't rely on agent non-determinism. Run a secondary automation script every 15 minutes that forces the manager agent to ingest all child-agent sessions, review progress, and push stalled tasks forward, effectively acting as an automated heartbeat for the org.

### 3. Video-First Agent Observability `[06:30]`

Require all builder agents to produce a screen-recorded video demonstrating a successful feature build and passing tests. This visual artifact is the primary human-in-the-loop requirement for approving PRs, effectively bridging the gap between agent output and human intent.

### 4. Agent-to-Agent Communication Protocols `[09:00]`

Enable direct messaging between agent sessions to handle task interdependencies. Agents communicate autonomously to resolve blocks without human intervention, which reduces the bottleneck on the human product owner.

### 5. The Merge Queue Bottleneck `[09:50]`

Introduce a dedicated 'Merge Queue Manager' agent to coordinate database migrations and concurrent PRs. This prevents race conditions and collisions when multiple agents attempt to commit to the same codebase simultaneously.

### 6. Agent-Centric Hiring Methodology `[11:20]`

Eliminate traditional interviews to avoid human bias. Instead, require candidates to submit a 45-minute screen recording of them operating an agent on a codebase, followed by a paid 16-hour project where performance is evaluated by an agent-assisted review.

## Technical Concepts & Tools Mentioned

- Devin (AI Software Engineer)
- Cursor
- Linear (Project Management)
- GitHub Merge Queues
- Loom

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:00` | **The Agent Org Chart** | Outlines the hierarchy of human managers, manager agents, and child-builder agents. |
| `04:20` | **Manager Automations** | The necessity of forcing periodic reviews of child agent states to prevent stalls. |
| `06:30` | **Video Verification** | Why video output is mandatory for human-in-the-loop validation of agent-written code. |
| `09:50` | **Merge Queue Management** | Strategies for handling collisions and dependencies when multiple agents operate concurrently. |
| `11:20` | **Agent-Based Hiring** | Moving from human-centric interviews to video-recorded agent operation tests. |

## Actionable Takeaways for AI Engineers

- Stop coding locally; use cloud-based agent harnesses to enable collaborative, multi-agent workflows.
- Require video documentation for every agent-generated PR to speed up human approval cycles.
- Use a dedicated merge queue manager agent to handle database migrations and concurrent PR collisions.
- Evaluate engineering candidates by reviewing screen-recorded sessions of them operating agents, not by their CV or conversational skills.

## Transcript Review Notes

A tactical talk/presentation detailing the operational architecture used at Untangle for managing high-scale AI agent workflows.
