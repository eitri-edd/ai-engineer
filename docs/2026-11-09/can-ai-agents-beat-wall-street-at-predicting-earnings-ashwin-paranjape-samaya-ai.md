---
title: Can AI Agents Beat Wall Street at Predicting Earnings? - Ashwin Paranjape, Samaya AI
video_id: SE6POOEjh4I
url: https://www.youtube.com/watch?v=SE6POOEjh4I
published_at: '2026-11-09T08:00:11+00:00'
published_date: '2026-11-09'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Ashwin Paranjape (AI Lead at Samaya AI)
- Arash (Collaborator at Samaya AI, formerly Bridgewater and Värde)
tags:
- agent-harness
- evals
- financial-ai
- reasoning
- retrieval-augmented-generation
tldr: This talk explores the capability of AI agents to outperform human analysts in financial earnings
  prediction by leveraging time-gated, context-efficient research harnesses. It demonstrates that frontier
  models can now process complex, unstructured financial data to generate forecasts that exceed the accuracy
  of sell-side consensus estimates.
learning_points_preview:
- Designing Point-in-Time Data Harnsesses
- Quantifying Agent Reasoning Against Qualitative Ground Truth
- The Criticality of Live Data over Parametric Knowledge
- Emergence of Consensus Reconstruction
concepts_and_tools:
- GPT-2
- Claude 3
- Claude 3.5 Opus
- Fable 5.1
- GPT-6
- Astra
- Somaya AI Financial Agent Harness
- Frontier Finance Benchmark
thumbnail: https://i.ytimg.com/vi/SE6POOEjh4I/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:09:10.378060+00:00'
---

# Can AI Agents Beat Wall Street at Predicting Earnings? - Ashwin Paranjape, Samaya AI

> **Watch on YouTube:** [https://www.youtube.com/watch?v=SE6POOEjh4I](https://www.youtube.com/watch?v=SE6POOEjh4I)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-09
> **Speakers:** Ashwin Paranjape (AI Lead at Samaya AI), Arash (Collaborator at Samaya AI, formerly Bridgewater and Värde)

## TL;DR

This talk explores the capability of AI agents to outperform human analysts in financial earnings prediction by leveraging time-gated, context-efficient research harnesses. It demonstrates that frontier models can now process complex, unstructured financial data to generate forecasts that exceed the accuracy of sell-side consensus estimates.

## Key Learning Points

### 1. Designing Point-in-Time Data Harnsesses `[05:10]`

To prevent data leakage, agents must operate within a rigid, authenticated, point-in-time gate. By programmatically restricting data access to timestamps prior to the prediction window, developers can ensure evaluable, honest performance metrics that mirror real-world forecasting conditions.

### 2. Quantifying Agent Reasoning Against Qualitative Ground Truth `[04:00]`

Earnings prediction is an ideal benchmark for AI because it provides both quantitative ground truth (the final EPS/revenue report) and qualitative justification (commentary on why the forecast succeeded or failed). This duality allows engineers to audit the chain-of-thought against actual company performance.

### 3. The Criticality of Live Data over Parametric Knowledge `[12:00]`

The speaker demonstrated that relying on an LLM's static weights (pre-training knowledge) is insufficient for financial forecasting. Even with advanced models, access to live, real-time data is the primary driver of accuracy, with stale data (even by 11 weeks) significantly degrading performance.

### 4. Emergence of Consensus Reconstruction `[13:40]`

While older models rely heavily on provided consensus data to make predictions, frontier models like Astra are increasingly capable of reconstructing the consensus view from raw news and document data, showing less reliance on external analyst aggregates.

### 5. Bridging Evidence to Conviction `[10:40]`

A major failure mode in financial agents is identifying relevant, high-signal information (like a peer's tariff refund) but failing to incorporate it into the final output due to insufficient conviction. Agents often need expert guidance frameworks to weight findings correctly during the synthesis phase.

## Technical Concepts & Tools Mentioned

- GPT-2
- Claude 3
- Claude 3.5 Opus
- Fable 5.1
- GPT-6
- Astra
- Somaya AI Financial Agent Harness
- Frontier Finance Benchmark

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:00` | **The Financial Prediction Challenge** | Defining earnings prediction as a high-value task with clear quantitative and qualitative ground truth. |
| `04:30` | **Building the Evaluation Environment** | Discussing the construction of a production-grade harness that enforces point-in-time constraints. |
| `06:30` | **Performance Benchmarks** | Presenting comparative results showing frontier models outperforming bias-corrected consensus. |
| `09:40` | **Agent Reasoning Failures** | Analyzing why agents succeed (evidence synthesis) versus why they fail (lack of conviction). |
| `11:50` | **Ablation Studies** | Comparing performance based on data recency and the impact of expert guidance. |

## Actionable Takeaways for AI Engineers

- Implement strict 'point-in-time' data gates for any agent dealing with time-sensitive domains to avoid information leakage.
- Use bias-corrected baselines when evaluating agent performance against human experts to account for systematic tendencies like under-reporting.
- Incorporate qualitative ground truth analysis to debug model failures rather than relying solely on scalar metrics.
- Develop or utilize expert guidance modules to help agents move from data collection to high-conviction decision making.

## Transcript Review Notes

This is a technical presentation by an AI lead at a financial-AI firm, focusing on agent evaluation, system design, and the practical challenges of deploying agents for real-world predictive tasks.
