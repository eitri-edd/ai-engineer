---
title: New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI
video_id: IPh9YsWvDQk
url: https://www.youtube.com/watch?v=IPh9YsWvDQk
published_at: '2026-11-17T19:43:56+00:00'
published_date: '2026-11-17'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Charlie Guo, OpenAI Developer Experience
- Dominik Kundel, OpenAI Developer Experience
tags:
- ai-automation
- coding-agents
- context-engineering
- dev-tools
- mcp
tldr: Codex has evolved from a simple code generator into a multi-surface agent harness capable of long-running
  autonomous tasks, cross-application context awareness, and team-wide collaboration. The talk emphasizes
  moving away from one-shot prompting toward persistent agents that manage environments, handle complex
  context through plugins, and leverage sub-agents for iterative development.
learning_points_preview:
- Context engineering vs. VAG-mping (Conversational Context)
- Using App Shots for richer context injection
- Optimizing reasoning tiers and speed trade-offs
- Cloud environments for long-running tasks
concepts_and_tools:
- Codex
- ChatGPT
- MCP (Model Context Protocol)
- Codex Cloud V2
- Agents API
- Tailscale
- Daybreak
- Ultra Fast mode
thumbnail: https://i.ytimg.com/vi/IPh9YsWvDQk/hqdefault.jpg
reading_time_minutes: 4
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:06:01.886848+00:00'
---

# New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI

> **Watch on YouTube:** [https://www.youtube.com/watch?v=IPh9YsWvDQk](https://www.youtube.com/watch?v=IPh9YsWvDQk)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-17
> **Speakers:** Charlie Guo, OpenAI Developer Experience, Dominik Kundel, OpenAI Developer Experience

## TL;DR

Codex has evolved from a simple code generator into a multi-surface agent harness capable of long-running autonomous tasks, cross-application context awareness, and team-wide collaboration. The talk emphasizes moving away from one-shot prompting toward persistent agents that manage environments, handle complex context through plugins, and leverage sub-agents for iterative development.

## Key Learning Points

### 1. Context engineering vs. VAG-mping (Conversational Context) `[02:00]`

Instead of manual context engineering, the goal is to treat the AI as a colleague who already possesses relevant background. By using plugins (MCP servers), agents gain access to persistent sources like Slack, Google Drive, and code repositories, allowing for natural, high-context interactions without needing to dictate every technical detail.

### 2. Using App Shots for richer context injection `[07:35]`

App shots go beyond standard screenshots by capturing the accessibility tree information. This allows the AI to see variables, UI structures, and non-visible page data, providing significantly higher context density than pixel-based analysis for debugging and UI generation.

### 3. Optimizing reasoning tiers and speed trade-offs `[10:15]`

The speakers caution against blindly using 'ultra-fast' settings for all tasks. If a task is bottlenecked by compiler or test suite execution times, the speedup of the LLM inference is negligible. Ultra-fast is best suited for iterative UI work and creative loops, while complex reasoning should remain on higher tiers.

### 4. Cloud environments for long-running tasks `[14:15]`

Codex Cloud V2 allows developers to spin up ephemeral VM environments that handle dependency installation, secret management, and repository syncing automatically. These environments support cross-repo context and even connectivity to internal resources via OIDC or Tailscale.

### 5. Delegation patterns with sub-agents and dots `[20:00]`

Sub-agents and 'dots' provide different delegation paradigms: sub-agents are task-specific, whereas dots act as autonomous 'safety nets' that monitor for merge conflicts, calendar overlaps, or security threats. Engineers can delegate to these systems to maintain situational awareness without active monitoring.

### 6. Harnessing the Agents API for production deployment `[23:00]`

The Agents API allows developers to programmatically instantiate ephemeral sessions with access to the same sandbox and plugin ecosystem that powers the internal Codex developer experience. This enables building custom autonomous workflows directly into production-grade applications.

## Technical Concepts & Tools Mentioned

- Codex
- ChatGPT
- MCP (Model Context Protocol)
- Codex Cloud V2
- Agents API
- Tailscale
- Daybreak
- Ultra Fast mode

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `00:45` | **The State of Codex** | Clarifying that Codex is not dead, but has evolved into a cloud-native agent harness integrated with ChatGPT. |
| `03:15` | **Plugins and MCP** | Demonstrating how plugins enable shared context across Slack, web, and local development environments. |
| `07:35` | **App Shots and Context** | Showing how App Shots capture the accessibility tree to give agents deeper UI context. |
| `14:40` | **Codex Cloud V2** | Walkthrough of setting up remote development environments with multi-repo support and Tailscale integration. |
| `20:00` | **Delegation with Dots** | Discussing the role of dots as persistent, background monitors for security and operational tasks. |

## Actionable Takeaways for AI Engineers

- Implement 'VAG-mping' by connecting your development agent to your primary communication (Slack) and documentation tools (Notion/Docs) via plugins.
- Use App Shots rather than standard screen captures when asking an agent to debug UI or extract information from complex web interfaces.
- When building complex features, pair sub-agents that share a communication channel rather than writing a single massive prompt.
- Standardize on a 'DevX' approach by using the Agents API to create ephemeral, reproducible environments rather than manually configuring local dev boxes.

## Transcript Review Notes

A technical keynote/demo hybrid presented by OpenAI's Developer Experience team, focusing on practical workflows for power users and agentic development.
