---
title: Our Smaller Model Beat Opus on Finance Tasks - Alexander Shevchenko, Ramp
video_id: T-42NrYjwxM
url: https://www.youtube.com/watch?v=T-42NrYjwxM
published_at: '2026-11-04T22:00:34+00:00'
published_date: '2026-11-04'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Alexander Shevchenko (Ramp)
tags:
- agentic-workflows
- applied-ai
- kv-cache
- llm-ops
- model-optimization
tldr: Ramp Labs demonstrates that even as frontier models improve, applying targeted research—such as
  post-training specialized models, KV cache compression, and massive agent swarms—provides a competitive
  advantage in latency and cost. By treating AI infrastructure as an internal R&D effort, companies can
  build highly resilient, domain-specific financial agents that outperform general-purpose models.
learning_points_preview:
- Post-Training Specialist Models for Financial Tasks
- Optimizing Context with KV Cache Cartridges
- Scaling Parallel Agents for Security and Testing
- Economics of Agentic Swarms
concepts_and_tools:
- Qwen 3.5
- Claude 3 Opus
- Prime Intellect
- KV Cache Cartridges
- MapReduce Agentic Pattern
- LoRA
- DataDog
- Ramp Tower
- Ramp Sheets
thumbnail: https://i.ytimg.com/vi/T-42NrYjwxM/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:12:13.526932+00:00'
---

# Our Smaller Model Beat Opus on Finance Tasks - Alexander Shevchenko, Ramp

> **Watch on YouTube:** [https://www.youtube.com/watch?v=T-42NrYjwxM](https://www.youtube.com/watch?v=T-42NrYjwxM)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-04
> **Speakers:** Alexander Shevchenko (Ramp)

## TL;DR

Ramp Labs demonstrates that even as frontier models improve, applying targeted research—such as post-training specialized models, KV cache compression, and massive agent swarms—provides a competitive advantage in latency and cost. By treating AI infrastructure as an internal R&D effort, companies can build highly resilient, domain-specific financial agents that outperform general-purpose models.

## Key Learning Points

### 1. Post-Training Specialist Models for Financial Tasks `[06:15]`

To solve high-friction tasks like financial modeling, Ramp fine-tuned a 35B parameter model (Qwen 3.5) for financial QA. This specialized model, paired with a frontier 'architect' model, achieved higher task accuracy and lower latency than then-state-of-the-art models like Claude 3 Opus, proving that vertical-specific models outperform general ones.

### 2. Optimizing Context with KV Cache Cartridges `[08:10]`

Cartridges allow for the offline compression of long-context data (20-30x) into the KV cache. By pre-computing the context for periodic tasks like month-end closing, the system avoids redundant processing, allowing agents to operate with full domain context immediately upon user interaction.

### 3. Scaling Parallel Agents for Security and Testing `[10:00]`

Ramp utilized a 'swarm' of 10,000 parallel agents to perform automated penetration testing. By using an agentic MapReduce pattern, they could simulate complex, multi-component attack vectors—like multi-stage script injections—that require end-to-end understanding, ultimately finding seven high-severity vulnerabilities.

### 4. Economics of Agentic Swarms `[12:15]`

The speaker notes that when utilizing large swarms, detection/task accuracy scales differently than with a single agent. Using models 5x cheaper than frontier leaders resulted in only a negligible decrease in detection rate, demonstrating that increased volume in an agentic workflow offsets lower per-token model intelligence.

### 5. Cross-Model Weight Transfer (Portal) `[16:45]`

Ramp Labs developed a method called 'Portal' that allows weights (e.g., LoRA adapters) trained on one base model to be transferred to newer generations or different model families. This decouples the research investment from specific model versions, significantly accelerating future post-training cycles.

## Technical Concepts & Tools Mentioned

- Qwen 3.5
- Claude 3 Opus
- Prime Intellect
- KV Cache Cartridges
- MapReduce Agentic Pattern
- LoRA
- DataDog
- Ramp Tower
- Ramp Sheets

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:15` | **The Bitter Lesson of AI Application** | Discussion on why internal R&D remains critical despite rapid advances in general frontier models. |
| `05:00` | **Ramp Sheets and Specialist Models** | How specialized post-training improved financial spreadsheet handling performance. |
| `08:00` | **KV Cache Cartridges** | Techniques for compressing domain-specific context for recurring enterprise workflows. |
| `10:00` | **Security Swarms** | Using 10,000 agents to perform automated penetration testing and vulnerability patching. |
| `16:30` | **Portal Weight Transfer** | Architectural approach to projecting fine-tuned weights across disparate model families. |

## Actionable Takeaways for AI Engineers

- Focus on post-training specialized small models for your core domain tasks rather than relying purely on prompt engineering for general-purpose frontier models.
- Implement offline KV cache pre-computation for predictable enterprise workflows to drastically reduce time-to-first-token.
- Utilize agent swarms for non-real-time tasks like pen-testing or log analysis, and optimize for cost by using open-weight models where high volume compensates for lower individual intelligence.
- Build modular weight-transfer pipelines (like Portal) to ensure fine-tuned research investments remain valid across model upgrades.

## Transcript Review Notes

A tactical technical talk from a lead engineer at Ramp detailing how they maintain an edge through internal applied research and bespoke infrastructure.
