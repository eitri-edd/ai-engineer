---
title: Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean
video_id: K5_ST-kMrvY
url: https://www.youtube.com/watch?v=K5_ST-kMrvY
published_at: '2026-11-27T20:00:36+00:00'
published_date: '2026-11-27'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Chinmay Goyal, Software Engineer at Glean
tags:
- architecture-patterns
- classification
- evaluation
- latency-optimization
- llm-ops
tldr: Glean argues that most AI product steps are bounded decision-making tasks rather than open-ended
  generation problems. By replacing general-purpose LLMs with lightweight, task-specific decision models
  (like Jev), engineers can achieve significant latency reductions, cost savings, and higher consistency
  without the overhead of maintaining fine-tuned models.
learning_points_preview:
- Shift from generative text to bounded decision models
- Overcoming taxonomy shifts without re-training
- Engineering for snappy UX in ranking systems
- Deterministic evaluation with LLM-as-a-judge
concepts_and_tools:
- Jev
- LLM-as-a-Judge
- Liar model
- T4 GPUs
thumbnail: https://i.ytimg.com/vi/K5_ST-kMrvY/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:04:28.802399+00:00'
---

# Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean

> **Watch on YouTube:** [https://www.youtube.com/watch?v=K5_ST-kMrvY](https://www.youtube.com/watch?v=K5_ST-kMrvY)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-27
> **Speakers:** Chinmay Goyal, Software Engineer at Glean

## TL;DR

Glean argues that most AI product steps are bounded decision-making tasks rather than open-ended generation problems. By replacing general-purpose LLMs with lightweight, task-specific decision models (like Jev), engineers can achieve significant latency reductions, cost savings, and higher consistency without the overhead of maintaining fine-tuned models.

## Key Learning Points

### 1. Shift from generative text to bounded decision models `[00:31]`

Many AI product tasks like intent classification, expert routing, and citation validation are essentially bounded classification problems. Using full-scale LLMs for these incurs unnecessary latency and cost; switching to specialized decision models (Jev) provides structured outputs without generation overhead.

### 2. Overcoming taxonomy shifts without re-training `[01:50]`

A major disadvantage of fine-tuned models is the need for expensive re-training when the classification taxonomy changes. Decision models allow teams to update prompts to handle new categories, offering a flexible 'no-training' approach that adapts at production speed.

### 3. Engineering for snappy UX in ranking systems `[07:20]`

For ranking tasks, Glean requires sub-2-second latency to maintain user engagement. Transitioning from general-purpose LLMs to decision models improved successful generation rates from 90% to 99.2% within strict time bounds.

### 4. Deterministic evaluation with LLM-as-a-judge `[11:10]`

Using decision models for validation (e.g., checking if a citation supports a claim) results in significantly higher consistency and reproducibility compared to generative models, which often suffer from non-deterministic variance that requires multiple repeated runs.

### 5. Simplifying infrastructure for multi-tenant deployments `[13:20]`

Managing individual GPU-backed virtual classifiers per customer is operationally prohibitive. Replacing these with efficient, lightweight decision models drastically simplifies the deployment pipeline and reduces both cloud infrastructure costs and maintenance engineering effort.

### 6. Dynamic thresholding for customized user experiences `[09:00]`

Decision models return probability distributions rather than binary outputs. This enables the implementation of self-learning systems that dynamically adjust classification thresholds based on individual customer usage patterns and requirements.

## Technical Concepts & Tools Mentioned

- Jev
- LLM-as-a-Judge
- Liar model
- T4 GPUs

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `00:31` | **Decision vs Generation** | Defining why bounded decision problems should not be handled by general generative LLMs. |
| `02:22` | **Evaluation Methodology** | Overview of Glean's multi-phase rollout: golden eval sets, internal dogfooding, and A/B testing. |
| `04:40` | **Expert Routing** | Case study on using decision models for routing queries, resulting in 8x latency reduction. |
| `06:40` | **Ranking Suggestions** | Using decision models to rank follow-up suggestions within tight latency bounds. |
| `10:00` | **LLM-as-a-Judge** | Leveraging Jev for reproducible citation validation in evaluation pipelines. |
| `12:40` | **Security and Infrastructure** | Replacing costly custom classifiers with efficient decision models across single-tenant instances. |

## Actionable Takeaways for AI Engineers

- Audit your current LLM pipeline to identify 'bounded' tasks (yes/no, classification, routing) where free-form generation is not required.
- Adopt a 'decision-first' architecture for validation tasks to increase speed and reproducibility.
- Utilize probabilistic outputs from decision models to implement customer-specific threshold tuning instead of global hard-coded logic.
- Prioritize simplicity: if your classification schema is volatile, choose prompt-based decision models over fine-tuned alternatives.

## Transcript Review Notes

A technical talk describing the architectural strategy of using lightweight decision models over LLMs for internal product engineering at Glean. Focuses on productionizing performance gains and operational simplicity.
