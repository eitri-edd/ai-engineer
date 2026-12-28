---
title: Keep the Harness, Own Your Inference — Francisco Javier Arceo, Baseten
video_id: 8qaJcrhTraA
url: https://www.youtube.com/watch?v=8qaJcrhTraA
published_at: '2026-12-13T14:00:29+00:00'
published_date: '2026-12-13'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Francisco Javier Arceo — Forward Deployed Engineer (FDE) at Baseten, vLLM Agentic API maintainer (formerly
  Red Hat)
tags:
- agentic-apis
- coding-agents
- context-engineering
- inference-serving
- open-weights
- vllm
tldr: Coding harnesses like Codex and Claude Code rely on increasingly complex, opaque server-side runtimes
  that manage state, compaction, retrieval, and tool execution—not just raw token generation. Francisco
  Javier Arceo introduces vLLM Agentic API, an open-source middleware layer supporting both OpenAI Responses
  and Anthropic Messages contracts, so engineers can keep their preferred harnesses while owning open-weight
  inference, state persistence, and disaggregated serving via vLLM, SGLang, Dynamo, and llm-d.
learning_points_preview:
- Stateful APIs and marginal turns split the agent loop
- The Responses API has evolved into a full server-side runtime
- Normalize OpenAI and Anthropic contracts with persistent state
- Server-side RAG matches closed APIs on retrieval benchmarks
concepts_and_tools:
- vLLM Agentic API
- vLLM
- SGLang
- Dynamo
- llm-d
- Ollama
- Codex
- Claude Code
- OpenAI Responses API
- Anthropic Messages API
- Messages threads
- Conversations API
thumbnail: https://i1.ytimg.com/vi/8qaJcrhTraA/hqdefault.jpg
reading_time_minutes: 7
model: gemini-helium
method: gemini-youtube-transcript
summarized_at: '2026-12-28T08:20:18.558278+00:00'
---

# Keep the Harness, Own Your Inference — Francisco Javier Arceo, Baseten

> **Watch on YouTube:** [https://www.youtube.com/watch?v=8qaJcrhTraA](https://www.youtube.com/watch?v=8qaJcrhTraA)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-12-13
> **Speakers:** Francisco Javier Arceo — Forward Deployed Engineer (FDE) at Baseten, vLLM Agentic API maintainer (formerly Red Hat)

## TL;DR

Coding harnesses like Codex and Claude Code rely on increasingly complex, opaque server-side runtimes that manage state, compaction, retrieval, and tool execution—not just raw token generation. Francisco Javier Arceo introduces vLLM Agentic API, an open-source middleware layer supporting both OpenAI Responses and Anthropic Messages contracts, so engineers can keep their preferred harnesses while owning open-weight inference, state persistence, and disaggregated serving via vLLM, SGLang, Dynamo, and llm-d.

## Key Learning Points

### 1. Stateful APIs and marginal turns split the agent loop `[02:31]`

Modern coding harnesses communicate with model servers over stateful protocols like OpenAI's Responses API (over WebSockets) and Anthropic's Messages threads, sending only the marginal turn payload rather than resending the entire conversation history each step. Passing a response ID lets the server rehydrate state, drastically lowering network overhead while giving the inference engine clean prefix hints for KV/prompt caching. The resulting agent loop spans two runtimes: client-side tool execution (e.g., local file edits and bash commands) and server-side tool execution.

### 2. The Responses API has evolved into a full server-side runtime `[10:26]`

Behind a single Responses endpoint sit multiple tightly coupled subsystems: Conversations API (branching and chaining), Compaction API (auto-compaction creating a new compact ID), Files and Vector Stores APIs (server-side chunking, embedding, hybrid keyword+vector search, and reranking), Shell tool (sandboxed code execution), Skills and Containers APIs (uploading markdown skills and dependencies to managed environments), image generation, and Memory (startup file search over past conversations). Replicating these primitives in the open is essential for observability, sandboxing/guardrails (such as NVIDIA OpenShell), and failure-mode debugging.

### 3. Normalize OpenAI and Anthropic contracts with persistent state `[20:29]`

vLLM Agentic API sits between client harnesses (Codex CLI/desktop, Claude Code) and open-source inference backends (vLLM, SGLang, Dynamo, llm-d, with Ollama planned) to expose unified OpenAI Responses and Anthropic Messages interfaces. State rehydration is backed by SQLite for local single-machine runs or Postgres for distributed, multi-tenant, shardable deployments. The team is also collaborating with the vLLM core community on a Rust frontend so this gateway can collapse into a single hop without extra network latency.

### 4. Server-side RAG matches closed APIs on retrieval benchmarks `[22:26]`

Exposing OpenAI's file_search tool backed by Milvus removes client-side chunking, embedding, and hybrid retrieval boilerplate; clients simply upload documents to a vector store and tune max results or reranking parameters. In empirical evaluations across NFCorpus, SciFact, and ArguAna (plus a citation demo over Tibshirani and Hastie's elastic net and glmnet papers), the open-source default configuration achieved retrieval performance comparable to OpenAI's implementation while returning structured file_citation annotations.

### 5. Compaction must preserve task state while retaining audit logs `[28:12]`

When long-running coding sessions saturate context, server-side auto-compaction summarizes history into a new compact ID, an approach frontier labs increasingly optimize directly via RL (and Hugging Face has begun offering LoRA modifiers targeting specific harnesses). Effective compaction preserves the active task, constraints, unfinished work, retrieved source documents, and tool call executions while compressing superfluous logs. Crucially, vLLM Agentic API retains the full uncompacted execution history on the server for enterprise auditability, traceability, and multi-bot collaboration.

### 6. Disaggregate CPU-bound agentic orchestration from GPU inference `[30:02]`

In a Kubernetes fleet, keeping state rehydration and server-side tool loops on GPU nodes wastes expensive accelerator cycles because those workloads are purely CPU-bound. Using llm-d's endpoint picker and proxy, vLLM Agentic API executes state hydration and tool calling on CPU pods, then routes inference to dedicated vLLM prefill pods (maximizing KV cache reuse) and decode pods. This disaggregated serving layout mirrors real production bottlenecks in long-horizon agent loops.

### 7. Open-weight coding fixes work end-to-end with local hardware `[25:24]`

Demonstrating both Claude Code and Codex CLI against vLLM running a Qwen model on a 128 GB unified-memory DGX Spark, the server successfully handled web search via you.com for post-cutoff queries (GPT-5.6) as well as a multi-turn Codex bug fix on penalty.py (correcting a flipped L1/L2 elastic net penalty term without modifying tests). Arceo notes that robust token and function-call parsing remain some of the hardest engineering problems maintained by the vLLM community, while a live remote Codex demo ran over WebSockets against the Spark box back in New Jersey.

### 8. Agent swarms rely on prefix-cache branching and shared checkpoints `[32:26]`

Frontier efforts are shifting from single local harnesses to cloud agent swarms—illustrated by OpenAI's reported massive server-side compute run on a Navier-Stokes candidate solution and community patterns like spinning up thousands of Cloudflare workers in OpenClaw. These fleets combine Containers and Skills APIs with periodic synchronization to divide, explore, and merge work. Starting branched agents from shared, cached checkpoints lets teams reuse KV cache prefixes across thousands of parallel trajectories, substantially reducing compute waste and cold-start latency.

## Technical Concepts & Tools Mentioned

- vLLM Agentic API
- vLLM
- SGLang
- Dynamo
- llm-d
- Ollama
- Codex
- Claude Code
- OpenAI Responses API
- Anthropic Messages API
- Messages threads
- Conversations API
- Compaction API
- Files API
- Vector Stores API
- Skills API
- Containers API
- NVIDIA OpenShell
- Milvus
- SQLite
- PostgreSQL
- Kubernetes
- DGX Spark
- Qwen
- you.com
- LoRA
- OpenClaw
- Cloudflare Workers
- NFCorpus
- SciFact
- ArguAna
- WebSockets
- KV caching
- disaggregated serving

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:55` | **The client and server agent loop** | Traces how Codex calls OpenAI's stateful Responses API over WebSockets, sending only marginal payloads per turn to optimize network efficiency and KV caching. |
| `07:07` | **Demo: server tools with Claude Code and vLLM** | Runs Claude Code against vLLM Agentic API on a 128 GB DGX Spark with you.com server-side web search to answer a post-cutoff question about GPT-5.6. |
| `10:26` | **Anatomy of the stateful Responses API** | Breaks down hidden server subsystems behind inference: Conversations, Compaction, Files/Vector Stores, Shell, Skills, Containers, and Memory. |
| `20:29` | **Dual API contracts and persistent state** | Shows how vLLM Agentic API normalizes OpenAI Responses and Anthropic Messages contracts over SQLite or Postgres and connects to vLLM, SGLang, Dynamo, and llm-d. |
| `22:26` | **File search and retrieval benchmarks** | Demonstrates Milvus-backed RAG with citations on elastic net papers and reports retrieval parity with OpenAI across NFCorpus, SciFact, and ArguAna. |
| `25:24` | **Fixing code with Codex and vLLM** | Walks through a recorded Codex session reproducing and fixing a flipped L1/L2 elastic net penalty bug in penalty.py using local vLLM inference. |
| `30:02` | **Kubernetes and disaggregated serving** | Explains separating CPU-bound state hydration and tool calling from GPU-bound prefill and decode pods using llm-d's endpoint picker and proxy. |
| `32:26` | **Scaling toward agent swarms** | Discusses branching sub-agents, server-side agent fleets, and reusing KV cache prefixes from shared checkpoints to cut swarm compute costs. |

## Actionable Takeaways for AI Engineers

- Route Codex or Claude Code to open-weight models via vLLM Agentic API instead of rebuilding harness UIs, using SQLite for local dev and Postgres for multi-tenant, auditable production state.
- Isolate state rehydration, compaction, retrieval, and server-side tool execution onto CPU nodes and use disaggregated prefill/decode routing (e.g., via llm-d) so GPU pods never sit idle waiting on CPU-bound agent logic.
- Offload RAG plumbing behind the Responses API file_search contract (e.g., backed by Milvus) and evaluate default hybrid search and reranking settings empirically against domain datasets like NFCorpus or SciFact.
- Design auto-compaction prompts and policies explicitly around what must survive (active task, constraints, unfinished work, retrieved docs, and tool calls) while archiving the full raw transcript server-side for debugging and traceability.
- Adopt stateful marginal-turn APIs and branch parallel sub-agents or swarms from shared checkpoints to maximize KV/prompt cache prefix reuse across long-running sessions.

## Transcript Review Notes

Technical conference talk with two recorded demos (Claude Code web search and Codex elastic-net bug fix) and a short live remote Codex CLI demo (~39 minutes, including brief audience Q&A at the end).
