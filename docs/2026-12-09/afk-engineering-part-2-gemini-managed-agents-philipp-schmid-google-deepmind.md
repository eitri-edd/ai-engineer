---
title: 'AFK Engineering (Part 2): Gemini Managed Agents — Philipp Schmid, Google DeepMind'
video_id: 8y9S9nh60zQ
url: https://www.youtube.com/watch?v=8y9S9nh60zQ
published_at: '2026-12-09T17:00:00+00:00'
published_date: '2026-12-09'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Philipp Schmid (Google DeepMind)
tags:
- agentic-workflows
- gemini-api
- mcp
- sandbox
- security
tldr: Gemini Managed Agents provide a serverless remote execution environment that separates model context
  from compute state, allowing developers to build secure, tool-use capable agents without managing infrastructure.
  The platform introduces a secure credentials API that uses an egress proxy to keep sensitive tokens
  out of the sandbox, effectively preventing credential exfiltration through prompt injection.
learning_points_preview:
- Decoupling Interaction State from Machine State
- Secure Credential Handling via Egress Proxying
- Ephemeral Serverless Sandboxing for Agents
- Credential Rotation without Environment Updates
concepts_and_tools:
- Gemini Managed Agents
- Anti-gravity IDE
- Model Context Protocol (MCP)
- Gemini 4 Carbon
- Egress Proxy
- OAuth
- Ubuntu Sandbox
thumbnail: https://i.ytimg.com/vi/8y9S9nh60zQ/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2026-12-29T08:21:43.725810+00:00'
---

# AFK Engineering (Part 2): Gemini Managed Agents — Philipp Schmid, Google DeepMind

> **Watch on YouTube:** [https://www.youtube.com/watch?v=8y9S9nh60zQ](https://www.youtube.com/watch?v=8y9S9nh60zQ)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-12-09
> **Speakers:** Philipp Schmid (Google DeepMind)

## TL;DR

Gemini Managed Agents provide a serverless remote execution environment that separates model context from compute state, allowing developers to build secure, tool-use capable agents without managing infrastructure. The platform introduces a secure credentials API that uses an egress proxy to keep sensitive tokens out of the sandbox, effectively preventing credential exfiltration through prompt injection.

## Key Learning Points

### 1. Decoupling Interaction State from Machine State `[07:10]`

Gemini Managed Agents utilize a two-tier state architecture: the interaction state (model context) and the machine state (sandbox filesystem/environment). This separation allows multiple agents or sub-agents to persist and share environmental context (files, installed packages) across different API calls without binding that state to a single ephemeral request.

### 2. Secure Credential Handling via Egress Proxying `[29:40]`

To prevent prompt injection from exfiltrating sensitive keys, the platform uses an egress proxy. Developers store credentials in the API rather than the sandbox; the proxy intercepts outgoing requests from the MCP tools, swaps placeholder values for real credentials, and only forwards them to pre-authorized domains.

### 3. Ephemeral Serverless Sandboxing for Agents `[05:20]`

The managed agent environment provides an Ubuntu-based 4-vCPU, 16GB RAM sandbox that spins up only during the agent's execution loop. It supports native file system operations, automatic context compaction when tokens exceed limits, and seamless integration with existing local agent skills and system instructions.

### 4. Credential Rotation without Environment Updates `[31:10]`

Because agents interact with dummy or reference values managed by the platform proxy, developers can rotate underlying tokens or OAuth secrets in the backend without modifying the agent's code, system instructions, or local environment files.

### 5. MCP Integration with Managed Environments `[34:10]`

Managed agents treat MCP (Model Context Protocol) servers as first-class citizens. By combining the Credentials API with MCP tools, the agent can invoke remote services like GitHub or Slack securely, ensuring that the model receives tool outputs without ever seeing the authentication headers.

## Technical Concepts & Tools Mentioned

- Gemini Managed Agents
- Anti-gravity IDE
- Model Context Protocol (MCP)
- Gemini 4 Carbon
- Egress Proxy
- OAuth
- Ubuntu Sandbox

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `00:20` | **Gemini Managed Agents Overview** | Introduction to the managed agent harness and its role as a secure, remote execution environment. |
| `05:15` | **Sandbox Architecture** | Details on the 4-vCPU/16GB RAM serverless sandbox and the agent execution loop. |
| `06:05` | **Programmatic Agent Definition** | Code walk-through for defining an agent, configuring the model, and environment requirements via the API. |
| `29:10` | **Secure Credential API** | Deep dive into preventing prompt injection by proxying network traffic and masking credentials. |
| `34:00` | **GitHub OAuth Workflow** | Demonstrating the full flow from user sign-in to secure tool invocation via the egress proxy. |

## Actionable Takeaways for AI Engineers

- Never store API keys or OAuth tokens directly in local agent files or sandbox environments to avoid exfiltration.
- Use the Managed Agents Credentials API to assign domain-specific allow-lists to your secrets, limiting the potential blast radius of a compromised agent.
- Use the Environment API to scaffold your sandbox with necessary artifacts and skills before triggering the agentic loop.
- Leverage the separation of machine state (persistent) and interaction state (ephemeral) to maintain complex project workspaces across multiple model calls.

## Transcript Review Notes

Workshop/demo format. Focuses heavily on the practical application of building secure agents using Google's proprietary 'anti-gravity' agent harness and the new Managed Agents API.
