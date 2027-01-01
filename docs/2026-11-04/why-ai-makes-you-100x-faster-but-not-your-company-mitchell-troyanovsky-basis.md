---
title: Why AI Makes You 100x Faster but Not Your Company - Mitchell Troyanovsky, Basis
video_id: JGtkTjn4120
url: https://www.youtube.com/watch?v=JGtkTjn4120
published_at: '2026-11-04T00:00:29+00:00'
published_date: '2026-11-04'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Mitchell Troyanovsky (Co-founder, Basis)
tags:
- agents
- evals
- process-automation
- production-engineering
- system-design
tldr: The disparity between individual AI productivity and enterprise-level stagnation stems from a lack
  of process standardization. Organizations must move beyond ad-hoc prompting to building opinionated
  agents that adhere to documented behavioral specs and reliability standards.
learning_points_preview:
- Competency and Process Gaps in Agent Adoption
- Treating Context as Runtime Training Data
- Behavior Specs for Non-Deterministic Reliability
- Scaling Evals via Process Supervision
concepts_and_tools:
- Behavior Specs
- Outcome-based Evals
- Process Supervision
- Trajectory Forking
- System Prompting
- VLM (Vision Language Model)
thumbnail: https://i.ytimg.com/vi/JGtkTjn4120/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:12:42.668016+00:00'
---

# Why AI Makes You 100x Faster but Not Your Company - Mitchell Troyanovsky, Basis

> **Watch on YouTube:** [https://www.youtube.com/watch?v=JGtkTjn4120](https://www.youtube.com/watch?v=JGtkTjn4120)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-04
> **Speakers:** Mitchell Troyanovsky (Co-founder, Basis)

## TL;DR

The disparity between individual AI productivity and enterprise-level stagnation stems from a lack of process standardization. Organizations must move beyond ad-hoc prompting to building opinionated agents that adhere to documented behavioral specs and reliability standards.

## Key Learning Points

### 1. Competency and Process Gaps in Agent Adoption `[02:30]`

Agent adoption fails in enterprises because current products offload complexity to the user (competency gap) and lack standardized workflows (process gap). Enterprises scale by institutionalizing processes, whereas current coding-style agents allow users to customize behavior ad-hoc, breaking consistency.

### 2. Treating Context as Runtime Training Data `[08:15]`

System prompts and context windows should be viewed as 'runtime training data' for the model. Every token in the prompt dictates behavioral latent space, meaning precision in context construction is as critical as fine-tuning for ensuring consistent agent outputs.

### 3. Behavior Specs for Non-Deterministic Reliability `[09:45]`

Instead of relying solely on outcome-based evals, teams should define 'behavior specs'—product-like specs that describe desired agent actions. These allow you to verify not just if the end goal was met, but whether the agent followed the mandated process throughout its trajectory.

### 4. Scaling Evals via Process Supervision `[07:20]`

Outcome-based evals (ground truth) cannot scale to long-horizon trajectories. By supervising the *behavioral process* via behavior specs, you can derive signal from every intermediate step of a trajectory, creating a much higher volume of feedback than just checking if the final output was correct.

### 5. The Forking Pattern for Debugging Trajectories `[11:20]`

When an agent fails a behavioral eval, the 'forking' pattern involves taking the state immediately prior to the failure and creating an isolated environment to re-run, inspect, and prompt-tweak that specific moment without needing to restart the full multi-hour workflow.

### 6. Agent-in-the-Loop Simulation for Rapid Iteration `[12:35]`

Engineers can use an agent to simulate a 'production agent' by providing it with the system prompt and skill set. This allows for fast, low-cost iterations of potential behavioral changes before applying them to the real, expensive production environment.

## Technical Concepts & Tools Mentioned

- Behavior Specs
- Outcome-based Evals
- Process Supervision
- Trajectory Forking
- System Prompting
- VLM (Vision Language Model)

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:10` | **The Enterprise Productivity Paradox** | Explains why personal AI productivity gains haven't translated to enterprise-scale results. |
| `04:50` | **Developing Opinions** | Discusses why being 'opinionated' about how an agent executes tasks is essential for reliability. |
| `08:50` | **Behavior Specs Implementation** | Introduces the behavior spec as a rubric for aligning agent behavior across long trajectories. |
| `11:10` | **Forking and Simulations** | Covers practical tooling patterns for debugging agent failures in production. |

## Actionable Takeaways for AI Engineers

- Define explicit 'behavioral specs' alongside functional requirements to enable process-level oversight.
- Stop viewing prompts as static text; treat every instruction as a weight-influencing signal for the model's behavior.
- Implement 'forking' mechanisms in your internal agent platform to debug specific failure points in long-running traces.
- Use agent-based simulations to rapidly test how system-prompt tweaks impact decision-making before deploying to production.

## Transcript Review Notes

This is a high-level conceptual talk from a technical founder focusing on the architectural challenges of deploying autonomous agents in regulated, enterprise accounting environments.
