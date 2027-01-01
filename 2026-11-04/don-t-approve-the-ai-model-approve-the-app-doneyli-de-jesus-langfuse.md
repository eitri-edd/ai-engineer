---
title: Don't Approve the AI Model. Approve the App - Doneyli De Jesus, Langfuse
video_id: -uBABM2AuFg
url: https://www.youtube.com/watch?v=-uBABM2AuFg
published_at: '2026-11-04T10:00:35+00:00'
published_date: '2026-11-04'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Doneyli De Jesus, Lead AI Engineer at Langfuse
tags:
- agentic-workflows
- compliance
- evals
- llm-ops
- tool-use
tldr: In regulated industries like banking, evaluating public model benchmarks is insufficient; engineers
  must instead implement application-level evaluation frameworks. By gating specific application configurations
  (prompts, tools, and models) against a custom 'golden dataset' of domain-specific test cases, teams
  can reliably ship AI agents to production while meeting strict compliance standards.
learning_points_preview:
- Shift focus from model certification to application gating
- Overcoming LLM numerical limitations via tool use
- Designing a multi-dimensional evaluation framework
- Operationalizing a golden dataset as test cases
concepts_and_tools:
- Langfuse
- LLM-as-a-judge
- Golden datasets
- Trace-based evaluation
- Human-in-the-loop annotation
- Deterministic tool-calling
thumbnail: https://i.ytimg.com/vi/-uBABM2AuFg/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:12:24.000466+00:00'
---

# Don't Approve the AI Model. Approve the App - Doneyli De Jesus, Langfuse

> **Watch on YouTube:** [https://www.youtube.com/watch?v=-uBABM2AuFg](https://www.youtube.com/watch?v=-uBABM2AuFg)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-04
> **Speakers:** Doneyli De Jesus, Lead AI Engineer at Langfuse

## TL;DR

In regulated industries like banking, evaluating public model benchmarks is insufficient; engineers must instead implement application-level evaluation frameworks. By gating specific application configurations (prompts, tools, and models) against a custom 'golden dataset' of domain-specific test cases, teams can reliably ship AI agents to production while meeting strict compliance standards.

## Key Learning Points

### 1. Shift focus from model certification to application gating `[02:30]`

Regulated industries certify the AI application (e.g., 10K financial analyst), not the underlying base model. Engineering teams must treat the entire application configuration—including system prompts, tool definitions, and retrieval parameters—as a versioned artifact that must pass quality gates.

### 2. Overcoming LLM numerical limitations via tool use `[07:30]`

LLMs often struggle with raw financial calculations (observed 60% accuracy). By offloading mathematical tasks to deterministic Python tools, accuracy for those specific sub-tasks can be improved from 60% to over 95%, demonstrating that agent performance is often improved by reducing model reasoning in favor of deterministic execution.

### 3. Designing a multi-dimensional evaluation framework `[12:15]`

A single average score is misleading for production readiness. Engineering teams must evaluate agents across distinct dimensions (e.g., grounding, completeness, regulatory compliance) and enforce strict, non-negotiable gates for sensitive categories like compliance, which might require a binary 100% pass rate.

### 4. Operationalizing a golden dataset as test cases `[05:45]`

Treat a golden dataset like software unit tests. Each test case consists of inputs, expected outputs, and metadata. When an agent configuration changes, the entire pipeline is rerun against this set to generate traces, providing immutable evidence for auditors.

### 5. Blending deterministic and LLM-as-a-judge scorers `[10:15]`

Reliance on a single evaluation method is a failure mode. Robust systems use a combination of deterministic tests (code-based validation for structure) and LLM-as-a-judge methods (for qualitative nuance), ensuring that the agent's path to an answer is also evaluated, not just the final output.

### 6. Closing the loop with domain expert annotation queues `[13:30]`

When agent runs fail, specific failure modes (e.g., regulatory violations) should be routed to an annotation queue. Experts review the traces, and their feedback is fed back into the golden dataset, creating a continuous improvement cycle for the evaluation framework itself.

## Technical Concepts & Tools Mentioned

- Langfuse
- LLM-as-a-judge
- Golden datasets
- Trace-based evaluation
- Human-in-the-loop annotation
- Deterministic tool-calling

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `00:45` | **The inadequacy of public benchmarks** | Discussion on why public model benchmarks fail to translate to domain-specific enterprise use cases. |
| `03:45` | **Infrastructure and sovereignty** | Explanation of why financial institutions are returning to on-premises GPU infrastructure for data privacy. |
| `06:00` | **The mechanics of an evaluation pipeline** | Defining the transition from inputs to traces, scores, and eventually, the production gate. |
| `08:15` | **Tooling to rescue reasoning** | How giving an agent Python tools for math drastically improved performance on financial data. |
| `11:45` | **Defining production gates** | Establishing pass/fail thresholds for production promotion based on multiple quality dimensions. |

## Actionable Takeaways for AI Engineers

- Build a custom 'golden dataset' specific to your internal data rather than relying on generic public evaluation sets.
- Implement a multi-dimensional scoring system where critical compliance dimensions act as 'hard gates' that fail a release.
- Use deterministic tools for deterministic tasks (math, data lookup) to reliably boost LLM accuracy metrics.
- Treat every configuration change (prompt, model, tool) as a new release requiring an automated evaluation run through your pipeline.

## Transcript Review Notes

This is a high-signal technical talk/case study format, focusing on the real-world application of LLM evaluation frameworks in highly regulated financial environments.
