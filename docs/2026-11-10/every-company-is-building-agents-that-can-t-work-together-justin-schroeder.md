---
title: Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents
video_id: 3Krz7Rdd4JI
url: https://www.youtube.com/watch?v=3Krz7Rdd4JI
published_at: '2026-11-10T20:00:31+00:00'
published_date: '2026-11-10'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Justin Stryder
tags:
- agent-architecture
- composability
- llm-ops
- standardization
- trust-and-safety
tldr: The talk critiques the current trend of building monolithic, over-privileged AI agents and proposes
  a 'Standard Agent Specification' to promote composability, portability, and trust. By treating agents
  as domain-specific, deterministic harnesses rather than generic models, engineers can build interoperable
  systems that safely execute business-critical processes.
learning_points_preview:
- Agents as Deterministic Harnesses
- The Triple Requirement for Business Agents
- Standardizing Agent Runtime Contracts
- Efficacy via Model-Agent Coupling
concepts_and_tools:
- Standard Agent Specification
- Model Context Protocol (MCP)
- DeepSeek V4.1 Flash
- Cloudflare Durable Objects
- TypeScript
- Jepa
- TypeSafe AI
thumbnail: https://i.ytimg.com/vi/3Krz7Rdd4JI/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:07:07.139959+00:00'
---

# Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents

> **Watch on YouTube:** [https://www.youtube.com/watch?v=3Krz7Rdd4JI](https://www.youtube.com/watch?v=3Krz7Rdd4JI)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-10
> **Speakers:** Justin Stryder

## TL;DR

The talk critiques the current trend of building monolithic, over-privileged AI agents and proposes a 'Standard Agent Specification' to promote composability, portability, and trust. By treating agents as domain-specific, deterministic harnesses rather than generic models, engineers can build interoperable systems that safely execute business-critical processes.

## Key Learning Points

### 1. Agents as Deterministic Harnesses `[14:15]`

Stryder defines an agent as software that harnesses non-deterministic model outputs to achieve a goal. By focusing on the 'harness'—the code that enforces guardrails, manages state, and defines tool usage—developers can treat the LLM as a modular component within a strictly controlled execution environment.

### 2. The Triple Requirement for Business Agents `[02:30]`

Organizations prioritize integration (embedding AI into proprietary workflows), trust (restricting agents to prevent unauthorized actions like email or web browsing), and efficiency (using smaller, specialized models like DeepSeek V4.1 Flash for specific tasks rather than one massive, generic model).

### 3. Standardizing Agent Runtime Contracts `[10:15]`

The proposed spec moves beyond tool distribution (like MCP) to define how an agent runtime manages state, tool execution, file access, and multi-turn loops. This enables portability, allowing the same agent definition to run across different infrastructure providers consistently.

### 4. Efficacy via Model-Agent Coupling `[06:45]`

Instead of a generic agent, developers should pin specific models to specific tasks. Small models fine-tuned or prompted for a narrow domain (e.g., warranty claims) often outperform large models on benchmark success rates for that specific task, while being significantly cheaper and easier to eval.

### 5. Composition via Parent-Child Hooks `[22:15]`

The specification supports hierarchical agent composition. Child agents can be installed into a parent agent's context, automatically exposing their capabilities and modifying the parent's available toolset without manual reconfiguration of the parent's system prompt.

## Technical Concepts & Tools Mentioned

- Standard Agent Specification
- Model Context Protocol (MCP)
- DeepSeek V4.1 Flash
- Cloudflare Durable Objects
- TypeScript
- Jepa
- TypeSafe AI

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:15` | **The Failure of Generic Agents** | Discussion on why businesses reject generic 'chatbots' for critical processes. |
| `09:40` | **Introduction of Standard Agent Spec** | Official announcement of the open-source specification for agent portability. |
| `15:20` | **Architectural Components** | Breakdown of the core spec: models, prompts, tools, sub-agents, and hooks. |
| `26:30` | **Live Demo: Warranty Claim Agent** | Using an LLM to generate a custom agent based on a PDF business requirement. |

## Actionable Takeaways for AI Engineers

- Decompose complex business workflows into multiple, single-purpose sub-agents rather than one monolithic agent.
- Pin specific models to specific agents to ensure predictable performance and lower costs; avoid swapping models dynamically without re-evaluation.
- Adopt the Standard Agent Specification to ensure your agent definitions are portable and can be easily composed into larger systems.
- Use TypeScript-based harness logic to allow agents to generate and execute their own specialized tool code safely.

## Transcript Review Notes

Keynote-style presentation and live demo introducing a new open-source standard for building and running interoperable AI agents.
