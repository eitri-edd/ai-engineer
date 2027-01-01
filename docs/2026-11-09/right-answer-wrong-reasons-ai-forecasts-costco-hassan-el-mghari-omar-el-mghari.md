---
title: 'Right Answer, Wrong Reasons: AI Forecasts Costco - Hassan El Mghari & Omar El Mghari, Together
  AI'
video_id: dznCt8xPW7o
url: https://www.youtube.com/watch?v=dznCt8xPW7o
published_at: '2026-11-09T08:00:21+00:00'
published_date: '2026-11-09'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Hassan El Mghari (Developer Experience, Together AI)
- Omar El Mghari (Former CFO/Head of Internal Audit, CPA)
tags:
- evals
- financial-ai
- forecasting
- human-in-the-loop
- structured-output
tldr: This talk demonstrates that LLM-based financial forecasting can produce seemingly accurate results
  while relying on flawed assumptions and incorrect logic. It emphasizes that engineering checks must
  be augmented by domain-specific expert oversight to ensure models are correct for the right reasons.
learning_points_preview:
- Preventing Information Leakage in Forecasting Models
- LLM-based Generation of Structured Financial Logic
- Parallel Execution for Increased Success Rates
- The Danger of Compensating Errors
concepts_and_tools:
- Together AI
- Llama-3.1
- GLM-4
- JSON Structured Output
- Financial Auditing Patterns
- Human-in-the-loop
thumbnail: https://i.ytimg.com/vi/dznCt8xPW7o/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:08:55.408406+00:00'
---

# Right Answer, Wrong Reasons: AI Forecasts Costco - Hassan El Mghari & Omar El Mghari, Together AI

> **Watch on YouTube:** [https://www.youtube.com/watch?v=dznCt8xPW7o](https://www.youtube.com/watch?v=dznCt8xPW7o)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-09
> **Speakers:** Hassan El Mghari (Developer Experience, Together AI), Omar El Mghari (Former CFO/Head of Internal Audit, CPA)

## TL;DR

This talk demonstrates that LLM-based financial forecasting can produce seemingly accurate results while relying on flawed assumptions and incorrect logic. It emphasizes that engineering checks must be augmented by domain-specific expert oversight to ensure models are correct for the right reasons.

## Key Learning Points

### 1. Preventing Information Leakage in Forecasting Models `[05:00]`

To ensure an unbiased forecast, researchers must use models whose training cut-off precedes the event being analyzed. Using newer models that already 'know' the outcome leads to trivial performance rather than predictive capability.

### 2. LLM-based Generation of Structured Financial Logic `[08:15]`

Rather than asking an LLM to perform complex multi-step math, prompt it to generate structured formulas and business logic (JSON/structured output). This allows for deterministic execution of the math via code, isolating the model to the role of 'formula architect'.

### 3. Parallel Execution for Increased Success Rates `[10:30]`

Since LLM output can be non-deterministic and prone to logical failure, generating 16 concurrent runs and filtering for those that pass basic sanity checks (e.g., non-recursive dependencies) proved highly effective and cost-efficient at 19 cents per batch.

### 4. The Danger of Compensating Errors `[14:30]`

A model may achieve high accuracy through 'canceling' errors (e.g., overstating the member base size while understating the executive membership percentage). This creates an illusion of performance, which can be diagnosed by checking for large variances in individual run results.

### 5. Implementing Multi-Layered Audit Controls `[16:45]`

Borrowing from financial auditing, AI engineers should implement three layers of defense: machine-enforced engineering checks, internal audit logic (business rules), and human subject matter expert (SME) validation to verify assumption validity.

## Technical Concepts & Tools Mentioned

- Together AI
- Llama-3.1
- GLM-4
- JSON Structured Output
- Financial Auditing Patterns
- Human-in-the-loop

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `03:45` | **The Problem Statement** | Using LLMs to forecast Costco's profits following their 2024 membership fee increase. |
| `05:15` | **Selection of Models** | Choosing older models to ensure the training cut-off avoids knowledge of the specific event. |
| `07:30` | **Architectural Approach** | Converting 214 public filings into 3,000 time-stamped facts as a RAG-like knowledge base. |
| `10:45` | **Error Handling Strategy** | Passing verification errors back to the model up to two times for self-correction. |
| `13:10` | **The Expert Critique** | An experienced CFO audits the model and identifies that it hallucinated critical assumptions. |

## Actionable Takeaways for AI Engineers

- Always validate model assumptions against source documents; never trust an LLM to accurately derive key ratios without explicit verification.
- Run experiments in parallel across multiple model instances and filter for consistency rather than relying on a single prompt attempt.
- Codify domain-specific business rules into validation checks to ensure output adheres to real-world domain constraints.
- Identify 'compensating errors' by selectively correcting individual variables and measuring the impact on the final output.

## Transcript Review Notes

A high-signal engineering case study presented by a practitioner and a domain expert (CFO) exploring the failure modes of AI-generated financial models.
