---
title: Give Your On-Call Its Own AI Teammate - Swaapnika Motapothula, Chinmay Gandhi & Vlad Tsvang, Meta
video_id: _NBx2NNOuA4
url: https://www.youtube.com/watch?v=_NBx2NNOuA4
published_at: '2026-11-10T17:57:20+00:00'
published_date: '2026-11-10'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Chinmay Gandhi (Meta)
- Swaapnika Motapothula (Meta)
- Vlad Tsvang (Meta)
tags:
- agentic-workflows
- ai-agents
- devops
- incident-response
- observability
tldr: Meta's on-call automation platform treats AI as a persistent team member rather than a tool, using
  a structured 'autonomy ladder' to graduate agents from investigation to full mitigation. By centralizing
  context across siloed signals—alerts, deploys, and incident history—they reduce human operator load
  from repetitive manual glue work to high-level decision-making.
learning_points_preview:
- 'The Autonomy Ladder: Tiered Agent Responsibility'
- Centralizing Context for Multi-Signal Synthesis
- Memory Architecture and Semantic Evolution
- Safe Execution via Human-in-the-Loop Filters
concepts_and_tools:
- Agentic Loops
- On-call Incident Response
- Semantic Memory
- Human-in-the-loop (HITL) Automation
- CI/CD Integration
thumbnail: https://i.ytimg.com/vi/_NBx2NNOuA4/hqdefault.jpg
reading_time_minutes: 4
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:07:45.457889+00:00'
---

# Give Your On-Call Its Own AI Teammate - Swaapnika Motapothula, Chinmay Gandhi & Vlad Tsvang, Meta

> **Watch on YouTube:** [https://www.youtube.com/watch?v=_NBx2NNOuA4](https://www.youtube.com/watch?v=_NBx2NNOuA4)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-10
> **Speakers:** Chinmay Gandhi (Meta), Swaapnika Motapothula (Meta), Vlad Tsvang (Meta)

## TL;DR

Meta's on-call automation platform treats AI as a persistent team member rather than a tool, using a structured 'autonomy ladder' to graduate agents from investigation to full mitigation. By centralizing context across siloed signals—alerts, deploys, and incident history—they reduce human operator load from repetitive manual glue work to high-level decision-making.

## Key Learning Points

### 1. The Autonomy Ladder: Tiered Agent Responsibility `[04:30]`

To ensure safe deployment of AI in production, agents are graduated through three levels: Level 1 (Investigative, no changes), Level 2 (Drafts fixes for human approval), and Level 3 (Autonomous closure of low-criticality/high-confidence issues). This progression mirrors how human engineers are onboarded, prioritizing risk mitigation over feature velocity.

### 2. Centralizing Context for Multi-Signal Synthesis `[03:15]`

Operational failures often manifest across siloed dashboards (alerts, deployment logs, tickets). The 'AI Teammate' acts as a single integration loop that correlates these disparate signals before a human wakes up, transforming the engineer's role from raw investigator to high-level reviewer.

### 3. Memory Architecture and Semantic Evolution `[07:30]`

The agent maintains a persistent team memory that stores historical incident resolutions, runbooks, and feedback loops. It uses semantic storage to promote or retire entries based on effectiveness, allowing the agent to 'learn' from shift corrections and improve over time.

### 4. Safe Execution via Human-in-the-Loop Filters `[05:15]`

The system ensures safety by requiring that all AI-generated mitigations pass through existing CI pipelines and standard code review processes. By making the AI a 'drafting' peer, the existing production infrastructure acts as the final gatekeeper for correctness.

### 5. Operationalizing Autonomous Remediation Thresholds `[04:55]`

The criteria for agent autonomy is determined by the cost of failure versus the ease of detection. If a mistake is cheap and highly detectable via automated tests, the agent is granted autonomy; if the cost of failure is high, the agent remains in advisory mode.

### 6. Proactive Health Monitoring for Automation `[06:20]`

To prevent 'stuck' agent runs, the platform includes a meta-automation layer that monitors for silent failures, retries broken tasks, and alerts human engineers only when the agent cannot resolve its own internal operational bottlenecks.

## Technical Concepts & Tools Mentioned

- Agentic Loops
- On-call Incident Response
- Semantic Memory
- Human-in-the-loop (HITL) Automation
- CI/CD Integration

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:25` | **The Problem with Traditional On-Call** | Comparison of manual versus AI-assisted incident response workflows at 2:00 AM. |
| `03:40` | **One Agent Per Rotation** | Rationale for moving from siloed scripts to a unified team agent with persistent memory. |
| `04:20` | **The Autonomy Ladder** | Explanation of the three-level progression from investigative shadow to autonomous mitigator. |
| `05:45` | **Surface Surfaces and Communication** | How the agent interacts with engineers via chat, digest emails, and incident dashboards. |
| `06:15` | **Under the Hood Architecture** | Breakdown of the automation loop, auto-tracing, and system self-healing. |
| `07:20` | **Team-Specific Memory** | How teams share expertise by teaching the agent and enabling continuous learning. |

## Actionable Takeaways for AI Engineers

- Implement a 'ladder' of autonomy for agents to safely build trust before allowing production-affecting actions.
- Centralize your operational context by building an agent that aggregates data from alerts, deploys, and incident history instead of using separate bot scripts.
- Treat feedback as a primary data source: any human correction should feed directly back into the agent's memory, not just sit in an incident comment thread.
- Focus your agent's initial autonomy on 'long-tail' and noisy alerts to reduce burnout, rather than complex production mitigations.

## Transcript Review Notes

This talk is a high-level engineering overview/case study from Meta engineers detailing the architecture and philosophy of their production AI on-call platform.
