---
title: What Your Coding Agent Can't See in the Code - Tom Moor, Linear
video_id: Xw9utONfhIY
url: https://www.youtube.com/watch?v=Xw9utONfhIY
published_at: '2026-11-09T08:00:03+00:00'
published_date: '2026-11-09'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Tom Moor (Co-founder, Linear)
tags:
- ai-workshops
- automation
- coding-agents
- context-engineering
- product-coherence
tldr: As AI models become cheaper and task horizons extend, the bottleneck shifts from code generation
  to maintaining product coherence. To scale engineering effectively, developers must move beyond codebase-only
  context and integrate organizational intent, product history, and human decision-making into the agentic
  workflow.
learning_points_preview:
- Shift from inner-loop to outer-loop context
- Intelligent triage for incoming task intake
- Context-aware code review beyond logical correctness
- Automated knowledge distillation loops
concepts_and_tools:
- Linear
- GitHub Copilot
- MCP (Model Context Protocol)
- DataDog
- CodeRabbit
- Grappile
- XAI
thumbnail: https://i.ytimg.com/vi/Xw9utONfhIY/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:09:15.062012+00:00'
---

# What Your Coding Agent Can't See in the Code - Tom Moor, Linear

> **Watch on YouTube:** [https://www.youtube.com/watch?v=Xw9utONfhIY](https://www.youtube.com/watch?v=Xw9utONfhIY)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-09
> **Speakers:** Tom Moor (Co-founder, Linear)

## TL;DR

As AI models become cheaper and task horizons extend, the bottleneck shifts from code generation to maintaining product coherence. To scale engineering effectively, developers must move beyond codebase-only context and integrate organizational intent, product history, and human decision-making into the agentic workflow.

## Key Learning Points

### 1. Shift from inner-loop to outer-loop context `[04:40]`

Modern coding agents are transitioning from short-lived, human-in-the-loop tasks to autonomous systems running over hours or days. Effective management of this chaos requires moving context from the local IDE environment into an 'outer loop' that manages state, intent, and cross-project decisions.

### 2. Intelligent triage for incoming task intake `[09:00]`

Triage agents can automate the ingestion of disparate signals (Slack, Zendesk, DataDog alerts) by labeling, grouping, and deduplicating work. This process enriches the raw request with customer value, logs, and linked historical decisions before a developer or coding agent ever sees the issue.

### 3. Context-aware code review beyond logical correctness `[13:40]`

Standard review agents focus on logical correctness, but a comprehensive review agent must incorporate product history, previous reverts, and cross-feature dependencies. This prevents common failure modes, such as re-implementing rejected UI patterns or breaking existing product hierarchies.

### 4. Automated knowledge distillation loops `[18:20]`

To prevent repeating mistakes, implement a daily automated sweep of merged PRs that extracts actionable lessons from review comments and reverts. These insights are injected back into the project's documentation or agent context files (e.g., agents.mmd), creating a self-improving development loop.

### 5. Surface decision logic via human-agent collaboration `[16:40]`

Code cannot store the 'why' behind product trade-offs, such as why a UI element was dropped to reduce clutter. Surfacing these non-code decisions during the PR process allows agents to respect organizational design constraints and maintain product consistency over time.

## Technical Concepts & Tools Mentioned

- Linear
- GitHub Copilot
- MCP (Model Context Protocol)
- DataDog
- CodeRabbit
- Grappile
- XAI

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:20` | **The rise of coding agents** | Discussion on how coding agents evolved from non-existent to primary dev tools in just two years. |
| `06:10` | **The new engineering bottleneck** | Argues that implementation is no longer the constraint; maintaining product coherence is. |
| `08:50` | **Automated triage systems** | Demonstrates using an agent to aggregate disparate feedback sources into a structured context. |
| `13:50` | **Next-gen review agents** | Explains why checking for code correctness is insufficient without checking product history. |
| `18:50` | **Daily distillation loop** | Automated process for extracting lessons from daily commits to feed into future agent cycles. |

## Actionable Takeaways for AI Engineers

- Integrate non-code signals (customer priority, previous reverts, product strategy) into your agent's initial prompt context.
- Implement a post-merge analysis script to extract 'lessons learned' from PR discussions and inject them into project context files.
- Standardize how you document design decisions and trade-offs so they are machine-readable for your review agents.
- Build a dedicated review UI that surfaces previous similar incidents rather than relying solely on automated code-only feedback.

## Transcript Review Notes

A strategic talk by Linear's co-founder on the architectural requirements for scaling AI-driven development. It focuses on organizational workflow, context management, and systemic improvement rather than pure model performance.
