---
title: What It Takes to Run a Company on Agent Swarms — Karan Vaidya, Composio
video_id: UexsaUJzmjg
url: https://www.youtube.com/watch?v=UexsaUJzmjg
published_at: '2026-12-12T20:00:22+00:00'
published_date: '2026-12-12'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Karan Vaidya (Co-founder & CTO, Composio)
tags:
- access-control
- agent-swarms
- ai-security
- multi-agent-systems
- prompt-injection
- sre-agents
tldr: Karan Vaidya shares a production case study of running Composio's security defense, SRE, GTM, and
  hiring operations with swarms of AI agents built around triggers, isolated surface-area agents, and
  human-in-the-loop review. Because company-wide agents operate across 106+ apps without tests or git
  rollbacks—and must ingest untrusted external data—running them safely requires granular scoped credentials,
  bidirectional prompt-injection firewalls powered by small language models, and periodic pruning to curb
  linear token-cost sprawl.
learning_points_preview:
- Why Company-Wide Agents Are Harder Than Coding Agents
- 'Core Swarm Loop: Trigger, Single-Surface Fan-Out, Review'
- Two-Tier Security Swarm Defending Against Sub-Day Exploits
- Deploy-Triggered SRE Swarm for Early Rollback Detection
concepts_and_tools:
- Composio
- Composio Firewall
- Claude
- Codex
- Model Context Protocol (MCP)
- Datadog
- AWS CloudTrail
- Cloudflare Audit Logs
- Cloudflare WAF
- Slack
- GitHub Advisories
- CVE feeds
thumbnail: https://i2.ytimg.com/vi/UexsaUJzmjg/hqdefault.jpg
reading_time_minutes: 6
model: gemini-helium
method: gemini-youtube-transcript
summarized_at: '2026-12-27T16:46:51.388512+00:00'
---

# What It Takes to Run a Company on Agent Swarms — Karan Vaidya, Composio

> **Watch on YouTube:** [https://www.youtube.com/watch?v=UexsaUJzmjg](https://www.youtube.com/watch?v=UexsaUJzmjg)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-12-12
> **Speakers:** Karan Vaidya (Co-founder & CTO, Composio)

## TL;DR

Karan Vaidya shares a production case study of running Composio's security defense, SRE, GTM, and hiring operations with swarms of AI agents built around triggers, isolated surface-area agents, and human-in-the-loop review. Because company-wide agents operate across 106+ apps without tests or git rollbacks—and must ingest untrusted external data—running them safely requires granular scoped credentials, bidirectional prompt-injection firewalls powered by small language models, and periodic pruning to curb linear token-cost sprawl.

## Key Learning Points

### 1. Why Company-Wide Agents Are Harder Than Coding Agents `[02:01]`

Coding agents like Claude and Codex operate nearly autonomously because software repositories give them four structural guarantees: unified context in one repo, automated tests for verifiability, git history explaining past decisions, and human code review. Operational agents running across a business face the opposite environment: fragmented context spread across 100+ SaaS apps (106 on average), chats, and calls, minimal verifiability, and no commit-revert undo button.

### 2. Core Swarm Loop: Trigger, Single-Surface Fan-Out, Review `[03:36]`

Across security, SRE, GTM, and hiring, Composio reuses one architectural loop: start on a cron schedule or event trigger (such as a deploy), fan out across surface areas with strictly one agent per surface area (e.g., Datadog logs, CloudTrail) to prevent attention conflict, evaluate anomalies or failure patterns, and tag the responsible human owner for final judgment.

### 3. Two-Tier Security Swarm Defending Against Sub-Day Exploits `[05:44]`

Citing Mandiant and Google threat stats, Vaidya notes exploit timelines have shifted from 63 days post-patch to minus 7 days (before patches exist), with 80–90% of attacks driven by agents in 4–6 hours. To match that speed, Composio runs a parent swarm every 3 hours scanning CVE feeds, vendor and GitHub advisories, breach writeups, and researcher posts, feeding a child swarm running every 30 minutes across Cloudflare audit logs, Datadog, and workspace logs—paging owners immediately on high-risk matches and batching lower-severity items into a morning review queue.

### 4. Deploy-Triggered SRE Swarm for Early Rollback Detection `[08:32]`

Because roughly 70% of production incidents originate from changes like deploys, environment variable edits, or config updates, Composio triggers its SRE swarm directly on those events. It monitors both input and output metrics (API errors, exceptions, databases, resources, and user logs) and, if anomaly patterns indicate a looming incident, posts a rollback recommendation and action items directly to the deploy owner in Slack roughly 14 minutes post-deploy.

### 5. Scoped Credentials and Bidirectional Agent Firewall `[10:39]`

Because probabilistic agents ingest untrusted external text (CVE feeds, advisories, GitHub issues), prompt injection—such as hidden instructions urging an agent to install a malicious MCP server—can turn a defender into an incident vector. Applying a WAF-style defense for non-deterministic systems, Composio combines strict least-privilege credentials (never granting production write access unnecessarily) with Composio Firewall, which uses patterns from 1.5 billion monthly tool executions to train small language models that screen both untrusted inputs and outgoing tool actions.

### 6. Pairing Surface-Based Agents With Cross-System Pattern Agents `[15:50]`

A single-surface agent design risks missing multi-service correlated attacks where each service looks benign individually. In Q&A, Vaidya explains Composio layers pattern-based agents on top of surface-based agents: once a known vector is identified (e.g., unusual OAuth activity or failed logins correlating with anomalous usage data), a dedicated LLM agent sweeps across multiple surfaces for that pattern, while deterministic checks are pushed down into code.

### 7. Feedback-Driven Memory and Skills for Non-Verifiable Workflows `[17:26]`

For fuzzy business operations like GTM and marketing that lack automated test suites, Composio keeps workflows anchored to a shared thread where human reviewers reply with corrections before actions ship. Those corrections are persisted into memory and curated into reusable skills (encoding brand voice and explicit do-nots) that are periodically merged into the master profile to improve future runs.

### 8. Controlling Linear Swarm Sprawl and Token Costs `[18:48]`

While token spend remains a small fraction of human payroll (Vaidya contrasts ~0.1% AI OpEx at Fortune 500s with ~10% at tech-forward companies like Stripe), self-expanding swarms create cost risk. When Composio paired a research agent with its core workflow starting at 10 agents, automated idea generation spawned 3–4 new agents per day—scaling linearly—forcing periodic audits to deduplicate overlapping agents and prune redundant work.

## Technical Concepts & Tools Mentioned

- Composio
- Composio Firewall
- Claude
- Codex
- Model Context Protocol (MCP)
- Datadog
- AWS CloudTrail
- Cloudflare Audit Logs
- Cloudflare WAF
- Slack
- GitHub Advisories
- CVE feeds
- Small Language Models (SLMs)
- Mandiant / Google threat statistics
- Prompt injection and context poisoning
- Agent-to-agent messaging protocols

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `00:13` | **Introduction and Security Motivation** | Vaidya frames Composio's internal agent swarm case study around the surge in CVEs and recent incidents at Fireworks and Railway. |
| `02:01` | **Moving Beyond Coding Agents** | Contrasts repo-level coding agents (unified context, tests, git revert, code review) with company operations spread across 100+ apps without undo or verifiability. |
| `03:36` | **Triggers, Focused Agents, and Human Review** | Walks through the core swarm loop: cron or event trigger, one-agent-per-surface-area fan-out, anomaly judgment, and routing findings to the right human. |
| `05:44` | **Agent-Driven Attacks vs. Defense** | Shares Mandiant/Google stats showing patch-to-exploit dropping from 63 days to -7 days, with 80–90% of attacks automated by agents in 4–6 hours. |
| `06:39` | **Security Monitoring Swarm Architecture** | Details the 3-hour parent threat-intel swarm and 30-minute child log-monitoring swarm, splitting urgent Slack pages from a morning review queue. |
| `08:32` | **SRE and Deployment Monitoring Swarm** | Explains deploy-triggered monitoring of input/output metrics to flag rollbacks in Slack roughly 14 minutes after production changes. |
| `12:05` | **Prompt Injection and Composio Firewall** | Shows a malicious MCP-install prompt injection example and explains bidirectional SLM-based filtering trained on 1.5B monthly tool executions. |
| `15:21` | **Q&A: Coordination, Feedback Skills, and Costs** | Covers pattern-based cross-surface agents, turning human review threads into reusable skills, and pruning swarms that grow by 3–4 agents per day. |

## Actionable Takeaways for AI Engineers

- Assign one agent per data surface area (logs, audit trails, ticketing) to keep context focused, then add separate cross-surface pattern agents specifically for correlated multi-system failure or attack vectors.
- Split alerting into two tiers: immediately page human owners for high-confidence risks (e.g., active exploit patterns or 14-minute post-deploy regressions) and buffer ambiguous items into a morning digest queue.
- Convert deterministic detection rules into code and reserve LLM-based swarm agents for non-deterministic triage, correlation, and judgment.
- Enforce least-privilege scoped credentials across SaaS integrations and wrap agents that read untrusted external text in a bidirectional firewall inspecting both incoming context and outgoing tool calls.
- Schedule periodic swarm audits to detect and merge duplicate agents whenever autonomous research loops are allowed to propose or spawn new workflows.

## Transcript Review Notes

Conference talk (~15 minutes) followed by a ~7-minute audience Q&A presented at AI Engineer, serving as a practical engineering case study of Composio's internal multi-agent operations. Note: ASR transcript contains minor phonetic errors (e.g., 'current' for Karan, 'CVS' for CVEs, 'cloud codecs' for Claude/Codex, 'Mandy' for Mandiant, 'RMCP' for external/malicious MCP, and 'SOM/swaps' for swarm), normalized carefully against context and talk metadata.
