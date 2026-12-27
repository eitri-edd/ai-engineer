---
title: 'Hands-on Gitar: An AI Code Verification Agent for Your CI — Taylor Luttrell-Williams, Sonar'
video_id: d9EXwn1Eshs
url: https://www.youtube.com/watch?v=d9EXwn1Eshs
published_at: '2026-12-16T20:00:29+00:00'
published_date: '2026-12-16'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Taylor Luttrell-Williams (Developer Content, Sonar)
tags:
- ci-cd
- code-review
- code-verification
- coding-agents
- devsecops
tldr: In this hands-on workshop, Taylor Luttrell-Williams walks through Gitar, Sonar's AI code change
  verification agent for CI, across three pull requests in a sample Python ticketing API (Boxoffice).
  Moving from out-of-the-box review to repository-level business rules and autonomous CI failure remediation,
  the session shows why teams scaling AI coding agents need high-signal verification that enforces business
  intent, diagnoses CI breakages, and pairs with deterministic static analysis.
learning_points_preview:
- Why Agent-Generated Code Needs High-Signal CI Verification
- Probabilistic AI Verification Complements Deterministic SAST
- Out-of-the-Box Review Catches Intent-Level Business Exploits
- Encoding Unwritten Conventions as Review Context and Rules
concepts_and_tools:
- Gitar (Sonar)
- SonarQube
- GitHub Apps
- GitHub Actions
- GitHub Branch Rulesets & Auto-merge
- pytest
- Boxoffice (sample Python ticketing API)
- Static Application Security Testing (SAST)
- Jira
- Linear
- Slack
- OpenAI Daybreak
thumbnail: https://i1.ytimg.com/vi/d9EXwn1Eshs/hqdefault.jpg
reading_time_minutes: 6
model: gemini-helium
method: gemini-youtube-transcript
summarized_at: '2026-12-27T16:43:42.045211+00:00'
---

# Hands-on Gitar: An AI Code Verification Agent for Your CI — Taylor Luttrell-Williams, Sonar

> **Watch on YouTube:** [https://www.youtube.com/watch?v=d9EXwn1Eshs](https://www.youtube.com/watch?v=d9EXwn1Eshs)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-12-16
> **Speakers:** Taylor Luttrell-Williams (Developer Content, Sonar)

## TL;DR

In this hands-on workshop, Taylor Luttrell-Williams walks through Gitar, Sonar's AI code change verification agent for CI, across three pull requests in a sample Python ticketing API (Boxoffice). Moving from out-of-the-box review to repository-level business rules and autonomous CI failure remediation, the session shows why teams scaling AI coding agents need high-signal verification that enforces business intent, diagnoses CI breakages, and pairs with deterministic static analysis.

## Key Learning Points

### 1. Why Agent-Generated Code Needs High-Signal CI Verification `[04:26]`

AI coding agents accelerate PR volume without scaling human reviewers, creating review bottlenecks and more production incidents because agents often miss project conventions and architecture. Gitar targets this with a high signal-to-noise ratio (minimizing false positives to save tokens and prevent unintended edits), CI failure diagnosis that separates real breakages from flaky or infrastructure noise, autonomous iterative fixes until CI passes, and configurable human-in-the-loop control.

### 2. Probabilistic AI Verification Complements Deterministic SAST `[18:05]`

Taylor emphasizes that Gitar is a probabilistic, non-rules-based verification agent designed to complement—not replace—deterministic, rules-based static analysis tools such as SonarQube. Teams should run both in tandem so deterministic checks cover strict syntax/security rules while AI verification catches subtle intent and logic defects.

### 3. Out-of-the-Box Review Catches Intent-Level Business Exploits `[20:14]`

In Stage 1 (adding ticket transfers to Boxoffice), Gitar reviewed the PR without custom project context and caught an exploit rather than a syntax bug: when the original buyer cancels a ticket for a refund, it also cancels tickets already transferred to other recipients. Commenting 'gitar fix' on the PR directs Gitar to iteratively push a fix commit while keeping tests passing and avoiding regressions.

### 4. Encoding Unwritten Conventions as Review Context and Rules `[23:30]`

Agents miss conventions that live only in Confluence docs or senior engineers' heads. Stage 2 adds two repo artifacts: a markdown instruction file in Gitar's review directory specifying 'all-in pricing' (so a new $3.50 per-ticket service fee is included in customer-facing prices rather than added at checkout) and a conditional rule that triggers whenever pricing code changes to post a 'Price Display Check' markdown table for human reviewers. Gitar also generates copyable prompts for handing findings off to other coding agents.

### 5. Gated CI Failure Diagnosis with Auto-Apply and Auto-Merge `[33:07]`

Stage 3 enables GitHub auto-merge and a branch ruleset requiring the 'test' workflow status check to pass on default branches. On the QR-code check-in PR, pytest fails on test_ticket_cannot_be_scanned_twice; Gitar diagnoses from CI logs that refactoring into resolve_ticket dropped the checked_in_at guard, returning HTTP 200 instead of 409 and allowing repeat ticket scans. Commenting 'gitar auto apply on' and 'gitar auto merge on' (or configuring this org-wide in the dashboard) lets Gitar iteratively fix the code and auto-merge once CI is green.

### 6. Functional Validation, External Context, and Seniority-Weighted Knowledge `[38:48]`

Beyond repository files, Gitar integrates with Jira, Linear, and Slack so PRs can be functionally validated against tickets or threads—checking that code is correct and complete, not just clean. A 'Knowledge' feature learns conventions and false positives from team feedback over time, weighting signals by reviewer seniority and surfacing which rules and sources informed each review in an analytics dashboard.

### 7. Cross-Repo, Cross-PR, and Agentic Security Checks `[40:31]`

As coding agents widen application change rates, PRs verified in isolation can still break production. Gitar offers cross-repo analysis (a dependency graph highlighting PRs that merge cleanly in one repo but break another, with no repo limit), cross-PR analysis (detecting two in-flight PRs that pass individually but conflict when merged together), and an agentic security capability powered by a partnership with OpenAI Daybreak to detect complex vulnerabilities in agent-generated code such as prompt injection.

## Technical Concepts & Tools Mentioned

- Gitar (Sonar)
- SonarQube
- GitHub Apps
- GitHub Actions
- GitHub Branch Rulesets & Auto-merge
- pytest
- Boxoffice (sample Python ticketing API)
- Static Application Security Testing (SAST)
- Jira
- Linear
- Slack
- OpenAI Daybreak
- Prompt injection

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `00:00` | **Introduction and Workshop Setup** | Introduces Gitar as a CI code change verification agent, shares the 14-day Pro trial signup and workshop repo links, and polls the room (about half already use an AI code reviewer in CI). |
| `04:26` | **Why Code Verification Matters** | Frames the review bottleneck and incident scaling caused by coding agents, and outlines Gitar's focus on signal-to-noise, CI failure diagnosis, autonomous fixes, and configurable automation. |
| `10:40` | **Forking Boxoffice and Opening Three PRs** | Forks sonar-samples/workshop-gitar-nov with all branches preserved, enables GitHub Actions on the fork, and opens Stage 1, 2, and 3 PRs concurrently so reviews run in parallel. |
| `16:19` | **Stage 1: Out-of-the-Box Ticket Transfer Review** | Inspects the ticket-transfer PR diff, walks through Gitar's catch of the refund-cancels-transferred-ticket exploit, and triggers an automated fix commit via 'gitar fix'. |
| `23:30` | **Stage 2: Business Context and Conditional Rules** | Demonstrates adding an all-in pricing markdown instruction file and a trigger-based rule that posts a Price Display Check table whenever pricing calculation or output changes. |
| `29:38` | **Stage 3: Auto-Merge and Branch Ruleset Setup** | Enables GitHub auto-merge and creates an active branch ruleset on default branches requiring the test status check to pass before merging. |
| `33:07` | **CI Failure Diagnosis and Automated Fix Loop** | Traces the pytest failure in the QR check-in PR to a missing checked_in_at guard returning 200 instead of 409, then enables auto-apply and auto-merge via PR comments. |
| `38:48` | **Advanced Features and Dashboard Tour** | Covers Jira/Linear/Slack functional validation, seniority-weighted Knowledge, cross-repo dependency graphs, cross-PR checks, and OpenAI Daybreak agentic security. |

## Actionable Takeaways for AI Engineers

- Pair probabilistic AI verification (PR intent, business rules, CI diagnosis) with deterministic rules-based static analysis tools like SonarQube rather than treating LLMs as a SAST replacement.
- Codify unwritten business invariants—such as pricing transparency or ticket ownership rules—in versioned repository markdown instructions so review agents can catch intent mismatches outside unit tests.
- Use conditional review rules (triggering structured tables or checklists when sensitive domains like pricing change) to make compliance easy for human reviewers to scan.
- Gate autonomous agent auto-apply and auto-merge loops behind GitHub branch rulesets that require passing CI status checks, and tune for high signal-to-noise to avoid wasted tokens and unintended changes.
- Connect PR reviews to external specs (Jira, Linear, Slack) and monitor cross-repo and cross-PR interactions as agent-generated PR volume increases.

## Transcript Review Notes

Browser-based hands-on conference workshop (~44 minutes) delivered by Sonar using the Boxoffice sample Python repository (sonar-samples/workshop-gitar-nov); combines live GitHub PR walkthroughs with a dashboard tour of enterprise features.
