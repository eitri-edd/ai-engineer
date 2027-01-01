---
title: An Agent That Fixes Its Own Mistakes - Saloni Gandhi & Ziwei Guo, LinkedIn
video_id: yH7_SIIgI-Y
url: https://www.youtube.com/watch?v=yH7_SIIgI-Y
published_at: '2026-11-10T00:00:13+00:00'
published_date: '2026-11-10'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Ziwei Guo (LinkedIn)
- Saloni Gandhi (LinkedIn)
tags:
- agentic-workflows
- evals
- llm-ops
- prompt-engineering
- self-improvement
tldr: LinkedIn engineers present a Recurrent Self-Improvement (RSI) framework that optimizes AI agent
  performance through an automated loop of production trace logging, evaluation-based diagnosis, and iterative
  prompt refinement. This approach emphasizes that the reliability of the evaluation and reflection layers
  is the primary bottleneck for scaling autonomous system optimization.
learning_points_preview:
- The Hierarchy of AI System Optimization Layers
- Evaluation Quality is the Bottleneck for Auto-Optimization
- Reflection Requires Rigorous Root Cause Diagnosis
- Mitigating LLM Judge Variance via Human-in-the-loop
concepts_and_tools:
- Recurrent Self-Improvement (RSI)
- LLM-as-a-judge
- Agent Trajectories/Traces
- Prompt Optimization
- Human-in-the-loop (HITL)
thumbnail: https://i.ytimg.com/vi/yH7_SIIgI-Y/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:08:12.876602+00:00'
---

# An Agent That Fixes Its Own Mistakes - Saloni Gandhi & Ziwei Guo, LinkedIn

> **Watch on YouTube:** [https://www.youtube.com/watch?v=yH7_SIIgI-Y](https://www.youtube.com/watch?v=yH7_SIIgI-Y)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-10
> **Speakers:** Ziwei Guo (LinkedIn), Saloni Gandhi (LinkedIn)

## TL;DR

LinkedIn engineers present a Recurrent Self-Improvement (RSI) framework that optimizes AI agent performance through an automated loop of production trace logging, evaluation-based diagnosis, and iterative prompt refinement. This approach emphasizes that the reliability of the evaluation and reflection layers is the primary bottleneck for scaling autonomous system optimization.

## Key Learning Points

### 1. The Hierarchy of AI System Optimization Layers `[04:55]`

Optimization follows a complexity ladder: L1 (prompt optimization), L2 (structured context), L3 (workflow design), L4 (harness code), and L5 (optimizer code). Focusing on the simplest layer (prompts) first provides immediate ROI while establishing the necessary evaluation foundations before tackling structural changes.

### 2. Evaluation Quality is the Bottleneck for Auto-Optimization `[17:50]`

Automated systems are only as effective as their judges. Analysis of 180-200 human reviews revealed that judges perform significantly better at identifying strong outputs than distinguishing between nuanced failures, often showing 'over-harshness' or bias toward plausibility over factuality.

### 3. Reflection Requires Rigorous Root Cause Diagnosis `[22:15]`

The 'reflection' or 'casting' phase must be distinct from basic evaluation. The team discovered that reflection agents often hallucinated root causes (e.g., blaming the prompt when the evaluation rubric was actually flawed). They addressed this by introducing a standardized taxonomy and explicit rubric-check steps.

### 4. Mitigating LLM Judge Variance via Human-in-the-loop `[23:45]`

To combat non-deterministic judge behavior, the team uses majority voting on hold-out sets and frequent human-in-the-loop audits. This is crucial for verifying that automated 'improvements' are not just stylistic changes but reflect genuine gains in output quality.

### 5. Taxonomy of Failure for Systematic Improvement `[12:10]`

Effectively debugging agents requires grouping failures by cause—prompt, model, tool-use, or rubric—rather than just symptom. Merging near-duplicate issues into canonical root causes prevents the optimization engine from chasing noise and ensures focus on high-frequency, high-impact issues.

## Technical Concepts & Tools Mentioned

- Recurrent Self-Improvement (RSI)
- LLM-as-a-judge
- Agent Trajectories/Traces
- Prompt Optimization
- Human-in-the-loop (HITL)

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:20` | **The RSI Loop** | Introduction to the seven-step recursive loop involving generation, evaluation, reflection, and validation. |
| `05:40` | **User Understanding Agent** | A breakdown of the specific LinkedIn agent being optimized, focusing on member profile synthesis. |
| `10:30` | **Agent Reflection Phase** | Detailed explanation of clustering production failures and running root cause diagnosis. |
| `16:45` | **Evaluation Calibration Results** | Quantitative analysis showing how rubric updates improved human-judge alignment from 57% to 64%. |

## Actionable Takeaways for AI Engineers

- Audit judge alignment against human labels before trusting automated evaluation scores.
- Prioritize rubric clarity over complex logic; often, failures are due to ambiguous definitions (e.g., skill vs. domain) rather than model capability.
- Treat reflection agents as separate, high-stakes components; they need their own validation to prevent them from misdiagnosing root causes.
- Implement an automated 'cleanup' step to deduplicate failure reports, ensuring you optimize for recurring system patterns rather than isolated outliers.

## Transcript Review Notes

This is a detailed technical talk delivered by two LinkedIn engineers, focusing on the infrastructure and engineering rigor required to build self-optimizing AI systems at scale.
