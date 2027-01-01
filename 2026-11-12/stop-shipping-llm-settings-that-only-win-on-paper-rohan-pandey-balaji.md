---
title: Stop Shipping LLM Settings That Only Win on Paper - Rohan Pandey & Balaji Varadarajan, DigitalOcean
video_id: cWrYEBlWpcY
url: https://www.youtube.com/watch?v=cWrYEBlWpcY
published_at: '2026-11-12T00:00:27+00:00'
published_date: '2026-11-12'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Rohan Pandey (DigitalOcean)
tags:
- benchmarking
- inference
- llm-optimization
- optuna
- vlm-serving
tldr: This demo introduces an automated optimization agent that uses Bayesian optimization via Optuna
  to tune VLM (Vision Language Model) serving configurations. By programmatically iterating through serving
  parameters, the agent replaces manual tuning, resulting in significant gains such as a 17.5% increase
  in throughput for GPT-OSS and a 2x throughput boost for DeepSeek-R1-Distill.
learning_points_preview:
- Bayesian Optimization for VLM Serving Recipes
- Optuna as the Orchestrator
- 'Performance Metrics: Goodput vs Raw Throughput'
- Configurable Regimes per Model
concepts_and_tools:
- Optuna
- Bayesian Optimization
- VLM Serving
- GPT-OSS-12B
- DeepSeek-R1-Distill
- YAML-based Configuration
- Goodput
thumbnail: https://i.ytimg.com/vi/cWrYEBlWpcY/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:06:19.128833+00:00'
---

# Stop Shipping LLM Settings That Only Win on Paper - Rohan Pandey & Balaji Varadarajan, DigitalOcean

> **Watch on YouTube:** [https://www.youtube.com/watch?v=cWrYEBlWpcY](https://www.youtube.com/watch?v=cWrYEBlWpcY)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-12
> **Speakers:** Rohan Pandey (DigitalOcean)

## TL;DR

This demo introduces an automated optimization agent that uses Bayesian optimization via Optuna to tune VLM (Vision Language Model) serving configurations. By programmatically iterating through serving parameters, the agent replaces manual tuning, resulting in significant gains such as a 17.5% increase in throughput for GPT-OSS and a 2x throughput boost for DeepSeek-R1-Distill.

## Key Learning Points

### 1. Bayesian Optimization for VLM Serving Recipes `[01:00]`

Instead of manual grid search or trial-and-error, the agent leverages Bayesian optimization to navigate the complex parameter space of VLM serving configurations. This approach minimizes the search space, allowing for faster convergence on optimal values for parameters like token limits and batch sizes.

### 2. Optuna as the Orchestrator `[01:30]`

The agent utilizes Optuna to manage the search loop. It takes an initial YAML configuration, assesses the performance of each trial through a score (goodput tokens), and updates the recipe for subsequent iterations based on the optimization strategy until the trial budget is exhausted.

### 3. Performance Metrics: Goodput vs Raw Throughput `[04:30]`

The agent evaluates configuration success based on 'goodput'—the count of successfully generated, usable tokens. This ensures that optimization doesn't just increase generation speed at the cost of stability or reliability during inference.

### 4. Configurable Regimes per Model `[02:30]`

Serving configs are categorized into distinct regimes (e.g., chat-short, chat-long, rag, batch-classify). Each regime requires specific tuning of input sequence length (ISL) and output sequence length (OSL) tokens to match real-world usage patterns.

### 5. Quantifiable Gains in Latency and Throughput `[04:40]`

Automated tuning resulted in a 17.5% throughput improvement for GPT-OSS and a 2x improvement for DeepSeek-R1-Distill. Notably, ITL (Inter-Token Latency) was reduced by nearly 50% for the DeepSeek-R1-Distill model.

## Technical Concepts & Tools Mentioned

- Optuna
- Bayesian Optimization
- VLM Serving
- GPT-OSS-12B
- DeepSeek-R1-Distill
- YAML-based Configuration
- Goodput

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `00:20` | **Goal of the Optimization Agent** | Eliminating manual tuning of VLM serving parameters to save time and maximize performance. |
| `01:00` | **Methodology** | Explanation of how Bayesian optimization within Optuna reduces the search space for hyperparameter optimization. |
| `02:10` | **Configuration Setup** | Overview of the droplet environment and the starting YAML recipe structure. |
| `04:00` | **Results and Output** | Analysis of the HTML reports and the resulting optimized YAML files after model-specific tuning. |

## Actionable Takeaways for AI Engineers

- Automate your model serving hyperparameter tuning using Optuna to avoid suboptimal 'out-of-the-box' configurations.
- Categorize your inference workloads into distinct regimes (RAG, Chat, Batch) and tune each independently to maximize throughput.
- Measure success via 'goodput' (completed valid tokens) rather than raw token generation speed to avoid benchmarking noise.
- Always generate persistent, shareable reports (like HTML summaries) alongside your optimized configs to track how specific trials influenced performance.

## Transcript Review Notes

A brief, technical demo presentation showcasing an automated tool for optimizing LLM/VLM serving parameters using Bayesian search.
