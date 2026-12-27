---
title: Build a Personal Agent with Exa Search — Jakub Hojsan, Exa
video_id: ENfIOhcxbWg
url: https://www.youtube.com/watch?v=ENfIOhcxbWg
published_at: '2026-12-17T14:00:23+00:00'
published_date: '2026-12-17'
channel: AI Engineer
channel_handle: '@aiDotEngineer'
speakers:
- Jakub Hojsan — First Forward-Deployed Engineer, Exa
tags:
- browser-use
- context-engineering
- mcp
- memory
- personal-agents
- web-search
tldr: Jakub Hojsan breaks down the underlying architecture of personal agents (like Instinct, Muse, and
  Grokbot) into four commodity building blocks—LLM inference, web search, memory, and browser use—paired
  with a messaging transport. Through a hands-on, prompt-driven workshop repo, he walks through wiring
  OpenRouter (Qwen), Exa Search highlights, Kernel, Mem0, and Linq (iMessage/RCS via ngrok webhooks),
  then closes with UX patterns for non-streaming chat apps and proactive alert loops.
learning_points_preview:
- The 80/20 Architecture of Personal Agents
- Personal Agents Shift Web Search Query Distributions
- Selecting Between Search, Contents, Agent, and Monitors
- Query-Conditioned Extractive Highlights Preserve Context
concepts_and_tools:
- Exa Search API
- Exa Contents API
- Exa Agent API
- Exa Monitors
- Exa Highlights (v5/v6)
- Exa Connect
- Exa MCP
- OpenRouter
- Qwen (inference and embeddings)
- Mem0
- Kernel (kernel.sh)
- Linq (iMessage and RCS API v3)
thumbnail: https://i2.ytimg.com/vi/ENfIOhcxbWg/hqdefault.jpg
reading_time_minutes: 7
model: gemini-helium
method: gemini-youtube-transcript
summarized_at: '2026-12-27T16:40:29.712656+00:00'
---

# Build a Personal Agent with Exa Search — Jakub Hojsan, Exa

> **Watch on YouTube:** [https://www.youtube.com/watch?v=ENfIOhcxbWg](https://www.youtube.com/watch?v=ENfIOhcxbWg)  
> **Channel:** [AI Engineer](https://www.youtube.com/@aiDotEngineer)  
> **Published:** 2026-12-17
> **Speakers:** Jakub Hojsan — First Forward-Deployed Engineer, Exa

## TL;DR

Jakub Hojsan breaks down the underlying architecture of personal agents (like Instinct, Muse, and Grokbot) into four commodity building blocks—LLM inference, web search, memory, and browser use—paired with a messaging transport. Through a hands-on, prompt-driven workshop repo, he walks through wiring OpenRouter (Qwen), Exa Search highlights, Kernel, Mem0, and Linq (iMessage/RCS via ngrok webhooks), then closes with UX patterns for non-streaming chat apps and proactive alert loops.

## Key Learning Points

### 1. The 80/20 Architecture of Personal Agents `[08:30]`

Roughly 80% of a personal agent consists of combining memory, an LLM, web search, and browser use behind a messaging interface. In the reference stack, OpenRouter serves Qwen for inference and embeddings, Mem0 stores user memory (callable either as a tool or injected automatically at the start of every turn), Exa handles web search, Kernel handles browser automation, and Linq bridges iMessage/RCS. The remaining 20%—and the real differentiator—is proactivity: determining what is important enough to trigger an outbound message.

### 2. Personal Agents Shift Web Search Query Distributions `[09:21]`

Exa indexes over 100 billion pages, tracks over 2 trillion URLs, and crawls tens of billions of pages daily, originally serving coding agents (Cursor, Cognition, OpenCode) and go-to-market enrichment. Over the last six months, personal agents surfaced very different retrieval demands, notably weather queries (frequently used as a vibe check during evaluations) and local point-of-interest recommendations backed by over 200 million indexed places. Exa also folded 3 million podcast transcripts and financial datasets directly into its main search index alongside external API connectors.

### 3. Selecting Between Search, Contents, Agent, and Monitors `[10:22]`

Exa exposes four distinct endpoints mapped to different orchestration needs: Search retrieves URLs and passages/highlights from a natural language query; Contents fetches static page content from one or more URLs via live crawl or cache; Agent executes multi-step, deep-research-style searches returning structured outputs with inline citations (suited for tasks like finding every Series B Bay Area role matching criteria); and Monitors wraps Search on a schedule to track topics or entity fields (fundraises, hiring, rebrands). Using raw Search for complex multi-hop LLM-style objectives often underperforms compared to Agent.

### 4. Query-Conditioned Extractive Highlights Preserve Context `[13:35]`

Even with large context windows, passing fewer tokens reduces compaction frequency and preserves longer conversation history. Exa Highlights (now on v5/v6) is fully extractive with no LLM summarization: an ML model reads the query to pull exact matching snippets from each page (with a research preview mode that deduplicates and condenses across results). Because extraction is query-conditioned, agents should send descriptive queries rather than short Google-style keywords—for example, including 'official price range' pulls Yelp budget info instead of a restaurant menu, and querying 'spark plug interval maintenance' extracts the exact passage from a 50-page motorcycle manual.

### 5. Static Contents Fetching vs. Cloud Browser Execution `[11:20]`

Exa's Contents API works well for static pages and lets callers choose between live crawling and cached versions. For JavaScript-heavy, dynamically rendered, or interactive pages, the architecture delegates to a dedicated browser-use sandbox like Kernel (kernel.sh), while noting open-source browser-use tools as an alternative.

### 6. Prompt-Driven Workshop Setup via MCP and llms.txt `[18:23]`

Instead of manual coding, attendees drive Codex, Claude Code, or another agent harness using structured prompts tied to a starter repository. Connecting the Exa MCP server replaces the harness's built-in web search with faster documentation lookups, and pointing the agent directly at vendor llms.txt/llmfull.txt files (such as Linq's docs) automates API client and webhook wiring.

### 7. iMessage Infrastructure Constraints and Messaging Fallbacks `[45:30]`

During the workshop, Linq's sandbox onboarding unexpectedly hit a waitlist/A/B test for most attendees despite offering a 7-day free trial and phone number previously. Hojsan notes this reflects real physical constraints behind iMessage APIs: Apple tightly binds phone numbers and iCloud accounts to actual Mac hardware (such as Mac minis or costly AWS Mac instances). When iMessage onboarding is blocked or Twilio's 2FA/KYC friction is undesirable, Telegram's open Bot API and terminal simulation serve as immediate drop-in adapters, with WhatsApp's Meta API as another option.

### 8. Non-Streaming Chat UX and Proactive Alert Loops `[57:43]`

Because iMessage does not support token streaming, personal agents maintain perceived responsiveness with emoji reactions while thinking, typing indicators during generation, rich Open Graph preview cards (for weather/places), and audio voice notes (using OpenRouter's speech API or ElevenLabs). For proactivity, connect email and calendar streams to a monitor that runs inference over each incoming ping against the user's Mem0 memory before texting, capping outbound cadence (similar to Instinct's 1-2 daily messages unless urgent) to avoid alert fatigue.

## Technical Concepts & Tools Mentioned

- Exa Search API
- Exa Contents API
- Exa Agent API
- Exa Monitors
- Exa Highlights (v5/v6)
- Exa Connect
- Exa MCP
- OpenRouter
- Qwen (inference and embeddings)
- Mem0
- Kernel (kernel.sh)
- Linq (iMessage and RCS API v3)
- ngrok
- Codex
- Claude Code
- OpenCode
- Cursor
- Cognition
- Telegram Bot API
- WhatsApp API
- Twilio
- ElevenLabs
- Instinct
- Muse
- OpenClaw
- llms.txt / llmfull.txt

## Key Timestamps

| Timestamp | Topic | Summary |
| --- | --- | --- |
| `07:08` | **Exa index scale and personal agent shift** | Covers Exa's 100B+ page index, coding agent roots (Cursor, Cognition, OpenCode), and new personal-agent needs like weather and 200M+ POIs. |
| `10:22` | **Exa API surface overview** | Contrasts Search, Contents (static crawl/cache), Agent (deep-research structured outputs), and Monitors (scheduled field/topic tracking). |
| `13:35` | **Extractive highlights for context efficiency** | Explains query-conditioned extractive snippets, the token-dense deduplicated research preview, and the restaurant price-range and motorcycle manual examples. |
| `17:26` | **Full personal agent architecture** | Walks through the Mem0, Qwen/OpenRouter, Exa Search, Kernel, and Linq stack and notes per-turn vs. tool-based memory retrieval. |
| `18:23` | **Hands-on setup: Exa MCP and OpenRouter** | Guides attendees through attaching Exa MCP to their coding harness and generating OpenRouter keys for Qwen chat and embeddings. |
| `34:29` | **Kernel browser and Mem0 memory integration** | Configures Kernel sandbox API keys for dynamic JS pages and wires up open-source Mem0 backed by Qwen embeddings. |
| `45:30` | **Linq iMessage waitlist and alternatives** | Troubleshoots Linq sandbox onboarding waitlists, explains underlying Mac hardware constraints for iMessage, and pivots to Telegram and terminal testing. |
| `57:43` | **Rich OG cards, reactions, voice notes, and proactivity** | Demos iMessage weather OG cards, thinking reactions, typing indicators, and an OpenRouter speech API voice note, then outlines memory-filtered proactive alerts. |

## Actionable Takeaways for AI Engineers

- Instruct agent search tools to pass detailed, intent-rich queries when using extractive highlight APIs (like Exa Highlights) rather than terse keywords so the extraction model selects the exact relevant passage and saves context tokens.
- Split web retrieval into two tiers: use a fast search/contents endpoint with extractive highlights for static pages and reserve headless browser sandboxes (e.g., Kernel) strictly for JavaScript-rendered or interactive pages.
- Consider injecting Mem0 (or equivalent user memory) unconditionally at the start of every turn in addition to—or instead of—exposing it purely as an optional tool call to improve personalization reliability.
- Abstract the messaging layer behind a thin adapter so you can develop locally via terminal or Telegram's open Bot API and avoid blocking on iMessage hardware-backed waitlists or SMS KYC/2FA onboarding.
- In non-streaming messaging apps, pair typing indicators and thinking emoji reactions with rich OG link cards and short voice notes, and gate any proactive email/calendar monitors through a memory-aware importance check with a strict daily cap.

## Transcript Review Notes

61-minute hands-on workshop with live attendee setup pauses, Q&A, and real-time troubleshooting of an unexpected Linq waitlist during onboarding; starter code and slides are linked in the GitHub repo (github.com/JakubHojsan/aie-code-personal-agent).
