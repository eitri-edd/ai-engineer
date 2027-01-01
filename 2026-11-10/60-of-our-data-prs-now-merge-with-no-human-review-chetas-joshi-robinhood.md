---
title: 60% of Our Data PRs Now Merge With No Human Review - Chetas Joshi, Robinhood
video_id: MQiojLnK-E0
url: https://www.youtube.com/watch?v=MQiojLnK-E0
published_at: '2026-11-10T01:00:08+00:00'
published_date: '2026-11-10'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Chetas Joshi (Engineer, Data Platform Team, Robinhood)
tags:
- ai-agents
- data-engineering
- evas
- lineage
- pr-automation
tldr: Robinhood's data platform team implemented a hybrid PR review system that separates deterministic
  script-based fact-checking from LLM-based contextual judgment. This approach manages machine-speed PR
  volume, achieves 60% automated merge rates, and reduces manual review effort by 75% while maintaining
  strict human oversight for high-risk changes.
learning_points_preview:
- 'Hybrid PR Review Architecture: Scripts vs. Agents'
- Handling Incomplete Lineage with Repository Code Walking
- The 'Flag, Never Clear' Policy for Sensitive Changes
- Human-in-the-loop Feedback Loops for Agent Improvement
concepts_and_tools:
- Data Lake
- Schema Registry
- Data Lineage
- CI/CD Pipeline
- Static Analysis
- Agentic Workflow
thumbnail: https://i.ytimg.com/vi/MQiojLnK-E0/hqdefault.jpg
reading_time_minutes: 4
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:08:05.013634+00:00'
---

# 60% of Our Data PRs Now Merge With No Human Review - Chetas Joshi, Robinhood

> **Watch on YouTube:** [https://www.youtube.com/watch?v=MQiojLnK-E0](https://www.youtube.com/watch?v=MQiojLnK-E0)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-10
> **Speakers:** Chetas Joshi (Engineer, Data Platform Team, Robinhood)

## TL;DR

Robinhood's data platform team implemented a hybrid PR review system that separates deterministic script-based fact-checking from LLM-based contextual judgment. This approach manages machine-speed PR volume, achieves 60% automated merge rates, and reduces manual review effort by 75% while maintaining strict human oversight for high-risk changes.

## Key Learning Points

### 1. Hybrid PR Review Architecture: Scripts vs. Agents `[02:22]`

The system utilizes a two-layer validation model: Layer 1 consists of deterministic scripts that verify facts against a source of truth (e.g., schema registries, catalog tags, lineage), and Layer 2 uses an AI agent to perform semantic code analysis and judgment. Scripts handle binary pass/fail conditions to keep AI costs low and ensure consistency, while the agent focuses on contextual risks that code analysis alone cannot surface.

### 2. Handling Incomplete Lineage with Repository Code Walking `[06:12]`

Registered lineage is often incomplete due to distributed query engines. The agent complements lineage tools by walking the repository’s pipeline code, access grants, and job definitions to identify unregistered consumers. If the agent cannot find evidence of a consumer, it remains honest, noting it found no evidence in the searched locations rather than declaring an 'all clear'.

### 3. The 'Flag, Never Clear' Policy for Sensitive Changes `[10:55]`

For high-risk categories like sensitive access grants, intentional data migrations, or when the agent lacks confidence in its own judgment, the system is hard-coded to refuse self-approval. The agent’s responsibility is limited to surfacing the risk and its supporting reasoning, ensuring the final, protected decision remains with a human engineer.

### 4. Human-in-the-loop Feedback Loops for Agent Improvement `[11:58]`

The system learns by treating human responses to review comments as labels. Engineers provide explanations when they disagree with the agent, and the on-call engineer reviews these weekly to update the agent's logic rules. This turns individual human corrections into reusable, system-wide logic improvements.

### 5. Metrics for Success: Measuring False Escalations `[13:28]`

To avoid a system that simply delegates all work to humans, the team measures both misses (bad PRs approved) and false escalations (good PRs sent to humans). A gate that escalates everything is considered a failure because it shifts manual burden rather than reducing it. The target is to minimize both while iteratively updating rules to resolve ambiguity.

## Technical Concepts & Tools Mentioned

- Data Lake
- Schema Registry
- Data Lineage
- CI/CD Pipeline
- Static Analysis
- Agentic Workflow

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:10` | **The Hybrid Approach** | Defining the separation of duties: scripts for facts, agents for judgment, and people for protected calls. |
| `04:18` | **Layer 1: Deterministic Checks** | Detailed explanation of using schema registries, data contracts, and performance testing as hard gates. |
| `06:45` | **Agent Reasoning & Code Walking** | How the agent performs semantic search over the repo to find unregistered downstream consumers. |
| `12:15` | **Learning from Human Corrections** | Case study of a false positive on PI tagging and how human feedback refined the agent's rules. |
| `16:20` | **Architecture Lessons** | The team discusses the limitations of current parallel execution and the desire for a unified, context-aware PR reviewer. |

## Actionable Takeaways for AI Engineers

- Separate deterministic validation (facts) from judgmental validation (context) to optimize for both cost and reliability.
- Do not trust lineage tools blindly; implement supplementary repository code-walking to identify 'dark' downstream consumers.
- Implement an explicit escalation policy for high-sensitivity operations (grants, PII changes) that prevents AI agents from ever performing final approval.
- Track false escalations as a primary metric; if your agent constantly flags benign PRs, the agent is simply moving the workload, not solving the bottleneck.

## Transcript Review Notes

Technical talk delivered by a platform engineer at Robinhood. The presentation outlines a production-grade system for automated data pipeline PR reviews, focusing on the architectural trade-offs between deterministic and LLM-driven verification.
