---
title: Inference Engineering for Coding Agents — Philip Kiely, Baseten
video_id: u-Gy1PQ4dYw
url: https://www.youtube.com/watch?v=u-Gy1PQ4dYw
published_at: '2026-12-06T14:00:00+00:00'
published_date: '2026-12-06'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Philip Kiely (Baseten, Inference/Agents Engineer)
tags:
- agentic-workflows
- gpu-optimization
- inference-engineering
- kv-caching
- llm-routing
tldr: Inference optimization for coding agents requires moving beyond micro-optimizing individual kernels
  to a systems-level view that includes intelligent model routing and end-to-end workload profiling. Philip
  demonstrates that real-world performance gains come from holistic orchestration—balancing model cost
  vs. efficacy and using agentic frameworks to automate kernel-level performance improvements.
learning_points_preview:
- Routing via Cost-Adjusted Success Prediction
- Improving Signal-to-Noise in Router Benchmarking
- Using Internal Activations for Task Difficulty Estimation
- Session Affinity and KV Cache Management
concepts_and_tools:
- Baseten
- DSpark
- Sweetbench
- vLLM
- SGLang
- TensorRT-LLM
- Claude 3.5 Opus
- Qwen 2.5/3
- KV Cache Compaction
thumbnail: https://i.ytimg.com/vi/u-Gy1PQ4dYw/hqdefault.jpg
reading_time_minutes: 4
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2026-12-29T08:25:03.002071+00:00'
---

# Inference Engineering for Coding Agents — Philip Kiely, Baseten

> **Watch on YouTube:** [https://www.youtube.com/watch?v=u-Gy1PQ4dYw](https://www.youtube.com/watch?v=u-Gy1PQ4dYw)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-12-06
> **Speakers:** Philip Kiely (Baseten, Inference/Agents Engineer)

## TL;DR

Inference optimization for coding agents requires moving beyond micro-optimizing individual kernels to a systems-level view that includes intelligent model routing and end-to-end workload profiling. Philip demonstrates that real-world performance gains come from holistic orchestration—balancing model cost vs. efficacy and using agentic frameworks to automate kernel-level performance improvements.

## Key Learning Points

### 1. Routing via Cost-Adjusted Success Prediction `[05:10]`

Effective routing for coding agents isn't just model selection; it's a mathematical optimization problem. The router should predict the probability of success for a task and subtract a penalty proportional to the task-based cost, rather than just simple token cost, to determine which model maximizes value per unit of work.

### 2. Improving Signal-to-Noise in Router Benchmarking `[08:10]`

Router benchmarks are inherently noisy due to pass@k variance and selection bias. To accurately measure performance, run tasks multiple times through each candidate model (e.g., 4x for Opus, 8x for GLM Flash) to establish a stable ground truth for training the routing head.

### 3. Using Internal Activations for Task Difficulty Estimation `[11:00]`

Beyond semantic embeddings, you can extract internal model activations (without generating output) to estimate task complexity. If a model 'works harder' internally, this signal can serve as a powerful feature for the router to decide if a heavier, more capable model is required for the task.

### 4. Session Affinity and KV Cache Management `[14:20]`

Maintaining session affinity headers is critical for coding agents to leverage prefix caching effectively. For sub-agents, determine whether to reset the session based on the cost of context compaction: if the sub-task is short-lived, it is often more efficient to reuse the existing cache rather than triggering a new compaction pass.

### 5. Limitations of Isolated Kernel Optimization `[18:10]`

Micro-benchmarking individual GPU kernels is misleading because performance is highly dependent on batch size and engine overhead. Simply replacing a kernel with a faster one does not guarantee end-to-end speedups; optimization must occur within the context of the entire serving engine's execution graph.

### 6. System-Level Overlap via Programmatic Dependent Launch `[21:20]`

To reduce GPU latency, use programmatic dependent launches (PDL) to enable grid-granular overlap. By allowing a consumer kernel block to start work as soon as its specific input dependencies are met—rather than waiting for the entire producer grid to flush to global memory—you eliminate idle scheduling gaps.

## Technical Concepts & Tools Mentioned

- Baseten
- DSpark
- Sweetbench
- vLLM
- SGLang
- TensorRT-LLM
- Claude 3.5 Opus
- Qwen 2.5/3
- KV Cache Compaction

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `00:50` | **The Evolution of Inference Infrastructure** | Discussion on how rapidly inference tech stacks shift, noting the replacement of older techniques by more performant options like DSpark. |
| `02:30` | **The Logic of Model Routing** | Why coding agents need to route between multiple models and how to approach building a router that balances intelligence and cost. |
| `14:30` | **KV Cache and Session Management** | Best practices for using session affinity headers to maximize cache hits in iterative coding sessions. |
| `20:50` | **Techniques for Kernel-Level Acceleration** | Overview of kernel fusion, PDL, and host-loop minimization to drive actual end-to-end latency gains. |

## Actionable Takeaways for AI Engineers

- Stop using deterministic, hard-coded compaction logic; let the agent models handle summarization as part of their native training environment.
- Implement a routing layer that accounts for both task-specific success probabilities and context-awareness (avoid routing to a cheaper model if the prompt would incur massive cold-start cache costs).
- When optimizing kernels, profile the entire engine pipeline rather than isolated functions; focus on fusion and reducing host-side loop overhead to see real-world P95 gains.
- Always run high-repetition benchmark passes (e.g., 4-8 trials) when training routers to ensure the signals captured are statistically significant.

## Transcript Review Notes

Technical talk delivered at an industry conference; provides high-level architectural guidance for engineers building agentic systems on top of large-scale inference stacks.
