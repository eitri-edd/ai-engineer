---
title: Claude Code Looked Right but Missed $800K - Natalia Connolly & Kevin Madura, AlixPartners
video_id: u7fsyrXsPBE
url: https://www.youtube.com/watch?v=u7fsyrXsPBE
published_at: '2026-11-08T18:00:08+00:00'
published_date: '2026-11-08'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Kevin Mendoza (AlixPartners)
- Natalia Connolly (AlixPartners)
tags:
- agentic-workflows
- data-engineering
- document-intelligence
- governance
- structured-extraction
tldr: This talk explores the challenges of deploying Claude Code for high-stakes procurement analysis
  in M&A scenarios. It emphasizes that relying on LLMs for raw extraction from unstructured documents
  is prone to failure, advocating for a 'structure-first' pipeline that normalizes data before agentic
  reasoning.
learning_points_preview:
- Prioritize structured data pipelines over naive RAG
- Handle multi-modal document elements explicitly
- Embed business logic into tool definitions, not just prompts
- Graceful failure via informative tool feedback
concepts_and_tools:
- Claude Code
- DS PI
- OCR
- Contract Lifecycle Management (CLM)
- SQL
- MCP
thumbnail: https://i.ytimg.com/vi/u7fsyrXsPBE/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:09:46.800751+00:00'
---

# Claude Code Looked Right but Missed $800K - Natalia Connolly & Kevin Madura, AlixPartners

> **Watch on YouTube:** [https://www.youtube.com/watch?v=u7fsyrXsPBE](https://www.youtube.com/watch?v=u7fsyrXsPBE)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-08
> **Speakers:** Kevin Mendoza (AlixPartners), Natalia Connolly (AlixPartners)

## TL;DR

This talk explores the challenges of deploying Claude Code for high-stakes procurement analysis in M&A scenarios. It emphasizes that relying on LLMs for raw extraction from unstructured documents is prone to failure, advocating for a 'structure-first' pipeline that normalizes data before agentic reasoning.

## Key Learning Points

### 1. Prioritize structured data pipelines over naive RAG `[05:18]`

LLMs often struggle with complex document hierarchies like orphan amendments or re-stated contract values. By building a robust five-stage pipeline—OCR, classification, extraction, service-to-spend mapping, and structural normalization—engineers enable programmatic verification, which is impossible with unstructured outputs.

### 2. Handle multi-modal document elements explicitly `[07:22]`

Standard OCR often fails to capture the relational context of charts and tables that span page breaks. Using computer vision models (like DS PI) to extract these elements into structured database tables prevents hallucinated arithmetic and preserves key business data.

### 3. Embed business logic into tool definitions, not just prompts `[09:30]`

Instead of relying on prompt engineering to handle edge cases, embed domain-specific constraints (like specific renewal logic versus termination logic) directly into the custom tools used by the agent. This enforces correctness at the function call level.

### 4. Graceful failure via informative tool feedback `[11:45]`

Agents often mask underlying governance or access errors by interpreting empty or error-coded returns as valid zeroes. Providing explicit feedback to the agent when a tool fails due to permissioning allows it to self-correct or seek alternative data sources.

### 5. Parallelize agent dispatching with deduplication workflows `[12:30]`

For complex tasks like identifying savings across 40,000 contracts, dispatching specialized agents in parallel is effective, but requires a strict, deterministic reconciliation step. This step must be prescriptive to ensure findings are not double-counted or based on stale project knowledge.

## Technical Concepts & Tools Mentioned

- Claude Code
- DS PI
- OCR
- Contract Lifecycle Management (CLM)
- SQL
- MCP

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:20` | **The Failure Case** | Detailed how a naive LLM implementation missed $800k in contract value and incorrect renewal dates. |
| `05:35` | **The Five-Stage Pipeline** | Walkthrough of the data processing architecture: pre-processing, classification, extraction, mapping, and programmatic verification. |
| `08:15` | **Tooling Strategy** | Explanation of using custom tools to enforce business logic rather than relying on prompt instructions. |
| `11:00` | **Governance and Access** | Managing data access across disparate entity databases and handling access denied errors. |

## Actionable Takeaways for AI Engineers

- Build a 'ground truth' structured database from raw documents before allowing the agent to reason over them.
- Implement programmatic validation for every agentic extraction to catch arithmetic errors.
- Avoid relying on prompt engineering to solve domain-specific business rules; encode these rules into the tool layer.
- Always provide agents with explicit feedback regarding why a tool call failed (e.g., access denied) rather than returning nulls.

## Transcript Review Notes

The talk is a practical, project-based retrospective from management consultants focused on applying agentic coding tools to real-world financial/legal data analysis.
