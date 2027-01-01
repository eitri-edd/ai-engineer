---
title: Stop Making Your Customers Click Approve - Emil Chetty, Wise
video_id: V2UqEUA8NjM
url: https://www.youtube.com/watch?v=V2UqEUA8NjM
published_at: '2026-11-05T08:00:07+00:00'
published_date: '2026-11-05'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Emil Chetty (Lead, Data and AI Product at Wise)
tags:
- agentic-workflows
- architecture-patterns
- autonomous-agents
- compliance
- trust-and-safety
tldr: Emil Chetty argues that the industry's current reliance on manual user approvals for every step
  of an agent's workflow creates an anti-pattern where humans act as APIs. By shifting to 'intent-based'
  immutable job agreements, Wise enables agents to operate with true autonomy while ensuring compliance
  and security through rigorous downstream service enforcement.
learning_points_preview:
- Intent-based vs. Step-based Approval Patterns
- Decoupling Intent from Execution
- Enforcement via Downstream Services, Not Models
- Dual-Representation Job Records
concepts_and_tools:
- Agentic Gateways
- Anthropic Auto Mode
- Kubernetes
- Immutable Job Records
- Intent-based Auth
thumbnail: https://i.ytimg.com/vi/V2UqEUA8NjM/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:12:05.747596+00:00'
---

# Stop Making Your Customers Click Approve - Emil Chetty, Wise

> **Watch on YouTube:** [https://www.youtube.com/watch?v=V2UqEUA8NjM](https://www.youtube.com/watch?v=V2UqEUA8NjM)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-05
> **Speakers:** Emil Chetty (Lead, Data and AI Product at Wise)

## TL;DR

Emil Chetty argues that the industry's current reliance on manual user approvals for every step of an agent's workflow creates an anti-pattern where humans act as APIs. By shifting to 'intent-based' immutable job agreements, Wise enables agents to operate with true autonomy while ensuring compliance and security through rigorous downstream service enforcement.

## Key Learning Points

### 1. Intent-based vs. Step-based Approval Patterns `[06:40]`

Instead of requiring user authorization for every tactical step (like file reading or lookup), capture the user's high-level intent first. Create an immutable job record that defines the boundaries of operation, allowing the agent to plan and execute within those pre-approved constraints without further human intervention.

### 2. Decoupling Intent from Execution `[07:20]`

Treat the user's agreement as a static 'promise' and the execution as a dynamic planning process. By decoupling these, the agent can re-plan or retry tasks when errors occur (like a network timeout) without needing to re-consult the user, provided the new plan still aligns with the original agreed-upon terms.

### 3. Enforcement via Downstream Services, Not Models `[13:30]`

Security should not rely on the LLM's ability to detect scams or follow instructions. By embedding authorization logic into the legacy backend (e.g., payment services), the system enforces constraints at the API/database level, effectively neutralizing prompt injections that attempt to modify payment destinations or amounts.

### 4. Dual-Representation Job Records `[09:30]`

Maintain two views of a job: a human-readable prompt that Sarah (the user) agrees to, and a machine-readable set of bounds (schema/state) that the execution engine verifies. This prevents 'hallucinated' unauthorized actions because the execution engine only recognizes commands that intersect with the verified job parameters.

### 5. Resilient Execution Loops `[11:40]`

If a process fails (e.g., a Kubernetes pod restart), the worker should re-fetch the state of the existing immutable job rather than initiating a new flow. This provides fault tolerance while ensuring the agent remains trapped within the initially authorized boundaries.

## Technical Concepts & Tools Mentioned

- Agentic Gateways
- Anthropic Auto Mode
- Kubernetes
- Immutable Job Records
- Intent-based Auth

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:00` | **The 'Customer as API' Problem** | Emil defines the core issue: agents often force users to spend more time approving steps than the original manual process would have taken. |
| `06:40` | **The Proposed Architecture** | A visual breakdown of moving from manual step approval to an immutable agreement-based system. |
| `09:00` | **The User Experience of Trusted Jobs** | Demonstrating how the agent prepares a proposal for the user to sign off on, creating the boundary for future actions. |
| `13:30` | **Security Against Prompt Injection** | How downstream service checks prevent agent-based prompt injection from modifying core transaction data. |

## Actionable Takeaways for AI Engineers

- Stop asking users for approval on intermediate steps; ask them to approve the end-state goal and the bounding box of the agent's authority.
- Implement immutable state records that your execution backend checks independently of the LLM's output.
- Use a gateway pattern to strictly control agent tool access, ensuring all actions are logged and verifiable against the original user agreement.
- Ensure your system architecture differentiates between the 'intent' (the agreement) and the 'plan' (the LLM's tactical execution).

## Transcript Review Notes

Keynote presentation focusing on real-world engineering architecture for regulated industries. High signal on solving the 'human-in-the-loop' bottleneck in agentic systems.
