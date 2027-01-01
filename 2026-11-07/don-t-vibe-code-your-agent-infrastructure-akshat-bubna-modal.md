---
title: Don't Vibe Code Your Agent Infrastructure - Akshat Bubna, Modal
video_id: _0SQh8a1Osk
url: https://www.youtube.com/watch?v=_0SQh8a1Osk
published_at: '2026-11-07T20:00:13+00:00'
published_date: '2026-11-07'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Akshat Bubna (CTO of Modal)
tags:
- agent-architecture
- compute-optimization
- infrastructure
- sandboxing
- security
tldr: Building robust agent infrastructure requires shifting from static server management to dynamic,
  disposable, and isolated sandboxed environments. Akshat argues that agents should manage their own ephemeral
  compute and storage via fine-grained primitives rather than relying on monolithic, long-lived containers.
learning_points_preview:
- Decoupling Agent Harness from Execution Environment
- Elastic Resource Allocation Patterns
- Persistence via File System Snapshotting
- Sandboxes as Dynamic Tools for Self-Improvement
concepts_and_tools:
- Modal Sandboxes
- Sidecars
- Shared Volumes
- Recursive Self-Improvement (RSI)
- Hyperscaler Aggregation
- Ramp Inspect
thumbnail: https://i.ytimg.com/vi/_0SQh8a1Osk/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:10:01.919048+00:00'
---

# Don't Vibe Code Your Agent Infrastructure - Akshat Bubna, Modal

> **Watch on YouTube:** [https://www.youtube.com/watch?v=_0SQh8a1Osk](https://www.youtube.com/watch?v=_0SQh8a1Osk)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-07
> **Speakers:** Akshat Bubna (CTO of Modal)

## TL;DR

Building robust agent infrastructure requires shifting from static server management to dynamic, disposable, and isolated sandboxed environments. Akshat argues that agents should manage their own ephemeral compute and storage via fine-grained primitives rather than relying on monolithic, long-lived containers.

## Key Learning Points

### 1. Decoupling Agent Harness from Execution Environment `[02:10]`

To improve security and resource isolation, separate the agent 'harness' (the loop managing LLM calls and logic) from the execution sandbox where tool code runs. Running these as distinct processes or containers within a shared sandbox allows for restricted execution of untrusted tool code.

### 2. Elastic Resource Allocation Patterns `[06:30]`

Agent workloads are highly volatile, with CPU and memory usage fluctuating significantly within single sessions. Rather than provisioning for peak load (e.g., 15 cores/15GB RAM), infrastructure should support on-demand, burstable resources to avoid high idle costs.

### 3. Persistence via File System Snapshotting `[05:40]`

Effective agent workflows require pausing and resuming state (e.g., waiting for human input). Instead of keeping compute active, snapshotting specific root or directory-level states allows for efficient cost-management while maintaining full task continuity.

### 4. Sandboxes as Dynamic Tools for Self-Improvement `[08:30]`

Providing agents with GPU-accelerated sandboxes enables recursive self-improvement (RSI) patterns, where agents perform their own ablations, run parallel training experiments, and optimize model performance without human intervention.

### 5. Granular Egress and Security Control `[10:00]`

Domain allow-lists are insufficient for advanced agents. Robust systems require path-level control for API calls (e.g., specific operations on GitHub) and the ability to inject credentials in a way that prevents exfiltration by the agent.

### 6. Observability for Autonomous Agents `[11:20]`

As agents manage more complex compute, observability must be exposed back to the agent. Agents need access to their own logs, metrics (e.g., GPU utilization), and budget status to perform autonomous error handling and recovery.

## Technical Concepts & Tools Mentioned

- Modal Sandboxes
- Sidecars
- Shared Volumes
- Recursive Self-Improvement (RSI)
- Hyperscaler Aggregation
- Ramp Inspect

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:30` | **Architecture of an Agent Sandbox** | Explaining the shift from 1:1 container mapping to multi-container sandboxes. |
| `06:30` | **Elasticity and Variable Resource Consumption** | Visualizing the unpredictable CPU/RAM usage of agent-driven coding tasks. |
| `08:30` | **Recursive Self-Improvement (RSI)** | Demonstrating how agents use GPU sandboxes to perform model training and experiments. |
| `10:00` | **Security and Egress Controls** | Discussing the risks of agents leaking data and the need for path-level proxy controls. |
| `14:30` | **Multi-Cloud Infrastructure Scaling** | Explaining why relying on a single cloud is insufficient for massive, rapid sandbox creation. |

## Actionable Takeaways for AI Engineers

- Stop provisioning for worst-case peak compute; utilize platforms that offer on-demand, burstable resources for agent tasks.
- Implement a sidecar proxy pattern to enforce custom security rules and path-level egress restrictions for untrusted agent code.
- Design agent workflows to be stateless at the compute layer by using file-system snapshots to persist long-running state.
- Expose execution metrics (CPU/GPU utilization, budget) directly to the agent's context to enable self-diagnostic error loops.

## Transcript Review Notes

This is a technical deep dive delivered at a developer-focused event. It focuses on the platform engineering requirements for scaling agent systems.
