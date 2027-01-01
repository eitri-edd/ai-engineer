---
title: AI Writes Code Faster Than Your Team Can Review It - Andrew Norrish, Sourcegraph
video_id: -X3yXTwGs9A
url: https://www.youtube.com/watch?v=-X3yXTwGs9A
published_at: '2026-11-02T09:00:13+00:00'
published_date: '2026-11-02'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Andrew Norrish (Director of Field Engineering at Sourcegraph)
tags:
- agentic-workflows
- code-intelligence
- code-review
- incident-response
- sre
tldr: The rise of AI-driven coding has shifted the engineering bottleneck from code generation to code
  review and incident resolution, leading to a surge in AI-generated bugs. To combat this, platform and
  SRE teams must implement robust code-based context engines to automate incident investigation, proactive
  security scanning, and bulk remediation.
learning_points_preview:
- The Shift in Software Development Bottlenecks
- Contextual Deficiency in AI-Generated Code
- SREs as Barometers for AI Trust
- Deterministic Search for Automated Root Cause Analysis
concepts_and_tools:
- Sourcegraph
- Code Graph
- HackerOne
- LLM-based Agents
- Monorepo Architecture
- Deterministic Search
thumbnail: https://i.ytimg.com/vi/-X3yXTwGs9A/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:13:22.675617+00:00'
---

# AI Writes Code Faster Than Your Team Can Review It - Andrew Norrish, Sourcegraph

> **Watch on YouTube:** [https://www.youtube.com/watch?v=-X3yXTwGs9A](https://www.youtube.com/watch?v=-X3yXTwGs9A)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-02
> **Speakers:** Andrew Norrish (Director of Field Engineering at Sourcegraph)

## TL;DR

The rise of AI-driven coding has shifted the engineering bottleneck from code generation to code review and incident resolution, leading to a surge in AI-generated bugs. To combat this, platform and SRE teams must implement robust code-based context engines to automate incident investigation, proactive security scanning, and bulk remediation.

## Key Learning Points

### 1. The Shift in Software Development Bottlenecks `[02:15]`

Increased AI adoption has moved the primary engineering constraint from developer bandwidth to code review capacity. AI tools generate code faster and in larger volumes, forcing humans to act as reviewers for code they often lack the context to fully vet, leading to a decline in trust and production stability.

### 2. Contextual Deficiency in AI-Generated Code `[04:30]`

AI models struggle with large, complex, and legacy codebases because they often lack the full organizational context to make informed decisions. When models cannot index or traverse the entire codebase (e.g., cross-service dependencies), they make guesses, resulting in breaking changes and production-impacting incidents.

### 3. SREs as Barometers for AI Trust `[07:15]`

Platform and SRE teams serve as the frontline for measuring AI efficacy. By monitoring the volume and root causes of AI-initiated incidents, these teams can identify where AI coding assistants lack necessary constraints, providing the feedback loop needed to improve AI-driven workflows.

### 4. Deterministic Search for Automated Root Cause Analysis `[09:10]`

In large-scale environments, reliance on non-deterministic LLM lookups for troubleshooting is insufficient. Engineering teams should use deterministic code search and graph-based traversal to investigate root causes across repositories, branches, and commits to ensure accurate incident resolution.

### 5. Automating Security and Compliance via Code Monitoring `[10:05]`

Proactive prevention requires moving beyond reactive reviews. By implementing monitors that trigger based on pattern matching against specific organizational compliance or security rules, teams can automatically flag non-compliant code emitted by AI agents before it enters the deployment pipeline.

### 6. Executing Organizational Bulk Remediations `[10:35]`

When a security vulnerability or architectural flaw is identified, the ability to propagate a fix across thousands of repositories is critical. Using automated bulk change management tools, platform teams can ensure that fixes applied in one location are consistently and rapidly enforced organization-wide.

## Technical Concepts & Tools Mentioned

- Sourcegraph
- Code Graph
- HackerOne
- LLM-based Agents
- Monorepo Architecture
- Deterministic Search

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:15` | **The Review Bottleneck** | Discussion on how increased velocity from AI has outpaced human review capacity. |
| `04:30` | **AI-Initiated Incidents** | Why AI-generated code leads to production failures and increased SRE workload. |
| `09:10` | **Investigation, Prevention, and Remediation** | The three pillars of using code intelligence to manage the lifecycle of AI-authored code. |
| `11:30` | **Real-world Security Triage** | How Sourcegraph internal teams integrate HackerOne webhooks with agentic search to triage security reports. |
| `12:50` | **Agentic Code Review** | Example of using read-only code finder agents for large-scale monorepo search across historical branches. |

## Actionable Takeaways for AI Engineers

- Implement automated monitors to detect risky or non-compliant coding patterns in real-time, rather than relying solely on manual PR reviews.
- Shift focus from just 'generating code' to 'maintaining context' by providing agents with indexed access to your entire codebase, not just localized snippets.
- Adopt deterministic search patterns for incident investigation to avoid the hallucinations and non-deterministic behavior of LLM-only tools during outages.
- Build standard pipelines for bulk remediation to push critical security fixes across heterogeneous service repositories automatically.

## Transcript Review Notes

This talk is a professional presentation/case study by a field engineering lead, focused on the operational challenges of scaling AI development in enterprise environments.
