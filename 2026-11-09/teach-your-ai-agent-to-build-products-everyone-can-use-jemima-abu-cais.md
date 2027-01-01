---
title: Teach Your AI Agent to Build Products Everyone Can Use - Jemima Abu, CAIS
video_id: YV1x6gCdgQA
url: https://www.youtube.com/watch?v=YV1x6gCdgQA
published_at: '2026-11-09T08:00:12+00:00'
published_date: '2026-11-09'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Jemima Abu (Product Engineer at CAIS, GDE, Microsoft MVP)
tags:
- accessibility
- agentic-workflows
- prompt-engineering
- technical-debt
- web-development
tldr: Building accessible digital products is often neglected due to perceived overhead, but providing
  AI agents with specific accessibility 'skills' improves code quality while reducing cost and development
  time. Engineers must treat accessibility as a foundational requirement rather than an overlay to avoid
  technical debt and legal liability.
learning_points_preview:
- Efficiency gains from accessibility-focused agentic prompts
- The risk of 'blueberry muffin' accessibility
- Preferring native HTML elements over custom JS
- Mitigating AI bias through codebase audits
concepts_and_tools:
- WAI-ARIA
- Semantic HTML
- Figma
- Chrome/Google Modern Web Guidance
- Americans with Disabilities Act (ADA)
thumbnail: https://i.ytimg.com/vi/YV1x6gCdgQA/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:09:07.009350+00:00'
---

# Teach Your AI Agent to Build Products Everyone Can Use - Jemima Abu, CAIS

> **Watch on YouTube:** [https://www.youtube.com/watch?v=YV1x6gCdgQA](https://www.youtube.com/watch?v=YV1x6gCdgQA)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-09
> **Speakers:** Jemima Abu (Product Engineer at CAIS, GDE, Microsoft MVP)

## TL;DR

Building accessible digital products is often neglected due to perceived overhead, but providing AI agents with specific accessibility 'skills' improves code quality while reducing cost and development time. Engineers must treat accessibility as a foundational requirement rather than an overlay to avoid technical debt and legal liability.

## Key Learning Points

### 1. Efficiency gains from accessibility-focused agentic prompts `[04:15]`

Integrating accessibility guidelines into agent prompts resulted in a 66% decrease in development time (from 15 to 5 minutes) and lower token usage in the speaker's experiment. Pre-defining constraints forces the model to select efficient native elements rather than verbose custom implementations.

### 2. The risk of 'blueberry muffin' accessibility `[07:30]`

Retrofitting accessibility (e.g., arbitrarily adding aria-labels) after a product is built is ineffective and often results in a poor user experience. Accessibility must be 'baked in' from the beginning, mirroring the way design systems ensure consistent implementation of accessible components.

### 3. Preferring native HTML elements over custom JS `[06:45]`

AI models often default to over-engineered JavaScript solutions for UI components. By forcing agents to prioritize semantic HTML (e.g., using <details> for accordions instead of custom JS), you leverage browser-native, keyboard-accessible, and pre-tested functionality.

### 4. Mitigating AI bias through codebase audits `[09:30]`

AI agents frequently inherit bad practices from existing, inaccessible codebases, creating a feedback loop of negative technical debt. Developers should run proactive agentic audits on the codebase to fix accessibility regressions before training or prompting agents on that code.

### 5. Defining strict accessibility skills for agents `[11:00]`

To ensure consistency, developers should create a 'skill' definition for agents that mandates semantic HTML, keyboard-only interaction support, and discourages the over-use of WAI-ARIA labels. This acts as a 'map' for the agent, preventing it from straying into non-standard patterns.

## Technical Concepts & Tools Mentioned

- WAI-ARIA
- Semantic HTML
- Figma
- Chrome/Google Modern Web Guidance
- Americans with Disabilities Act (ADA)

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `00:00` | **The Blind Accessibility Experiment** | An interactive demonstration showing why UI muscle memory and accessibility are critical. |
| `03:45` | **Experimental Data** | Comparison of agent performance metrics with vs. without accessibility-focused prompting. |
| `05:30` | **Preventing AI-Induced Inaccessibility** | Discussion on how models inherit and propagate human-made accessibility issues. |
| `08:15` | **Business Impact** | Explaining the correlation between accessibility, user retention, and legal risks. |
| `09:45` | **Implementation Strategies** | Tactical steps to enforce accessibility standards through agent skills and audit loops. |

## Actionable Takeaways for AI Engineers

- Create a mandatory accessibility 'system prompt' or 'skill' for all coding agents used in your CI/CD or development workflow.
- Perform a code audit on existing repositories before using them as context for AI fine-tuning or RAG to ensure you aren't training agents on inaccessible patterns.
- Shift focus from using third-party accessibility overlays to implementing native HTML5 elements that are accessible by default.
- Adopt a design system approach to ensure that once a component is made accessible, the improvement propagates throughout the entire product.

## Transcript Review Notes

The talk is a conference-style presentation focused on the intersection of AI engineering, developer experience (DX), and web accessibility compliance.
