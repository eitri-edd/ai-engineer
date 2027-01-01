---
title: Your Agent Doesn't Need an LLM for Every Decision - Raymond Weitekamp, OpenProse
video_id: hFNbPmzzcEs
url: https://www.youtube.com/watch?v=hFNbPmzzcEs
published_at: '2026-11-10T23:00:07+00:00'
published_date: '2026-11-10'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Raymond Wacamp (OpenProse)
tags:
- agentic-architecture
- decision-models
- latency-optimization
- reasoning-systems
- system-design
tldr: The talk argues for 'Recurrent Decision Models' (RDMs), an architectural pattern where complex tasks
  are decomposed into hierarchies of small, fast, non-generative decisions. By replacing LLM-heavy reasoning
  with composition of small decision-making models, engineers can achieve lower latency, higher convergence,
  and more efficient state-driven agents.
learning_points_preview:
- Decoupling Generation from Decision Making
- Recursive Decision Model Architecture
- Context Management via External Slicing
- Implementation of the Arbiter Pattern
concepts_and_tools:
- TypeSafe Jeff
- Recurrent Language Models (RLM)
- DSPy
- Wekinator
- Chuck (Chi AI)
- WebGPU
- Gemma 2
thumbnail: https://i.ytimg.com/vi/hFNbPmzzcEs/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:06:52.260236+00:00'
---

# Your Agent Doesn't Need an LLM for Every Decision - Raymond Weitekamp, OpenProse

> **Watch on YouTube:** [https://www.youtube.com/watch?v=hFNbPmzzcEs](https://www.youtube.com/watch?v=hFNbPmzzcEs)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-10
> **Speakers:** Raymond Wacamp (OpenProse)

## TL;DR

The talk argues for 'Recurrent Decision Models' (RDMs), an architectural pattern where complex tasks are decomposed into hierarchies of small, fast, non-generative decisions. By replacing LLM-heavy reasoning with composition of small decision-making models, engineers can achieve lower latency, higher convergence, and more efficient state-driven agents.

## Key Learning Points

### 1. Decoupling Generation from Decision Making `[02:15]`

Generative models (LLMs) excel at open-ended text but are prone to divergence and slop, making them hard to use for reliable control. Decision models (like those from TypeSafe/Jeff) enforce convergence by choosing between pre-defined, constrained options rather than generating free-form tokens.

### 2. Recursive Decision Model Architecture `[04:30]`

RDMs function as a tree of decisions where root agents can recursively call sub-agents up to a maximum depth. The leaf nodes ultimately execute a single system-one decision call, allowing for programmatic decomposition of tasks that naively seem to require 'reasoning'.

### 3. Context Management via External Slicing `[08:15]`

To maintain efficiency, the full application state is kept outside the model. The controlling code slices this context, passing only the relevant, minimal state to each sub-decision model (e.g., separating bird's-eye map navigation from first-person combat in gaming).

### 4. Implementation of the Arbiter Pattern `[18:40]`

Because decision models are fast and inexpensive, multiple can run in parallel. An 'arbiter' is required to handle potential state collisions by gatekeeping which concurrent decision is allowed to modify the system, similar to a mutex in concurrent programming.

### 5. The Map as a Shared Interface `[16:20]`

A structured interface called a 'map' enables communication between generative models (which can update/edit the map) and decision models (which can query it). This decouples the agent's internal logic from the specific function implementation.

### 6. Real-time Trust-based Learning `[23:15]`

Systems can use teacher-student setups where a smaller, real-time model (like a 40ms-100ms inference model) is trained on-the-fly. A second, higher-level layer monitors performance and dynamically decides when to trust the smaller model vs. falling back to heavier inference.

## Technical Concepts & Tools Mentioned

- TypeSafe Jeff
- Recurrent Language Models (RLM)
- DSPy
- Wekinator
- Chuck (Chi AI)
- WebGPU
- Gemma 2

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:20` | **System 1 vs System 2 Reasoning** | Discussion of Daniel Kahneman's framework applied to AI model architecture. |
| `06:10` | **Composition of AI** | Using the Doom-playing agent example to show how distinct decision agents compose complex behaviors. |
| `13:00` | **Decisions All The Way Down** | Demonstrating how a hierarchical search can be implemented without generative tokens. |
| `21:30` | **Earshot Demo** | Real-time audio classification using recursive decision models and trust-based feedback loops. |

## Actionable Takeaways for AI Engineers

- Stop using generative LLMs for tasks that can be framed as classification or selection; use decision-specific APIs instead.
- Adopt the 'Arbiter' pattern if running multiple speculative agent loops in parallel to avoid state collisions.
- Externally slice your state context; don't rely on the model to parse large, monolithic context windows.
- Implement trust-based gating to migrate tasks from heavy models to small, fast models as they achieve confidence.

## Transcript Review Notes

The talk is a deep-dive engineering presentation that contrasts the emerging 'decision model' paradigm with standard generative AI, proposing a recursive architectural pattern for more reliable agents.
