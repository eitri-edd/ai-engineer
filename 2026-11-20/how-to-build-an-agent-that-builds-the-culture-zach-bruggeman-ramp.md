---
title: How to build an agent that builds the culture — Zach Bruggeman, Ramp
video_id: MDI81OaZAD4
url: https://www.youtube.com/watch?v=MDI81OaZAD4
published_at: '2026-11-20T20:00:36+00:00'
published_date: '2026-11-20'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Zach Bruggeman (Engineer at Ramp)
tags:
- coding-agents
- collaboration
- developer-productivity
- engineering-culture
- knowledge-management
tldr: At Ramp, the 'Inspect' coding agent is more than a technical tool; it is a cultural artifact that
  enables company-wide knowledge sharing and eliminates information silos. By keeping agent sessions public
  and collaborative by default, Ramp has scaled engineering productivity and accelerated the adoption
  of best practices without formal training mandates.
learning_points_preview:
- Standardize development environments to kill information silos
- Default to public sessions to enable peer learning
- Agents as transparent, shareable artifacts
- Iterative feedback loops for agent capabilities
concepts_and_tools:
- Inspect
- Slack
- Linear
- DataDog
- Cloudflare Workers
- Hotel telemetry library
thumbnail: https://i.ytimg.com/vi/MDI81OaZAD4/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:05:18.020933+00:00'
---

# How to build an agent that builds the culture — Zach Bruggeman, Ramp

> **Watch on YouTube:** [https://www.youtube.com/watch?v=MDI81OaZAD4](https://www.youtube.com/watch?v=MDI81OaZAD4)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-20
> **Speakers:** Zach Bruggeman (Engineer at Ramp)

## TL;DR

At Ramp, the 'Inspect' coding agent is more than a technical tool; it is a cultural artifact that enables company-wide knowledge sharing and eliminates information silos. By keeping agent sessions public and collaborative by default, Ramp has scaled engineering productivity and accelerated the adoption of best practices without formal training mandates.

## Key Learning Points

### 1. Standardize development environments to kill information silos `[02:10]`

Ramp moved away from individual, fragmented developer setups toward a unified 'Inspect' base. This removes the maintenance tax of individual configurations and ensures that improvements to workflows propagate instantly across the entire organization, keeping everyone on the same technical baseline.

### 2. Default to public sessions to enable peer learning `[04:20]`

By making all agentic coding sessions visible to the whole company, engineers naturally learn prompting strategies and problem-solving patterns from colleagues. This 'learn-by-watching' culture effectively crowdsources internal documentation and best practices without needing formal, synchronous training.

### 3. Agents as transparent, shareable artifacts `[06:20]`

Every agent session acts as a living document. Instead of just sharing code diffs, engineers share the full conversation, tool usage, and verification evidence (e.g., browser screenshots or video recordings), which builds trust and accountability during code reviews.

### 4. Iterative feedback loops for agent capabilities `[05:00]`

Observing how engineers use the agent in the wild creates a self-sustaining feedback loop. When the development team sees unexpected usage patterns, it directly informs the creation of new native primitives or the integration of missing data/tooling, making the product better for everyone.

### 5. Democratizing tool building through modular triggers `[11:40]`

By exposing automation triggers (e.g., when a pull request opens), Ramp allowed engineers outside the core 'Inspect' team to build extensions like 'Review Buddy.' This prevented the tool from stagnating and pushed the core platform to evolve faster by demonstrating new, unexpected use cases.

## Technical Concepts & Tools Mentioned

- Inspect
- Slack
- Linear
- DataDog
- Cloudflare Workers
- Hotel telemetry library

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `00:20` | **The Inspect Agent** | Introduction to Inspect, Ramp's internal multiplayer coding agent that integrates with Slack and Linear. |
| `02:10` | **Cultural Shift through Tooling** | Discussion on how individual agent setups create technical debt and how a unified platform solves this. |
| `04:21` | **Working in Public** | The organizational benefits of making agent sessions visible to all employees by default. |
| `07:05` | **Debugging with Agents** | A case study where Inspect debugged its own telemetry instrumentation issues, demonstrating trust-building through public collaboration. |
| `11:35` | **Peer-Led Feature Evolution** | How engineers built the Review Buddy agent on top of Inspect without waiting for management permission. |

## Actionable Takeaways for AI Engineers

- Adopt a 'public-by-default' policy for agent sessions to facilitate organic knowledge sharing.
- Invest in creating shareable session artifacts (e.g., full chat logs and visual verification) instead of just relying on git diffs for reviews.
- Expose agent hooks to your internal teams so they can build custom extensions on top of your central agentic platform.
- Stop mandating specific AI workflows; instead, build a 'solid baseline' tool that is so helpful that adoption becomes the path of least resistance.

## Transcript Review Notes

A high-energy, cultural-focused engineering talk. The speaker emphasizes organizational psychology and the social mechanics of tool adoption over raw model performance or low-level technical architecture.
