---
title: Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley
video_id: 438fSpJ-FjE
url: https://www.youtube.com/watch?v=438fSpJ-FjE
published_at: '2026-11-29T14:00:07+00:00'
published_date: '2026-11-29'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Frank Coyle (UC Berkeley, Code Supreme AI)
tags:
- agentic-workflows
- guardrails
- knowledge-graphs
- neurosymbolic-ai
- ontologies
tldr: This talk argues for integrating neurosymbolic AI by combining the agentic capabilities of LLMs
  with formal ontologies and logical guardrails. By treating agent loops as data flows and enforcing data
  structures with standards like SHACL and RDFS, developers can mitigate LLM hallucinations and improve
  reliability in production systems.
learning_points_preview:
- LLMs as probabilistic brains in a box
- Modeling agents as data flow loops
- Leveraging hooks for runtime intervention
- Ontologies as formal specification for reasoning
concepts_and_tools:
- Ontologies
- Knowledge Graphs
- RDFS (Resource Description Framework Schema)
- OWL (Web Ontology Language)
- SHACL (Shapes Constraint Language)
- SPARQL
- Pydantic
- FOAF (Friend of a Friend)
- Schema.org
- ODRL
- PROV-O
thumbnail: https://i.ytimg.com/vi/438fSpJ-FjE/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:04:11.616949+00:00'
---

# Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley

> **Watch on YouTube:** [https://www.youtube.com/watch?v=438fSpJ-FjE](https://www.youtube.com/watch?v=438fSpJ-FjE)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-29
> **Speakers:** Frank Coyle (UC Berkeley, Code Supreme AI)

## TL;DR

This talk argues for integrating neurosymbolic AI by combining the agentic capabilities of LLMs with formal ontologies and logical guardrails. By treating agent loops as data flows and enforcing data structures with standards like SHACL and RDFS, developers can mitigate LLM hallucinations and improve reliability in production systems.

## Key Learning Points

### 1. LLMs as probabilistic brains in a box `[03:32]`

LLMs are not databases; they function in high-dimensional latent space to predict tokens based on input. Because they are fundamentally probabilistic and lack built-in factual persistence, hallucinations are an inherent feature rather than a bug, necessitating external logical constraints.

### 2. Modeling agents as data flow loops `[09:10]`

Agent loops can be modeled as data flow diagrams, where the LLM is just one component. By decomposing the 'while loop' of an agent, developers can insert guardrails between the LLM's output and the actual execution of tools, effectively controlling behavior at each state transition.

### 3. Leveraging hooks for runtime intervention `[11:40]`

Modern frontier models (like Claude) provide event-based hooks for pre-tool usage and post-tool usage. These hooks allow engineers to intercept control flow to validate inputs or sanitize outputs without needing to inject complex logic directly into the core agent execution code.

### 4. Ontologies as formal specification for reasoning `[15:40]`

Ontologies, defined as formal specifications of a shared conceptualization, help establish hierarchical relationships (classes, attributes, properties). Using standards like RDFS (domain/range inference) and OWL (transitive/inverse properties) allows systems to infer facts rather than relying solely on LLM completion.

### 5. Layered validation stack: Pydantic to SHACL `[24:10]`

A robust validation strategy involves multiple layers: Pydantic for schema-based data structure enforcement, SHACL for validating the shape of JSON graphs, and SPARQL for querying facts within the knowledge base. These tools ensure that agent-generated output adheres to business-specific constraints.

## Technical Concepts & Tools Mentioned

- Ontologies
- Knowledge Graphs
- RDFS (Resource Description Framework Schema)
- OWL (Web Ontology Language)
- SHACL (Shapes Constraint Language)
- SPARQL
- Pydantic
- FOAF (Friend of a Friend)
- Schema.org
- ODRL
- PROV-O

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `02:51` | **Neurosymbolic AI** | Introduction of combining LLM agent loops with formal ontological constraints. |
| `06:50` | **The Power of Loops** | Discussion on why LLM-controlled loops are Turing complete and why they require strict governance. |
| `11:30` | **Model Hooks** | Explaining how to use native API hooks to intercept agent decisions. |
| `17:40` | **Ontology Pick and Roll** | A strategy for jumpstarting domain ontologies by borrowing from established frameworks like FOAF. |
| `23:20` | **Knowledge Graph Provenance** | How to attach metadata to relations for tracking data lineage. |

## Actionable Takeaways for AI Engineers

- Map agent decision steps to a data flow diagram to identify exactly where to place programmatic guardrails.
- Use existing ontologies (e.g., FOAF, schema.org) to bootstrap your domain model instead of defining schemas from scratch.
- Implement a validation layer using SHACL to ensure agent output conforms to expected graph shapes before downstream tool execution.
- Leverage pre-tool and post-tool API hooks to perform semantic validation of inputs and outputs.

## Transcript Review Notes

Keynote presentation covering the intersection of classical symbolic AI (ontologies) and modern probabilistic AI (LLMs).
