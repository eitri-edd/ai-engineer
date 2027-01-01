---
title: Training Your Own Agent Models With RL Is Now Practical - Jason Mancuso, Modal
video_id: 3nDMYV-QHLs
url: https://www.youtube.com/watch?v=3nDMYV-QHLs
published_at: '2026-11-09T08:00:25+00:00'
published_date: '2026-11-09'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Jason Mancuso (Modal)
tags:
- agents
- fine-tuning
- inference-optimization
- infrastructure
- reinforcement-learning
tldr: Fine-tuning agent models via Reinforcement Learning (RL) has moved from a research challenge to
  a practical necessity for competitive agent deployments. By using an asynchronous, robust RL recipe,
  engineers can overcome training instability and scale agent performance while maintaining cost-efficiency
  across fragmented compute infrastructure.
learning_points_preview:
- SFT vs. RL for Agent Branching Logic
- Architecting Asynchronous RL Training Loops
- The Robust RL Training Recipe
- Leveraging Sparse Weight Delta Compression
concepts_and_tools:
- GRPO (Group Relative Policy Optimization)
- Mass Importance Sampling
- Score Centering
- Top-P Sampling
- DeepSeek R1
- Modal
- Miles (RL framework)
- Silang (Inference engine)
thumbnail: https://i.ytimg.com/vi/3nDMYV-QHLs/hqdefault.jpg
reading_time_minutes: 3
model: gemini-3.1-flash-lite
method: gemini-youtube-transcript
summarized_at: '2027-01-01T10:08:45.439700+00:00'
---

# Training Your Own Agent Models With RL Is Now Practical - Jason Mancuso, Modal

> **Watch on YouTube:** [https://www.youtube.com/watch?v=3nDMYV-QHLs](https://www.youtube.com/watch?v=3nDMYV-QHLs)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-11-09
> **Speakers:** Jason Mancuso (Modal)

## TL;DR

Fine-tuning agent models via Reinforcement Learning (RL) has moved from a research challenge to a practical necessity for competitive agent deployments. By using an asynchronous, robust RL recipe, engineers can overcome training instability and scale agent performance while maintaining cost-efficiency across fragmented compute infrastructure.

## Key Learning Points

### 1. SFT vs. RL for Agent Branching Logic `[03:40]`

Supervised Fine-Tuning (SFT) is inherently brittle for agents because it trains on linear traces. Agents rely on decision trees; if an agent encounters a branch not present in its training trace, performance degrades. RL, conversely, forces the model to explore these branches, resulting in better generalization across diverse interaction paths.

### 2. Architecting Asynchronous RL Training Loops `[07:42]`

Synchronous training wastes compute by forcing sequential steps between rollouts and weight updates. Asynchronous training maximizes GPU utilization by parallelizing rollout generation and gradient updates, though it introduces 'staleness' (rollouts generated from older model versions). Modern techniques effectively mitigate this staleness.

### 3. The Robust RL Training Recipe `[09:40]`

To stabilize training, the speaker suggests: (1) GRPO for policy optimization, (2) Mass Importance Sampling to correct token-wise distribution mismatches, (3) Score Centering to prevent cumulative weight drift, and (4) Top-P sampling with mass replay to avoid catastrophic errors during low-probability token selection.

### 4. Leveraging Sparse Weight Delta Compression `[15:10]`

During RL training, the difference between consecutive model weights (deltas) is sparse (100x to 1000x). By compressing these deltas, engineers can decouple the training cluster from the rollout inference fleet, allowing inference to scale across diverse, heterogeneous, or off-site compute hardware without saturating the network.

### 5. Managing Heterogeneous Compute Fragmentation `[16:40]`

Running rollouts across different GPU types (e.g., H100 vs. B200) introduces systemic mismatches. The proposed RL recipe uses mass importance sampling to normalize these hardware-induced differences, enabling stable training even when the rollout fleet is highly fragmented across multiple cloud providers.

## Technical Concepts & Tools Mentioned

- GRPO (Group Relative Policy Optimization)
- Mass Importance Sampling
- Score Centering
- Top-P Sampling
- DeepSeek R1
- Modal
- Miles (RL framework)
- Silang (Inference engine)

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `00:50` | **Why Fine-tuning is Required** | Discusses the transition from static model consumption to vertical integration for reliability and SLOs. |
| `07:00` | **RL Loop Mechanics** | Breakdown of the trainer-sampler architecture and the move to asynchronous execution. |
| `09:40` | **Stability Recipe** | Outlines the four core components to fix mismatch and staleness in RL training. |
| `15:00` | **Scaling Across Fleet** | Explains how sparse delta compression allows for decoupling training nodes from rollout nodes. |

## Actionable Takeaways for AI Engineers

- Shift from SFT to RL if your agent deployments suffer from high variance in interaction paths.
- Adopt asynchronous training loops to eliminate compute idle time, but implement mass importance sampling to neutralize the resulting staleness.
- Use sparse delta compression to separate your training and rollout fleets to maximize infrastructure flexibility.
- Prioritize synthetic task generation mined from production failure cases to ensure RL training targets actual user pain points.

## Transcript Review Notes

Technical deep-dive/talk. Provides high-level engineering strategy paired with specific mathematical/systemic fixes for RL stability.
