---
title: Our Agents Shipped 6,000 PRs. Now They Build Features — Alex Lebedev, PostHog
video_id: bQp756z71R0
url: https://www.youtube.com/watch?v=bQp756z71R0
published_at: '2026-12-15T20:00:32+00:00'
published_date: '2026-12-15'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Alex Lebedev — AI Research and Self-Driving Team, PostHog
tags:
- agent-memory
- autonomous-agents
- code-review
- coding-agents
- evals
- observability
tldr: Alex Lebedev breaks down how PostHog built its open-source self-driving product pipeline—which surfaced
  315k+ reports, created 66k+ PRs (23k+ merged), and launched 2.8M+ sandboxes between July and October
  across 10.7k orgs—and evolved it from reactive bug fixing into an autonomous feature factory. The core
  engineering thesis is that code generation is now cheap; the hard problems are deduplication, aggressive
  noise filtering, durable memory, rubric-based benchmarking at trillion-token scale, and post-merge verification
  so humans only spend attention on what matters.
learning_points_preview:
- Six-stage signal-to-PR pipeline with batch buffering
- Verified reports outweigh code generation as the product
- Autonomous Scouts require durable markdown memory
- Noise reduction via neural ranking and autoresearch
concepts_and_tools:
- PostHog Self-Driving
- Replay Vision
- PostHog Error Tracking
- PostHog Data Warehouse
- npx @posthog/wizard self-driving
- Modal (long-living sandboxes)
- Scouts
- StampHog
- Greptile
- CodeRabbit
- autoresearch
- GEPA (rubric-guided optimization)
thumbnail: https://i3.ytimg.com/vi/bQp756z71R0/hqdefault.jpg
reading_time_minutes: 7
model: gemini-helium
method: gemini-youtube-video
summarized_at: '2026-12-28T08:25:51.290680+00:00'
---

# Our Agents Shipped 6,000 PRs. Now They Build Features — Alex Lebedev, PostHog

> **Watch on YouTube:** [https://www.youtube.com/watch?v=bQp756z71R0](https://www.youtube.com/watch?v=bQp756z71R0)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-12-15
> **Speakers:** Alex Lebedev — AI Research and Self-Driving Team, PostHog

## TL;DR

Alex Lebedev breaks down how PostHog built its open-source self-driving product pipeline—which surfaced 315k+ reports, created 66k+ PRs (23k+ merged), and launched 2.8M+ sandboxes between July and October across 10.7k orgs—and evolved it from reactive bug fixing into an autonomous feature factory. The core engineering thesis is that code generation is now cheap; the hard problems are deduplication, aggressive noise filtering, durable memory, rubric-based benchmarking at trillion-token scale, and post-merge verification so humans only spend attention on what matters.

## Key Learning Points

### 1. Six-stage signal-to-PR pipeline with batch buffering `[07:55]`

PostHog ingests roughly 40 product and external signals (error tracking, session replays, Linear, GitHub Issues, Slack, PGAnalyze) through a six-stage pipeline: Ingest (polling, filtering, shared buffers), Group (semantic clustering and deduplication), Research (agentic root-cause analysis), Assess (LLM reasoning on whether a PR is warranted), Execute (sandboxed agent writes, tests, and opens a PR), and Follow-Up. A deliberate 15-minute buffer before PR generation aggregates duplicate reports from multiple users into one consolidated report and PR instead of spawning hundreds of redundant fixes.

### 2. Verified reports outweigh code generation as the product `[10:25]`

Between July and October, PostHog surfaced 315k+ reports but created only 66k+ PRs (with 23k+ merged across 3.1k+ organizations, and 399+ PRs merged by a single power user). At least half of customers pay primarily for accurate, prioritized reports rather than generated PRs, either handing them to their own coding agents or resolving non-code issues like churn risk manually.

### 3. Autonomous Scouts require durable markdown memory `[17:53]`

PostHog runs 90+ scheduled, single-purpose Scouts internally covering web analytics, churn, ad spend, Discord feedback, feature flag cleanup, competitor comparison accuracy, CI flake fixes, and meta-scouts like agent-feedback that audit other scouts (fixing a CI secret leak autonomously in about 40 minutes). Before adding long-term memory—implemented as long-living sandboxes on Modal storing markdown scratchpads or Karpathy-style wikis of stack quirks, working recipes, and false positives—scouts repeated mistakes and yielded low value.

### 4. Noise reduction via neural ranking and autoresearch `[28:23]`

Flooding an inbox with hundreds of agent-generated findings breaks user trust and pushes teams to deploy yet another agent just to triage the output. PostHog trains a small neural ranking model (iterated with autoresearch) to predict open, action, and fixed rates for top-5 inbox items—lifting Team 2 (PostHog internal) open rate from a 20% random baseline to roughly 58%, compressing 1,600+ weekly org reports down to around 3 actionable items in a typical 3-day personal view.

### 5. Replay Vision captures silent UX failures without exceptions `[32:39]`

Traditional error tracking misses confusing UI flows, dead clicks, and hidden form-validation errors that throw no exceptions. Replay Vision applies a visual encoder and cheap single-condition scanners to consented session replay videos; over the last 30 days it contributed 32% of all self-driving sources (236k triggers, 3.2k projects, 67k reports, and 1.3k merged PRs), including inbox session scanners that diagnose and fix PostHog's own self-driving UI.

### 6. Rubric benchmarking replaces vibes at trillion-token scale `[26:02]`

At roughly 2 to 2.5 trillion tokens consumed per month, even a 5% gain in model selection saves significant spend, so vibe-based evaluation fails. PostHog evaluates Scout variations and models against domain-specific rubrics (for example, checking Salesforce and Clay data verification on account-outreach scouts) and evaluates code review agents by replaying 33 real PostHog incidents to measure how many incident-causing PRs defaults would have caught.

### 7. Post-merge follow-up checks close the agentic loop `[36:00]`

Across 10.7k diverse codebases, an agent opening and merging a green PR does not guarantee it resolved the root cause rather than chasing a red herring. Before merging, research binds a cheap metric or CI check and a monitoring window (30 minutes by default); if the check fails or regresses post-merge, the same signal automatically reopens a linked follow-up report.

### 8. Three-layer isolation for high-volume automated code review `[50:40]`

Generating up to 10,000 PRs per month internally pushed PostHog to replace Greptile and CodeRabbit with an internal review pipeline (paired with StampHog for low-risk auto-approvals) that discards over 90% of raw LLM bug findings. To prevent self-confirmation bias, roles are isolated in separate sandboxes and across model families: a model never reviews code it wrote, never validates findings it reviewed, and never implements fixes from findings it validated.

## Technical Concepts & Tools Mentioned

- PostHog Self-Driving
- Replay Vision
- PostHog Error Tracking
- PostHog Data Warehouse
- npx @posthog/wizard self-driving
- Modal (long-living sandboxes)
- Scouts
- StampHog
- Greptile
- CodeRabbit
- autoresearch
- GEPA (rubric-guided optimization)
- Karpathy-style markdown wiki
- GitHub Issues
- Linear
- Slack
- Discord
- Salesforce
- Clay
- PGAnalyze
- Cloudflare
- Bit Wombat (demo app)

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `03:08` | **Production scale metrics** | Shares July-October self-driving numbers: 315k+ reports surfaced, 66k+ PRs created, 23k+ PRs merged, 2.8M+ sandboxes launched, 10.7k orgs reached, and 399+ PRs merged by one customer. |
| `04:06` | **Live bug-to-PR demo** | Demonstrates clicking a broken tab on his Bit Wombat pet project, correlating the DOM exception and Replay Vision recording, merging the generated PR, and deploying to Cloudflare. |
| `07:55` | **Signal-to-PR pipeline architecture** | Walks through the open-source 6-stage pipeline (Ingest, Group, Research, Assess, Execute, PR) and why deduplication and skipping low-value issues matter more than generating code. |
| `11:47` | **Inside PostHog's production inbox** | Shows the live internal inbox where 1,600+ weekly org reports are filtered down to a few personal priority items, plus real signup and feature-flag validation fixes. |
| `17:53` | **Scouts and durable memory** | Introduces 90+ scheduled Scouts backed by markdown scratchpad memory, covering examples from competitor comparison audits to a meta-scout fixing CI secret leaks in 40 minutes. |
| `26:02` | **Rubric benchmarking and inbox ranking** | Demonstrates trial-based rubric evaluation for Scout model selection and the neural ranking dashboard tracking open, action, and fixed rates against a 20% random baseline. |
| `32:39` | **Replay Vision and post-merge monitoring** | Details Replay Vision driving 32% of all sources (67k reports in 30 days) and follow-up monitoring windows (30-minute default) that verify fixes after merge. |
| `47:16` | **Q&A on code review, benchmarks, and memory** | Covers PostHog's 33-incident code review benchmark, isolated three-layer review/validation/fix sandboxes discarding 90%+ of LLM findings, and Modal-hosted markdown memory. |

## Actionable Takeaways for AI Engineers

- Add a 15-minute ingestion buffer and semantic clustering before spawning coding agents so concurrent user complaints produce one consolidated report and PR rather than duplicate token burn.
- Give scheduled background agents durable markdown scratchpads (or a small wiki) of stack quirks, working recipes, and false positives, and require them to read it before every run.
- Build a small ranking layer and report cap based on real open/action/fix telemetry—earning trust depends more on what your agents suppress than on how many PRs they open.
- Attach a cheap post-merge CI or metric check with a default monitoring window to every agent PR, and automatically reopen a linked report if the underlying issue persists or returns.
- Isolate review, validation, and implementation into separate sandboxes (ideally across model families) so no model reviews its own code, validates its own findings, or implements fixes for findings it validated.

## Transcript Review Notes

Interactive workshop and live demo recorded at AI Engineer Code Summit (November 10, 2026, Workshop Room 2, ~58 min) featuring live production PostHog dashboards, audience-submitted feature requests on a personal app, slide walkthroughs, and audience Q&A. Slide metrics were cross-verified directly against on-screen frames where ASR slightly garbled numbers (e.g., 66k+ PRs created, 315k+ reports, 399+ PRs by one user, 90+ scouts, 32% Replay Vision share).
