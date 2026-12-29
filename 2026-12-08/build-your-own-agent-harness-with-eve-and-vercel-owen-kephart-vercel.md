---
title: Build Your Own Agent Harness with eve and Vercel — Owen Kephart, Vercel
video_id: 8ySD9XA19_Y
url: https://www.youtube.com/watch?v=8ySD9XA19_Y
published_at: '2026-12-08T20:00:00+00:00'
published_date: '2026-12-08'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Owen Kephart (Vercel)
tags:
- agents
- architecture
- llm-ops
- production-engineering
- vercel
tldr: This talk introduces 'Eve', a framework for building production-grade AI agents, focusing on the
  transition from local scripts to scalable, multi-user infrastructure. It emphasizes architectural patterns
  like durable execution, credential isolation via sandboxing, and separating the 'brain' (LLM orchestration)
  from the 'hands' (code/tool execution).
learning_points_preview:
- 'Architectural pattern: Durable agent execution using serverless'
- Separating agent 'brain' from execution 'hands'
- Handling multi-tenant permissions securely
- The risk of 'over-contextualization' with excessive tools
concepts_and_tools:
- Eve (Vercel)
- Vercel AI SDK
- OpenAI GPT-4o
- Slack Block Kit
- Oauth
- Serverless functions
thumbnail: https://i.ytimg.com/vi/8ySD9XA19_Y/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2026-12-29T08:23:38.624533+00:00'
---

# Build Your Own Agent Harness with eve and Vercel — Owen Kephart, Vercel

> **Watch on YouTube:** [https://www.youtube.com/watch?v=8ySD9XA19_Y](https://www.youtube.com/watch?v=8ySD9XA19_Y)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-12-08
> **Speakers:** Owen Kephart (Vercel)

## TL;DR

This talk introduces 'Eve', a framework for building production-grade AI agents, focusing on the transition from local scripts to scalable, multi-user infrastructure. It emphasizes architectural patterns like durable execution, credential isolation via sandboxing, and separating the 'brain' (LLM orchestration) from the 'hands' (code/tool execution).

## Key Learning Points

### 1. Architectural pattern: Durable agent execution using serverless `[17:15]`

To move beyond local development, agents should be modeled as persistent event logs on durable storage rather than always-on VMs. This enables the system to spin down and release compute resources while waiting for user interaction (e.g., waiting for approvals), resuming state from the last checkpoint upon activity.

### 2. Separating agent 'brain' from execution 'hands' `[19:15]`

Do not run LLM orchestration and sensitive tools in the same environment. The 'brain' (orchestration process) handles credentials and logic, while the 'hands' (sandbox) execute code. This prevents the model from accidentally leaking or misusing credentials if it produces unsafe code, especially since models are highly persistent.

### 3. Handling multi-tenant permissions securely `[14:20]`

Avoid using a single global service account for agent tools. Instead, bind Oauth-based credentials to the specific user interacting with the agent thread. The framework should ensure that the agent context is aware of the requesting user's identity, requiring individual authentication for restricted tools.

### 4. The risk of 'over-contextualization' with excessive tools `[21:30]`

Adding too many tools to an agent's harness degrades response quality because the model's available context window is flooded with irrelevant function definitions. Engineering agents requires careful pruning and modularity to ensure the agent maintains high accuracy for its specific domains.

### 5. Implementing rigorous agent evals `[22:15]`

Production-grade agents require more than unit tests. Use LLM-as-a-judge to evaluate specific agent trajectories and ensure they follow correct tool-calling paths. This helps prevent 'skill drift' when new capabilities are added to the agent's repository.

## Technical Concepts & Tools Mentioned

- Eve (Vercel)
- Vercel AI SDK
- OpenAI GPT-4o
- Slack Block Kit
- Oauth
- Serverless functions

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `04:30` | **The agent loop** | Core architectural definition of an agent as a simple while-loop combined with tools and instructions. |
| `07:30` | **Handling Slack integration** | Discussion on managing Slack interfaces, permissions, and avoiding 'ambient' noise from bot replies. |
| `13:30` | **Permission management** | The trade-off between giving agents broad access vs. user-scoped OAuth permissions. |
| `17:00` | **Serverless execution models** | Why persistent VMs fail at scale and how durable workflows enable cost-effective, crash-resistant agents. |
| `21:30` | **Scaling agent codebases** | Managing non-deterministic behavior and quality degradation when increasing tool counts. |

## Actionable Takeaways for AI Engineers

- Implement tool-use with explicit human-in-the-loop approval policies for any destructive or sensitive actions.
- Adopt a proxy API pattern for external tool calls so that credentials are injected at the proxy layer, never reaching the LLM-run sandbox directly.
- Use durable workflow SDKs to manage state so that individual agent steps can crash and retry without losing the entire conversation history.
- Limit the number of tools available in the system prompt to maintain LLM performance and reasoning clarity.

## Transcript Review Notes

Technical talk and live coding demo focusing on the Vercel 'Eve' agent framework and best practices for moving local prototypes to production environments.
