---
title: Your KV Cache Can Spot Attacks on Your AI Agents - Ari Azarafrooz, Intrinsec AI
video_id: 1NWnSwCB4NM
url: https://www.youtube.com/watch?v=1NWnSwCB4NM
published_at: '2026-11-09T08:00:38+00:00'
published_date: '2026-11-09'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Ari Azarafrooz (Founder, Intrinsec AI)
tags:
- agent-safety
- inference-optimization
- kv-cache
- llm-security
- observability
tldr: The KV cache—typically treated only as a throughput optimization—serves as a rich, stateful source
  of truth for detecting agent anomalies and security threats. By treating inference as a series of computational
  states rather than just text, engineers can identify adversarial patterns or data exfiltration attempts
  even after standard prompt-level guardrails have failed.
learning_points_preview:
- KV cache as a stateful security telemetry source
- Establishing baselines for anomaly detection
- KV-first security for multi-modal agents
- Integration points in the inference stack
concepts_and_tools:
- KV Cache
- vLLM
- LLM-Cache
- Nvidia Dynamo
- Qwen-3-14B
- Gemini Flash
- AIGC-Bench
- HashGen
thumbnail: https://i.ytimg.com/vi/1NWnSwCB4NM/hqdefault.jpg
reading_time_minutes: 4
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:08:28.942934+00:00'
---

# Your KV Cache Can Spot Attacks on Your AI Agents - Ari Azarafrooz, Intrinsec AI

> **Watch on YouTube:** [https://www.youtube.com/watch?v=1NWnSwCB4NM](https://www.youtube.com/watch?v=1NWnSwCB4NM)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-09
> **Speakers:** Ari Azarafrooz (Founder, Intrinsec AI)

## TL;DR

The KV cache—typically treated only as a throughput optimization—serves as a rich, stateful source of truth for detecting agent anomalies and security threats. By treating inference as a series of computational states rather than just text, engineers can identify adversarial patterns or data exfiltration attempts even after standard prompt-level guardrails have failed.

## Key Learning Points

### 1. KV cache as a stateful security telemetry source `[01:10]`

Modern inference engines generate KV caches for every input before the model acts or decodes. This cache acts as a record of computation that persists even if prompt-level guardrails or input filters are bypassed, providing a 'last-line-of-defense' audit trail for agent behavior.

### 2. Establishing baselines for anomaly detection `[02:10]`

Anomaly detection in the KV cache involves building a baseline of 'normal' computational footprints for specific agent workloads. By identifying KV cache pages that deviate statistically from these baselines, one can surface anomalous events, such as unauthorized tool usage or hidden prompt injections.

### 3. KV-first security for multi-modal agents `[04:30]`

Even for non-text agents like voice models (e.g., Gemini Flash), the KV cache provides a domain-agnostic feature set. Experiments showed that using KV pages as features allowed for the classification of sensitive data exposure (PII, location) despite the model not being specifically trained on those audio inputs.

### 4. Integration points in the inference stack `[02:40]`

Security analysis can be integrated directly into inference engines (like vLLM) or cache management layers (like LLM-Cache or Nvidia Dynamo). Integrating at this level allows alerts to ride along with future tool calls or stateful agent transitions, hardening the agent in real time.

### 5. Overcoming the shared representation challenge `[06:10]`

Because different model versions and fine-tunes write KV pages to different coordinate spaces, you cannot simply use a single static classifier. Engineers must map these heterogeneous outputs into a shared representation space to maintain a unified security posture across evolving model stacks.

### 6. Performance trade-offs of real-time cache analysis `[06:40]`

Analyzing KV caches introduces significant data movement overhead (e.g., a 1256-token chunk for Qwen-3-14B is ~40MB). Implementing this requires high-performance streaming techniques or compression methods like HashGen to ensure security analysis does not bottleneck the inference latency.

## Technical Concepts & Tools Mentioned

- KV Cache
- vLLM
- LLM-Cache
- Nvidia Dynamo
- Qwen-3-14B
- Gemini Flash
- AIGC-Bench
- HashGen

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `00:10` | **KV Cache as an untapped security asset** | Introduction to the concept of viewing the KV cache beyond its standard role as a throughput optimization. |
| `02:00` | **The Three-Step Security Recipe** | A framework for establishing baselines, identifying rare KV pages, and classifying potential security threats. |
| `03:50` | **Voice Agent Case Study** | Demonstration of detecting anomalies in a voice-based agent using KV cache data even without textual analysis. |
| `05:10` | **Text Agent Benchmarking** | Evaluating the approach against the AIGC-Bench dataset using Qwen-3-14B, achieving high efficacy in detecting agent failures. |
| `06:00` | **Challenges in Production Scaling** | Discussion on the difficulties of dealing with model drift, finetunes, and the computational costs of analyzing large cache objects. |

## Actionable Takeaways for AI Engineers

- Monitor KV cache volatility as a proxy for anomalous agent behavior, especially when prompt-based filtering is insufficient.
- Implement security classification as a sidecar process within your inference stack (e.g., via vLLM middleware) to enable real-time intervention.
- Map heterogeneous model cache footprints to a unified embedding or feature space to allow one security policy to cover multiple model variants.
- Prioritize KV cache inspection for high-risk applications where you cannot inspect raw inputs or outputs due to privacy requirements.

## Transcript Review Notes

Technical talk describing an architectural pattern for using KV cache as a telemetry source for security monitoring and anomaly detection.
