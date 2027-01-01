---
title: Your Old Prompts Are Making Claude Worse - Lance Martin, Anthropic
video_id: ys6YQ2yfBpM
url: https://www.youtube.com/watch?v=ys6YQ2yfBpM
published_at: '2026-11-06T21:00:18+00:00'
published_date: '2026-11-06'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Lance Martin (Member of Technical Staff, Anthropic)
tags:
- agentic-workflows
- cost-optimization
- evals
- llm-ops
- prompt-engineering
tldr: Modern frontier models are significantly more capable than older versions, rendering many legacy
  'prompt engineering' techniques obsolete. By auditing prompts, utilizing prompt caching, and employing
  autonomous hill-climbing for evaluation design, engineers can achieve both significant cost reductions
  and performance gains without sacrificing reliability.
learning_points_preview:
- Audit and remove legacy prompt anti-patterns
- Maximize prompt caching for multi-turn economics
- Build climbable evaluations to avoid saturation
- Use automated hill climbing with test/train splits
concepts_and_tools:
- Claude 3.5 Sonnet
- Prompt Caching
- Anthropic Prompt Audit
- Hill Climbing
- Managed Agents API
- Test-Train Split
- Sandboxing
thumbnail: https://i.ytimg.com/vi/ys6YQ2yfBpM/hqdefault.jpg
reading_time_minutes: 4
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:10:59.763403+00:00'
---

# Your Old Prompts Are Making Claude Worse - Lance Martin, Anthropic

> **Watch on YouTube:** [https://www.youtube.com/watch?v=ys6YQ2yfBpM](https://www.youtube.com/watch?v=ys6YQ2yfBpM)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-06
> **Speakers:** Lance Martin (Member of Technical Staff, Anthropic)

## TL;DR

Modern frontier models are significantly more capable than older versions, rendering many legacy 'prompt engineering' techniques obsolete. By auditing prompts, utilizing prompt caching, and employing autonomous hill-climbing for evaluation design, engineers can achieve both significant cost reductions and performance gains without sacrificing reliability.

## Key Learning Points

### 1. Audit and remove legacy prompt anti-patterns `[02:15]`

Frontier models like Claude 3.5 Sonnet do not require traditional rituals such as 'think step-by-step', 'verify your work', or kindness boosters. These tokens add unnecessary latency and cost, and can sometimes confuse models by introducing contradictory instructions; automated auditing tools can identify and prune these from your codebase.

### 2. Maximize prompt caching for multi-turn economics `[05:10]`

Prompt caching, which costs roughly 1/10th of base tokens, is critical for long-running agent applications. It functions as a strict prefix match; architectural decisions that cause minor byte changes to prefixes invalidate the cache, destroying efficiency. Engineers should architect systems to separate static system instructions from dynamic turn-based state.

### 3. Build climbable evaluations to avoid saturation `[07:30]`

A high-quality evaluation must show improved scores as model intelligence or thinking time increases, and must possess 'headroom' (not be saturated). Many common evaluations fail because they contain ambiguous tasks that no model can solve, leading to wasted compute as agents attempt to improve on fundamentally flawed rubrics.

### 4. Use automated hill climbing with test/train splits `[09:45]`

Frontier models can autonomously optimize prompts or system instructions by 'hill climbing' on an evaluation surface. To prevent overfitting to the benchmark, the system should split evaluations into test and train sets, only allowing the model to reflect on failures in the train set while validating progress against the test set.

### 5. Decouple brain from hands for agent reliability `[14:15]`

Long-duration agents require a separation between the 'brain' (harness/orchestrator) and the 'hands' (sandbox/environment). By maintaining a separate, append-only session log as an independent object, systems can recover from sandbox or orchestrator crashes without losing state, which is vital for agents running for hours or days.

### 6. Choose smarter models at lower effort `[12:10]`

A common intuition is that moving to higher-capability models at lower effort settings is often more token-efficient and performant than using smaller models at maximum effort. The intelligence of the larger model allows it to solve tasks with less internal 'thinking' overhead, yielding better results at a lower cost.

## Technical Concepts & Tools Mentioned

- Claude 3.5 Sonnet
- Prompt Caching
- Anthropic Prompt Audit
- Hill Climbing
- Managed Agents API
- Test-Train Split
- Sandboxing

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:30` | **The Frontier Model Fallacy** | Discusses how engineers often sit inside the performance-cost frontier due to configuration debt. |
| `05:10` | **Prompt Caching Essentials** | Explains the strict prefix match requirement for cache hits and how to organize prompts for cost optimization. |
| `07:30` | **Evaluation Design Fundamentals** | Covers what makes a 'climbable' eval including headroom, low variance, and scalability with model intelligence. |
| `09:45` | **Autonomous Hill Climbing** | Demonstrates using an agent to iteratively improve prompts/skills while avoiding overfitting. |
| `14:15` | **Managed Agents Architecture** | Introduces the pattern of decoupling agent brains from execution environments for recovery and security. |

## Actionable Takeaways for AI Engineers

- Run `cloud code prompt audit` on existing projects to remove legacy instructional noise that inflates costs.
- Track your prompt cache hit rate religiously; if your hit rate is low, re-order your system prompts and global tools.
- When designing evals, prefer binary 'good/bad' rubrics over arbitrary 1-10 scales to reduce noise and ambiguity.
- Implement an append-only session log to ensure your long-running agents can recover state after a crash.

## Transcript Review Notes

This is a technical, demo-heavy talk by an Anthropic engineer focused on practical, actionable strategies for optimizing LLM agent performance and economics. It assumes familiarity with modern LLM workflows.
