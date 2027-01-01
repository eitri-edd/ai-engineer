---
title: Your Financial Agent Needs to Show Its Work - Anirudh Veeraragavan, Fieldguide
video_id: gdzsJZJ6DDs
url: https://www.youtube.com/watch?v=gdzsJZJ6DDs
published_at: '2026-11-07T18:00:02+00:00'
published_date: '2026-11-07'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Anirudh Veeraragavan, Lead Security Engineer at Fieldguide
tags:
- agentic-workflows
- auditability
- evals
- human-in-the-loop
- observability
tldr: In high-stakes environments like financial auditing, agent output is insufficient; developers must
  build 'decision assurance' patterns that enable full auditability and human-in-the-loop oversight. Anirudh
  argues that defensibility requires rigorous control over authorization, execution, evidence provenance,
  and evaluation integrity to prevent silent, high-impact failures.
learning_points_preview:
- Context-Aware Authorization and State Guardrails
- Deterministic vs. Probabilistic Chain Recording
- Evidence Provenance via Immutable Identity
- Auditing the Evaluation Dataset
concepts_and_tools:
- Fieldguide
- Agentic Audit
- Decision Assurance Pattern
- Human-in-the-loop (HITL)
- Automation Bias
thumbnail: https://i.ytimg.com/vi/gdzsJZJ6DDs/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:10:09.218683+00:00'
---

# Your Financial Agent Needs to Show Its Work - Anirudh Veeraragavan, Fieldguide

> **Watch on YouTube:** [https://www.youtube.com/watch?v=gdzsJZJ6DDs](https://www.youtube.com/watch?v=gdzsJZJ6DDs)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-07
> **Speakers:** Anirudh Veeraragavan, Lead Security Engineer at Fieldguide

## TL;DR

In high-stakes environments like financial auditing, agent output is insufficient; developers must build 'decision assurance' patterns that enable full auditability and human-in-the-loop oversight. Anirudh argues that defensibility requires rigorous control over authorization, execution, evidence provenance, and evaluation integrity to prevent silent, high-impact failures.

## Key Learning Points

### 1. Context-Aware Authorization and State Guardrails `[04:30]`

Authorization for AI agents must extend beyond tool-level permissions to object-level state. Agents should not be permitted to overwrite decisions already signed off by a human, even if the model's new reasoning is technically correct, to maintain consistency in the review process.

### 2. Deterministic vs. Probabilistic Chain Recording `[06:00]`

To enable system interrogation, record the agent execution as a chain of discrete steps with unique IDs, inputs, and outputs. This structure allows developers to identify whether a failure occurred in a deterministic code execution step or a non-deterministic LLM extraction step, facilitating granular debugging and comparative analysis between runs.

### 3. Evidence Provenance via Immutable Identity `[07:30]`

Citations must be more than just strings; they require a permanent record (a hash) of the document version, the actor who provided it, and specific file metadata. This prevents hallucinations or data tampering by ensuring the agent is always referencing an immutable, verified source of truth.

### 4. Auditing the Evaluation Dataset `[08:50]`

Gold datasets are not immune to drift or error. Because legacy audit data can become superseded by new regulations or methodological changes, AI engineers must treat the test set as a living, auditable asset to ensure that high performance scores aren't masking underlying inaccuracies or outdated logic.

### 5. Strategic Human-in-the-Loop Escalations `[10:10]`

Automation bias leads humans to blindly accept agent outputs. Instead of constant pings, limit human intervention to high-consequence scenarios—such as when a new agent run diverges from a historical run or a manual review—and design interfaces that explicitly present the delta or discrepancy that requires human verification.

## Technical Concepts & Tools Mentioned

- Fieldguide
- Agentic Audit
- Decision Assurance Pattern
- Human-in-the-loop (HITL)
- Automation Bias

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:20` | **Agentic Audit Workflow** | Outlining the standard workflow for an AI agent in financial reconciliation. |
| `03:10` | **Framework for Assurance** | The four pillars of auditability: authorization, execution, provenance, and evaluation. |
| `05:40` | **Execution Control and Logging** | Implementing chain-of-thought logging to allow for run comparison and step-by-step debugging. |
| `07:30` | **Evidence Provenance** | Moving beyond simple text citations to unique identity-based references for evidence. |
| `10:00` | **Escalation Logic** | The importance of surfacing only high-risk discrepancies to human reviewers. |

## Actionable Takeaways for AI Engineers

- Implement an immutable ID and hash system for every document or data source used by your agent for citation.
- Log every step of the agent's decision chain with distinct IDs to allow for individual step-reruns during debugging.
- Periodically 'audit your audits' by reviewing the gold datasets used for evaluation to ensure they haven't become outdated.
- Design UI/UX for human reviewers that flags *why* a decision was escalated, focusing only on high-value, high-risk interventions.

## Transcript Review Notes

Keynote presentation focusing on the architecture and reliability requirements for high-stakes, regulated AI agents.
