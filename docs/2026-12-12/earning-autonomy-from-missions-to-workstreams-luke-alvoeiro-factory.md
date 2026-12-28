---
title: 'Earning Autonomy: From Missions to Workstreams — Luke Alvoeiro, Factory'
video_id: PEkRWqhBbl4
url: https://www.youtube.com/watch?v=PEkRWqhBbl4
published_at: '2026-12-12T14:00:33+00:00'
published_date: '2026-12-12'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Luke Alvoeiro (Core Agent Team Lead, Factory)
tags:
- agent-orchestration
- coding-agents
- evals
- sandboxing
- software-factory
- tool-use
tldr: 'Factory''s Luke Alvoeiro explains why production teams get the most from coding agents by ramping
  autonomy gradually—checkpoint by checkpoint—rather than handing over full control on day one. Drawing
  lessons from their earlier Missions product, Factory rebuilt around Workstreams: an OS-inspired platform
  combining programmatic tool calling, pluggable VPC sandboxes, shared agent memory, policy-isolated risk
  judging, and regret-free merge rate tracking. Running Workstreams internally, Factory ships 52% of its
  PRs from autonomous workstreams and hit ~800 weekend PRs with Droid writing 99% and reviewing all of
  them.'
learning_points_preview:
- Why Upfront Multi-Agent Plans (Missions) Hit a Ceiling
- Programmatic Tool Calling Cuts Agent Token Spend by ~16x
- Decouple Compute With Reusable, VPC-Pluggable Sandbox Environments
- Replace Rigid Agent DAGs With OS-Style Workstream Orchestrators
concepts_and_tools:
- Factory
- Droid
- Missions
- Workstreams
- Environments (sandbox definitions)
- Programmatic tool calling (code mode)
- Risk judge (mainline policy evaluation)
- Regret-free merge rate
- Autonomy levels (L1-L4)
- Linear
- Sentry
- Slack
thumbnail: https://i1.ytimg.com/vi/PEkRWqhBbl4/hqdefault.jpg
reading_time_minutes: 6
model: gemini-helium
method: gemini-youtube-transcript
summarized_at: '2026-12-28T08:22:09.024844+00:00'
---

# Earning Autonomy: From Missions to Workstreams — Luke Alvoeiro, Factory

> **Watch on YouTube:** [https://www.youtube.com/watch?v=PEkRWqhBbl4](https://www.youtube.com/watch?v=PEkRWqhBbl4)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-12-12
> **Speakers:** Luke Alvoeiro (Core Agent Team Lead, Factory)

## TL;DR

Factory's Luke Alvoeiro explains why production teams get the most from coding agents by ramping autonomy gradually—checkpoint by checkpoint—rather than handing over full control on day one. Drawing lessons from their earlier Missions product, Factory rebuilt around Workstreams: an OS-inspired platform combining programmatic tool calling, pluggable VPC sandboxes, shared agent memory, policy-isolated risk judging, and regret-free merge rate tracking. Running Workstreams internally, Factory ships 52% of its PRs from autonomous workstreams and hit ~800 weekend PRs with Droid writing 99% and reviewing all of them.

## Key Learning Points

### 1. Why Upfront Multi-Agent Plans (Missions) Hit a Ceiling `[02:12]`

Factory's earlier Missions product excelled at clear, verifiable long-horizon migrations, but broke down for day-to-day engineering across three dimensions: it assumed upfront planning with no interactive mid-run steering, it isolated context to a single user so teams couldn't compound learnings, and inserting adversarial review at every milestone exploded scope from roughly 60 features to over 200 with runaway token bills and timelines.

### 2. Programmatic Tool Calling Cuts Agent Token Spend by ~16x `[04:40]`

Treating multi-agent orchestration like an operating system starts with eliminating compounding inefficiencies in the agent harness across thousands of turns (extra inference calls, bloated tool results, prompt cache misses). Switching to programmatic tool calling ('code mode')—where the model writes a small program to batch tool execution and print only the relevant summary—reduced moving 150 Linear tickets from ~30 inference requests and ~1M tokens down to ~60k tokens, while Factory also tunes the harness to smooth out behavioral jaggedness across frontier models.

### 3. Decouple Compute With Reusable, VPC-Pluggable Sandbox Environments `[05:45]`

Remote Missions stalled because a single machine ran all agent work, causing agents to contend for files and system resources. Factory introduced Environments—reusable sandbox definitions bundling repos, tools, and dependencies—managed by a single governable control plane but executed inside the customer's own VPC (EC2, Kubernetes, etc.), making compute pluggable in the same way BYO and automodel layers make models pluggable.

### 4. Replace Rigid Agent DAGs With OS-Style Workstream Orchestrators `[06:54]`

Rigid rule-based agent DAGs reproduced Missions' cost, fragility, and poor generalization. A Workstream instead pairs a standing goal with an identity (starting as the individual user and graduating to a service account with org-controlled credentials), an environment, memory, and a lightweight orchestrator that delegates by area of ownership. Orchestrators can also establish proactive intake loops—for example, polling Slack channels every 30 minutes, deduplicating against Linear issues and Sentry alerts, and drafting specs against the workstream's goal.

### 5. Graduate Autonomy Checkpoints From L1 to L4 Based on Evidence `[09:28]`

Every signal follows the same standardized stages—spec creation, PR stewardship, and merge—regardless of output type. Instead of an all-or-nothing trust decision, owners set a per-workstream autonomy dial: L1 pauses for human review at spec, PR, and pre-merge, while L4 automerges by default. Teams only unlock the next checkpoint after observing consistent accuracy and quality at the current stage.

### 6. Use a Shared Filesystem for Compounding Memory and Parallel Fan-Out `[10:18]`

To stop agents from starting cold and repeating past mistakes, each Workstream exposes a shared filesystem storing agent memory and versioned skills. Agents proactively pull teammates' related PRs and review comments to update those artifacts, and the orchestrator uses the same folder as a coordination bus—assigning write paths when fanning out dozens of investigative agents (e.g., diagnosing checkout latency) and merging their findings.

### 7. Isolate Risk-Judge Policies on Mainline to Prevent Self-Modification `[11:30]`

Every PR undergoes code review, security review, and dedicated QA against a live preview before hitting a risk judge that checks out the branch to build and test the exact diff. Crucially, the risk judge loads its policy strictly from the mainline branch so a proposed change cannot rewrite the rules it is evaluated against. Weekly droids mine acted-on review comments to update guidelines, while daily droids trace reverts, hotfixes, and Sentry regressions back to their originating PRs.

### 8. Gate Full Autonomy on Regret-Free Merge Rate vs. Human Baselines `[12:30]`

Factory's north-star metric is regret-free merge rate—the share of merged PRs that never require a revert or follow-up fix—measured side-by-side for droid-written and human-written PRs. Modeled on self-driving car safety bars, L4 automerge is only justified once agent PRs break production less often than human PRs. Internally, Factory shipped ~800 dev-branch PRs in one October weekend (99% droid-authored, 100% droid-reviewed), with 52% of all shipped PRs originating from workstreams—including ~53/week from a Slack bug-fix workstream and ~40/week from a flaky-test workstream.

## Technical Concepts & Tools Mentioned

- Factory
- Droid
- Missions
- Workstreams
- Environments (sandbox definitions)
- Programmatic tool calling (code mode)
- Risk judge (mainline policy evaluation)
- Regret-free merge rate
- Autonomy levels (L1-L4)
- Linear
- Sentry
- Slack
- Amazon EC2
- Kubernetes
- BYO models / automodel

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `00:13` | **Software factory foundations** | Defines a human-centered software factory loop built around signals and five foundations: transparent, modular, governable, efficient, and frontier. |
| `02:12` | **Lessons from Missions** | Breaks down three failure modes of upfront multi-agent plans: non-interruptible UX, scope/cost blowup from milestone adversarial reviews (60 to 200+ features), and isolated single-user context. |
| `04:40` | **Programmatic tool calling** | Shows how code mode cut moving 150 Linear tickets from ~30 inference requests and ~1M tokens to ~60k tokens by batching execution and surfacing only relevant output. |
| `05:45` | **Scalable sandbox Environments** | Introduces reusable sandbox definitions orchestrated by one control plane across customer-owned VPC compute (EC2, Kubernetes). |
| `07:20` | **Workstreams and OS orchestration** | Replaces rigid DAGs with standing goals, identity migration to service accounts, area-of-ownership delegation, and 30-minute Slack/Linear/Sentry triage listeners. |
| `09:28` | **L1-L4 autonomy checkpoints** | Maps spec, PR, and merge gates onto tunable autonomy levels so teams earn trust incrementally before enabling automerge. |
| `11:30` | **Validation, risk judge, and metrics** | Details mainline-anchored risk judging, weekly/daily feedback-mining droids, and measuring regret-free merge rate against human PRs. |
| `13:31` | **Internal production metrics** | Shares Factory's dogfooding stats (~800 weekend PRs, 52% from workstreams, 53/week Slack bugs, 40/week flaky tests) and frames engineers as system regulators. |

## Actionable Takeaways for AI Engineers

- Replace sequential one-tool-at-a-time loops with programmatic tool calling ('code mode') for batch operations to slash inference round-trips and keep raw tool bloat out of the context window.
- Anchor automated risk-judge and validation policies strictly to your mainline branch rather than the PR branch so agents cannot weaken the guardrails evaluating their own diffs.
- Track regret-free merge rate (percentage of PRs requiring no revert or follow-up fix) separately for agent and human PRs, and use parity or outperformance against humans as your quantitative gate for enabling automerge.
- Turn high-friction team feedback into reusable agent artifacts: mine review comments that authors actually acted on weekly, trace reverts/Sentry errors back to originating PRs daily, and store findings in shared memory and versioned skills.
- Start building a software factory by cataloging your existing engineering signals (Slack bug reports, flaky CI jobs, Sentry spikes), picking the highest-waste signal, and assigning it to an L1 workstream with full validation before relaxing checkpoints.

## Transcript Review Notes

15-minute conference talk by Factory's core agent lead covering architecture evolution, harness efficiency numbers, validation design, and internal production metrics.
