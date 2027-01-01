---
title: Your Spec Has Bugs. Catch Them Before Your Agent Codes. - Rajath Mahendrappa Kotyal, AWS
video_id: 0EnLxIbAvYk
url: https://www.youtube.com/watch?v=0EnLxIbAvYk
published_at: '2026-11-11T22:00:35+00:00'
published_date: '2026-11-11'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Rajat Mahendrappa Kotyal (AWS Automated Reasoning Group)
tags:
- automated-reasoning
- coding-agents
- formal-methods
- llm-evals
- specification-testing
tldr: The Kero project uses formal methods and SMT solvers to detect logical contradictions and ambiguities
  in natural language specifications before they are passed to coding agents. By treating specifications
  as mathematical formulas, developers can catch architectural flaws that would otherwise lead to high
  failure rates in generated code.
learning_points_preview:
- Detecting Logical Conflicts in Natural Language Specs
- Three-Step Formal Verification Pipeline
- Clustering LLM Interpretations by Logical Equivalence
- Human-in-the-Loop for Ambiguity Resolution
concepts_and_tools:
- Kero Specification Analyzer
- SMT-LIB
- Satisfiability (SAT) Solvers
- Automated Reasoning
- Formal Methods
thumbnail: https://i.ytimg.com/vi/0EnLxIbAvYk/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:06:27.294564+00:00'
---

# Your Spec Has Bugs. Catch Them Before Your Agent Codes. - Rajath Mahendrappa Kotyal, AWS

> **Watch on YouTube:** [https://www.youtube.com/watch?v=0EnLxIbAvYk](https://www.youtube.com/watch?v=0EnLxIbAvYk)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-11
> **Speakers:** Rajat Mahendrappa Kotyal (AWS Automated Reasoning Group)

## TL;DR

The Kero project uses formal methods and SMT solvers to detect logical contradictions and ambiguities in natural language specifications before they are passed to coding agents. By treating specifications as mathematical formulas, developers can catch architectural flaws that would otherwise lead to high failure rates in generated code.

## Key Learning Points

### 1. Detecting Logical Conflicts in Natural Language Specs `[00:30]`

Natural language specifications often contain contradictory rules (e.g., one rule requiring back-orders and another forbidding them). By converting these rules into SMT-LIB formulas, formal solvers can mathematically identify logical inconsistencies that LLMs typically overlook during the prompt-to-code phase.

### 2. Three-Step Formal Verification Pipeline `[01:30]`

The workflow consists of: 1) LLM-driven refinement to normalize language; 2) translation of English to SMT-LIB formulas; 3) satisfiability checking via an SMT solver to return a boolean validation of the spec's logical integrity.

### 3. Clustering LLM Interpretations by Logical Equivalence `[02:00]`

Since LLMs are probabilistic, the system samples the translation process 7-10 times. It then clusters these translations based on logical equivalence to see if the LLM's ambiguity stems from inherent model uncertainty or specific linguistic issues in the source text.

### 4. Human-in-the-Loop for Ambiguity Resolution `[02:30]`

When the solver identifies a contradiction, the tool prompts the user to disambiguate the specification rather than letting the LLM hallucinate a resolution. Providing the user with explicit conflict options preserves the integrity of domain-specific business logic.

### 5. Quantifying the Cost of Unclear Specifications `[00:50]`

Research indicates that unclear prompts cause a 20-40% drop in LLM code accuracy. Furthermore, even valid-looking code generated from ambiguous specs results in a 2x increase in deployment bugs, necessitating pre-coding validation.

## Technical Concepts & Tools Mentioned

- Kero Specification Analyzer
- SMT-LIB
- Satisfiability (SAT) Solvers
- Automated Reasoning
- Formal Methods

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `00:15` | **The Problem of Ambiguity** | Demonstrates how two seemingly benign rules can cause a logical contradiction in an e-commerce context. |
| `00:45` | **The Cost of Poor Specs** | Highlights the 20-40% performance drop and 2x post-deployment bug rate caused by vague requirements. |
| `01:25` | **Verification Workflow** | Explains the transition from natural language refinement to SMT-LIB formula generation. |
| `02:00` | **Logic-Based Clustering** | Details the process of sampling multiple translations to identify and cluster LLM interpretations. |

## Actionable Takeaways for AI Engineers

- Implement a formal verification step for your specification docs before they hit the agent's context window.
- Use SMT solvers to test if your requirement set is mathematically satisfiable.
- Always cluster your LLM model outputs by logical intent to identify where the model is struggling with ambiguity.
- Abstain from implementing code when the spec's logical outcome is ambiguous; defer to human input to resolve domain conflicts.

## Transcript Review Notes

A technical talk describing the Kero project, an architectural pattern for using formal methods and SAT solvers to validate specifications before LLM code generation.
