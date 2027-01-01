---
title: Build the Workshop Before the Software Factory — Armin Ronacher, Earendil
video_id: JNexz3Tbiu8
url: https://www.youtube.com/watch?v=JNexz3Tbiu8
published_at: '2026-11-22T20:00:27+00:00'
published_date: '2026-11-22'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Armin Ronacher (Earendil)
tags:
- agentic-workflows
- architecture
- coding-agents
- durable-agents
- software-engineering
tldr: The core thesis is that rather than rushing to build automated software factories, developers should
  focus on creating high-quality 'workshops' that emphasize human-in-the-loop oversight and long-term
  architectural integrity. As base models improve, agents are becoming more capable with existing harnesses,
  making the focus shift from prompt engineering tricks to robust, durable, and collaborative software
  workflows.
learning_points_preview:
- Models improve faster than harnesses
- The shift toward longer-running agent sessions
- Human attention remains the primary bottleneck
- Replacing complex plugins with model capabilities
concepts_and_tools:
- Earendil
- Pi coding agent
- Claude 3.5 Sonnet
- Claude 3 Opus
- Jeff (classifier model)
- Rust
- GitHub
- Electron
thumbnail: https://i.ytimg.com/vi/JNexz3Tbiu8/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:05:10.148157+00:00'
---

# Build the Workshop Before the Software Factory — Armin Ronacher, Earendil

> **Watch on YouTube:** [https://www.youtube.com/watch?v=JNexz3Tbiu8](https://www.youtube.com/watch?v=JNexz3Tbiu8)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-22
> **Speakers:** Armin Ronacher (Earendil)

## TL;DR

The core thesis is that rather than rushing to build automated software factories, developers should focus on creating high-quality 'workshops' that emphasize human-in-the-loop oversight and long-term architectural integrity. As base models improve, agents are becoming more capable with existing harnesses, making the focus shift from prompt engineering tricks to robust, durable, and collaborative software workflows.

## Key Learning Points

### 1. Models improve faster than harnesses `[01:30]`

Agent harnesses like the one used at Earendil have remained structurally unchanged for a year, yet agent performance has skyrocketed purely through advancements in base models. This suggests that engineers should stop over-engineering complex prompt hacks and focus on stable, simple interfaces that allow models to exhibit emergent behavior.

### 2. The shift toward longer-running agent sessions `[03:10]`

P90 execution times for agentic tasks have shifted from ~2.5 minutes to over 14 minutes as agent ambition increases. This transition requires moving away from synchronous, babysitted sessions toward 'durable agents' that can suspend, resume, and manage long-term state across interruptions.

### 3. Human attention remains the primary bottleneck `[04:50]`

While generating new projects has become trivial, maintaining them over time has not. Automated agents tend to generate massive volumes of commits, which creates a 'Simpson car' of features if not moderated by human oversight and consistent architectural judgment.

### 4. Replacing complex plugins with model capabilities `[02:10]`

Many early agentic 'tricks' or specialized plugins (like Auto-Research) are now obsolete because state-of-the-art models handle these sub-tasks natively. Simplifying the tool harness often improves reliability and reduces the maintenance burden.

### 5. Standardization as a defense against uncontrolled growth `[11:30]`

AI-generated code increases the risk of 'wildwuchs' (uncontrolled growth) and implementation drift across file formats. Promoting open, standardized protocols and strict file specifications is essential to ensure that AI-generated software remains interoperable and maintainable as output volumes explode.

### 6. Orchestrating logic with JavaScript rather than prompts `[17:10]`

Moving from stuffing tool calls into the model context to allowing the harness to execute JavaScript-based workflows significantly improves efficiency. This approach allows the agent to handle large-scale logic and decision points (e.g., using small classifier models like 'Jeff') without incurring the high cost of full LLM context.

## Technical Concepts & Tools Mentioned

- Earendil
- Pi coding agent
- Claude 3.5 Sonnet
- Claude 3 Opus
- Jeff (classifier model)
- Rust
- GitHub
- Electron

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:25` | **The stability of the harness** | Discussion on how agent performance improved without changing the underlying software harness. |
| `03:15` | **P90 runtime metrics** | Data showing that modern agents run significantly longer, necessitating new infrastructure patterns. |
| `07:20` | **The maintenance trap** | The observation that while starting projects is easy, maintaining them requires consistent human attention and interest. |
| `15:45` | **Durable workflows** | The necessity of building agents that can persist state and handle long-running, asynchronous tasks. |
| `17:15` | **Code mode and orchestration** | Shifting complex decision-making to programmatic logic via JavaScript rather than relying on LLM context. |

## Actionable Takeaways for AI Engineers

- Stop chasing prompt-engineering fads; favor stable, minimal tool harnesses that leverage the latest model's base intelligence.
- Implement durable, resumable workflows for agent tasks that run for longer than 5 minutes to save on compute costs and handle failures gracefully.
- Incorporate executive summaries and human-readable checkpoints into agent workflows to maintain oversight as project volume scales.
- Prioritize the use of small, fast classifier models (e.g., for logic routing) to handle high-volume decision tasks instead of sending everything to an expensive LLM.

## Transcript Review Notes

Keynote presentation focusing on the engineering philosophy of building reliable AI-agent infrastructure rather than just increasing output volume.
