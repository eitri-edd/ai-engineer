---
title: AI Writes Code Faster Than Uber Can Merge It - Preetam Dwivedi & Manjari Akella, Uber
video_id: hX140a5klW0
url: https://www.youtube.com/watch?v=hX140a5klW0
published_at: '2026-11-09T07:00:15+00:00'
published_date: '2026-11-09'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Preetam Dwivedi (Staff Engineer, Uber)
- Manjari Akella (Senior Engineer, Uber)
tags:
- cicd
- developer-productivity
- engineering-management
- monorepo
- scaling
tldr: Uber scaled their monorepo merge process to handle a 44% surge in AI-generated PRs by evolving from
  a strict pre-merge queue to a hybrid model. They combined admission gating and conflict graph relaxation
  with post-merge validation to maintain throughput without sacrificing long-term repository stability.
learning_points_preview:
- Managing Scale with Merge Queues
- Admission Gating for Throughput Control
- Implementing Deferrals for Better UX
- Conflict Relaxation via Graph Scoring
concepts_and_tools:
- Submit Q
- Stovepipe
- Jaccard Scoring
- Monorepo Architecture
- CI/CD Pipelines
thumbnail: https://i.ytimg.com/vi/hX140a5klW0/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:09:17.862737+00:00'
---

# AI Writes Code Faster Than Uber Can Merge It - Preetam Dwivedi & Manjari Akella, Uber

> **Watch on YouTube:** [https://www.youtube.com/watch?v=hX140a5klW0](https://www.youtube.com/watch?v=hX140a5klW0)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-09
> **Speakers:** Preetam Dwivedi (Staff Engineer, Uber), Manjari Akella (Senior Engineer, Uber)

## TL;DR

Uber scaled their monorepo merge process to handle a 44% surge in AI-generated PRs by evolving from a strict pre-merge queue to a hybrid model. They combined admission gating and conflict graph relaxation with post-merge validation to maintain throughput without sacrificing long-term repository stability.

## Key Learning Points

### 1. Managing Scale with Merge Queues `[03:10]`

To prevent trunk breakage, Uber uses 'Submit Q' to predict the future state of the repository. By testing combinations of pending PRs against the trunk, they ensure that multiple concurrent changes remain compatible before landing.

### 2. Admission Gating for Throughput Control `[08:00]`

During peak hours, expensive changes (those affecting many targets/the entire build graph) are rejected to protect queue capacity. This forces developers to resubmit these during off-peak times, keeping the queue free for smaller, high-velocity changes.

### 3. Implementing Deferrals for Better UX `[10:40]`

Instead of hard rejection, expensive changes are sent to a 'deferred queue.' The system automatically replays these into the main queue when system capacity allows, removing the manual burden from developers to time their resubmissions.

### 4. Conflict Relaxation via Graph Scoring `[14:30]`

By using Jaccard similarity scores on target overlaps, the system identifies 'weak' dependencies in the conflict graph. It drops these weak edges to force parallelism, ensuring at least 50% queue parallelism even when changes theoretically conflict.

### 5. Post-Merge Validation with Stovepipe `[20:00]`

Because conflict relaxation allows potentially broken code to land, 'Stovepipe' acts as a post-merge safety net. It maintains a 'verified main' pointer that only advances once a range of commits has been proven to build and pass tests successfully.

## Technical Concepts & Tools Mentioned

- Submit Q
- Stovepipe
- Jaccard Scoring
- Monorepo Architecture
- CI/CD Pipelines

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:10` | **The Trunk Instability Problem** | Demonstrates why independent CI passes fail when multiple PRs merge in sequence. |
| `03:40` | **Submit Q Mechanics** | Explains predictive modeling for merging multiple PRs to keep the trunk green. |
| `06:10` | **Impact of AI-Generated PRs** | Highlights the 44% throughput increase in 2 months due to AI, leading to 4-hour latencies. |
| `14:30` | **Conflict Relaxation Logic** | The technical process of scoring and dropping graph edges to increase concurrency. |
| `20:00` | **Stovepipe Architecture** | How post-merge validation recovers trunk state after intentional conflict relaxation. |

## Actionable Takeaways for AI Engineers

- Prioritize smaller PRs during peak traffic to maintain high throughput and reduce developer wait times.
- Use Jaccard similarity or similar metrics to quantify the 'strength' of code dependencies, allowing for intelligent parallelism in CI.
- Adopt a hybrid validation approach: use strict pre-merge gating for critical paths and looser post-merge validation for high-volume, lower-risk changes.
- Implement an automated 'verified' pointer for your main branch to maintain a known good state for downstream consumers.

## Transcript Review Notes

Technical conference talk detailing specific infrastructure changes made at Uber to handle high-volume PR submission rates generated by AI coding tools.
