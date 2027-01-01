---
title: 'Autocomplete for Actions: System One from the UI to the DB — Scott Roberts, Workday'
video_id: 5hhlNHRVxB4
url: https://www.youtube.com/watch?v=5hhlNHRVxB4
published_at: '2026-11-28T20:00:34+00:00'
published_date: '2026-11-28'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Scott Roberts (Workday)
tags:
- agentic-workflows
- cost-optimization
- intent-classification
- rag
- system-one
tldr: Workday demonstrates using Jeff, a fast and lightweight decision/classification model, to replace
  heavy LLM-based agentic loops for real-time UI intent classification and database filtering. By treating
  classification as a high-speed probability task rather than a generative one, engineers can achieve
  sub-second responsiveness and dramatic cost savings.
learning_points_preview:
- Replace generative LLM loops with fast decision models
- Zero-shot classification vs. custom-trained classifiers
- Just-in-time UI rendering via streaming intent
- Classification-driven database filtering
concepts_and_tools:
- Jeff (Decision/Classification Model)
- Workday
- DocDB
- System 1 vs System 2 Thinking
thumbnail: https://i.ytimg.com/vi/5hhlNHRVxB4/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:04:21.364424+00:00'
---

# Autocomplete for Actions: System One from the UI to the DB — Scott Roberts, Workday

> **Watch on YouTube:** [https://www.youtube.com/watch?v=5hhlNHRVxB4](https://www.youtube.com/watch?v=5hhlNHRVxB4)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-28
> **Speakers:** Scott Roberts (Workday)

## TL;DR

Workday demonstrates using Jeff, a fast and lightweight decision/classification model, to replace heavy LLM-based agentic loops for real-time UI intent classification and database filtering. By treating classification as a high-speed probability task rather than a generative one, engineers can achieve sub-second responsiveness and dramatic cost savings.

## Key Learning Points

### 1. Replace generative LLM loops with fast decision models `[02:30]`

Generative LLMs are often 'too much intelligence' for routing or classification tasks. By switching to lightweight decision models like Jeff, you replace expensive, slow, deliberate 'system-two' reasoning with fast 'system-one' probability scoring, allowing for real-time UI updates while the user is still typing.

### 2. Zero-shot classification vs. custom-trained classifiers `[03:45]`

Traditional classifiers require constant maintenance of training datasets and iterative retraining as new data arrives. Jeff models generalize out-of-the-box, allowing engineers to define intent schemas or classification logic without the heavy overhead of MLOps pipelines.

### 3. Just-in-time UI rendering via streaming intent `[07:15]`

By running an intent-matching model on every keystroke, the UI can progressively render and fill out specific task cards. This moves the system from 'predicting the next word' to 'predicting the intent and helping the user complete the task'.

### 4. Classification-driven database filtering `[10:30]`

Instead of using vector databases and complex embedding-based retrieval pipelines, you can run a Jeff function directly against raw database rows to calculate relevance scores. This eliminates embedding overhead and provides more precise, semantic-aware filtering.

### 5. Handling adversarial queries with probability scoring `[11:45]`

By using a scoring mechanism instead of lexical search, you can effectively filter out documents that contain specific keywords but fail the overall intent check (e.g., distinguishing between a candidate's 'AI pipeline' experience and 'plumbing').

### 6. Efficiency at scale: 20 dollars per million judgments `[08:20]`

The cost efficiency of lightweight models is orders of magnitude lower than generative models. At ~$20 per million judgments, these models enable high-frequency execution that would be prohibitively expensive or slow using standard LLM API calls.

## Technical Concepts & Tools Mentioned

- Jeff (Decision/Classification Model)
- Workday
- DocDB
- System 1 vs System 2 Thinking

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:15` | **The Problem with LLM-only Agentic Loops** | LLMs acting as a hammer for every nail leading to expensive, slow, and unnecessary cognitive overhead. |
| `04:10` | **Jeff vs. Traditional Classifiers** | Comparison of the zero-shot capabilities of Jeff models versus the intensive maintenance required for standard training-based classifiers. |
| `07:20` | **Demo: Auto-complete for Actions** | A demonstration showing how intent classification can dynamically render UI components in real-time. |
| `10:50` | **Demo: Database Filtering for Recruiting** | Using Jeff inside a SQL-like query to rank and filter candidate resumes by relevance without pre-computed embeddings. |

## Actionable Takeaways for AI Engineers

- Analyze your agentic loops to identify steps that can be replaced by high-speed classifiers instead of generative LLM calls.
- Implement real-time intent classification for search bars to transition from 'auto-complete' to 'action-complete' interfaces.
- Use classification models for database query reranking to improve precision without the infrastructure burden of vector databases.
- Prioritize low-latency decision models in your stack to enable 'system-one' user experiences that feel instantaneous.

## Transcript Review Notes

This is a technical demonstration talk presented at an AI Engineering meetup. The speaker focuses on replacing expensive, generative agentic loops with specialized, high-throughput classification models to solve real-world enterprise UX and data retrieval problems.
