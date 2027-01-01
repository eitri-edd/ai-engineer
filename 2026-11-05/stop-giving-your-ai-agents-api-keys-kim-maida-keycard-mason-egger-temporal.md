---
title: Stop Giving Your AI Agents API Keys - Kim Maida, Keycard & Mason Egger, Temporal
video_id: YqJ4asgj1R8
url: https://www.youtube.com/watch?v=YqJ4asgj1R8
published_at: '2026-11-05T21:00:16+00:00'
published_date: '2026-11-05'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Kim Maida (Keycard)
- Mason Egger (Temporal)
tags:
- agent-security
- durable-execution
- mcp
- oauth
- observability
tldr: This talk explains how to secure and scale AI agents by replacing static API keys with identity-based
  token exchange and durable execution workflows. These patterns prevent credential leakage and ensure
  that long-running agentic processes can survive failures without losing state or re-executing expensive
  LLM calls.
learning_points_preview:
- Replace API keys with OAuth 2.0 Token Exchange
- Implementing identity chaining for downstream resource access
- Durable execution for agentic loops
- Intercepting tool calls for just-in-time authentication
concepts_and_tools:
- OAuth 2.0
- RFC 8693 (Token Exchange)
- Model Context Protocol (MCP)
- Temporal
- Keycard
- LangChain
thumbnail: https://i.ytimg.com/vi/YqJ4asgj1R8/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:11:50.143080+00:00'
---

# Stop Giving Your AI Agents API Keys - Kim Maida, Keycard & Mason Egger, Temporal

> **Watch on YouTube:** [https://www.youtube.com/watch?v=YqJ4asgj1R8](https://www.youtube.com/watch?v=YqJ4asgj1R8)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-05
> **Speakers:** Kim Maida (Keycard), Mason Egger (Temporal)

## TL;DR

This talk explains how to secure and scale AI agents by replacing static API keys with identity-based token exchange and durable execution workflows. These patterns prevent credential leakage and ensure that long-running agentic processes can survive failures without losing state or re-executing expensive LLM calls.

## Key Learning Points

### 1. Replace API keys with OAuth 2.0 Token Exchange `[02:00]`

Static API keys grant agents broad, permanent access. By implementing RFC 8693 (Token Exchange), engineers can delegate fine-grained, short-lived scopes to agents based on the specific identity of the user and the agent, significantly reducing the attack surface.

### 2. Implementing identity chaining for downstream resource access `[07:40]`

When an agent acts on behalf of a user, it receives a subject token that it can exchange for a resource-specific token. The downstream MCP server can perform a second exchange, effectively creating a verifiable audit trail that identifies both the agent and the human user who triggered the request.

### 3. Durable execution for agentic loops `[42:00]`

Agents are inherently distributed systems prone to failure. Temporal acts as a durable state machine that checkpointed the execution of an agentic loop, allowing the process to resume from the point of failure after a service or infrastructure crash without re-triggering LLM calls.

### 4. Intercepting tool calls for just-in-time authentication `[44:40]`

Instead of hardcoding credentials in agents, developers can use SDK interceptors to dynamically inject tokens before an activity execution. This pattern allows for secure, ephemeral credential management that remains decoupled from the agent's application code.

### 5. Protecting sensitive data in workflow event histories `[50:30]`

Sensitive tokens should not be stored in workflow event histories. The recommended approach is to use interceptors for just-in-time injection or implement payload encoders that encrypt data at rest within the workflow orchestration engine.

## Technical Concepts & Tools Mentioned

- OAuth 2.0
- RFC 8693 (Token Exchange)
- Model Context Protocol (MCP)
- Temporal
- Keycard
- LangChain

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:20` | **The problem with static API keys** | Discussion on why API keys are insecure for agents due to lack of identity attribution and unrestricted permissions. |
| `05:00` | **Token exchange architecture** | A breakdown of how authorization servers, agents, and MCP servers interact using token exchange to maintain security. |
| `32:00` | **Integrating human identity** | Demonstration of how agents can distinguish between autonomous actions and those performed on behalf of a human user. |
| `41:50` | **Durable execution with Temporal** | Explanation of how to make agent loops fault-tolerant by persisting state across infrastructure failures. |
| `47:00` | **Resuming workflows after crash** | Live demonstration of stopping a worker mid-execution and resuming it to show the recovery of the agent's state. |

## Actionable Takeaways for AI Engineers

- Stop embedding permanent API keys in agent config files; implement short-lived OAuth token exchange to delegate access.
- Adopt an MCP-based architecture to standardize how agents interact with tools and downstream APIs.
- Use durable execution frameworks (like Temporal) to manage long-running agent loops to avoid cost-intensive re-execution during failures.
- Encrypt workflow payloads or use interceptors to ensure sensitive identity tokens are never persisted in plain text within task logs.

## Transcript Review Notes

This is a technical workshop and demonstration, alternating between security architecture principles (Keycard) and workflow orchestration (Temporal).
