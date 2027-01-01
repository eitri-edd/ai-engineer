---
title: The Agents Were Fine. Everything Around Them Broke. - Joey Wang, Harvey
video_id: ktbAVYsAxpk
url: https://www.youtube.com/watch?v=ktbAVYsAxpk
published_at: '2026-11-10T02:00:24+00:00'
published_date: '2026-11-10'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Joy Wang (Harvey)
tags:
- agentic-workflows
- automation
- ci-cd
- infrastructure
- system-design
tldr: Scaling AI agents in production is less about model performance and more about building a robust
  'harness' that handles code execution, testing, secrets management, and concurrency. This talk emphasizes
  that as agent autonomy increases, the infrastructure must account for failure loops, resource throttling,
  and automated queue management to prevent system-wide instability.
learning_points_preview:
- Prioritize the Harness Over Model Performance
- Implement Robust Agentic Feedback Loops
- Standardize Tooling via Agent-Accessible Interfaces
- Throttle Agent Concurrency and Resource Consumption
concepts_and_tools:
- Cursor
- CI/CD
- Harvey Agent Platform
- GitHub Actions
- Slack API
thumbnail: https://i.ytimg.com/vi/ktbAVYsAxpk/hqdefault.jpg
reading_time_minutes: 4
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:07:59.304754+00:00'
---

# The Agents Were Fine. Everything Around Them Broke. - Joey Wang, Harvey

> **Watch on YouTube:** [https://www.youtube.com/watch?v=ktbAVYsAxpk](https://www.youtube.com/watch?v=ktbAVYsAxpk)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-10
> **Speakers:** Joy Wang (Harvey)

## TL;DR

Scaling AI agents in production is less about model performance and more about building a robust 'harness' that handles code execution, testing, secrets management, and concurrency. This talk emphasizes that as agent autonomy increases, the infrastructure must account for failure loops, resource throttling, and automated queue management to prevent system-wide instability.

## Key Learning Points

### 1. Prioritize the Harness Over Model Performance `[01:25]`

The speaker argues that the most critical engineering challenge for agentic workflows is not the model itself but the surrounding infrastructure: environment setup, secret management, CI integration, and automated PR lifecycles. Engineering effort should focus on the 'harness'—the code that triggers, monitors, and validates agent actions.

### 2. Implement Robust Agentic Feedback Loops `[04:00]`

A critical design pattern for production agents is the 'follow-up loop.' When an agent generates code that fails, the CI system catches the failure and pipes it back to the agent to attempt a fix, repeating this until the PR is green. This transforms an agent from a simple code generator into a system that actually finishes the job.

### 3. Standardize Tooling via Agent-Accessible Interfaces `[06:15]`

To achieve consistency across different IDEs or environments, expose platform capabilities (starting a task, running CI, auto-merging) via a unified API or CLI that any agent can call. This ensures that whether an agent runs locally on a laptop or in the cloud, it follows the same operational rules.

### 4. Throttle Agent Concurrency and Resource Consumption `[09:30]`

Uncontrolled agent activity—such as 900+ agents responding to a single system alert—can crash a platform. Implementation of a request queue with priority for human-initiated tasks and hard caps on concurrent agent tasks per user is necessary to maintain system stability.

### 5. Mitigate Latency via Pre-warmed Repositories `[08:45]`

Agent performance is often bottlenecked by simple tasks like cloning repositories. By maintaining a persistent, warmed copy of the codebase on a centralized server and allowing agent processes to 'borrow' or reference this cache, you can significantly reduce task start times.

### 6. Enforce Circuit Breakers for Automation `[12:10]`

Automation that runs on triggers or schedules requires safety mechanisms. Harvey implements a policy where if an automated agent fails five times consecutively, the system automatically shuts it off to prevent resource exhaustion and infinite error loops.

## Technical Concepts & Tools Mentioned

- Cursor
- CI/CD
- Harvey Agent Platform
- GitHub Actions
- Slack API

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `00:00` | **The Problem of Scale** | Introduction of the Harvey agent platform and the realization that agent infrastructure matters more than the agent themselves. |
| `02:45` | **The Agent Loop** | Description of the 'follow-up loop' where agents recursively fix their own code errors through CI feedback. |
| `05:50` | **Tooling and Rules** | Building a standard interface so any agent can trigger critical platform actions. |
| `09:10` | **Failure Modes** | Case study of how massive agent concurrency led to platform failure and the subsequent implementation of a queue. |
| `12:00` | **Future of Autonomous Agents** | Moving toward persistent agents that operate on a schedule rather than human triggers. |

## Actionable Takeaways for AI Engineers

- Build a 'follow-up loop' where CI errors are fed back into the agent context to enable self-healing code.
- Implement request throttling and task queues to prevent cascading agent failures when multiple triggers fire simultaneously.
- Abstract platform actions (like merge or test) into a standardized, agent-agnostic interface to ensure cross-tool compatibility.
- Add 'circuit breakers' to automated agents: if an agent fails X times, kill the process to save compute and prevent spam.

## Transcript Review Notes

This is an engineering-focused talk presented by a software engineer at Harvey. It moves away from high-level AI concepts to focus on operational challenges, architectural bottlenecks, and practical reliability patterns.
