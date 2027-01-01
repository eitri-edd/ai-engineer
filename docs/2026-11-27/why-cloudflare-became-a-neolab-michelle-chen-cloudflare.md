---
title: Why Cloudflare Became a Neolab — Michelle Chen, Cloudflare
video_id: cYcYfM9Mvwo
url: https://www.youtube.com/watch?v=cYcYfM9Mvwo
published_at: '2026-11-27T14:00:04+00:00'
published_date: '2026-11-27'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Michelle Chan (Group Product Manager, Cloudflare)
tags:
- agentic-workflows
- edge-computing
- latency-optimization
- model-distillation
- system-1-models
tldr: Cloudflare transitioned into an AI 'neolab' by identifying that edge infrastructure is uniquely
  suited for 'System 1' decision-making models. By pairing these fast, low-latency models with traditional
  'System 2' LLMs, developers can drastically reduce cost and latency while improving agentic workflows.
learning_points_preview:
- System 1 vs System 2 Model Paradigm
- Infrastructure/Model Latency Hypothesis
- Optimizing Agentic Tool Use
- Bridging Unstructured Data with Extraction Models
concepts_and_tools:
- Workers AI
- Durable Objects
- Cliff (System 1 model)
- Cleric (Extraction model)
- Jeff (System 1 paradigm)
- Auto-regressive LLMs
- R2 Object Storage
- D1 Database
thumbnail: https://i.ytimg.com/vi/cYcYfM9Mvwo/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:04:31.564547+00:00'
---

# Why Cloudflare Became a Neolab — Michelle Chen, Cloudflare

> **Watch on YouTube:** [https://www.youtube.com/watch?v=cYcYfM9Mvwo](https://www.youtube.com/watch?v=cYcYfM9Mvwo)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-27
> **Speakers:** Michelle Chan (Group Product Manager, Cloudflare)

## TL;DR

Cloudflare transitioned into an AI 'neolab' by identifying that edge infrastructure is uniquely suited for 'System 1' decision-making models. By pairing these fast, low-latency models with traditional 'System 2' LLMs, developers can drastically reduce cost and latency while improving agentic workflows.

## Key Learning Points

### 1. System 1 vs System 2 Model Paradigm `[07:15]`

System 1 models perform a single forward pass for rapid decision-making, in contrast to auto-regressive System 2 LLMs that are expensive and slow. Integrating both allows for a tiered architecture where simple tasks are offloaded from heavy, costly LLMs.

### 2. Infrastructure/Model Latency Hypothesis `[05:30]`

Initial assumptions that models would get smaller were proven wrong by the scaling laws pushing toward multi-trillion parameter models. However, the emergence of high-speed System 1 models has made network latency relevant again for real-time edge inference.

### 3. Optimizing Agentic Tool Use `[12:45]`

Agents often blow up context windows by passing 40+ tools to an LLM repeatedly. Using a smaller 'extraction' or 'decision' model to prune tool lists or extract specific structured values from unstructured logs significantly reduces token count and latency.

### 4. Bridging Unstructured Data with Extraction Models `[09:30]`

Unstructured input (emails, slack messages, logs) often causes issues for LLMs expecting structured data. Custom extraction models (e.g., 'Cleric') normalize this into typed JSON objects, enabling agents to act programmatically without human-in-the-loop intervention.

### 5. Cost-Benefit of Tiered AI Architectures `[15:20]`

Demonstrated benchmark: using a System 1/System 2 hybrid approach reduced LLM calls from 6 to 1 and decreased token usage by 94% compared to a pure LLM approach, while achieving the same task accuracy.

## Technical Concepts & Tools Mentioned

- Workers AI
- Durable Objects
- Cliff (System 1 model)
- Cleric (Extraction model)
- Jeff (System 1 paradigm)
- Auto-regressive LLMs
- R2 Object Storage
- D1 Database

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:45` | **Cloudflare Compute Evolution** | Evolution from CDN to serverless functions (Workers) and stateful compute (Durable Objects). |
| `05:10` | **The Shift to AI** | Explaining the 2023 shift to GPU-enabled edge infrastructure and the subsequent pivot to serving large models. |
| `07:30` | **System 1 Model Introduction** | Defining the 'East Wind' moment: why System 1 models are necessary to complement LLMs. |
| `13:00` | **Live Demo: CI Build Triage** | Side-by-side comparison of pure LLM workflow vs. System 1 + LLM hybrid workflow. |
| `16:15` | **Building Forward** | Encouraging engineers to build autonomously using the new decision and extraction model paradigms. |

## Actionable Takeaways for AI Engineers

- Offload task-routing and extraction logic to specialized, smaller models to save on token costs and latency.
- Do not pass full context or complete tool lists to your LLM; use a pre-processing step to prune relevant information.
- Treat agents as stateful objects using persistent storage (Durable Objects) to allow them to sleep and resume without re-running full chains.
- Adopt a tiered strategy where simple decisions are made instantly at the edge and heavy reasoning is reserved for complex tasks.

## Transcript Review Notes

Keynote presentation delivered at the AI Engineer Code Summit. The talk balances corporate history/product philosophy with practical architectural advice for AI agents.
