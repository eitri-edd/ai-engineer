---
title: Building the AI Agent Is Easy. Proving It's Safe Isn't - Jonathan Osborne, NatWest
video_id: 5UgnatzpZ9E
url: https://www.youtube.com/watch?v=5UgnatzpZ9E
published_at: '2026-11-04T08:00:39+00:00'
published_date: '2026-11-04'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Jonathan Osborne (Lead AI Engineer, NatWest Group)
tags:
- banking-ai
- evals
- llm-ops
- observability
- rag
tldr: In a highly regulated banking environment, the engineering challenge shifts from building the LLM-based
  agent to establishing a robust, reproducible evaluation framework. Success requires a multi-layered
  routing architecture, a clear separation between traditional ML and generative components, and continuous,
  automated evaluation pipelines that include human-in-the-loop validation.
learning_points_preview:
- Architecting a multi-stage routing funnel for safety
- The danger of LLM-as-a-judge calibration drift
- Differentiating failure modes with multi-dimensional scoring
- Shadow deployment as a risk mitigation strategy
concepts_and_tools:
- RAG
- OpenTelemetry
- LLM-as-a-judge
- Feature Flags
- Neural Networks
- Embeddings
- Comet
thumbnail: https://i.ytimg.com/vi/5UgnatzpZ9E/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:12:36.922763+00:00'
---

# Building the AI Agent Is Easy. Proving It's Safe Isn't - Jonathan Osborne, NatWest

> **Watch on YouTube:** [https://www.youtube.com/watch?v=5UgnatzpZ9E](https://www.youtube.com/watch?v=5UgnatzpZ9E)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-04
> **Speakers:** Jonathan Osborne (Lead AI Engineer, NatWest Group)

## TL;DR

In a highly regulated banking environment, the engineering challenge shifts from building the LLM-based agent to establishing a robust, reproducible evaluation framework. Success requires a multi-layered routing architecture, a clear separation between traditional ML and generative components, and continuous, automated evaluation pipelines that include human-in-the-loop validation.

## Key Learning Points

### 1. Architecting a multi-stage routing funnel for safety `[06:15]`

To shrink the blast radius, implement a deterministic routing funnel before invoking LLMs. Start with metadata-based filtering and traditional intent classification, ensuring only relevant, high-confidence queries hit the generative model to maintain strict access control and governance.

### 2. The danger of LLM-as-a-judge calibration drift `[12:45]`

LLMs used as judges tend to be overly generous and optimistic. Relying on average scores can mask poor performance; engineers must analyze distribution spreads and correlation with human labels. Changing the judge model can introduce breaking changes, effectively making the judge part of the configuration.

### 3. Differentiating failure modes with multi-dimensional scoring `[08:30]`

Avoid using a single 'accuracy' score. Score agent responses across three distinct categories: safety (potential harm), task execution (did it perform the action), and experience (customer sentiment). This granularity allows engineers to distinguish between hallucinations, policy errors, and helpfulness issues.

### 4. Shadow deployment as a risk mitigation strategy `[17:15]`

Run agents in shadow mode where the AI processes queries but the legacy system provides the response. This enables the collection of real production input distributions and validates model behavior against actual user data without exposing customers to unproven generative responses.

### 5. Treating evaluation as production infrastructure `[14:20]`

Continuous evaluation cannot be a one-off notebook task. Integrate observability using open standards like OpenTelemetry to trace every node in the agent loop. Use this for CI/CD regression testing to ensure prompt or context changes do not cause unexpected degradation before they reach production.

### 6. Handling non-determinism in regulated environments `[05:10]`

Standard software assertions fail with non-deterministic LLMs. Replace traditional unit tests with statistically-backed evaluation sets and human-validated benchmarks to ensure that the agent remains within policy boundaries regardless of output variance.

## Technical Concepts & Tools Mentioned

- RAG
- OpenTelemetry
- LLM-as-a-judge
- Feature Flags
- Neural Networks
- Embeddings
- Comet

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `03:45` | **The Failure Surface** | Discussion on how generative agents introduce failure modes like prompt injection, hallucination, and non-determinism that traditional scripts do not. |
| `06:15` | **The Routing Funnel** | Detailed breakdown of a multi-gate architecture designed to isolate LLM invocations and ensure security. |
| `12:45` | **Judge Model Calibration** | Analyzing why judge models often fail to correlate with human evaluation and the risks of judge model versioning. |
| `17:15` | **Shadow Deployments** | Strategy for deploying agents in a regulated environment to test on live traffic without impacting the user experience. |

## Actionable Takeaways for AI Engineers

- Use distinct model families for the main agent and the judge model to avoid correlated blind spots.
- Implement an automated shadow mode to capture production data distributions before enabling LLM-driven responses.
- Treat the 'LLM-as-a-judge' model as a configurable component in your pipeline with its own versioning and regression testing.
- Monitor input feature drift as a leading indicator of performance decline in intent classifiers before waiting for F1 score drops.

## Transcript Review Notes

This is a high-signal technical talk/presentation from a lead AI engineer working in a highly regulated enterprise environment. It focuses heavily on the shift from model experimentation to robust production governance and observability.
