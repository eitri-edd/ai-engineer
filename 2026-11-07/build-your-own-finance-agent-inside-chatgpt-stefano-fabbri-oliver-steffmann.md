---
title: Build Your Own Finance Agent Inside ChatGPT - Stefano Fabbri & Oliver Steffmann, OpenAI
video_id: ZJjRgvjhq3M
url: https://www.youtube.com/watch?v=ZJjRgvjhq3M
published_at: '2026-11-07T19:00:33+00:00'
published_date: '2026-11-07'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Stefano Fabbri (OpenAI, Applied AI Engineering)
- Oliver Steffmann (OpenAI, Applied AI Engineering)
- Dom (OpenAI, Applied AI Engineering)
tags:
- agents
- context-engineering
- evals
- financial-ai
- plugin-architecture
tldr: OpenAI's applied engineers demonstrate how to integrate domain-specific financial data and agentic
  workflows into ChatGPT and Codex. The talk emphasizes leveraging plugin architectures and goal-based
  optimization to build robust, enterprise-compliant AI applications that minimize bespoke development
  overhead.
learning_points_preview:
- Domain-Specific Data Ontologies for LLMs
- Strategy for Optimizing Inference Costs
- Orchestration through Multi-Agent Loops
- Compaction Mode for Long-Running Context
concepts_and_tools:
- Astra Model
- Luna Model
- Codex
- ChatGPT for Financial Services
- MCP (Model Context Protocol)
- Compaction Mode
- Goal Mode
thumbnail: https://i.ytimg.com/vi/ZJjRgvjhq3M/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:10:44.586323+00:00'
---

# Build Your Own Finance Agent Inside ChatGPT - Stefano Fabbri & Oliver Steffmann, OpenAI

> **Watch on YouTube:** [https://www.youtube.com/watch?v=ZJjRgvjhq3M](https://www.youtube.com/watch?v=ZJjRgvjhq3M)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-07
> **Speakers:** Stefano Fabbri (OpenAI, Applied AI Engineering), Oliver Steffmann (OpenAI, Applied AI Engineering), Dom (OpenAI, Applied AI Engineering)

## TL;DR

OpenAI's applied engineers demonstrate how to integrate domain-specific financial data and agentic workflows into ChatGPT and Codex. The talk emphasizes leveraging plugin architectures and goal-based optimization to build robust, enterprise-compliant AI applications that minimize bespoke development overhead.

## Key Learning Points

### 1. Domain-Specific Data Ontologies for LLMs `[08:40]`

Simply piping raw financial data into an LLM is insufficient. The speakers highlight the need for a 'data ontology' layer that pre-processes and structures inputs (e.g., 10-Ks, SEC filings) to explicitly map data fields to the model's expected consumption patterns, significantly improving extraction accuracy.

### 2. Strategy for Optimizing Inference Costs `[42:10]`

Instead of defaulting to top-tier models like Astra for every task, engineering teams should use them for complex orchestration and research while delegating sub-tasks to smaller, cheaper models (like Luna). The key is building granular, well-defined skills that provide sufficient context for smaller models to maintain 95% of performance.

### 3. Orchestration through Multi-Agent Loops `[69:00]`

Effective financial research agents utilize a 'planner-agent' to split queries, 'sub-agents' for parallel investigation, and a 'critique-agent' to detect conflicts. This dynamic feedback loop ensures high-quality reports and allows for the automation of complex validation tasks without manual intervention.

### 4. Compaction Mode for Long-Running Context `[78:30]`

For long-running tasks like replicating quantitative finance papers over several hours, 'compaction mode' is essential. It uses a secondary model to distill the context of a conversation dynamically, removing redundancy to maintain token efficiency and preventing context window overflows.

### 5. Enterprise-Grade Sandboxing in Codex `[89:00]`

To balance security with developer velocity, use the configuration-based security sandboxing in Codex. By defining TOML policies, administrators can restrict plugin access to specific URLs or sensitive internal directories, ensuring that agentic tool calls remain within approved enterprise boundaries.

## Technical Concepts & Tools Mentioned

- Astra Model
- Luna Model
- Codex
- ChatGPT for Financial Services
- MCP (Model Context Protocol)
- Compaction Mode
- Goal Mode

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `05:00` | **Platform Interfaces** | Overview of the three primary interfaces: ChatGPT, ChatGPT for Work, and Codex. |
| `36:30` | **Plugin Architecture** | Explanation of how skills, MCP servers, and UI components form a cohesive plugin ecosystem. |
| `69:40` | **Deep Research Orchestration** | Technical breakdown of building a multi-agent system for financial research. |
| `89:30` | **Governance Policies** | Security and compliance guardrails using custom configuration files. |

## Actionable Takeaways for AI Engineers

- Standardize on a 'plugin' architecture rather than one-off bespoke apps to ensure easier enterprise approval and reuse of core skills.
- Implement evaluations (evals) early by decomposing scoring (1-5) into simple 'yes/no' decision nodes to simplify agent performance tracking.
- Use 'Goal Mode' in Codex to allow agents to iteratively self-calibrate prompts based on quantitative performance metrics rather than manual prompting.
- Prioritize building shareable skill libraries that can serve as organizational baselines for recurring tasks like LBO modeling or portfolio attribution.

## Transcript Review Notes

A hands-on, two-hour workshop format led by OpenAI engineers for a financial services audience. It combines high-level product strategy with deep-dive architectural patterns for deploying agents in regulated environments.
