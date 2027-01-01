---
title: Your Coding Agent Can't Undo Its Own Mistakes - Tanmay Sah & Dolly Sah
video_id: BT1Mo-fD-g0
url: https://www.youtube.com/watch?v=BT1Mo-fD-g0
published_at: '2026-11-08T08:00:03+00:00'
published_date: '2026-11-08'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Tanmay Sah
- Dolly Sah
tags:
- coding-agents
- evals
- fault-tolerance
- observability
- reliability
tldr: Coding agents frequently fail to recover from runtime errors because they lack mechanisms to reverse
  state changes outside of git. This talk introduces UndoBench and EvoUndo to demonstrate that agent capability
  improvements often introduce recovery defects, necessitating state-witnessing and formal verification
  to achieve reliable autonomy.
learning_points_preview:
- Success in execution does not imply successful recovery
- Distinguishing failed responses from failed operations
- The danger of agent hardness self-evolution
- Pre-state witnessing for reliable rollbacks
concepts_and_tools:
- UndoBench
- EvoUndo
- Git
- Autonomous Coding Agents
- State-witnessing
- Formal Verification
thumbnail: https://i.ytimg.com/vi/BT1Mo-fD-g0/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:09:54.221825+00:00'
---

# Your Coding Agent Can't Undo Its Own Mistakes - Tanmay Sah & Dolly Sah

> **Watch on YouTube:** [https://www.youtube.com/watch?v=BT1Mo-fD-g0](https://www.youtube.com/watch?v=BT1Mo-fD-g0)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-08
> **Speakers:** Tanmay Sah, Dolly Sah

## TL;DR

Coding agents frequently fail to recover from runtime errors because they lack mechanisms to reverse state changes outside of git. This talk introduces UndoBench and EvoUndo to demonstrate that agent capability improvements often introduce recovery defects, necessitating state-witnessing and formal verification to achieve reliable autonomy.

## Key Learning Points

### 1. Success in execution does not imply successful recovery `[01:31]`

In experiments with UndoBench, while agents achieved an 84% success rate under normal conditions, only 47% of those successful trials were able to recover when an injected failure occurred. This highlights that recovery is a distinct and significantly harder challenge than task completion.

### 2. Distinguishing failed responses from failed operations `[02:30]`

Agents often perform 'naive retries' after receiving a timeout, which can cause duplicate side effects (e.g., creating two tickets instead of one) because the agent cannot distinguish between a dropped response and a failed server-side operation. Proper recovery requires checking the state of the target system before retrying.

### 3. The danger of agent hardness self-evolution `[05:24]`

When agents modify their own environment (prompts, tools, middleware, configs) to improve capabilities, they often become less recoverable. Approximately 42% of 'capability improvements' in evaluated tasks contained recovery defects, creating a trade-off between increased performance and system stability.

### 4. Pre-state witnessing for reliable rollbacks `[06:10]`

Reversing a state change (e.g., changing a 30s timeout back to 30s) requires knowing the original value. EvoUndo captures a 'state witness'—a snapshot of the configuration before mutation—to ensure the agent has the necessary information to restore the system to its prior, known-good state.

### 5. Decoupling state grounding and recovery expressivity `[08:30]`

Recovery failure often stems from two bottlenecks: lack of state grounding (the agent doesn't know the original state) and limited recovery expressivity (the agent lacks the tools to reverse specific actions). Providing precise state data improved recovery from 0% to 79%, while richer recovery operations pushed that success significantly higher.

### 6. Formalizing the recovery-aware admission cycle `[10:30]`

The EvoUndo algorithm mandates that before a self-evolution mutation is admitted, an independent verifier must confirm that the original state can be restored if the change fails. Recovery becomes a prerequisite for admission, shifting the paradigm from 'fix it later' to 'recoverability-first development'.

## Technical Concepts & Tools Mentioned

- UndoBench
- EvoUndo
- Git
- Autonomous Coding Agents
- State-witnessing
- Formal Verification

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:21` | **Introducing UndoBench** | Overview of the research benchmark used to test agent ability to recover from failures. |
| `02:22` | **The Failure Scenario** | Explanation of how timeouts lead to duplicate side effects in external API calls. |
| `04:41` | **Limitations of Git for Undo** | Discussion on why git-based rollbacks fail for runtime configurations and external side effects. |
| `06:30` | **The EvoUndo Algorithm** | Step-by-step walkthrough of capturing state witnesses and using independent verifiers. |
| `14:10` | **When to Retrying vs. Compensate** | Framework for choosing between simple retries, compensation actions, or escalation. |

## Actionable Takeaways for AI Engineers

- Implement state witnesses by recording configurations or system states before applying autonomous modifications.
- Introduce a decoupling layer between 'execution' and 'recovery' tools to allow agents to perform specific compensation tasks.
- Use independent verification steps to validate the effectiveness of recovery actions, not just the success of the original command.
- Treat recovery as an admission criterion for autonomous agent updates to prevent system rot during self-evolution.

## Transcript Review Notes

Technical research presentation detailing methodology and experimental results for improving AI agent reliability through recovery-aware design.
