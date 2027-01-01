---
title: Your Self-Hosted LLM Needs to Say No - Harshul Jain & Parv Khatri, Audible & SAP
video_id: ntVpbyDTYaQ
url: https://www.youtube.com/watch?v=ntVpbyDTYaQ
published_at: '2026-11-09T23:00:23+00:00'
published_date: '2026-11-09'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Hershel Jain (Audible)
- Parv Khatri (SAP)
tags:
- inference-optimization
- latency-management
- llm-ops
- load-shedding
- observability
tldr: Self-hosted LLM inference engines often fail under heavy load because they accept requests without
  pre-admission checks, leading to memory saturation and SLO violations. Implementing an ingress-level
  admission control layer that distinguishes between request admission, deferral, and rejection is critical
  for maintaining stable cluster throughput and latency.
learning_points_preview:
- Admission control must happen at the ingress layer
- Distinguishing between admit, defer, and reject
- Moving beyond request counting for admission
- The trap of silent failure with signal monitoring
concepts_and_tools:
- vLLM
- SGLang
- TensorRT-LLM
- KV Cache
- AdmitPerf
- Qwen 2.5
- A10 GPU
thumbnail: https://i.ytimg.com/vi/ntVpbyDTYaQ/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:08:20.760827+00:00'
---

# Your Self-Hosted LLM Needs to Say No - Harshul Jain & Parv Khatri, Audible & SAP

> **Watch on YouTube:** [https://www.youtube.com/watch?v=ntVpbyDTYaQ](https://www.youtube.com/watch?v=ntVpbyDTYaQ)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-09
> **Speakers:** Hershel Jain (Audible), Parv Khatri (SAP)

## TL;DR

Self-hosted LLM inference engines often fail under heavy load because they accept requests without pre-admission checks, leading to memory saturation and SLO violations. Implementing an ingress-level admission control layer that distinguishes between request admission, deferral, and rejection is critical for maintaining stable cluster throughput and latency.

## Key Learning Points

### 1. Admission control must happen at the ingress layer `[18:30]`

Admission decisions should occur before a request enters the inference engine to prevent unfillable requests from consuming GPU VRAM and KV cache. Placing this logic at the ingress allows developers to leverage existing inference engines like vLLM or SGLang without modifying their internal schedulers.

### 2. Distinguishing between admit, defer, and reject `[19:00]`

A robust system returns specific HTTP codes: 200 for admission, 503 with a 'retry-after' header for deferral (when capacity is temporarily constrained), and 429/529 for rejection (when the client is overloading the system or the provider is saturated). Proper handling of these states prevents 'thundering herd' issues during retries.

### 3. Moving beyond request counting for admission `[29:00]`

Simply rate-limiting based on request counts ignores the variable compute cost of different prompts (e.g., short vs. long output). An effective policy must use system signals like KV cache usage, queue depth, or deadline slack to make admission decisions based on actual hardware pressure.

### 4. The trap of silent failure with signal monitoring `[46:40]`

When building an admission controller, if the system cannot access the required telemetry signal, it may return a zero value, causing the system to default to an 'admit everything' state. Policies must be designed to fail loudly if a required monitoring signal is unavailable.

### 5. Goodput as the primary benchmarking metric `[40:30]`

Standard throughput metrics are misleading because they ignore rejected requests. 'Goodput'—the ratio of successfully completed requests meeting latency SLOs to the total volume of incoming requests—is the only accurate way to evaluate admission policy effectiveness.

## Technical Concepts & Tools Mentioned

- vLLM
- SGLang
- TensorRT-LLM
- KV Cache
- AdmitPerf
- Qwen 2.5
- A10 GPU

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `04:30` | **The Inference Engine Pipeline** | Explains how batching and KV cache management are fundamental to GPU memory consumption during LLM inference. |
| `07:20` | **Real-world Postmortems** | Analysis of OpenAI and Anthropic incidents showing how lack of graceful load shedding leads to infrastructure collapse. |
| `17:30` | **Placement of Admission Control** | Evaluation of where to insert logic: directly at the engine, at the queue boundary, or as an ingress proxy. |
| `34:10` | **Policy Decision Strategies** | Comparing decision mechanisms from academic papers including thresholds, dual-gate logic, and formal bounds. |
| `47:50` | **Benchmarking Results** | Demonstration showing how a queue-depth policy improved P95 latency by 2.5x compared to no admission control. |

## Actionable Takeaways for AI Engineers

- Implement exponential backoff with jitter on the client side to handle 503 deferral signals effectively.
- Define a strict 'Goodput' metric for your inference stack that includes rejected requests in the denominator.
- Ensure your admission controller triggers on sub-second signals (e.g., current queue length) rather than 1-minute averages which are too slow for agentic traffic.
- Use a tool like AdmitPerf to simulate load on your policy before deploying to production.

## Transcript Review Notes

Technical talk describing an architectural pattern for LLM serving reliability. It emphasizes practical benchmarking methodologies and provides a tool-based approach for implementing admission control.
