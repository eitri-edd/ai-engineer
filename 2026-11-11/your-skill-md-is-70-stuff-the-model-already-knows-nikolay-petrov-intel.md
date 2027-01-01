---
title: Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel
video_id: yzx4IuEh_tU
url: https://www.youtube.com/watch?v=yzx4IuEh_tU
published_at: '2026-11-11T23:00:23+00:00'
published_date: '2026-11-11'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Nikolay Petrov (Intel)
tags:
- context-optimization
- evals
- llm-agents
- mcp
- prompt-engineering
tldr: This talk presents a deterministic framework for optimizing agent skills by measuring the 'novelty'
  of instructions versus what the model already knows. By decomposing skills into atomic items and using
  judge models to validate impact, engineers can prune redundant context to save tokens and improve performance.
learning_points_preview:
- Decomposing Skills into Atomic Items
- Comparative Evaluation Using Two-Arm Testing
- Identifying Performance Degradation
- General Knowledge vs. Specific Detail Gap
concepts_and_tools:
- Docum
- Anthropic Claude 3.5 Sonnet
- Anthropic Claude 3 Haiku
- MCP (Model Context Protocol)
- Skill.md
thumbnail: https://i.ytimg.com/vi/yzx4IuEh_tU/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:06:25.083827+00:00'
---

# Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel

> **Watch on YouTube:** [https://www.youtube.com/watch?v=yzx4IuEh_tU](https://www.youtube.com/watch?v=yzx4IuEh_tU)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-11
> **Speakers:** Nikolay Petrov (Intel)

## TL;DR

This talk presents a deterministic framework for optimizing agent skills by measuring the 'novelty' of instructions versus what the model already knows. By decomposing skills into atomic items and using judge models to validate impact, engineers can prune redundant context to save tokens and improve performance.

## Key Learning Points

### 1. Decomposing Skills into Atomic Items `[04:00]`

Instead of treating a skill as a monolithic prompt, break instructions into atomic units (items). Pair each item with a Q&A pair representing the expected output or behavior to allow for granular evaluation of whether a specific line adds new value or is redundant.

### 2. Comparative Evaluation Using Two-Arm Testing `[02:30]`

Validate skills by running two parallel evaluation arms: one without the skill loaded and one with the skill in context. Compare success rates, token usage, and latency to quantify the skill's actual performance contribution beyond the model's base capabilities.

### 3. Identifying Performance Degradation `[05:15]`

Skills can inadvertently harm model performance. By testing items against a judge model, identify 'negative items'—instructions that cause the model to perform worse than the baseline—and remove them to maintain or improve model reliability.

### 4. General Knowledge vs. Specific Detail Gap `[07:30]`

Models often possess high 'general' understanding of a concept but struggle with 'specific' parameters or steps. Experiments show models might score 70% on general conceptual understanding but drop to 22% when asked for precise data, indicating a need for targeted, data-rich skill prompting.

### 5. Optimizing Context via Pruning `[08:45]`

After mapping the novelty of each line, remove redundant information that the model already knows. This optimization vector allows for reducing context window consumption without sacrificing task performance.

## Technical Concepts & Tools Mentioned

- Docum
- Anthropic Claude 3.5 Sonnet
- Anthropic Claude 3 Haiku
- MCP (Model Context Protocol)
- Skill.md

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:30` | **Skill definitions and types** | Distinction between knowledge-based skills (adding information) and steering skills (managing flow). |
| `02:45` | **Validation methodology** | Using two-arm testing to compare baseline performance against skill-injected performance. |
| `05:30` | **Evaluation matrix** | Defining the four states of model capability: irrelevant, degraded, improved, or missed. |
| `07:15` | **General vs. Specific understanding** | Analysis of the performance drop-off when moving from conceptual questions to specific parameter extraction. |

## Actionable Takeaways for AI Engineers

- Implement an atomic evaluation pipeline that tests individual lines of your prompt against a judge model to identify redundancies.
- Run two-arm A/B tests (Baseline vs. Skill-Enabled) for every major update to ensure your skills are not causing silent performance regressions.
- Prioritize providing hard data and specific operational details in skills rather than general instructions, as models are better at generalizing concepts than recalling obscure specifics.
- Use a judge model like Claude 3.5 Sonnet to categorize each part of your system prompt into 'Value Add' vs 'Already Known' to aggressively prune context usage.

## Transcript Review Notes

A technical deep-dive presentation focusing on the engineering methodology for optimizing agentic skill files through deterministic evaluation.
