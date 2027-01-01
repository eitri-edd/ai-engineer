---
title: Agents Made Code Free. Maintaining It Didn't Get Cheaper. - Dmitry Buykin, Maersk
video_id: oeknLUsN_GE
url: https://www.youtube.com/watch?v=oeknLUsN_GE
published_at: '2026-11-11T20:00:12+00:00'
published_date: '2026-11-11'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Dmitry Buykin (Maersk)
tags:
- architecture
- coding-agents
- evals
- observability
- system-design
tldr: 'The talk presents a strategy for managing large-scale AI-generated codebases by shifting from manual
  oversight to systematic, ledger-based feedback loops. It introduces a ''third option'' between manual
  maintenance and total rewrites: maintaining small, weekly sweeps grounded in evidence-based verification.'
learning_points_preview:
- 'The Three-Quarters Principle: Restricting Agent Context'
- Replacing Tests with Real-Task Ledgers
- Blast Radius and Derivative-Based Monitoring
- The Principle of Independent Verification
concepts_and_tools:
- mutation testing
- ledger-based auditing
- blast-radius analysis
- agentic feedback loops
- decision-table architectures
thumbnail: https://i.ytimg.com/vi/oeknLUsN_GE/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:06:38.331515+00:00'
---

# Agents Made Code Free. Maintaining It Didn't Get Cheaper. - Dmitry Buykin, Maersk

> **Watch on YouTube:** [https://www.youtube.com/watch?v=oeknLUsN_GE](https://www.youtube.com/watch?v=oeknLUsN_GE)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-11
> **Speakers:** Dmitry Buykin (Maersk)

## TL;DR

The talk presents a strategy for managing large-scale AI-generated codebases by shifting from manual oversight to systematic, ledger-based feedback loops. It introduces a 'third option' between manual maintenance and total rewrites: maintaining small, weekly sweeps grounded in evidence-based verification.

## Key Learning Points

### 1. The Three-Quarters Principle: Restricting Agent Context `[07:30]`

To prevent agents from hallucinating or 'inventing' logic, restrict the context they can see. In the speaker's system, the runtime provides only necessary handles rather than the full data payload. This keeps the model focused on the specific decision at hand, preventing it from inventing features based on peripheral data present in the context window.

### 2. Replacing Tests with Real-Task Ledgers `[08:15]`

Static tests often become 'zombie' code in agentic workflows. Instead, move to a system where agent outcomes—both accepted and rejected—are logged in a ledger. Use these real-world traces to validate new changes against historical performance, ensuring the agent is improving based on empirical evidence rather than potentially outdated test suites.

### 3. Blast Radius and Derivative-Based Monitoring `[11:45]`

When an agentic system grows beyond the ability of one human to monitor, build instruments that track the 'blast radius' of changes. By measuring the derivative of failure rates across different market segments, engineers can identify where a generic agent fix inadvertently breaks specialized logic required for specific geographic or legal contexts.

### 4. The Principle of Independent Verification `[14:20]`

Never trust an agent to evaluate its own output. Implement a 'checklist agent' that evaluates the primary agent's work without having access to the authoring agent's original reasoning. This forces a double-blind consistency check that catches logical drifts that a single model would otherwise ignore.

### 5. Managing Logic as Code vs. Prose `[06:10]`

Distinguish between code (execution) and prose (business rules). Business experts should own decision tables in plain language, while agents handle the implementation of those facts. When a 'walk' through the logic becomes repetitive and consistent across multiple contexts, it is then mature enough to be refactored into rigid code, reducing complexity.

## Technical Concepts & Tools Mentioned

- mutation testing
- ledger-based auditing
- blast-radius analysis
- agentic feedback loops
- decision-table architectures

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:15` | **The Scaling Dilemma** | The speaker explains the entropy trap: coding agents make changes cheap, which leads to unmanageable code growth. |
| `05:40` | **The Compiler for Prose** | Introducing a custom system to track and version 'prose' (natural language instructions) similar to how code is tracked. |
| `07:30` | **Context Minimization** | Strategies for limiting agent context to avoid hallucinatory logic and over-fitting. |
| `11:45` | **Automating Observability** | Using derivatives and blast radius metrics to identify when agent-driven changes require human intervention. |
| `14:20` | **Independent Evaluation** | Why a second, separate agent must perform checklist-based verification of the primary agent's outputs. |

## Actionable Takeaways for AI Engineers

- Build a ledger that records every agent decision rather than relying on standard unit tests.
- Implement an automated 'checklist agent' to cross-verify the work of your primary coding agents.
- Define a strict boundary between 'prose' business rules and 'code' implementation; move logic to code only when it shows consistent repetition.
- Stop reading every code diff; instead, build instrumentation to visualize the blast radius and derivative of failure rates.

## Transcript Review Notes

A dense, high-level engineering talk structured as a personal narrative of managing complex, high-scale agentic coding workflows at Maersk.
