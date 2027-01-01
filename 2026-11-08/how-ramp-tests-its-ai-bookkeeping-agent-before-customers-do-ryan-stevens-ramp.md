---
title: How Ramp Tests Its AI Bookkeeping Agent Before Customers Do - Ryan Stevens, Ramp
video_id: WJTQBENv0KI
url: https://www.youtube.com/watch?v=WJTQBENv0KI
published_at: '2026-11-08T19:00:27+00:00'
published_date: '2026-11-08'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Ryan Stevens (Applied Science Lead, Ramp)
tags:
- agents
- benchmarking
- evals
- ml-engineering
- synthetic-data
tldr: Building robust AI agents requires treating evaluation as a rigorous software engineering process,
  moving beyond simple prompt engineering to building synthetic 'worlds' and datasets. Ramp uses these
  stable environments to run backtests, perform skill ablation, and test memory systems, ensuring agent
  reliability in complex domains like accounting.
learning_points_preview:
- Define Task Success Through Granular Benchmarking
- Simulate Worlds with Synthetic Data
- Adopt Pass-at-K for Critical Workflows
- Conduct Skill Ablation to Optimize Context
concepts_and_tools:
- Ramp
- Mcor
- Pass-at-K
- Skill Ablation
- Role-Forward Worlds
- Synthetic Data Generation
thumbnail: https://i.ytimg.com/vi/WJTQBENv0KI/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:09:38.467705+00:00'
---

# How Ramp Tests Its AI Bookkeeping Agent Before Customers Do - Ryan Stevens, Ramp

> **Watch on YouTube:** [https://www.youtube.com/watch?v=WJTQBENv0KI](https://www.youtube.com/watch?v=WJTQBENv0KI)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-08
> **Speakers:** Ryan Stevens (Applied Science Lead, Ramp)

## TL;DR

Building robust AI agents requires treating evaluation as a rigorous software engineering process, moving beyond simple prompt engineering to building synthetic 'worlds' and datasets. Ramp uses these stable environments to run backtests, perform skill ablation, and test memory systems, ensuring agent reliability in complex domains like accounting.

## Key Learning Points

### 1. Define Task Success Through Granular Benchmarking `[02:15]`

Before coding an agent, break down a professional process (like bookkeeping) into specific, discrete tasks. Define success criteria (10-20 per task) rather than just evaluating the end result, as this allows for partial credit metrics and clearer diagnostic feedback.

### 2. Simulate Worlds with Synthetic Data `[06:15]`

In the absence of production data, use synthetic businesses with full ERP, vendor, and customer datasets. This allows you to create controlled 'worlds' where the agent's performance can be backtested consistently over time without user-driven noise.

### 3. Adopt Pass-at-K for Critical Workflows `[10:30]`

While accuracy tracks partial success, use Pass-at-K for high-stakes domains like financial reconciliation where partial correctness is functionally equivalent to failure. Pass-at-K provides an all-or-nothing metric essential for building trust in automated systems.

### 4. Conduct Skill Ablation to Optimize Context `[13:20]`

Similar to feature selection in traditional machine learning, prune the agent's available skills and tools to identify which contribute to performance versus those that just waste context window space. This systematic removal helps refine agent efficiency and reduce latency.

### 5. Role-Forward Testing for Memory Systems `[14:15]`

Evaluate memory systems by running consecutive tasks where the agent must read from and write to a persistent store. 'Role-forward' testing verifies if the agent effectively persists learned rules and behaviors from a previous period into the next, which is crucial for long-term agent utility.

## Technical Concepts & Tools Mentioned

- Ramp
- Mcor
- Pass-at-K
- Skill Ablation
- Role-Forward Worlds
- Synthetic Data Generation

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:15` | **Process Decomposition** | Breaking down the bookkeeping job into discrete, measurable tasks like reconciliation and variance analysis. |
| `06:40` | **Synthetic Environments** | Creating 'worlds' with complete synthetic data to facilitate rigorous, repeatable offline evaluation. |
| `11:45` | **Error Analysis** | Categorizing model failures into reasoning, data gathering, or instruction following to target optimizations. |
| `13:20` | **Skill Ablation** | Using ablation to determine the incremental value of specific skills in the agent’s repertoire. |
| `14:15` | **Memory Evaluation** | Measuring the effectiveness of persistent memory by testing the agent across multiple time-bound tasks. |
| `15:45` | **Regression Testing** | Implementing automated background evaluation pipelines to detect performance regressions in CI/CD. |

## Actionable Takeaways for AI Engineers

- Do not trust raw model performance; build synthetic datasets that mirror your production data to establish a stable ground truth.
- Prioritize building an evaluation platform that runs recurring regression tests rather than relying solely on gated CI/CD checks.
- Avoid the trap of 'auto-researching' agents; focus on manual, principled optimization based on concrete evaluation data.
- Test your agent's memory systems by simulating multi-session state changes to ensure persistence logic actually works.

## Transcript Review Notes

This is a tactical, engineering-focused talk by the Applied Science lead at Ramp. It emphasizes the maturity required for production-grade AI agents, focusing on rigorous testing, synthetic data, and performance monitoring.
