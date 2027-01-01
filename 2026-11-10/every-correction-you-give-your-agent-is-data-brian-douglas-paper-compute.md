---
title: Every Correction You Give Your Agent Is Data - Brian Douglas, Paper Compute
video_id: vg3JdjGuJwM
url: https://www.youtube.com/watch?v=vg3JdjGuJwM
published_at: '2026-11-10T17:57:20+00:00'
published_date: '2026-11-10'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- B Douggee (Brian Douglas) - Paper Compute
tags:
- agent-telemetry
- developer-productivity
- fine-tuning
- infrastructure-as-code
- vibe-coding
tldr: The talk argues that agent interactions represent a massive, underutilized dataset for engineering
  teams. By capturing and labeling 'push-back' sessions where humans correct agent behavior, developers
  can create specialized skills or fine-tune models to mirror internal team standards and prevent common
  pitfalls like library reinvention.
learning_points_preview:
- Treating Agent Interaction Traces as Training Data
- The Value of 'Push-Back' Signals
- Bridging the Junior-Senior Knowledge Gap via LLMs
- 'Skills vs. Fine-Tuning: Where to Start'
concepts_and_tools:
- tapes.dev
- stereos
- sweeper-agent
- qwen-4b
- paper-compute
- fireworks-ai
- brev.dev
- direct-preference-optimization-dpo
- lora
thumbnail: https://i.ytimg.com/vi/vg3JdjGuJwM/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:07:34.337334+00:00'
---

# Every Correction You Give Your Agent Is Data - Brian Douglas, Paper Compute

> **Watch on YouTube:** [https://www.youtube.com/watch?v=vg3JdjGuJwM](https://www.youtube.com/watch?v=vg3JdjGuJwM)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-10
> **Speakers:** B Douggee (Brian Douglas) - Paper Compute

## TL;DR

The talk argues that agent interactions represent a massive, underutilized dataset for engineering teams. By capturing and labeling 'push-back' sessions where humans correct agent behavior, developers can create specialized skills or fine-tune models to mirror internal team standards and prevent common pitfalls like library reinvention.

## Key Learning Points

### 1. Treating Agent Interaction Traces as Training Data `[03:40]`

Agent sessions are essentially logs of decision-making. By capturing these traces, you build a dataset that reflects how experienced engineers correct agents, which can then be used to create 'skills' or fine-tune smaller models to enforce organizational coding standards.

### 2. The Value of 'Push-Back' Signals `[04:30]`

When a senior engineer corrects an agent, it signals a discrepancy between generic code generation and domain-specific API requirements or architectural preferences. Labeling these specific interactions provides the highest-quality signal for training models to avoid common mistakes, such as reinventing existing internal libraries.

### 3. Bridging the Junior-Senior Knowledge Gap via LLMs `[06:10]`

Junior developers often accept agent-generated code at face value due to a lack of deep context. By using captured traces to train an 'agent-reviewer' (a digital twin of a senior engineer), teams can provide automated guardrails that catch stylistic or architectural errors before they reach human review.

### 4. Skills vs. Fine-Tuning: Where to Start `[10:10]`

While fine-tuning is powerful, the speaker recommends starting by writing 'skills'—tool-use patterns derived from session data—as they often provide more immediate ROI. Fine-tuning or DPO (Direct Preference Optimization) should only be pursued once you have a massive, well-labeled dataset and a clear requirement for behavior that cannot be satisfied via system prompts.

### 5. Quantized Fine-Tuning for Small Language Models `[10:40]`

Utilizing architectures like Qwen-4B allows for efficient fine-tuning on consumer-grade hardware like the NVIDIA 5090. Adapters act as 'notes in the margin' of the base model, providing a cost-effective way to customize model behavior without the massive compute overhead of full model training.

## Technical Concepts & Tools Mentioned

- tapes.dev
- stereos
- sweeper-agent
- qwen-4b
- paper-compute
- fireworks-ai
- brev.dev
- direct-preference-optimization-dpo
- lora

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:50` | **Capturing Agent Sessions** | Introduction to Tapes and the importance of collecting telemetry for all agent-based development. |
| `02:40` | **Building Self-Healing Infrastructure** | Using parallel agents to scale defined work tasks like documentation and test writing. |
| `04:30` | **Labeling 'Push-Back' Sessions** | The importance of capturing human-in-the-loop corrections as a high-signal data source. |
| `06:20` | **The Twin Reviewer Concept** | Developing a tool that mimics specific senior engineer feedback patterns to automate code reviews. |
| `10:30` | **Fine-Tuning Strategies** | Comparing specialized fine-tuning (LoRA/adapters) versus DPO and the compute requirements for each. |

## Actionable Takeaways for AI Engineers

- Implement telemetry capture for all local AI agent interactions immediately to start building a proprietary training dataset.
- Prioritize building deterministic 'skills' or tools based on your session traces before attempting full model fine-tuning.
- Identify common 'push-back' patterns—such as the tendency to reinvent existing libraries—and create automated linter-like agents to prevent those specific behaviors.
- Use Qwen or other smaller 4B-7B models with adapters for specialized tasks to keep training costs and latency manageable.

## Transcript Review Notes

A high-energy, practitioner-focused technical talk emphasizing the importance of treating AI-human interaction logs as a first-class engineering artifact.
