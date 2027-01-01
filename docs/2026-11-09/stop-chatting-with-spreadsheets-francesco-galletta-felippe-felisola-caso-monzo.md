---
title: Stop Chatting With Spreadsheets — Francesco Galletta & Felippe Felisola Caso, Monzo
video_id: ATMcd9tkhhc
url: https://www.youtube.com/watch?v=ATMcd9tkhhc
published_at: '2026-11-09T23:04:36+00:00'
published_date: '2026-11-09'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Francesco Galletta
- Felippe Felisola Caso (Monzo)
tags:
- agentic-workflows
- data-engineering
- evals
- financial-tech
- observability
tldr: Financial analysis requires moving beyond chat interfaces into deterministic harnesses that treat
  AI as one component of a broader, verified pipeline. The talk argues that for high-stakes domains like
  finance, trust is built through rigid design principles—shared domain, consistency, evidence, accountability,
  and verification—rather than relying on model stochasticity.
learning_points_preview:
- Shared domain modeling over natural language ambiguity
- Hybridizing deterministic code with stochastic reasoning
- Evidence-based traceability (showing the receipts)
- High-signal gated accountability
concepts_and_tools:
- Looker Studio
- Python
- Claude
- Monzo internal agent framework
- Agentic workflows
thumbnail: https://i.ytimg.com/vi/ATMcd9tkhhc/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:08:12.967049+00:00'
---

# Stop Chatting With Spreadsheets — Francesco Galletta & Felippe Felisola Caso, Monzo

> **Watch on YouTube:** [https://www.youtube.com/watch?v=ATMcd9tkhhc](https://www.youtube.com/watch?v=ATMcd9tkhhc)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-09
> **Speakers:** Francesco Galletta, Felippe Felisola Caso (Monzo)

## TL;DR

Financial analysis requires moving beyond chat interfaces into deterministic harnesses that treat AI as one component of a broader, verified pipeline. The talk argues that for high-stakes domains like finance, trust is built through rigid design principles—shared domain, consistency, evidence, accountability, and verification—rather than relying on model stochasticity.

## Key Learning Points

### 1. Shared domain modeling over natural language ambiguity `[08:40]`

To build trust, the AI and the user must align on a shared domain model. Relying on the model's internal training data leads to hallucinations and misunderstanding; forcing the agent to undergo an 'interview' process to define constraints and variables creates a shared context that reduces misalignment.

### 2. Hybridizing deterministic code with stochastic reasoning `[38:50]`

For financial calculations, rely on deterministic code (e.g., Python scripts or libraries) rather than LLM token generation. The harness should enforce a boundary: LLMs for planning and high-level reasoning, but dedicated, versioned, and unit-tested code for arithmetic and data aggregation.

### 3. Evidence-based traceability (showing the receipts) `[56:10]`

Every decision and output must have an attributable provenance. The system should distinguish between user-provided facts, inferred assumptions, and verified calculations, allowing users to drill down into the logic behind a financial figure or investment decision.

### 4. High-signal gated accountability `[68:00]`

Avoid the anti-pattern of 'auto-mode' where agents run unchecked or 'human-in-the-loop' where users review every line of code. Implement high-signal gates—strategic points where the user reviews completed tasks rather than granular code changes, maintaining accountability without excessive toil.

### 5. Verification via external points of reference `[80:40]`

To avoid bias loops, establish external validation points for AI-generated results. This involves cross-referencing AI outputs with independent data sources or 'golden examples' to ensure the model isn't just hallucinating plausible-sounding results that diverge from ground reality.

## Technical Concepts & Tools Mentioned

- Looker Studio
- Python
- Claude
- Monzo internal agent framework
- Agentic workflows

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `04:20` | **The Problem of Trust** | Introduction to why financial applications cannot rely on standard, non-deterministic agent chat interfaces. |
| `08:40` | **Core Design Principles** | The five pillars of a trustworthy financial harness: shared domain, consistency, evidence, accountability, and verification. |
| `38:50` | **Deterministic Calculations** | Deep dive into why LLMs are unsuitable for core arithmetic and how to force tool-calling/scripting. |
| `56:10` | **Evidence and Traceability** | Discussion on how to label facts vs. assumptions to maintain system auditability. |
| `80:40` | **Verification Loops** | Implementing healthy challenges and external checks to prevent model bias. |

## Actionable Takeaways for AI Engineers

- Implement an 'interview' phase in your agent flow to force explicit constraint setting before execution.
- Replace LLM-driven math with versioned, unit-tested code modules that the LLM invokes as a tool.
- Build audit logs that explicitly label data sources as 'Hard Fact', 'Assumption', or 'Model Inference'.
- Design review gates around business outcomes/tasks rather than reviewing every individual prompt-response pair.
- Use 'forking' or branching chat strategies to isolate speculative side-quests from the main analytical thread.

## Transcript Review Notes

Interactive workshop session focusing on the architectural design of financial-grade agent harnesses, emphasizing software engineering rigour over prompt engineering.
