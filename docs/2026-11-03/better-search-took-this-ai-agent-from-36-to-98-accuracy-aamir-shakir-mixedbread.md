---
title: Better Search Took This AI Agent From 36% to 98% Accuracy - Aamir Shakir, Mixedbread
video_id: 3Ad73Onx3Aw
url: https://www.youtube.com/watch?v=3Ad73Onx3Aw
published_at: '2026-11-03T08:00:24+00:00'
published_date: '2026-11-03'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Aamir Shakir (Co-founder, Mixedbread)
tags:
- agentic-workflows
- data-engineering
- multi-modal
- rag
- retrieval
- vector-search
tldr: Aamir Shakir argues that the failure of RAG in enterprise is largely due to lossy data ingestion
  pipelines ('the Frankenstein stack') rather than model intelligence. By moving from simple dense embedding
  retrieval to late-interaction, multi-modal search architectures, they improved agent accuracy from 36%
  to 98% in hedge fund production environments.
learning_points_preview:
- The failure of the 'Frankenstein' RAG stack
- Moving beyond single-vector embeddings
- The value of multi-modal visual embeddings
- Agentic search as a performance driver
concepts_and_tools:
- Mixedbread (mxbai)
- RAG (Retrieval Augmented Generation)
- BM25
- Vector Databases
- OCR
- Late-interaction models
- Agentic Search
- Hedge Fund Tech Stacks
thumbnail: https://i.ytimg.com/vi/3Ad73Onx3Aw/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:13:01.179323+00:00'
---

# Better Search Took This AI Agent From 36% to 98% Accuracy - Aamir Shakir, Mixedbread

> **Watch on YouTube:** [https://www.youtube.com/watch?v=3Ad73Onx3Aw](https://www.youtube.com/watch?v=3Ad73Onx3Aw)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-03
> **Speakers:** Aamir Shakir (Co-founder, Mixedbread)

## TL;DR

Aamir Shakir argues that the failure of RAG in enterprise is largely due to lossy data ingestion pipelines ('the Frankenstein stack') rather than model intelligence. By moving from simple dense embedding retrieval to late-interaction, multi-modal search architectures, they improved agent accuracy from 36% to 98% in hedge fund production environments.

## Key Learning Points

### 1. The failure of the 'Frankenstein' RAG stack `[04:00]`

Standard RAG pipelines often combine disparate vendors for OCR, chunking, and embedding, each introducing noise and lossy representations. This leads to semantic collision in vector databases, where documents with similar structures (e.g., quarterly reports from different years) become indistinguishable, degrading retrieval performance as data scales.

### 2. Moving beyond single-vector embeddings `[10:00]`

Single-vector embeddings collapse complex document semantics into a single point in latent space, stripping away fine-grained detail. Late-interaction models, which store multiple embeddings per document, allow the system to maintain contextual relevance for specific items like net income or revenue figures within a larger report.

### 3. The value of multi-modal visual embeddings `[12:00]`

OCR often fails to capture the semantic intent of charts and complex tabular layouts. By treating pages as visual objects and creating embeddings based on their layout and visual structure, the system can retrieve documents based on spatial reasoning rather than just text extraction.

### 4. Agentic search as a performance driver `[13:30]`

Agentic search (using models that perform multi-hop reasoning and query decomposition) significantly outperforms simple keyword or vector search for complex queries. Using agentic orchestration to determine search complexity can also optimize cost by avoiding expensive LLM calls when a simple semantic search suffices.

### 5. Optimizing token economics through retrieval quality `[15:30]`

Improving the signal-to-noise ratio in retrieval allows for smaller, more relevant context windows. By providing only the correct snippets to the LLM, the speaker reports a 3x reduction in LLM inference costs while simultaneously increasing task accuracy.

## Technical Concepts & Tools Mentioned

- Mixedbread (mxbai)
- RAG (Retrieval Augmented Generation)
- BM25
- Vector Databases
- OCR
- Late-interaction models
- Agentic Search
- Hedge Fund Tech Stacks

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `03:30` | **The RAG bottleneck** | Discussion of why traditional RAG systems fail when applied to large-scale, complex document corpuses. |
| `04:10` | **The Frankenstein stack** | Deconstruction of the lossy pipeline involving OCR, chunking, and isolated vendor dependencies. |
| `10:00` | **Late interaction models** | Technical overview of how multi-embedding approaches capture fine-grained document context. |
| `12:10` | **Visual layout embedding** | Demonstrating the benefit of using visual structure to query documents rather than relying on raw text extraction. |
| `14:40` | **Hedge fund case study** | Quantitative results showing an accuracy jump from 36% to 98% after swapping the stack. |

## Actionable Takeaways for AI Engineers

- Audit your ingestion pipeline for 'information leakage'—if your OCR process or chunking strategy loses structural cues (like tables/diagrams), your retrieval will never hit the mark.
- Evaluate your current RAG performance by benchmarking at scale; if performance degrades as you move from 100 to 1,000,000+ documents, you are likely suffering from semantic collision in your vector space.
- Consider multi-modal approaches to document indexing, specifically using visual-aware models rather than treating all enterprise data as plain text.
- Implement agentic query decomposition (multi-hop) to replace broad searches for complex analytical questions.

## Transcript Review Notes

A technical talk describing the architectural shifts required to move RAG from a prototype to enterprise-grade production, focusing on the limitations of current vector-based retrieval systems.
