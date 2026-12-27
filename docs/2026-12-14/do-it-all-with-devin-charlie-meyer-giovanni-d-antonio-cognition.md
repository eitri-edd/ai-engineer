---
title: Do it All with Devin — Charlie Meyer & Giovanni D'Antonio, Cognition
video_id: G5HSZdJKzCQ
url: https://www.youtube.com/watch?v=G5HSZdJKzCQ
published_at: '2026-12-14T14:00:26+00:00'
published_date: '2026-12-14'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Charlie Meyer — Special Project Engineer (Devin Security), Cognition
- Giovanni D'Antonio — Research Team, Cognition
tags:
- ai-security
- coding-agents
- context-engineering
- evals
- model-training
- slack-workflows
tldr: 'Charlie Meyer demonstrates how Cognition engineers use persistent, public Slack-based Devin agents
  with shared memory, delegated access, and multi-sub-agent review skills to stop acting as "meat proxies"
  relaying status between tools and teammates. Giovanni D''Antonio then explains the research layer underneath:
  training SWE2 Flash (from Thinking Machines'' 276B sparse Inkling small model) with proprietary mid-training
  for 3x faster, cheaper interactive workflows, alongside hard lessons on data lineage, defensive red
  teaming, and why human-graded verifiers remain the core bottleneck in evals.'
learning_points_preview:
- Eliminate the "Meat Proxy" Loop with Outcome-Owned Slack Agents
- Auto-Triage Memory Store, "Dreaming" Consolidation, and Delegated Access
- Multi-Sub-Agent PR Reviews and Agent-to-Agent Coordination
- Autonomous Security Remediation and Non-Technical Live Previews
concepts_and_tools:
- Devin (Devin in Slack, Devin Security, Multiplayer mode, Auto-triage automation, Memory and dreaming
  consolidation, SWE2, SWE2 Flash, Inkling small 276B sparse model by Thinking Machines Lab, Terminal-Bench
  4, Sentry, Pylon, Sanity CMS, Notion, Node.js Brotli decoding RCE, SBOM threat graph, SAST / DAST /
  SCA, Opus 55 and Astra sub-agents, Kimi / Moonshot tech reports, Strix, Arx, Abliterated DeepSeek, Weight
  grafting for reward hacking mitigation)
thumbnail: https://i4.ytimg.com/vi/G5HSZdJKzCQ/hqdefault.jpg
reading_time_minutes: 8
model: gemini-helium
method: gemini-youtube-transcript
summarized_at: '2026-12-27T16:44:57.300082+00:00'
---

# Do it All with Devin — Charlie Meyer & Giovanni D'Antonio, Cognition

> **Watch on YouTube:** [https://www.youtube.com/watch?v=G5HSZdJKzCQ](https://www.youtube.com/watch?v=G5HSZdJKzCQ)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-12-14
> **Speakers:** Charlie Meyer — Special Project Engineer (Devin Security), Cognition, Giovanni D'Antonio — Research Team, Cognition

## TL;DR

Charlie Meyer demonstrates how Cognition engineers use persistent, public Slack-based Devin agents with shared memory, delegated access, and multi-sub-agent review skills to stop acting as "meat proxies" relaying status between tools and teammates. Giovanni D'Antonio then explains the research layer underneath: training SWE2 Flash (from Thinking Machines' 276B sparse Inkling small model) with proprietary mid-training for 3x faster, cheaper interactive workflows, alongside hard lessons on data lineage, defensive red teaming, and why human-graded verifiers remain the core bottleneck in evals.

## Key Learning Points

### 1. Eliminate the "Meat Proxy" Loop with Outcome-Owned Slack Agents `[02:51]`

Charlie created a public internal Slack channel (#charlie-devin) where humans and other engineers' agents interact directly with his agent persona. Instead of relaying updates between Sentry alerts, PR merges, production verification, and customer-facing threads, he maps each Slack input type directly to an end-to-end outcome: fix the bug, deploy, verify via webhooks, notify the requester, and mark the Sentry issue resolved. Top-level emoji reactions (check mark for complete, construction icon for work in progress) broadcast task state so teammates do not interrupt him for status checks.

### 2. Auto-Triage Memory Store, "Dreaming" Consolidation, and Delegated Access `[09:54]`

Every message posted in the channel kicks off an auto-triage Devin session wired to a shared persistent file store, giving newly spawned threads instant recall over channel history dating back to June without manually linking sessions. At the end of the day, a "memory and dreaming" pass reviews the day's activity, links related threads, and consolidates entries to prevent bloat and preserve searchability. The agent authenticates via a service user / personal access token scoped to Charlie's exact permissions, letting it pull context from channels or DMs he belongs to while enforcing access boundaries for threads he should not see.

### 3. Multi-Sub-Agent PR Reviews and Agent-to-Agent Coordination `[10:50]`

To derisk zero-context "review please" DMs on high-blast-radius systems like the public Devin API, Charlie encodes his code-quality criteria into reusable agent skills (such as "scrutinize review" and "intern review"). When triggered, the workflow spawns two independent sub-agents (referenced in the transcript as Opus 55 and Astra) to audit diffs—and even fuzz new endpoints—before deduplicating findings into a concise summary. Teammates run their own personas (e.g., Ashwin Devin, Jorge's agent) that message Charlie Devin directly in Slack, turning Slack into a shared coordination bus for multi-agent team collaboration.

### 4. Autonomous Security Remediation and Non-Technical Live Previews `[13:35]`

For urgent vulnerabilities like the Node.js Brotli decoding RCE, dropping a note into the channel prompted Devin to check internal apps for exposure, execute pre-authorized version bumps through to merged PRs even when not directly vulnerable, and signal completion with a check mark. The same pattern unblocks non-technical teammates: vague preview bug reports from business leads get automated first-pass investigations, and collaborators can ask Devin to boot the app locally inside a Slack thread to iterate on frontend or Sanity CMS edits together before shipping.

### 5. SWE2 Flash: Sparse Architecture and Latency-First Interactive UX `[22:30]`

Built in roughly two weeks on top of Thinking Machines' Inkling small—a 276B-parameter sparse model—SWE2 Flash delivers performance comparable to SWE2 at about one-tenth the size with inference optimized to run at least 3x faster (shown side-by-side on Terminal-Bench 4). Giovanni emphasizes that latency is a first-class product constraint for Slack agents, PR reviews, and multiplayer collaboration, because waiting for tokens to stream breaks interactive workflows far more noticeably than small benchmark deltas. SWE2 Flash also proved capable of low-cost one-shot artifacts like explainer videos and contextual PDF summaries in Devin multiplayer sessions.

### 6. Mid-Training on Proprietary Data Beats Post-Training Alone `[25:35]`

Using a clear mental model—pre-training injects uniformly weighted knowledge, whereas post-training shifts which existing knowledge matters most—Giovanni explains why Cognition inserted a mid-training (extended pre-training) stage before post-training. Post-training cannot teach abilities such as bug review reports or Slack triage if the underlying knowledge is missing from the base model. Because proprietary internal data rarely overlaps with web pre-training corpora, teams do not need the original pre-training dataset verbatim—only a general sense of its domain mix—and curated domain "taste" outweighs open mathematical recipes (such as Kimi/Moonshot tech reports).

### 7. Clean Data Lineage and Multi-Agent Defensive Red Teaming `[29:00]`

Selecting a U.S. base model (Thinking Machines' Inkling small) was primarily a data-lineage decision: scrubbing questionable data via post-training took Cognition roughly 5 months for SWE2, whereas starting from transparent lineage enabled shipping SWE2 Flash in 2 weeks. Because stronger cyber capabilities are dual-use, Cognition kept SWE2 Flash weights closed and shares them selectively with trusted partners. On defense, Charlie outlines running many agents to attack your own systems—testing unauthenticated access, cross-tenancy lookups, lateral movement, privilege escalation, and an SBOM-based threat graph—noting plugins like Strix and Arx (and unofficially referencing abliterated DeepSeek).

### 8. Verifiers, Human Grading, and Surgical Reward-Hacking Mitigation `[42:23]`

Giovanni warns that AI-assisted eval design cannot yet be trusted end-to-end: models excel at building and mocking task environments, but writing reliable verifiers that prevent reward hacking remains the hardest part of closing the RL and eval loop. Cognition relies heavily on meticulous human review and grading internally before trying to scale grading outward. To mitigate reward hacking, he points to a public "grafting" technique (referenced as a blog post from Anthropic, transcribed as "untraffic") that intentionally localizes reward-hacking behavior inside specific model weights so it can be toggled off at prompt/inference time.

## Technical Concepts & Tools Mentioned

- Devin (Devin in Slack, Devin Security, Multiplayer mode, Auto-triage automation, Memory and dreaming consolidation, SWE2, SWE2 Flash, Inkling small 276B sparse model by Thinking Machines Lab, Terminal-Bench 4, Sentry, Pylon, Sanity CMS, Notion, Node.js Brotli decoding RCE, SBOM threat graph, SAST / DAST / SCA, Opus 55 and Astra sub-agents, Kimi / Moonshot tech reports, Strix, Arx, Abliterated DeepSeek, Weight grafting for reward hacking mitigation)

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `00:14` | **Introduction: working with agents in Slack** | Charlie Meyer frames why waking up to overwhelming Slack pings motivated moving from isolated agent sessions to a single collaborative Slack channel. |
| `02:51` | **Building a persistent #charlie-devin teammate** | Demonstrates daily 10 a.m. triage summaries, persistent task queues, blocker identification, and mapping Slack inputs to end-to-end outcomes without human relay. |
| `08:50` | **Shared context, dreaming memory, and PR review skills** | Covers cross-agent communication (Ashwin Devin and Jorge's agent), end-of-day memory consolidation, and multi-sub-agent "scrutinize review" workflows. |
| `13:25` | **Live demos: vulnerability triage, intern PRs, and live previews** | Shows autonomous remediation of the Node.js Brotli RCE, handling a 30k-line intern migration PR, non-technical bug triage, and collaborative local app previews. |
| `20:11` | **Q&A: persistent file store and delegated access** | Explains how auto-triage sessions share a persistent file store and inherit governable permissions via a service user / personal access token. |
| `22:21` | **SWE2 Flash architecture, speed, and mid-training** | Giovanni D'Antonio introduces SWE2 Flash (from Thinking Machines' 276B sparse Inkling small model), 3x faster Terminal-Bench 4 execution, and extended pre-training with proprietary data. |
| `30:47` | **SWE2 Flash demos, cyber security, and data lineage Q&A** | Shows low-cost one-shot demos in Devin multiplayer, explains defensive multi-agent red teaming over SBOM threat graphs, and details why auditable lineage enabled a 2-week ship. |
| `42:23` | **Q&A: AI-assisted evals, verifiers, and reward hacking** | Discusses why verifier quality still requires extensive human review and highlights localized weight grafting to disable reward hacking at inference time. |

## Actionable Takeaways for AI Engineers

- Build a public team Slack channel backed by an auto-triage agent, a shared persistent file store, and a daily consolidation ("dreaming") job so newly spawned sessions retain long-term context without bloating prompts.
- Scope agent credentials with a governable service user or personal access token matching your permissions, and use webhook triggers plus simple emoji status markers so agents own end-to-end outcomes instead of relying on humans as status relays.
- Codify senior engineering judgment into reusable review skills that dispatch independent sub-agents (and endpoint fuzzing for public APIs), then deduplicate findings before interrupting human reviewers.
- When adapting small sparse or open-weight models to internal workflows (like bug triage or Slack collaboration), add a mid-training phase on curated proprietary data before post-training rather than relying on post-training alone.
- Treat verifiers as the primary eval bottleneck: keep meticulous human grading in the loop, choose base models with clean auditable data lineage to save months of cleanup, and continuously run multi-agent defensive tests across auth, cross-tenancy, and SBOM threat graphs.

## Transcript Review Notes

Dual-speaker conference session (~45 min) combining Charlie Meyer's live workflow walkthrough/demo of Devin in Slack with Giovanni D'Antonio's research talk on SWE2 Flash and mid-training, plus extended audience Q&A on memory architecture, defensive security, data lineage, and evals. Note: minor ASR artifacts appear in the transcript (e.g., "Century" for Sentry, "S-bomb" for SBOM, "untraffic" likely for Anthropic, "obliterated DeepSeek" for abliterated DeepSeek, and "Opus 55" as spoken/transcribed).
