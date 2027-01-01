---
title: Why Datasite Stopped Building Its Own Parsing - Adit Abraham, Reducto & Raj Bakhru, Datasite
video_id: 0PqGT2L6cZM
url: https://www.youtube.com/watch?v=0PqGT2L6cZM
published_at: '2026-11-04T09:00:20+00:00'
published_date: '2026-11-04'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Adit Abraham (CEO, Reducto)
- Raj Bakhru (Global CTO, Datasite)
tags:
- build-vs-buy
- data-engineering
- evals
- rag
- vertical-ai
tldr: Datasite optimized their complex document ingestion and RAG pipeline by outsourcing parsing to specialized
  tooling, allowing their engineering team to focus on high-value agentic workflows. They demonstrate
  that extraction quality is the primary bottleneck in financial RAG, often outweighing the performance
  of the LLM itself.
learning_points_preview:
- Extraction quality is the primary bottleneck for RAG
- The buy vs. build decision for infrastructure
- Leveraging domain-specific data as a moat
- Engineering team structure and the barbell effect
concepts_and_tools:
- Reducto
- Datasite
- Graph RAG
- Turbopuffer
- Azure
- VDRBench
- Claude
- OpenAI
thumbnail: https://i.ytimg.com/vi/0PqGT2L6cZM/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:12:31.749393+00:00'
---

# Why Datasite Stopped Building Its Own Parsing - Adit Abraham, Reducto & Raj Bakhru, Datasite

> **Watch on YouTube:** [https://www.youtube.com/watch?v=0PqGT2L6cZM](https://www.youtube.com/watch?v=0PqGT2L6cZM)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-04
> **Speakers:** Adit Abraham (CEO, Reducto), Raj Bakhru (Global CTO, Datasite)

## TL;DR

Datasite optimized their complex document ingestion and RAG pipeline by outsourcing parsing to specialized tooling, allowing their engineering team to focus on high-value agentic workflows. They demonstrate that extraction quality is the primary bottleneck in financial RAG, often outweighing the performance of the LLM itself.

## Key Learning Points

### 1. Extraction quality is the primary bottleneck for RAG `[05:00]`

Raj Bakhru highlights that model-based answering is secondary to the quality of upstream parsing. Financial data, specifically complex charts and merged Excel cells, creates endless edge cases where even the best vision models fail if the input representation is flawed.

### 2. The buy vs. build decision for infrastructure `[06:10]`

Scaling to 55,000+ data rooms annually requires immense maintenance effort for document ingestion. Raj argues that internal engineering talent is better deployed on revenue-generating AI products rather than support-heavy tasks like managing parsing pipelines for proprietary formats.

### 3. Leveraging domain-specific data as a moat `[11:50]`

Combining proprietary data (like M&A data rooms and private company databases) with AI models creates a distinct competitive advantage. Bringing data closer to the model architecture reduces latency and token costs while drastically improving answer quality compared to off-the-shelf models.

### 4. Engineering team structure and the barbell effect `[13:40]`

AI coding tools have created a barbell effect in hiring. Senior engineers gain leverage by using LLMs to navigate complex codebases, while junior engineers become productive faster. This allows leadership to focus talent on high-impact business initiatives instead of low-level infrastructure.

### 5. Benchmarking RAG with proprietary evaluation sets `[18:40]`

Datasite uses 'VDRBench,' a custom eval set consisting of hundreds of documents and known answers. They hold their system to a higher standard than raw frontier models, validating that their specialized parsing pipeline consistently outperforms default ingestion strategies.

## Technical Concepts & Tools Mentioned

- Reducto
- Datasite
- Graph RAG
- Turbopuffer
- Azure
- VDRBench
- Claude
- OpenAI

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:30` | **The Scale of Datasite** | Overview of the massive volume of sensitive financial data stored in virtual data rooms. |
| `05:20` | **Parsing Edge Cases** | Why financial documents like charts and spreadsheets are the hardest inputs for current vision and text models. |
| `14:50` | **Strategic Resource Allocation** | How to align 250 engineers across five high-revenue initiatives by eliminating maintenance burdens. |
| `17:10` | **Pipeline Architecture** | Breakdown of the technical stack: ingestion -> Reducto -> Turbopuffer -> custom Graph RAG. |
| `18:40` | **Custom Evals** | The role of VDRBench in ensuring output quality exceeds frontier model baselines. |

## Actionable Takeaways for AI Engineers

- Invest heavily in your extraction layer before fine-tuning or optimizing your LLM prompt strategy; bad input data makes quality control impossible.
- Categorize your internal engineering effort: if a module is commodity-like (like parsing), outsource it to focus on business-specific logic.
- Build custom benchmark suites tailored to your specific domain (e.g., VDRBench) to measure performance, rather than relying on generic LLM benchmarks.
- Focus on data locality to improve RAG performance; the proximity of proprietary data to the model layer provides a measurable boost in cost and quality.

## Transcript Review Notes

This is a conversational interview between two founders focused on the practicalities of building enterprise-grade AI in the financial services sector.
