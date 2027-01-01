---
title: '"Where is all the automation?" — Diogo Almeida, TypeSafe AI'
video_id: Cyt3LU8TyNc
url: https://www.youtube.com/watch?v=Cyt3LU8TyNc
published_at: '2026-11-15T21:00:07+00:00'
published_date: '2026-11-15'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Diego Almada (TypeSafe AI)
tags:
- ai-agents
- reliability
- rlhf
- software-engineering
- system-architecture
tldr: Current LLMs are optimized for assistance rather than reliable automation, creating a 'jagged' capability
  gap where models excel at research but fail at basic deterministic tasks. The path forward requires
  shifting from vibe-based coding to rigorous software engineering, focusing on reliability, state management,
  and treating AI intelligence as a fundamental logic gate.
learning_points_preview:
- The Assistance vs. Automation Capability Gap
- The Failure Mode of RLHF for Automation
- Scaling Data over Compute and Algorithms
- The Tyranny of the KV Cache in Agents
concepts_and_tools:
- RLHF
- InstructGPT
- ChatGPT
- KV Cache
- TypeSafe AI
thumbnail: https://i.ytimg.com/vi/Cyt3LU8TyNc/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:06:07.491328+00:00'
---

# "Where is all the automation?" — Diogo Almeida, TypeSafe AI

> **Watch on YouTube:** [https://www.youtube.com/watch?v=Cyt3LU8TyNc](https://www.youtube.com/watch?v=Cyt3LU8TyNc)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-15
> **Speakers:** Diego Almada (TypeSafe AI)

## TL;DR

Current LLMs are optimized for assistance rather than reliable automation, creating a 'jagged' capability gap where models excel at research but fail at basic deterministic tasks. The path forward requires shifting from vibe-based coding to rigorous software engineering, focusing on reliability, state management, and treating AI intelligence as a fundamental logic gate.

## Key Learning Points

### 1. The Assistance vs. Automation Capability Gap `[04:30]`

LLMs currently prioritize human-pleasing interactions due to RLHF, which makes them excellent assistants but poor at background cognitive work. True automation requires a model that can perform tasks correctly and reliably, not just expressively.

### 2. The Failure Mode of RLHF for Automation `[05:15]`

RLHF inherently forces a human-in-the-loop requirement, which contradicts the goal of autonomous systems. By optimizing for user preference, models often sacrifice the rigorous, deterministic reliability needed for complex, multi-stage software workflows.

### 3. Scaling Data over Compute and Algorithms `[08:10]`

The speaker argues that 'doing the right task'—defining the correct objective—far outweighs raw compute or algorithmic complexity. Next-token prediction was transformative not because of the math, but because it created a highly useful generative primitive.

### 4. The Tyranny of the KV Cache in Agents `[15:45]`

Current agent designs are constrained by KV cache limitations, preventing long-term state persistence and efficient multi-agent collaboration. Architectural improvements must move beyond global state reliance to enable continuous learning.

### 5. Software Research as a New Paradigm `[14:20]`

Engineering with AI should transition from 'vibe-based' interaction to disciplined software engineering, incorporating techniques like decompilation, state management, and formal verification to handle edge cases reliably.

### 6. Intelligence as a Fourth Logic Gate `[13:00]`

Treating AI as a primitive, analogous to hardware logic gates, allows developers to encode intent and common sense into software logic. This shift enables new patterns like sporadic dependent typing or real-time intelligent security.

## Technical Concepts & Tools Mentioned

- RLHF
- InstructGPT
- ChatGPT
- KV Cache
- TypeSafe AI

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:30` | **The Two Cults of AI** | Discussion on the dissonance between optimistic AI benchmarks and the lack of real-world productivity improvements. |
| `04:30` | **Automation vs. Assistance** | Explanation of why models fail at accounting or drive-throughs despite mastering complex mathematical problems. |
| `07:15` | **The Bitter Lesson Refined** | An argument that defining the correct task objective is more impactful than scaling compute or model size. |
| `12:15` | **Adding a Fourth Logic Gate** | The conceptual framework of using AI as a programmable logic gate to enable human-like reasoning in software. |
| `16:30` | **Reliability and Slop** | Addressing how unreliable intelligence leads to 'slop' and the need for rigorous, verifiable output. |

## Actionable Takeaways for AI Engineers

- Design agentic workflows that avoid global state reliance to mitigate KV cache bottlenecks.
- Prioritize reliability metrics over general benchmarks when evaluating models for autonomous tasks.
- Shift from 'vibe-based' prompting to structured engineering patterns, including task decomposition and verifiable state transition.
- Investigate persistent memory mechanisms that allow agents to carry context across sessions rather than discarding it.

## Transcript Review Notes

A high-energy, contrarian talk challenging current LLM deployment patterns, specifically focusing on the transition from chatbot interfaces to robust, reliable software automation.
