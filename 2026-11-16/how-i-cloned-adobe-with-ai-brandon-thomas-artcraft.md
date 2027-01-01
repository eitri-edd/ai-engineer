---
title: How I cloned Adobe with AI — Brandon Thomas, ArtCraft
video_id: UCL4K36SHp0
url: https://www.youtube.com/watch?v=UCL4K36SHp0
published_at: '2026-11-16T13:00:07+00:00'
published_date: '2026-11-16'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Brandon Thomas (Founder, ArtCraft)
tags:
- autonomous-agents
- mcp
- open-source
- rust
- software-engineering
tldr: Brandon Thomas explains how ArtCraft is using autonomous AI agents to rebuild the proprietary software
  stack—cloning major desktop applications like Photoshop and Premiere—into open-source, agent-ready protocols.
  This project demonstrates a transition from platform-locked, extractive web-2 models to a developer-owned,
  AI-driven software ecosystem.
learning_points_preview:
- Rapid Prototyping via Large-Context Agent Prompting
- Rust as the Foundation for Agentic Desktop Apps
- Agentic vs. Human-In-The-Loop Development Strategies
- The Autonomous Software Factory Model
concepts_and_tools:
- Rust
- WASM
- MCP (Model Context Protocol)
- Electron
- Unreal Engine
- CodeRabbit
- NetBSD
thumbnail: https://i.ytimg.com/vi/UCL4K36SHp0/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:05:55.913211+00:00'
---

# How I cloned Adobe with AI — Brandon Thomas, ArtCraft

> **Watch on YouTube:** [https://www.youtube.com/watch?v=UCL4K36SHp0](https://www.youtube.com/watch?v=UCL4K36SHp0)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-16
> **Speakers:** Brandon Thomas (Founder, ArtCraft)

## TL;DR

Brandon Thomas explains how ArtCraft is using autonomous AI agents to rebuild the proprietary software stack—cloning major desktop applications like Photoshop and Premiere—into open-source, agent-ready protocols. This project demonstrates a transition from platform-locked, extractive web-2 models to a developer-owned, AI-driven software ecosystem.

## Key Learning Points

### 1. Rapid Prototyping via Large-Context Agent Prompting `[09:20]`

To clone complex desktop software, the team used large-context prompts that provided the agent with the 'basic shape' of the application, including UI/UX separation, data structures, and CLI/MCP compatibility requirements. This approach enabled the construction of a functional Photoshop-like clone within 24 hours.

### 2. Rust as the Foundation for Agentic Desktop Apps `[16:10]`

Rust was selected as the core language due to its low defect rates, high performance, and native support for cross-platform deployment. It enables applications to reach near-native speeds while maintaining the flexibility to compile to WASM for web distribution, bypassing the performance overhead of traditional Electron-based apps.

### 3. Agentic vs. Human-In-The-Loop Development Strategies `[17:39]`

The speaker advises applying agentic development differently based on task type: humans should manage sensitive backend work, schema migrations, and API design, while agents can autonomously handle the development of immutable desktop components, games, and UI elements with high confidence.

### 4. The Autonomous Software Factory Model `[18:10]`

ArtCraft is developing an 'autonomous software factory' that automates the full lifecycle of software production, including issue ingestion, triage, development, and post-training evaluation. All agent decisions are captured as training data to improve decision trees and future performance.

### 5. Decoupling UI/UX through Modularity `[15:50]`

By decomposing desktop apps into small, reusable 2D and 3D primitives and libraries, the team enables non-technical contributors to build customized interfaces. This allows users to strip away bloat and constrain applications to specific professional workflows, essentially 'vibe coding' custom tools.

## Technical Concepts & Tools Mentioned

- Rust
- WASM
- MCP (Model Context Protocol)
- Electron
- Unreal Engine
- CodeRabbit
- NetBSD

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `03:40` | **The Shift from Ownership to Extraction** | Discussion on how the web evolved from open protocols and individual ownership to extractive, rent-seeking platforms. |
| `09:20` | **Cloning Photoshop via AI** | Technical overview of prompting an agent to build a professional-grade image editor with CLI and MCP support. |
| `16:10` | **Why Rust Wins** | Justification for choosing Rust over Electron to achieve high-performance desktop apps. |
| `18:10` | **The Autonomous Factory** | Architecture overview of an autonomous system that triages and develops code for complex software projects. |

## Actionable Takeaways for AI Engineers

- Adopt Rust for long-term project stability and performance in desktop AI agent applications.
- Use large-context architectural prompts to define system boundaries before initiating agentic coding tasks.
- Transition from human-only coding to an autonomous factory model for low-risk, UI-heavy codebases.
- Prioritize building modular primitives that allow non-technical users to customize their own application interfaces.

## Transcript Review Notes

Keynote-style presentation detailing the journey and technical architecture of the ArtCraft project. Highly focused on open-source philosophy, agentic development, and engineering strategy.
