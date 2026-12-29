---
title: Machine Trust — CJ Avilla, Anthropic
video_id: _uyN-ie7L9g
url: https://www.youtube.com/watch?v=_uyN-ie7L9g
published_at: '2026-12-06T20:00:00+00:00'
published_date: '2026-12-06'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- CJ Avilla (Anthropic)
tags:
- agentic-systems
- mcp
- observability
- security-by-design
- trust-engineering
tldr: AI engineers must move from 'trust but verify' to building 'trustworthy-by-default' architectures
  that treat agent autonomy as a configurable boundary. By implementing dynamic policy-based access control
  (base vs. ceiling policies) and observability-driven feedback loops, teams can securely scale agentic
  systems.
learning_points_preview:
- Redefining trust as managing vulnerability without total control
- Implementing a base-ceiling policy model for agents
- Evolving trust through shrink-and-grow feedback loops
- Hardening the model layer with inference hooks
concepts_and_tools:
- Claude 3.5 Sonnet
- Model Context Protocol (MCP)
- Nvidia OpenShell
- OpenTelemetry (OTEL)
- Cloud Managed Agents
- Anthropic Agent SDK
thumbnail: https://i.ytimg.com/vi/_uyN-ie7L9g/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2026-12-29T08:24:52.865427+00:00'
---

# Machine Trust — CJ Avilla, Anthropic

> **Watch on YouTube:** [https://www.youtube.com/watch?v=_uyN-ie7L9g](https://www.youtube.com/watch?v=_uyN-ie7L9g)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-12-06
> **Speakers:** CJ Avilla (Anthropic)

## TL;DR

AI engineers must move from 'trust but verify' to building 'trustworthy-by-default' architectures that treat agent autonomy as a configurable boundary. By implementing dynamic policy-based access control (base vs. ceiling policies) and observability-driven feedback loops, teams can securely scale agentic systems.

## Key Learning Points

### 1. Redefining trust as managing vulnerability without total control `[03:10]`

Drawing on organizational trust models, Avilla argues that AI engineering has moved beyond the 'verify everything' phase where systems were deterministic. Trust is now defined as the willingness to remain vulnerable while agents operate in spaces where human supervision of every action is impossible.

### 2. Implementing a base-ceiling policy model for agents `[16:30]`

To maintain control, define a 'base policy' representing the minimum required access for an agent and a 'ceiling policy' representing the maximum human-authorized scope. Agents dynamically request and release permissions within this range, allowing for a tight, adaptive security posture.

### 3. Evolving trust through shrink-and-grow feedback loops `[17:50]`

Use observability data to prune unused permissions from agent sessions. If an agent fails to use a granted tool or domain for a significant duration, the system automatically shrinks its scope back toward the base policy, minimizing the potential blast radius of a compromise.

### 4. Hardening the model layer with inference hooks `[20:20]`

Inference hooks provide a pre-processing step before requests reach the model layer. By routing requests through an internal web hook, teams can perform real-time security validation (e.g., detecting PII or blocking unauthorized tool calls) on their own infrastructure.

### 5. Using OTEL for standardized AI agent tracing `[22:40]`

Leveraging the OpenTelemetry (OTEL) standard for agent workflows allows engineers to pipe traces directly into observability platforms like Sentry. This provides standardized, actionable alerts when agent behavior deviates from expected patterns in production.

### 6. Mitigating risk via ephemeral sandboxing and MCP `[15:40]`

Using MCP (Model Context Protocol) tunnels avoids sending tool traffic over the public internet, keeping agent execution within private infrastructure. Coupling this with self-hosted, isolated sandboxes prevents agents from exfiltrating environment variables or secrets during runtime errors.

## Technical Concepts & Tools Mentioned

- Claude 3.5 Sonnet
- Model Context Protocol (MCP)
- Nvidia OpenShell
- OpenTelemetry (OTEL)
- Cloud Managed Agents
- Anthropic Agent SDK

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:49` | **Sociological definition of trust** | Defining trust in the context of systems that cannot be fully monitored by a human operator. |
| `13:30` | **Alignment as integrity and benevolence** | Breakdown of model trust into ability, benevolence, and integrity to ensure alignment with user goals. |
| `16:30` | **Base and Ceiling policy architecture** | Detailed explanation of using YAML-based policies to constrain agent access dynamically. |
| `20:10` | **Inference hooks implementation** | Using web hooks to validate requests on internal infra before they reach the inference provider. |
| `23:30` | **Reducing blast radius** | Strategies for interrupting complex multi-agent flows and revoking access instantly during an incident. |

## Actionable Takeaways for AI Engineers

- Replace manual human 'allow' buttons with automated, policy-driven tool-call approval mechanisms.
- Implement an automated pruning script that revokes unused agent permissions to force adherence to the principle of least privilege.
- Use OTEL instrumentation to monitor agent traces, ensuring you have clear audit logs for post-incident analysis.
- Adopt a 'base-ceiling' YAML policy architecture to define explicit boundaries for what agents are allowed to access.
- Utilize MCP tunnels to prevent sensitive tool communication from ever touching the public internet.

## Transcript Review Notes

Keynote presentation covering architectural patterns for building secure, trustworthy agentic workflows. Focuses on balancing agent utility with robust, policy-based guardrails.
