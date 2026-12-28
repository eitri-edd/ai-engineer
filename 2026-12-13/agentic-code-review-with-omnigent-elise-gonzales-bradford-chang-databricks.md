---
title: Agentic Code Review with Omnigent — Elise Gonzales & Bradford Chang, Databricks
video_id: TqWEJhxcWzk
url: https://www.youtube.com/watch?v=TqWEJhxcWzk
published_at: '2026-12-13T20:00:15+00:00'
published_date: '2026-12-13'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Elise Gonzales — Product Manager, Databricks (Omnigent)
- Bradford Chang — Solution Architect, Databricks
tags:
- code-review
- coding-agents
- github-actions
- multi-agent
- sandboxing
- tool-policies
tldr: Elise Gonzales and Bradford Chang run a hands-on workshop demonstrating how to build an end-to-end
  agentic code review and repair loop using Omnigent, an open-source meta-harness that wraps coding agents
  like Claude Code, Codex, and Cursor behind a unified YAML-driven layer. By fanning a single pull request
  diff across multiple harnesses, swapping models and review prompts declaratively, and enforcing cross-harness
  tool policies alongside manual repair triggers, teams can offload first-pass triage from overloaded
  human reviewers without sacrificing control or safety.
learning_points_preview:
- Multi-harness cross-review catches bugs single models miss
- Meta-harness architecture unifies routing, control, and native capabilities
- Declarative YAML decouples review criteria and model selection from CI plumbing
- Cross-harness tool policies block actions without crashing agent loops
concepts_and_tools:
- Omnigent (open-source meta-harness)
- Poly (Omnigent multi-harness orchestrator agent)
- Claude Code (Sonnet, Opus)
- Codex (GPT)
- Cursor
- Pi
- Model Context Protocol (MCP)
- Neon AI Gateway
- GitHub Actions
- Declarative YAML policies & OS-level sandboxing
- agentic-sdlc-workshop repository
- omni-resolve agent
thumbnail: https://i1.ytimg.com/vi/TqWEJhxcWzk/hqdefault.jpg
reading_time_minutes: 6
model: gemini-helium
method: gemini-youtube-transcript
summarized_at: '2026-12-28T08:26:23.837729+00:00'
---

# Agentic Code Review with Omnigent — Elise Gonzales & Bradford Chang, Databricks

> **Watch on YouTube:** [https://www.youtube.com/watch?v=TqWEJhxcWzk](https://www.youtube.com/watch?v=TqWEJhxcWzk)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-12-13
> **Speakers:** Elise Gonzales — Product Manager, Databricks (Omnigent), Bradford Chang — Solution Architect, Databricks

## TL;DR

Elise Gonzales and Bradford Chang run a hands-on workshop demonstrating how to build an end-to-end agentic code review and repair loop using Omnigent, an open-source meta-harness that wraps coding agents like Claude Code, Codex, and Cursor behind a unified YAML-driven layer. By fanning a single pull request diff across multiple harnesses, swapping models and review prompts declaratively, and enforcing cross-harness tool policies alongside manual repair triggers, teams can offload first-pass triage from overloaded human reviewers without sacrificing control or safety.

## Key Learning Points

### 1. Multi-harness cross-review catches bugs single models miss `[32:22]`

Facing roughly 4,400 PRs per month on the open-source Omnigent repo, the team uses Poly—a built-in orchestrator agent that runs no edits itself—to dispatch the same PR diff to both Claude Code (Sonnet) and Codex (GPT) in parallel and synthesize their outputs into one report. In the live CSV export demo, both surfaced an authorization leak where the query returned every user's notes instead of filtering by owner, but only Claude Code flagged that the new test failed to catch the bug, illustrating why combining independent harnesses raises review recall.

### 2. Meta-harness architecture unifies routing, control, and native capabilities `[04:04]`

Omnigent wraps existing local agent harnesses (Claude Code, Codex, Cursor, Pi) rather than replacing them, preserving each tool's built-in sub-agents, side chats, skills, and extensions while layering an internal MCP server and common API on top. Through Poly, engineers can run cross-review (one vendor implements, another reviews), fan-out (multiple harnesses tackle a list of issues), or read-only investigations, and match cost tiers or open-source models to specific workflow stages.

### 3. Declarative YAML decouples review criteria and model selection from CI plumbing `[35:15]`

All workflow tuning lives in configuration files rather than GitHub Actions code. Editing a single focus line in review.yaml shifts the bot from a basic correctness/privacy check to a production-readiness prompt emphasizing backward compatibility, failure handling, missing tests, and explicit suppression of style-only nits, while swapping Sonnet for Opus in providers/models.yaml re-routes inference through a single Neon AI Gateway token without touching repository secrets.

### 4. Cross-harness tool policies block actions without crashing agent loops `[56:40]`

To avoid re-implementing safety checks separately for Claude Code, Codex, and other tools (such as blocking Databricks API key leakage), Omnigent enforces declarative policies uniformly across harnesses. In the workshop, a no-search policy forbids repo-wide search so the repair agent can only inspect the diff; when prompted to search for callers of export_notes, a hook intercepts and blocks the tool call, and the agent gracefully adapts to complete the task without erroring out.

### 5. Treat tool policies as guardrails and isolate execution with sandboxes `[50:44]`

The speakers draw a sharp defense-in-depth boundary: declarative policies constrain expected behavior, not untrusted code execution. Because running a PR-comment-triggered repair agent directly on a GitHub Actions runner exposes the environment, repairs are explicitly human-triggered here, whereas in production Omnigent spins up isolated ephemeral machines to execute agent changes and reports results back to GitHub alongside OS-level sandboxing.

### 6. Session forking enables vendor switching and mobile-to-desktop collaboration `[47:21]`

Running Omnigent through a central server exposes sessions across desktop and mobile surfaces, allowing engineers to inspect agent transcripts, chime in, or fork a live session mid-task to a different harness (for example, switching from Claude Code to Codex). This solves practical rate-limit and token-exhaustion bottlenecks by letting teams draw from existing subscriptions and gateways as one pool instead of maintaining handoff scripts.

### 7. Issue-to-PR automation extends beyond code review to full reproduction `[59:00]`

In production on the Omnigent repository, incoming GitHub issues automatically spin up a reproduction agent to establish a consistent repro before passing it to an omni-resolve agent that opens a PR for maintainer review. The same declarative pattern powers auto-triage (P0/P1/P2), fast first replies, sensitive-path policies, failing-test repairs, scheduled cleanup sweeps, and automated release-note generation.

## Technical Concepts & Tools Mentioned

- Omnigent (open-source meta-harness)
- Poly (Omnigent multi-harness orchestrator agent)
- Claude Code (Sonnet, Opus)
- Codex (GPT)
- Cursor
- Pi
- Model Context Protocol (MCP)
- Neon AI Gateway
- GitHub Actions
- Declarative YAML policies & OS-level sandboxing
- agentic-sdlc-workshop repository
- omni-resolve agent

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `01:10` | **The 4,400 PRs/month review bottleneck** | Elise frames why human attention cannot keep up with AI-generated PR volume and cites a real terminal-exit reply-loss bug caught by an agent before human review. |
| `04:04` | **Omnigent meta-harness overview** | Explains the unified API over multiple coding harnesses, cross-harness policies, OS-level sandboxing, collaborative sessions, and custom YAML agents. |
| `13:06` | **Neon AI Gateway and GitHub secrets setup** | Walks attendees through provisioning a single gateway base URL and token as repository secrets so any model can be swapped in YAML without changing credentials. |
| `27:32` | **Opening the PR and running Poly review** | Triggers the automated GitHub Actions review against the CSV export branch, running Claude Code and Codex in parallel and consolidating results. |
| `32:22` | **Comparing multi-harness review findings** | Inspects the owner-filtering data leak caught by the review and highlights a missing-test finding flagged exclusively by Claude Code and missed by Codex. |
| `35:15` | **Swapping review focus and reviewer model** | Edits review.yaml to drop style-only nits and focus on production readiness, then updates providers/models.yaml from Sonnet to Opus and re-runs the PR review. |
| `40:27` | **Omnigent UI, MCP, and session forking** | Demos the desktop/mobile Omnigent interface, Poly's cross-review and fan-out modes, built-in MCP orchestration, and mid-session switching across harnesses. |
| `48:50` | **Bounded PR repair and policy hook enforcement** | Triggers a manual repair via PR comment that adds a parameterized WHERE owner filter and regression test, then shows a hook blocking repo-wide search without crashing the run. |

## Actionable Takeaways for AI Engineers

- Run at least two distinct harnesses or model vendors on the same PR diff and consolidate findings—disagreements frequently surface high-signal gaps like inadequate tests that a single reviewer misses.
- Store review prompts, model selections, and tool policies in declarative YAML backed by a single inference gateway credential so teams can iterate on review signal (for example, suppressing style-only comments) and cost tiers without modifying CI pipelines.
- Pair declarative cross-harness tool policies (to restrict scope like diff-only access or block sensitive actions gracefully via hooks) with ephemeral VM/container sandboxing whenever agents execute code or modify branches.
- Gate write-capable repair agents behind explicit maintainer triggers (such as PR comments) when running on shared CI runners to prevent untrusted contributors from executing arbitrary workflows.
- Prioritize high-leverage SDLC automations that protect human attention first—specifically automated issue reproduction before code review or triage—and wire reproducible issues into a human-approved PR repair loop.

## Transcript Review Notes

Recorded 62-minute hands-on AI Engineer workshop using the open-source omnigent-ai/agentic-sdlc-workshop repo. Includes live setup pauses for attendee Neon credits and GitHub forks, audience Q&A on MCP wrapping and session forking, and live CI demonstrations of multi-harness review, YAML reconfiguration, comment-triggered repair, and hook-based policy enforcement. A few spoken model version IDs appear garbled in auto-transcription and are omitted in favor of verified model family names.
