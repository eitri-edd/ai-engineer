---
title: Your Company Has No Model of Itself. Agents Can Build One - Joao Wenzel, Citadel Securities
video_id: jDwc0aXTAFg
url: https://www.youtube.com/watch?v=jDwc0aXTAFg
published_at: '2026-11-08T07:00:36+00:00'
published_date: '2026-11-08'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Joao Wenzel, Citadel Securities
tags:
- agentic-workflows
- data-engineering
- enterprise-ai
- evals
- rag
tldr: Organizations often lack a cohesive 'world model' to track project reality versus stated progress.
  By building an institutional memory layer using a state estimation framework, engineers can synthesize
  disparate data signals to predict project outcomes and improve executive decision-making.
learning_points_preview:
- Treating Enterprise Data as a State Estimator
- Multi-Modal Synthesis for Document Parsing
- Distinguishing Reported Status vs. Ground-Truth Evidence
- Implementing Feed-Forward Signal Updates
concepts_and_tools:
- State Estimator
- RAG (Retrieval-Augmented Generation)
- XML Extraction
- Vision-Language Models
- Longitudinal Records
- Back-testing
thumbnail: https://i.ytimg.com/vi/jDwc0aXTAFg/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:09:59.183264+00:00'
---

# Your Company Has No Model of Itself. Agents Can Build One - Joao Wenzel, Citadel Securities

> **Watch on YouTube:** [https://www.youtube.com/watch?v=jDwc0aXTAFg](https://www.youtube.com/watch?v=jDwc0aXTAFg)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-08
> **Speakers:** Joao Wenzel, Citadel Securities

## TL;DR

Organizations often lack a cohesive 'world model' to track project reality versus stated progress. By building an institutional memory layer using a state estimation framework, engineers can synthesize disparate data signals to predict project outcomes and improve executive decision-making.

## Key Learning Points

### 1. Treating Enterprise Data as a State Estimator `[02:30]`

Drawing inspiration from robotics, treat organizational data as a series of belief states. Trust in a piece of information decays over time (aging) and is only reset or collapsed when new, verifiable evidence is ingested from sources like status reports, Slack, or code repositories.

### 2. Multi-Modal Synthesis for Document Parsing `[04:30]`

Parsing PowerPoint files via XML extraction is often insufficient for business intelligence. Combining XML data (structure) with vision-model outputs (visual context of slides) yields a significantly more accurate picture of project health than relying on either modality alone.

### 3. Distinguishing Reported Status vs. Ground-Truth Evidence `[06:15]`

Models should be tuned to differentiate between 'claimed' status (e.g., a green icon in a deck) and 'evidential' status (e.g., comments about failed tests or dependencies). This prevents 'watermelon projects'—which appear green on the outside but are operationally failing.

### 4. Implementing Feed-Forward Signal Updates `[07:05]`

Avoid retroactively modifying historical records to maintain a clear audit trail. Instead, use a feed-forward mechanism where new evidence builds upon the existing longitudinal record to update the current belief state of a project.

### 5. Agentic Workflows Over 'YOLO' RAG `[09:40]`

Directly feeding entire corporate corpuses into a model results in attention loss. Instead, use a specialized agentic workflow where specific agents extract, review, and synthesize data from distinct sources (e.g., code, Slack, meeting notes) before final evaluation.

### 6. Predictive Back-Testing for Agentic Evals `[10:45]`

Validate system performance by running back-tests. By using a historical snapshot as of a past date, measure if the agent’s assessment of project risk accurately predicted subsequent actual project outcomes, allowing for iterative improvement of the model's flagging logic.

## Technical Concepts & Tools Mentioned

- State Estimator
- RAG (Retrieval-Augmented Generation)
- XML Extraction
- Vision-Language Models
- Longitudinal Records
- Back-testing

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:30` | **The State Estimator Framework** | Introduction of the core architectural pattern for managing institutional memory. |
| `04:30` | **Multi-Modal Parsing** | Why XML extraction and vision models must be combined to parse corporate collateral accurately. |
| `08:10` | **Temporal Decay of Information** | Applying a half-life to data to manage recency bias in agentic assessments. |
| `10:45` | **Back-testing and Predictive Evals** | Validating agentic performance against historical outcomes. |
| `13:30` | **Future Challenges** | Identifying gaps in entity resolution and stakeholder feedback loops. |

## Actionable Takeaways for AI Engineers

- Implement a 'recency bias' weight to data sources so stale status reports lose influence automatically.
- Build a back-testing pipeline to check if your agents actually flag project risks before they happen.
- Design feedback loops that ask users for 'rules' rather than just 'facts' to ensure the model learns generalized patterns.
- Use specialized, scoped agents rather than a single 'all-knowing' model to prevent attention loss during synthesis.

## Transcript Review Notes

A technical keynote presentation exploring the design of an internal 'world model' for enterprise decision-making, emphasizing architectural patterns over simple RAG implementations.
