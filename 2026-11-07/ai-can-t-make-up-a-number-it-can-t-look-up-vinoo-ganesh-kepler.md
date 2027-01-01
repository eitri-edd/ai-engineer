---
title: AI Can't Make Up a Number It Can't Look Up - Vinoo Ganesh, Kepler
video_id: RdQCY_-SXbA
url: https://www.youtube.com/watch?v=RdQCY_-SXbA
published_at: '2026-11-07T08:00:25+00:00'
published_date: '2026-11-07'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Vinoo Ganesh (CEO & Co-founder, Kepler)
tags:
- ai-agents
- infrastructure
- rag
- security
- verification
tldr: To move beyond 'hallucination' in high-stakes environments like finance, AI engineers must move
  from probabilistic generation to deterministic retrieval and computation. By decoupling planning from
  execution using pointer-based referencing, developers can ensure that models only output verified, source-grounded
  data.
learning_points_preview:
- Architectural separation of planning and computation
- Deterministic pointer de-referencing for grounding
- Failure modes in retrieval-augmented systems
- Wide-search strategy over depth-first exploration
concepts_and_tools:
- RAG
- BM25
- Cross-encoders
- Deterministic verification
- Pointer de-referencing
- 10k filings
- Terobubber
thumbnail: https://i.ytimg.com/vi/RdQCY_-SXbA/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:10:28.155797+00:00'
---

# AI Can't Make Up a Number It Can't Look Up - Vinoo Ganesh, Kepler

> **Watch on YouTube:** [https://www.youtube.com/watch?v=RdQCY_-SXbA](https://www.youtube.com/watch?v=RdQCY_-SXbA)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-07
> **Speakers:** Vinoo Ganesh (CEO & Co-founder, Kepler)

## TL;DR

To move beyond 'hallucination' in high-stakes environments like finance, AI engineers must move from probabilistic generation to deterministic retrieval and computation. By decoupling planning from execution using pointer-based referencing, developers can ensure that models only output verified, source-grounded data.

## Key Learning Points

### 1. Architectural separation of planning and computation `[06:14]`

Do not treat the LLM as the sole reasoning and execution engine. Instead, use the model as a 'smart analyst' that plans the steps, while delegating fact retrieval and arithmetic to deterministic tools (CPU cycles/code execution) that reference a structured data store.

### 2. Deterministic pointer de-referencing for grounding `[06:40]`

During pre-processing, ingest unstructured data into a structured store and assign unique identifiers (pointers) to specific facts or numbers. The LLM output generation is constrained such that it can only render a number if it successfully de-references a valid pointer in the database.

### 3. Failure modes in retrieval-augmented systems `[04:30]`

Three primary failure modes exist: (1) retrieving the wrong document, (2) extracting the wrong number from the right document, and (3) incorrect mental math. Standard RAG post-processing filters are insufficient; systems require deep integration of verification at the search and compute stages.

### 4. Wide-search strategy over depth-first exploration `[09:40]`

LLMs often struggle with broad information gathering because they are optimized for quick reward functions. Kepler uses a wide search strategy (n + BM25, followed by cross-encoder re-ranking) to gather up to 60 relevant document chunks before narrowing down to ensure comprehensive coverage.

### 5. Embedding security in multi-tenant RAG `[10:55]`

Security must be baked into the query layer, not added as a post-filter. Engineers should implement tenant-scoped retrievals, enforce document allow-lists, and validate authorization for every user session to prevent information leakage or cross-firm contamination.

### 6. Handling model output 'refusals' `[12:55]`

In high-stakes systems, it is better to have an explicit refusal than a hallucination. If a model cannot map its internal plan to a valid, verified pointer in the database, the system should trigger a hard refusal, which provides users with verifiable safety rather than probabilistic noise.

## Technical Concepts & Tools Mentioned

- RAG
- BM25
- Cross-encoders
- Deterministic verification
- Pointer de-referencing
- 10k filings
- Terobubber

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `04:20` | **The three points of failure in AI finance** | Categorizes errors into retrieval mistakes, extraction mistakes, and arithmetic errors. |
| `06:14` | **Kepler architecture: The pointer system** | Explains the shift from probabilistic output to pointer-based fact rendering. |
| `09:20` | **Wide vs. narrow search strategies** | Discusses why LLMs typically perform poor wide searches and how to fix it with RAG pipelines. |
| `10:30` | **Security and multi-tenancy** | Outlines critical security pitfalls like failing to filter tenant contexts. |
| `12:45` | **Verification metrics** | Discusses the reduction of hallucinations via forced pointer de-referencing. |

## Actionable Takeaways for AI Engineers

- Force your LLM to perform calculations via dedicated CPU code execution rather than chain-of-thought token generation.
- Map all ingested data to unique pointers in a database to ensure every claim can be traced to a specific source.
- Implement an 'output guardrail' that blocks any model-generated number that cannot be linked back to a verified database key.
- Use cross-encoder re-ranking on a wide initial search pool to improve fact retrieval precision.

## Transcript Review Notes

This is a technical deep-dive talk from an AI conference, focusing on the architectural patterns required to build verifiable, deterministic AI systems for high-stakes professional environments.
