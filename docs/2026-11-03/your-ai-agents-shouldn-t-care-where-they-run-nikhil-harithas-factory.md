---
title: Your AI Agents Shouldn't Care Where They Run - Nikhil Harithas, Factory
video_id: XIHZpZtYCzo
url: https://www.youtube.com/watch?v=XIHZpZtYCzo
published_at: '2026-11-03T09:00:22+00:00'
published_date: '2026-11-03'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Nikhil Harithas (Lead for Developer Engineering, Factory)
tags:
- agents
- compute-abstraction
- enterprise-ai
- infrastructure
- security
tldr: Factory addresses enterprise constraints for autonomous agents by introducing an 'Open Computer'
  abstraction layer. This architecture decouples agent execution from infrastructure, allowing agents
  to run within a customer's VPC while maintaining full control over compute lifecycle, identity, and
  security.
learning_points_preview:
- Decoupling Control Plane from Compute Plane
- Egress-Only Communication Patterns
- Abstracting Compute Lifecycle with Drivers
- Snapshotting and Forking for Multi-Day Missions
concepts_and_tools:
- Open Computer (Project)
- Factory (Company)
- Droid (Agent)
- AWS EC2
- Kubernetes
- WebSockets
- AWS Bedrock
thumbnail: https://i.ytimg.com/vi/XIHZpZtYCzo/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:12:56.363290+00:00'
---

# Your AI Agents Shouldn't Care Where They Run - Nikhil Harithas, Factory

> **Watch on YouTube:** [https://www.youtube.com/watch?v=XIHZpZtYCzo](https://www.youtube.com/watch?v=XIHZpZtYCzo)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-03
> **Speakers:** Nikhil Harithas (Lead for Developer Engineering, Factory)

## TL;DR

Factory addresses enterprise constraints for autonomous agents by introducing an 'Open Computer' abstraction layer. This architecture decouples agent execution from infrastructure, allowing agents to run within a customer's VPC while maintaining full control over compute lifecycle, identity, and security.

## Key Learning Points

### 1. Decoupling Control Plane from Compute Plane `[05:15]`

To satisfy strict enterprise security requirements (like those at Blackstone), the architecture separates the agent's control plane (where logic resides) from the compute plane (where the agent executes). By using a relay and compute gateway, agents run exclusively within a customer's VPC, ensuring no inward ingress connections are required.

### 2. Egress-Only Communication Patterns `[07:15]`

To bypass strict enterprise firewall restrictions, the agent daemon establishes an outbound-only WebSocket connection to a relay. This design avoids the need for opening inbound ports in the customer's VPC, significantly reducing security friction during the procurement and deployment process.

### 3. Abstracting Compute Lifecycle with Drivers `[09:30]`

The 'Open Computer' project uses a driver-based architecture to standardize compute operations like start, pause, resume, and destroy. By defining a common spec, the system can seamlessly switch between EC2, Kubernetes, or microVM providers without changing the underlying agent logic.

### 4. Snapshotting and Forking for Multi-Day Missions `[11:20]`

Long-running autonomous agents often exceed provider-specific timeouts (e.g., microVM session caps). Snapshotting state allows the system to persist the agent's memory and environment, enabling it to resume or fork into sub-tasks, which is essential for multi-day mission-based engineering workflows.

### 5. Moving Beyond Temporary Identity Delegation `[03:45]`

The speaker argues that relying on user-impersonation tokens for agents is a temporary, unsustainable pattern. Instead, agents should be treated as formal, non-deterministic applications with their own scoped identities and compute environments managed via standardized infrastructure code.

## Technical Concepts & Tools Mentioned

- Open Computer (Project)
- Factory (Company)
- Droid (Agent)
- AWS EC2
- Kubernetes
- WebSockets
- AWS Bedrock

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:15` | **The Enterprise Problem** | Outlines the constraints of large financial institutions regarding agent compute and data security. |
| `05:15` | **The Architecture Pattern** | Explains the relationship between the compute gateway, relay, and the customer-hosted sandbox. |
| `07:15` | **Egress-Only Networking** | Details why the egress-only approach is critical for enterprise security compliance. |
| `09:30` | **Driver-based Abstractions** | Discusses how to implement drivers to normalize different compute environments. |
| `11:20` | **State Persistence** | Covers snapshotting and forking to handle long-running agent missions. |

## Actionable Takeaways for AI Engineers

- Implement an egress-only communication model (outbound WebSockets) to bypass firewall hurdles in enterprise environments.
- Adopt a driver-based architecture for your compute layer to ensure your agent stack remains platform-agnostic (K8s/EC2/GCloud).
- Treat agents as persistent applications with their own lifecycle rather than ad-hoc scripts using user-borrowed identity.
- Develop snapshotting mechanisms for agent state to support long-duration tasks and handle infrastructure-enforced session timeouts.

## Transcript Review Notes

This is a technical talk summarizing field experience from deploying autonomous coding agents in highly regulated environments. It focuses on infrastructure architecture and lifecycle management rather than model performance.
