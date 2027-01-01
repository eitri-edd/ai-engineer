---
title: How Agents Cut Hour-Long Data Checks to 5 Minutes - Amol Kapoor & Clifford Ressel, Nori Agentic
video_id: kIlVNGZZr8o
url: https://www.youtube.com/watch?v=kIlVNGZZr8o
published_at: '2026-11-07T07:00:18+00:00'
published_date: '2026-11-07'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Amol Kapoor (CEO, Nori Agentic)
- Clifford Ressel (CTO/Co-founder, Nori Agentic)
tags:
- agentic-workflows
- cloud-agents
- data-engineering
- enterprise-ai
- finance-ai
tldr: The speakers demonstrate how 'cloud agents'—autonomous agents running in remote server environments
  rather than local machines—can automate the tedious, high-labor data reconciliation tasks inherent in
  private asset finance. By delegating document triage and verification to agents, firms can shift from
  reactive, human-only workflows to proactive, agent-assisted systems that reduce task time by over 90%.
learning_points_preview:
- Cloud Agents vs. Local Coding Assistants
- SecMaster as an Organizational Primitive
- Handling Unstructured Private Asset Data
- The 95% Automation Threshold Strategy
concepts_and_tools:
- SecMaster (Security Master Database)
- Cloud Agents
- Bloomberg APIs
- Box API
- LLMs (locally deployed)
- Agentic Workflows
thumbnail: https://i.ytimg.com/vi/kIlVNGZZr8o/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:10:36.108881+00:00'
---

# How Agents Cut Hour-Long Data Checks to 5 Minutes - Amol Kapoor & Clifford Ressel, Nori Agentic

> **Watch on YouTube:** [https://www.youtube.com/watch?v=kIlVNGZZr8o](https://www.youtube.com/watch?v=kIlVNGZZr8o)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-07
> **Speakers:** Amol Kapoor (CEO, Nori Agentic), Clifford Ressel (CTO/Co-founder, Nori Agentic)

## TL;DR

The speakers demonstrate how 'cloud agents'—autonomous agents running in remote server environments rather than local machines—can automate the tedious, high-labor data reconciliation tasks inherent in private asset finance. By delegating document triage and verification to agents, firms can shift from reactive, human-only workflows to proactive, agent-assisted systems that reduce task time by over 90%.

## Key Learning Points

### 1. Cloud Agents vs. Local Coding Assistants `[12:35]`

Unlike local developer tools, cloud agents run in dedicated remote infrastructure. This enables autonomous execution on schedules, rigorous audit logging, persistent observability, and the ability to interact directly with sensitive data sources (like Box, Bloomberg, or email) without manual developer intervention.

### 2. SecMaster as an Organizational Primitive `[04:35]`

A Security Master (SecMaster) acts as the source-of-truth database for financial assets. It acts as a bottleneck for quality, enforcing standards and schema validation before data reaches critical downstream systems like risk modeling, P&L calculations, and regulatory reporting.

### 3. Handling Unstructured Private Asset Data `[09:00]`

Private assets lack standard market identifiers (like ISINs or CUSIPs), causing data to reside in fragmented, unstructured forms (PDFs, email threads, transcripts). Agents excel here by performing entity extraction and mapping across non-standardized documents, which replaces manual analyst labor.

### 4. The 95% Automation Threshold Strategy `[17:50]`

Targeting 100% autonomous end-to-end automation in finance often fails due to complex edge cases and audit requirements. The optimal pattern is 95% automation—where the agent prepares the case, cites sources, and suggests a decision, leaving the final 5% (judgment/verification) to a human.

### 5. Defining Agent Behavior via Configuration `[14:40]`

Rather than hard-coding agent logic, developers should treat agent behavior as code. By using natural language instructions, agent-specific markdown files (skills/agent.md), and environment-based credential injection, teams can maintain a generic agent infrastructure that performs wildly different tasks based on the injected context.

## Technical Concepts & Tools Mentioned

- SecMaster (Security Master Database)
- Cloud Agents
- Bloomberg APIs
- Box API
- LLMs (locally deployed)
- Agentic Workflows

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `04:20` | **The SecMaster Defined** | Clifford Ressel explains the role of the SecMaster in connecting engineering, operations, and back-office data. |
| `08:20` | **When Happy Paths Break** | Discussion on why public asset data fits traditional databases but private asset data creates severe downstream bottlenecks. |
| `12:35` | **What are Cloud Agents?** | Amol Kapoor distinguishes between local coding agents and cloud-hosted autonomous agents for enterprise workflows. |
| `14:40` | **Declarative Agent Instructions** | Explains how to customize agent behavior using natural language files and configuration rather than writing bespoke code for every task. |
| `17:25` | **Lessons for AI Engineers** | Three core takeaways on bridging the gap between domain experts, engineering feasibility, and automation thresholds. |

## Actionable Takeaways for AI Engineers

- Adopt the 'human-in-the-loop' pattern to maintain accountability and handle edge cases that prevent full automation.
- Centralize your agent orchestration layer to ensure security, observability, and auditability are shared across all business tasks.
- Use natural language markdown files to define agent 'skills' and instructions, allowing domain experts to influence agent behavior without direct coding.
- Focus agent efforts on low-complexity, high-effort tasks (e.g., cross-referencing PDFs against databases) to free up human capacity for essentially complex problems.

## Transcript Review Notes

A conference keynote presentation at AIE New York featuring a technical exploration of agentic architectures for financial data management.
