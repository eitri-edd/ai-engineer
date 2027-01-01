---
title: How Financial Planners With Zero Coding Experience Built Their Own Agents - Matt Ragone, Range
video_id: EaOit1mmR9g
url: https://www.youtube.com/watch?v=EaOit1mmR9g
published_at: '2026-11-08T08:00:14+00:00'
published_date: '2026-11-08'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Matt Ragone (Financial Planner, Range)
- David Kusadus (Cofounder, Range)
tags:
- agent-workflows
- compliance
- human-in-the-loop
- no-code-ai
- operational-efficiency
tldr: A non-technical financial planning team at Range successfully deployed specialized AI agents by
  standardizing internal workflows and implementing a structured 'build-test-ship' lifecycle. By treating
  domain experts as agent managers rather than just users, the team scaled their throughput significantly
  while maintaining high regulatory compliance standards.
learning_points_preview:
- Standardize Processes Before Automating with Agents
- Effective Prompting via Context-Driven Narration
- Implement Guardrails Through Interactive Querying
- 'The Lifecycle: Pick, Teach, Pack, Test, and Ship'
concepts_and_tools:
- Claude Co-work
- Notion
- Google Docs
- Slack
- Ranger (Internal AI agent)
thumbnail: https://i.ytimg.com/vi/EaOit1mmR9g/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:09:48.346266+00:00'
---

# How Financial Planners With Zero Coding Experience Built Their Own Agents - Matt Ragone, Range

> **Watch on YouTube:** [https://www.youtube.com/watch?v=EaOit1mmR9g](https://www.youtube.com/watch?v=EaOit1mmR9g)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-08
> **Speakers:** Matt Ragone (Financial Planner, Range), David Kusadus (Cofounder, Range)

## TL;DR

A non-technical financial planning team at Range successfully deployed specialized AI agents by standardizing internal workflows and implementing a structured 'build-test-ship' lifecycle. By treating domain experts as agent managers rather than just users, the team scaled their throughput significantly while maintaining high regulatory compliance standards.

## Key Learning Points

### 1. Standardize Processes Before Automating with Agents `[05:40]`

Before using LLMs, the team documented every workflow (insurance, taxes, investment) into reference documents. By grounding agents in these standardized procedure documents, the team ensured the AI outputs reflected firm-specific conservative advice rather than generic recommendations.

### 2. Effective Prompting via Context-Driven Narration `[07:45]`

Building an agent requires 'narrating' the rationale to the model during the creation process. For instance, when uploading a pay stub, the user explains why specific deductions are being highlighted, which teaches the model how to reason about edge cases in future executions.

### 3. Implement Guardrails Through Interactive Querying `[09:15]`

Rather than trusting the model to guess parameters, the team forces agents to ask the user clarifying questions—such as tax year, state of residence, or primary client focus—before proceeding with analysis. This ensures precision in regulated financial contexts.

### 4. The Lifecycle: Pick, Teach, Pack, Test, and Ship `[06:30]`

The team utilizes a five-step framework: pick simple high-frequency tasks, teach via multiple real-world examples, pack into a skill with defined limits, test on edge cases, and ship with clear ownership. This iterative approach allows non-engineers to build robust systems without writing code.

### 5. Regulatory Compliance and Human-in-the-Loop `[10:15]`

Since the business is an RIA, no agent is permitted to send communications directly to clients. The system architecture enforces a mandatory review process by a Certified Financial Planner (CFP) to validate all outputs before delivery.

### 6. Agent Management as a Future Role `[13:30]`

As the volume of agents grows, individual team members transition into 'AI agent managers' responsible for testing, updating, and iterating on agents. This role requires subject matter experts to be the primary maintainers of the agents in their domain.

## Technical Concepts & Tools Mentioned

- Claude Co-work
- Notion
- Google Docs
- Slack
- Ranger (Internal AI agent)

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:15` | **The Bottleneck** | Discussion of how manual drafting and typing speed limited client capacity. |
| `03:45` | **Claude Co-work Integration** | How the team shifted from simple chat interfaces to agent-driven workflows. |
| `06:10` | **The Five-Step Build Guide** | Overview of the non-coding framework for building and deploying AI skills. |
| `09:50` | **Regulatory Limits** | Why and how the team enforces human review on all generated content. |
| `12:15` | **Cross-Functional Collaboration** | How different departments share and build upon each other's agent skills. |

## Actionable Takeaways for AI Engineers

- Start by automating mundane, high-frequency workflows rather than complex, one-off tasks.
- Require the agent to ask clarifying questions in the initial system prompt to reduce hallucinations.
- Maintain a clear separation between 'Owner' (who builds) and 'Reviewer' (who validates), especially in regulated industries.
- Use edge cases during the testing phase to train the model on how to handle non-standard inputs.

## Transcript Review Notes

Talk format: Practical case study presentation. Highly accessible for non-technical teams looking to implement AI, while offering useful 'agent manager' mental models for technical teams.
