---
title: Your Company Should Train Its Own AI Models - Will Brown, Prime Intellect
video_id: 5SRjPT2Eo7A
url: https://www.youtube.com/watch?v=5SRjPT2Eo7A
published_at: '2026-11-02T20:00:09+00:00'
published_date: '2026-11-02'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Will Brown (Applied Research at Prime Intellect)
tags:
- agentic-workflows
- data-curation
- enterprise-ai
- evals
- model-training
tldr: Enterprises should shift from relying solely on frontier models to training internal, model-based
  representations of their specific workflows and latent institutional knowledge. By transforming production
  agent traces into continuous self-improvement loops, organizations can compound their competitive advantage
  and reduce long-term inference costs.
learning_points_preview:
- Transitioning from Contextual Learning to Model Training
- Automating Evals Using Agent Traces
- Decision Routing as a Cost and Performance Strategy
- Dynamic UIs as Structured Data Collection
concepts_and_tools:
- Prime Intellect
- RLHF
- Open Source Models
- Decision Models
- Agentic Workflows
thumbnail: https://i.ytimg.com/vi/5SRjPT2Eo7A/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:13:12.377378+00:00'
---

# Your Company Should Train Its Own AI Models - Will Brown, Prime Intellect

> **Watch on YouTube:** [https://www.youtube.com/watch?v=5SRjPT2Eo7A](https://www.youtube.com/watch?v=5SRjPT2Eo7A)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-02
> **Speakers:** Will Brown (Applied Research at Prime Intellect)

## TL;DR

Enterprises should shift from relying solely on frontier models to training internal, model-based representations of their specific workflows and latent institutional knowledge. By transforming production agent traces into continuous self-improvement loops, organizations can compound their competitive advantage and reduce long-term inference costs.

## Key Learning Points

### 1. Transitioning from Contextual Learning to Model Training `[08:15]`

While in-context learning is useful for rapid prototyping, it is fundamentally limited by high input token costs and the inability to retain institutional 'latent' knowledge. Training models on internal organizational data creates durable, efficient performance improvements that mimic the intuitive expertise human employees gain over time.

### 2. Automating Evals Using Agent Traces `[12:30]`

Organizations should view their production agent traces (which contain user prompts and feedback) as a goldmine for building automated evaluation suites. By using agents to judge the performance of other agents, you can build robust CI/CD-like pipelines for LLMs, effectively treating your model as a growing, testable codebase.

### 3. Decision Routing as a Cost and Performance Strategy `[14:15]`

Routing tasks between large frontier models and smaller, domain-specific models (decision models) is a critical optimization pattern. Using a 'big model/small model' paradigm allows you to collect labels for the smaller model, creating a continuous feedback loop that reduces latency and cloud costs.

### 4. Dynamic UIs as Structured Data Collection `[17:10]`

Instead of parsing long, unstructured chat threads, engineers should build dynamic, widget-based UIs that force clear, structured human feedback. These widget interactions serve as high-quality labels for model refinement, effectively solving the data collection bottleneck for RLHF and supervised fine-tuning.

### 5. Continuous Self-Improving Infrastructure Loops `[21:45]`

The future of enterprise AI lies in automated nightly training cycles. By converting the day's production agent traces into fine-tuning datasets, companies can utilize off-peak compute time to incrementally update models, compounding their institutional knowledge every 24 hours.

## Technical Concepts & Tools Mentioned

- Prime Intellect
- RLHF
- Open Source Models
- Decision Models
- Agentic Workflows

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `03:15` | **The Enterprise AI Maturity Model** | Discussion on moving from basic chatbots and agents to AI-native enterprise operations. |
| `06:40` | **The Latent Knowledge Problem** | Why implicit institutional knowledge is currently lost and how training models can help capture it. |
| `12:30` | **Evals as Test Cases** | Treating model evolution like a software lifecycle with robust testing suites. |
| `17:10` | **Dynamic UI for Human-in-the-Loop** | Using interactive widgets to collect high-fidelity feedback and labels. |
| `21:45` | **Nightly Training Loops** | Architecting infrastructure to consume daily production logs for overnight model updates. |

## Actionable Takeaways for AI Engineers

- Stop manually managing 'system prompts' for every edge case; start collecting traces to create automated eval benchmarks.
- Implement a model-routing layer immediately to switch between large models for logic and small/fine-tuned models for repetitive tasks.
- Replace chat-thread feedback with interactive UI components (buttons/widgets) to capture cleaner, more actionable training data.
- Begin a pilot project to fine-tune an open-source model on 300k+ tokens of your domain-specific data to evaluate ROI vs. using frontier APIs.

## Transcript Review Notes

Keynote presentation at AI Engineer Conference, focused on the architectural shift from general-purpose LLM consumption to bespoke, self-improving enterprise AI systems.
