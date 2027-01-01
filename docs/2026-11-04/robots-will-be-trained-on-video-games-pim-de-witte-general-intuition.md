---
title: Robots Will Be Trained on Video Games - Pim de Witte, General Intuition
video_id: MpkARD5pq-M
url: https://www.youtube.com/watch?v=MpkARD5pq-M
published_at: '2026-11-04T20:00:37+00:00'
published_date: '2026-11-04'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Pim de Witte (General Intuition)
tags:
- computer-use
- embodied-ai
- foundation-models
- robotics
- world-models
tldr: General Intuition is building foundation models that map raw visual inputs directly to complex action
  sequences by training on massive amounts of video game data. This 'pixel-to-action' approach bypasses
  the limitations of turn-based LLMs, offering a more reliable and real-time capable architecture for
  robotics and computer control.
learning_points_preview:
- Pixel-to-action versus LLM token generation
- Action density and gaming data advantage
- Leveraging game controllers as universal robotic interfaces
- Observational training for real-time control
concepts_and_tools:
- General Intuition Metal
- JPA (Joint-Predictive Architecture)
- LLMs
- Robotic Teleoperation
- World Models
thumbnail: https://i.ytimg.com/vi/MpkARD5pq-M/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:12:23.893325+00:00'
---

# Robots Will Be Trained on Video Games - Pim de Witte, General Intuition

> **Watch on YouTube:** [https://www.youtube.com/watch?v=MpkARD5pq-M](https://www.youtube.com/watch?v=MpkARD5pq-M)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-04
> **Speakers:** Pim de Witte (General Intuition)

## TL;DR

General Intuition is building foundation models that map raw visual inputs directly to complex action sequences by training on massive amounts of video game data. This 'pixel-to-action' approach bypasses the limitations of turn-based LLMs, offering a more reliable and real-time capable architecture for robotics and computer control.

## Key Learning Points

### 1. Pixel-to-action versus LLM token generation `[04:30]`

While LLMs are architected for discrete, turn-based text generation, robotic systems require continuous, high-frequency control in spatial and temporal environments. General Intuition treats video game frames as inputs and controller inputs as output tokens, enabling the model to learn motor coordination through the same interface humans use for gaming.

### 2. Action density and gaming data advantage `[09:45]`

Gaming data provides a significantly higher action-per-minute (APM) count compared to traditional teleoperation data. This high-density data is critical for training robots to perform fluid, multi-step adjustments that are otherwise too sparse in human-guided teleoperation datasets.

### 3. Leveraging game controllers as universal robotic interfaces `[03:15]`

Most robotics systems with limited degrees of freedom already utilize standard controllers. By training on gaming data, the model inherits a pre-existing, universal mapping between visual observations and control signals, eliminating the need to solve for specific motor poses at an end-to-end level.

### 4. Observational training for real-time control `[01:25]`

Unlike standard LLM training which focuses on predicting the next word, these robotic agents are trained to observe as they act. This creates a feedback loop where the agent understands the semantic meaning of the action being predicted in relation to the state changes captured in subsequent frames.

### 5. Combining world models with high-frequency control `[07:10]`

The architecture separates long-term planning (often handled by external LLMs like Gemini or Claude) from high-frequency reactive control. World models are used to generate synthetic environments for the agent, allowing it to learn and explore without needing to execute every interaction in the physical world.

## Technical Concepts & Tools Mentioned

- General Intuition Metal
- JPA (Joint-Predictive Architecture)
- LLMs
- Robotic Teleoperation
- World Models

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:00` | **The Olaf analogy** | Comparing LLM limitations to a disassociated state versus the fluid, observant nature of real-time robotic agents. |
| `02:15` | **The Metal platform** | Introduction of the data collection pipeline that treats video games as the 'internet' for robotic intelligence. |
| `05:45` | **Scaling pixel space** | Explanation of how they are scaling the model by collecting 1.5 trillion action tokens per month. |
| `11:00` | **Accessibility applications** | How the model can act as an assistive interface for users with motor limitations by predicting complex inputs. |

## Actionable Takeaways for AI Engineers

- Prioritize high-APM training data when developing models for physical or interactive environments.
- Decouple long-term planning (LLMs) from short-term reactive motor control policies.
- Use video games as a proxy for physical-world interaction to bootstrap robotic agents.
- Design interfaces for human-model collaboration where the model acts as a co-pilot by observing input streams.

## Transcript Review Notes

This is a conference talk/presentation given by Pim de Witte at the AI Engineer event, focusing on the architectural approach of General Intuition to robotics and computer control.
