---
title: 225,000 Lines of Tests, Written and Merged by Agents - Kush Agrawal, Duolingo
video_id: D_4Rn6uLdQM
url: https://www.youtube.com/watch?v=D_4Rn6uLdQM
published_at: '2026-11-11T21:00:23+00:00'
published_date: '2026-11-11'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Kush Agrawal, Staff Engineer at Duolingo
tags:
- ai-agents
- ci-cd
- llm-ops
- temporal
- testing
tldr: Duolingo scaled their unit test coverage from 11% to 24% by building a durable, agentic workflow
  using Temporal to automate the end-to-end PR lifecycle. The system demonstrates how to successfully
  integrate AI agents for high-volume, low-risk code generation tasks by focusing on observability, rigorous
  validation, and human-in-the-loop review.
learning_points_preview:
- Durable Workflows for Reliable Agent Orchestration
- Optimizing Agent Performance with Synthetic Data
- Implementing an 'LLM as a Judge' Pattern
- Systematizing the PR Lifecycle via State Machines
concepts_and_tools:
- Temporal
- GitHub Actions
- AWS S3
- Datadog
- Swift/Xcode
- MVVM Architecture
- LLM-as-a-Judge
thumbnail: https://i.ytimg.com/vi/D_4Rn6uLdQM/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:06:34.615777+00:00'
---

# 225,000 Lines of Tests, Written and Merged by Agents - Kush Agrawal, Duolingo

> **Watch on YouTube:** [https://www.youtube.com/watch?v=D_4Rn6uLdQM](https://www.youtube.com/watch?v=D_4Rn6uLdQM)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-11
> **Speakers:** Kush Agrawal, Staff Engineer at Duolingo

## TL;DR

Duolingo scaled their unit test coverage from 11% to 24% by building a durable, agentic workflow using Temporal to automate the end-to-end PR lifecycle. The system demonstrates how to successfully integrate AI agents for high-volume, low-risk code generation tasks by focusing on observability, rigorous validation, and human-in-the-loop review.

## Key Learning Points

### 1. Durable Workflows for Reliable Agent Orchestration `[05:00]`

The team used Temporal to manage the agentic loop because it provides built-in state management, retry logic, and durability. By treating an agent task as a workflow, they ensured that long-running processes (seconds to hours) could survive crashes and coordinate across disparate systems like GitHub, S3, and CI.

### 2. Optimizing Agent Performance with Synthetic Data `[13:30]`

Agents were failing due to environment mismatches (Linux vs. macOS) and complex legacy code. By moving agent execution to Mac runners, they enabled local building and linting prior to PR creation, which eliminated a large class of CI failures and reduced wasted compute costs.

### 3. Implementing an 'LLM as a Judge' Pattern `[15:30]`

To prevent agents from taking shortcuts (e.g., modifying production code to satisfy a test), they implemented a reviewer agent that serves as a guardrail. This judge checks diffs for forbidden behaviors like deleting tests or production logic changes, automatically rejecting non-compliant PRs before human review.

### 4. Systematizing the PR Lifecycle via State Machines `[11:00]`

The system acts as a state machine that handles common PR tasks: linting, fixing CI regressions, assigning reviewers based on git blame, and managing 30-day cooldowns for rejected files. This ensures that hundreds of generated PRs don't overwhelm human engineers or get stuck in stale states.

### 5. Prioritizing Files for Agentic Intervention `[08:15]`

Instead of blanket generation, they used a selection script that scores files by 'testability.' They applied a 2.5x boost for MVVM components while applying penalties to large files and legacy code, ensuring agents focused on high-confidence, high-leverage areas.

## Technical Concepts & Tools Mentioned

- Temporal
- GitHub Actions
- AWS S3
- Datadog
- Swift/Xcode
- MVVM Architecture
- LLM-as-a-Judge

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `03:30` | **Problem Context** | Outlines the shift from writing code to verifying it as the bottleneck at Duolingo. |
| `05:40` | **System Architecture** | Detailed breakdown of the Temporal workflow coordinating S3 state and Cloud Code agents. |
| `11:30` | **Addressing Technical Challenges** | Discusses how moving to Mac runners solved CI linting failures. |
| `14:45` | **Quality Guardrails** | Introduction of the 'LLM as a judge' pattern to block bad code changes. |

## Actionable Takeaways for AI Engineers

- Use durable workflow engines like Temporal for any agentic loop that requires long-lived state or failure recovery.
- Implement 'LLM as a judge' to validate code quality or policy compliance before human eyes touch a PR.
- Use git blame metadata to programmatically assign reviewers to agent-generated code.
- Establish a file scoring system based on code modularity to prioritize which parts of your codebase an agent should touch first.

## Transcript Review Notes

Highly practical engineering talk focused on productionizing LLM agents for non-trivial infrastructure tasks. The speaker emphasizes architectural patterns (durable workflows) over prompt engineering.
