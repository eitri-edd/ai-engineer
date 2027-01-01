---
title: Why Waiting for the Next AI Model Can Pay Off - John Stecher, Blackstone & Scott Worland, Norm
  AI
video_id: ra8X7_bnujw
url: https://www.youtube.com/watch?v=ra8X7_bnujw
published_at: '2026-11-05T10:00:37+00:00'
published_date: '2026-11-05'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Scott Worland, CTO of Norm AI
- John Stecher, CTO of Blackstone
tags:
- agentic-workflows
- enterprise-ai
- evals
- system-design
- technical-debt
tldr: This talk highlights a balanced engineering strategy for AI agent deployment in highly regulated
  industries, emphasizing the trade-off between immediate implementation and waiting for more capable
  foundation models. It advocates for prioritizing clean data infrastructure, robust evaluation frameworks,
  and a willingness to 'rip and replace' systems as the technology evolves.
learning_points_preview:
- Prioritizing Data Architecture over Model Complexity
- Treating Agent Scaffolding as Technical Debt
- The ROI of Waiting for Model Maturity
- Evaluation-Driven Development for Regulated AI
concepts_and_tools:
- Large Language Models (LLMs)
- Agentic Workflows
- MapReduce
- Straight-Through Processing (STP)
- Software Development Life Cycle (SDLC) automation
- Evaluation Harnesses
- The Bitter Lesson (Rich Sutton)
thumbnail: https://i.ytimg.com/vi/ra8X7_bnujw/hqdefault.jpg
reading_time_minutes: 4
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:11:58.086739+00:00'
---

# Why Waiting for the Next AI Model Can Pay Off - John Stecher, Blackstone & Scott Worland, Norm AI

> **Watch on YouTube:** [https://www.youtube.com/watch?v=ra8X7_bnujw](https://www.youtube.com/watch?v=ra8X7_bnujw)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-05
> **Speakers:** Scott Worland, CTO of Norm AI, John Stecher, CTO of Blackstone

## TL;DR

This talk highlights a balanced engineering strategy for AI agent deployment in highly regulated industries, emphasizing the trade-off between immediate implementation and waiting for more capable foundation models. It advocates for prioritizing clean data infrastructure, robust evaluation frameworks, and a willingness to 'rip and replace' systems as the technology evolves.

## Key Learning Points

### 1. Prioritizing Data Architecture over Model Complexity `[01:40]`

Successful agent deployment in enterprise environments is rarely limited by model intelligence but rather by the ability to access and manage proprietary data. Shifting from siloed transactional systems to unified, accessible data stores is the prerequisite for agent efficacy.

### 2. Treating Agent Scaffolding as Technical Debt `[04:30]`

Many early agentic workflows involve complex, hard-coded 'MapReduce-style' orchestration that quickly becomes obsolete as foundation models become more capable. Engineers should be prepared to discard rigid scaffolding and favor simpler, model-native approaches as frontier performance increases.

### 3. The ROI of Waiting for Model Maturity `[09:40]`

Engineering teams should perform a cost-benefit analysis before building complex agents. In some cases, waiting for the next generation of models to solve a problem natively is more cost-effective than over-engineering a complex system to work around current model limitations today.

### 4. Evaluation-Driven Development for Regulated AI `[05:20]`

In high-stakes industries like finance or law, building a comprehensive, expert-labeled benchmark dataset is non-negotiable. This enables developers to perform regression testing, ensuring that updates to models, harnesses, or data do not degrade system reliability or output consistency.

### 5. Building 'Conduits' Instead of 'Dams' `[16:50]`

Architect systems to be 'conduits' for future model capabilities rather than 'dams' that lock you into specific versioning or logic. This requires abstracting agent primitives (sandboxes, tools, and execution environments) so that the underlying model can be upgraded with minimal friction.

### 6. Distinguishing Core Primitives from Temporary Logic `[15:50]`

Maintain high-integrity 'core primitives' that require human oversight, while allowing the peripheral agent logic to remain flexible. This ensures safety and data integrity while allowing for rapid velocity in non-critical development tasks.

## Technical Concepts & Tools Mentioned

- Large Language Models (LLMs)
- Agentic Workflows
- MapReduce
- Straight-Through Processing (STP)
- Software Development Life Cycle (SDLC) automation
- Evaluation Harnesses
- The Bitter Lesson (Rich Sutton)

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:20` | **The Data Strategy Imperative** | John Stecher emphasizes that the primary blocker for enterprise AI adoption is the lack of cohesive, accessible data. |
| `04:20` | **From Hard-Coded Scaffolding to Agentic Systems** | Scott Worland discusses how early, complex system structures were necessary but ultimately made obsolete by better model capabilities. |
| `05:20` | **Building Expert-Labeled Evaluation Sets** | The importance of creating large-scale, human-verified benchmarks to maintain performance in production. |
| `09:00` | **Strategic Delay in Development** | The decision-making process for determining when to build now versus waiting for more capable future models. |
| `12:50` | **The Generalizability of Code Execution** | The shift in perspective that agents capable of writing and executing code unlock generalizable intelligence for enterprise work. |

## Actionable Takeaways for AI Engineers

- Focus on building robust evaluation harnesses early, using hand-labeled expert data to serve as a ground truth for your agent's performance.
- Perform a 'build-versus-wait' audit for every major project to determine if waiting 6 months for a more capable model will lower development costs.
- Design agent architectures with modular 'conduits' so that swapping out model providers or versions does not require a full rewrite of your infrastructure.
- Prioritize getting to a Proof of Value (POV) quickly, avoiding over-scaffolding until the problem space is sufficiently understood.

## Transcript Review Notes

This is a fireside chat format between two CTOs. The conversation is highly practical, focusing on the high-level trade-offs of building agentic systems in financial and legal enterprises.
