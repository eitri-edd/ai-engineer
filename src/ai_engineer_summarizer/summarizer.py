"""Gemini Interactions API client for video discovery and transcript summarization."""

from __future__ import annotations

import logging
import os
import time
from datetime import datetime, timedelta, timezone
from typing import Any

from google import genai

from .models import (
    MonthlyReflectionSchema,
    ReflectionTalkItem,
    SummaryDocument,
    VideoDiscoveryResponse,
    VideoItem,
    VideoSummary,
)
from .youtube import (
    DEFAULT_CHANNEL_HANDLE,
    DEFAULT_CHANNEL_ID,
    DEFAULT_CHANNEL_NAME,
    DEFAULT_CHANNEL_URL,
    extract_video_id,
    fetch_rss_videos,
    fetch_transcript_text,
    resolve_channel_id,
)

logger = logging.getLogger(__name__)

DEFAULT_MODEL = "gemini-helium"
DEFAULT_TIMEOUT_MS = 300_000

SUMMARY_SYSTEM_INSTRUCTION = """You are a principal AI engineer distilling technical talks, demos, and interviews from the AI Engineer YouTube channel (@aiDotEngineer) into high-signal engineering notes.

Guidelines:
- Review the full transcript carefully. Ground every claim, benchmark, architecture detail, tool name, and timestamp directly in what is actually said or shown in the talk.
- Do not write vague filler ("The speaker talks about AI agents"). Write concrete, specific engineering insights: architectural patterns, trade-offs, failure modes, prompt/context strategies, eval methodologies, and real numbers or lessons learned.
- Prefer concise, crisp technical prose that an experienced AI engineer can scan in 3 minutes and apply immediately.
- Use lowercase kebab-case tags (e.g. coding-agents, context-engineering, evals, mcp, tool-use, observability)."""


def create_gemini_client(api_key: str | None = None) -> genai.Client:
    """Create a google-genai client configured for the Interactions API."""
    resolved_key = api_key or os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not resolved_key:
        raise RuntimeError(
            "GEMINI_API_KEY environment variable is required to call the Gemini API."
        )
    return genai.Client(
        api_key=resolved_key,
        http_options={"timeout": DEFAULT_TIMEOUT_MS},
    )


def _call_with_retries(fn: Any, *, max_attempts: int = 3, base_delay: float = 3.0) -> Any:
    last_exc: Exception | None = None
    for attempt in range(1, max_attempts + 1):
        try:
            return fn()
        except Exception as exc:
            last_exc = exc
            msg = str(exc).lower()
            if "api_key_invalid" in msg or "api key not valid" in msg:
                raise RuntimeError(
                    "Gemini API rejected GEMINI_API_KEY (API_KEY_INVALID). "
                    "If using an Antigravity Network Secret for generativelanguage.googleapis.com, "
                    "ensure Auth Type is set to Custom Header 'x-goog-api-key' (not Bearer)."
                ) from exc
            is_retryable = any(
                token in msg
                for token in ("429", "500", "502", "503", "504", "rate", "timeout", "temporarily", "unavailable")
            )
            if not is_retryable or attempt == max_attempts:
                raise
            sleep_for = base_delay * (2 ** (attempt - 1))
            logger.warning(
                "Transient Gemini API error (attempt %d/%d): %s — retrying in %.1fs",
                attempt,
                max_attempts,
                exc,
                sleep_for,
            )
            time.sleep(sleep_for)
    assert last_exc is not None
    raise last_exc


def discover_videos_via_gemini(
    client: genai.Client,
    channel_url: str = DEFAULT_CHANNEL_URL,
    days: int = 7,
    model: str = DEFAULT_MODEL,
    now: datetime | None = None,
    channel_handle: str = DEFAULT_CHANNEL_HANDLE,
) -> list[VideoItem]:
    """Use Gemini Interactions API with Google Search grounding to find recent channel uploads."""
    reference_now = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    cutoff = reference_now - timedelta(days=days)
    start_str = cutoff.strftime("%Y-%m-%d")
    end_str = reference_now.strftime("%Y-%m-%d")

    prompt = (
        f"Find all YouTube videos published by the official AI Engineer channel "
        f"({channel_url}, handle {channel_handle}) between {start_str} and {end_str} (UTC, last {days} days).\n"
        "Requirements:\n"
        "- Include only genuine videos from this exact channel published within that date window.\n"
        "- Return exact 11-character YouTube video IDs and canonical https://www.youtube.com/watch?v=<id> URLs.\n"
        "- Do not invent or guess video IDs. If no videos were published in this window, return an empty list."
    )

    interaction = _call_with_retries(
        lambda: client.interactions.create(
            model=model,
            input=prompt,
            tools=[{"type": "google_search"}],
            response_format={
                "type": "text",
                "mime_type": "application/json",
                "schema": VideoDiscoveryResponse.model_json_schema(),
            },
        )
    )

    if not interaction.output_text:
        return []

    parsed = VideoDiscoveryResponse.model_validate_json(interaction.output_text)
    results: list[VideoItem] = []
    seen_ids: set[str] = set()

    for raw in parsed.videos:
        video_id = extract_video_id(raw.video_id) or extract_video_id(raw.url)
        if not video_id or video_id in seen_ids:
            continue
        try:
            pub_dt = datetime.strptime(raw.published_date.strip()[:10], "%Y-%m-%d").replace(
                tzinfo=timezone.utc
            )
        except ValueError:
            logger.warning("Skipping Gemini-discovered video with invalid date: %r", raw)
            continue

        if pub_dt.date() < cutoff.date() or pub_dt.date() > reference_now.date():
            continue

        seen_ids.add(video_id)
        results.append(
            VideoItem(
                video_id=video_id,
                title=raw.title.strip(),
                url=f"https://www.youtube.com/watch?v={video_id}",
                published_at=pub_dt,
                channel_name=DEFAULT_CHANNEL_NAME,
                channel_handle=channel_handle,
                description=raw.description.strip(),
                thumbnail_url=f"https://i.ytimg.com/vi/{video_id}/hqdefault.jpg",
            )
        )

    results.sort(key=lambda item: item.published_at, reverse=True)
    return results


def discover_recent_videos(
    *,
    channel: str = DEFAULT_CHANNEL_URL,
    channel_id: str | None = None,
    days: int = 7,
    discovery_mode: str = "hybrid",
    client: genai.Client | None = None,
    model: str = DEFAULT_MODEL,
    now: datetime | None = None,
) -> list[VideoItem]:
    """Discover videos published in the last `days` days using RSS, Gemini Search, or both.

    Modes:
    - "hybrid" (default): Uses YouTube's authoritative Atom RSS feed and falls back to
      (or merges with) Gemini Google Search grounding if RSS fails or is supplemented.
    - "rss": Uses only the YouTube Atom RSS feed.
    - "gemini": Uses Gemini Google Search grounding, enriched with RSS timestamps when available.
    """
    if discovery_mode not in {"hybrid", "rss", "gemini"}:
        raise ValueError(f"Unsupported discovery_mode: {discovery_mode!r}")

    resolved_id = channel_id or (
        DEFAULT_CHANNEL_ID if "aidotengineer" in channel.lower() else resolve_channel_id(channel)
    )
    rss_by_id: dict[str, VideoItem] = {}

    if discovery_mode in {"rss", "hybrid", "gemini"}:
        try:
            rss_videos = fetch_rss_videos(channel_id=resolved_id, days=days, now=now)
            rss_by_id = {v.video_id: v for v in rss_videos}
            logger.info("RSS discovery found %d video(s) in last %d days.", len(rss_videos), days)
        except Exception as exc:
            if discovery_mode == "rss":
                raise
            logger.warning("RSS discovery failed (%s); will rely on Gemini discovery.", exc)

    if discovery_mode == "rss":
        return sorted(rss_by_id.values(), key=lambda v: v.published_at, reverse=True)

    gemini_videos: list[VideoItem] = []
    if client is not None and (discovery_mode == "gemini" or not rss_by_id or len(rss_by_id) >= 15):
        # When RSS has >=15 items in 7 days (e.g. a major conference drop), Gemini Search
        # can surface videos beyond the 15-item RSS cap; when RSS failed, Gemini acts as fallback.
        try:
            gemini_videos = discover_videos_via_gemini(
                client=client,
                channel_url=channel,
                days=days,
                model=model,
                now=now,
            )
            logger.info(
                "Gemini Google Search discovery found %d video(s) in last %d days.",
                len(gemini_videos),
                days,
            )
        except Exception as exc:
            if discovery_mode == "gemini" and not rss_by_id:
                raise
            logger.warning("Gemini discovery failed (%s); keeping RSS results.", exc)

    merged: dict[str, VideoItem] = {}
    if discovery_mode == "gemini":
        for gv in gemini_videos:
            merged[gv.video_id] = rss_by_id.get(gv.video_id, gv)
        if not merged and rss_by_id:
            merged.update(rss_by_id)
    else:
        # hybrid: RSS metadata is authoritative; add any extra videos discovered by Gemini
        merged.update(rss_by_id)
        for gv in gemini_videos:
            merged.setdefault(gv.video_id, gv)

    return sorted(merged.values(), key=lambda v: v.published_at, reverse=True)


def _build_summary_prompt(video: VideoItem, transcript: str | None = None) -> str:
    description_block = (
        f"YouTube description:\n{video.description[:2500]}\n\n" if video.description else ""
    )
    transcript_block = (
        f"Transcript:\n{transcript[:180000]}\n\n" if transcript else ""
    )
    return (
        f"Review the transcript of this AI Engineer YouTube video and extract structured learning points.\n\n"
        f"Video title: {video.title}\n"
        f"Channel: {video.channel_name} ({video.channel_handle})\n"
        f"Published: {video.published_at.isoformat()}\n"
        f"URL: {video.url}\n\n"
        f"{description_block}"
        f"{transcript_block}"
        "Produce a structured JSON summary containing:\n"
        "1. speakers: speaker names and companies/roles mentioned.\n"
        "2. tldr: crisp 2-3 sentence summary of the core thesis and why it matters.\n"
        "3. learning_points: 5-8 substantive technical learning points with clear headings, deep explanations, and approximate timestamps.\n"
        "4. concepts_and_tools: specific models, tools, libraries, protocols, and benchmarks referenced.\n"
        "5. timestamps: 4-8 notable timestamped highlights across the talk.\n"
        "6. actionable_takeaways: 3-5 concrete takeaways an AI engineer can apply.\n"
        "7. tags: 3-6 concise lowercase kebab-case topic tags.\n"
        "8. transcript_notes: brief note on talk format and depth."
    )


def summarize_video(
    client: genai.Client,
    video: VideoItem,
    *,
    model: str = DEFAULT_MODEL,
    transcript: str | None = None,
) -> tuple[VideoSummary, str]:
    """Summarize a YouTube video's transcript using the Gemini Interactions API.

    Uses a 3-tier resilient pipeline:
    1. Gemini native YouTube URL with transcript-layer processing (`content_layers: ["transcript"]`).
    2. Gemini native YouTube URL standard video understanding fallback.
    3. Local caption transcript (via youtube-transcript-api) + Gemini text summarization fallback.
    """
    response_format = {
        "type": "text",
        "mime_type": "application/json",
        "schema": VideoSummary.model_json_schema(),
    }

    prompt = _build_summary_prompt(video)

    # Tier 1: Gemini Interactions API with YouTube URI + transcript content layer
    try:
        logger.info("Summarizing %s (%s) via Gemini YouTube transcript layer...", video.video_id, video.title)
        interaction = _call_with_retries(
            lambda: client.interactions.create(
                model=model,
                system_instruction=SUMMARY_SYSTEM_INSTRUCTION,
                input=[
                    {
                        "type": "video",
                        "uri": video.url,
                        "processing": {
                            "type": "static",
                            "content_layers": ["transcript"],
                        },
                    },
                    {"type": "text", "text": prompt},
                ],
                response_format=response_format,
            )
        )
        if interaction.output_text:
            return VideoSummary.model_validate_json(interaction.output_text), "gemini-youtube-transcript"
    except Exception as exc:
        logger.warning(
            "Tier 1 (YouTube transcript layer) failed for %s: %s — trying standard YouTube URL mode.",
            video.video_id,
            exc,
        )

    # Tier 2: Gemini Interactions API with standard YouTube URL video understanding
    try:
        logger.info("Summarizing %s (%s) via Gemini native YouTube video...", video.video_id, video.title)
        interaction = _call_with_retries(
            lambda: client.interactions.create(
                model=model,
                system_instruction=SUMMARY_SYSTEM_INSTRUCTION,
                input=[
                    {"type": "video", "uri": video.url},
                    {"type": "text", "text": prompt},
                ],
                response_format=response_format,
            )
        )
        if interaction.output_text:
            return VideoSummary.model_validate_json(interaction.output_text), "gemini-youtube-video"
    except Exception as exc:
        logger.warning(
            "Tier 2 (native YouTube URL) failed for %s: %s — trying local transcript fallback.",
            video.video_id,
            exc,
        )

    # Tier 3: Local transcript fetch + Gemini text Interactions API
    local_transcript = transcript if transcript is not None else fetch_transcript_text(video.video_id)
    if not local_transcript:
        raise RuntimeError(
            f"Unable to summarize video {video.video_id} ({video.url}): "
            "both Gemini native YouTube ingestion and local transcript fetch failed."
        )

    logger.info("Summarizing %s (%s) via fetched transcript text...", video.video_id, video.title)
    text_prompt = _build_summary_prompt(video, transcript=local_transcript)
    interaction = _call_with_retries(
        lambda: client.interactions.create(
            model=model,
            system_instruction=SUMMARY_SYSTEM_INSTRUCTION,
            input=text_prompt,
            response_format=response_format,
        )
    )
    if not interaction.output_text:
        raise RuntimeError(f"Gemini returned empty output for video {video.video_id}")
    return VideoSummary.model_validate_json(interaction.output_text), "transcript-text-fallback"


REFLECTION_SYSTEM_INSTRUCTION = """You are a principal AI engineer authoring an executive, slide-ready monthly reflection synthesizing all AI Engineer (@aiDotEngineer) talks from a calendar month.

Guidelines:
- Classify EVERY single video in the month into exactly ONE primary thematic group (typically 4–6 balanced groups).
- Always consider core engineering categories such as:
  1. Products & Launches (new products, open-source frameworks, APIs, or major platform launches unveiled on stage)
  2. Agentic Coding & Verification (coding agent harnesses, migrations, CI/CD code review, evals, software factories)
  3. Agent Management & Orchestration (multi-agent workflows, swarms, orchestrators, workstreams, multiplayer coordination)
  4. Agent Infrastructure & Inference (serving, KV caching, sandboxes, durable execution, copy-on-write state)
  5. Trust, Security & Search Context (machine trust, policies, guardrails, agentic retrieval, personal agents)
  Adapt or add categories only when the month's talks clearly warrant it.
- Keep slide copy crisp, scannable, and concrete: cite real numbers, benchmarks, tool names, and architectural trade-offs directly from the talks.
- Ensure 100% coverage: every provided video_id must appear in one group's talks list with an accurate 1–2 sentence key_learning."""


def generate_monthly_reflection(
    client: genai.Client,
    month_key: str,
    docs: list[SummaryDocument],
    *,
    model: str = DEFAULT_MODEL,
) -> MonthlyReflectionSchema:
    """Synthesize a structured monthly reflection across all talks in a calendar month."""
    if not docs:
        raise ValueError(f"Cannot generate monthly reflection for {month_key}: no talk summaries provided.")

    catalog_lines: list[str] = []
    for idx, doc in enumerate(docs, start=1):
        speakers = ", ".join(doc.speakers) if doc.speakers else "Unknown"
        tags = ", ".join(doc.tags)
        tools = ", ".join(doc.concepts_and_tools[:10])
        points = " | ".join(doc.learning_points_preview[:4])
        catalog_lines.append(
            f"{idx}. video_id={doc.video_id} | date={doc.published_date} | title={doc.title}\n"
            f"   speakers: {speakers}\n"
            f"   tags: {tags}\n"
            f"   tools: {tools}\n"
            f"   tldr: {doc.tldr}\n"
            f"   points: {points}"
        )

    prompt = (
        f"Synthesize a PowerPoint-style monthly reflection for {month_key} covering all {len(docs)} "
        f"@aiDotEngineer talks listed below.\n\n"
        "Requirements:\n"
        "- Classify EVERY video_id into exactly one thematic group (4–6 balanced groups, starting with Products & Launches when new products/tools were launched).\n"
        "- For each group, provide a crisp tagline, 3–4 cross-talk key_takeaways, 2–3 quantitative metrics/benchmarks, notable spotlight_items, and every classified talk with a 1–2 sentence key_learning and 2–4 word highlight_tag.\n"
        "- Provide 3–4 macro_shifts spanning the month and 4–6 concrete playbook actions.\n"
        "- Ground every claim, tool name, and number in the talks below. Do not invent video IDs.\n\n"
        "Archived talks:\n"
        + "\n".join(catalog_lines)
    )

    response_format = {
        "type": "text",
        "mime_type": "application/json",
        "schema": MonthlyReflectionSchema.model_json_schema(),
    }

    interaction = _call_with_retries(
        lambda: client.interactions.create(
            model=model,
            system_instruction=REFLECTION_SYSTEM_INSTRUCTION,
            input=prompt,
            response_format=response_format,
        )
    )
    if not interaction.output_text:
        raise RuntimeError(f"Gemini returned empty output for monthly reflection {month_key}")

    reflection = MonthlyReflectionSchema.model_validate_json(interaction.output_text)

    # Guarantee 100% coverage & canonical metadata alignment for every archived talk
    docs_by_id = {d.video_id: d for d in docs if d.video_id}
    seen_ids: set[str] = set()
    for group in reflection.groups:
        deduped_talks: list[ReflectionTalkItem] = []
        for item in group.talks:
            if item.video_id in seen_ids or item.video_id not in docs_by_id:
                continue
            seen_ids.add(item.video_id)
            doc = docs_by_id[item.video_id]
            deduped_talks.append(
                item.model_copy(
                    update={
                        "published_date": doc.published_date,
                        "page_path": f"{doc.date_folder}/{doc.slug}/index.html",
                    }
                )
            )
        group.talks = deduped_talks

    missing_docs = [doc for doc in docs if doc.video_id not in seen_ids]
    if missing_docs and reflection.groups:
        fallback_group = reflection.groups[-1]
        for doc in missing_docs:
            fallback_group.talks.append(
                ReflectionTalkItem(
                    video_id=doc.video_id,
                    title=doc.title,
                    published_date=doc.published_date,
                    speakers=", ".join(doc.speakers),
                    key_learning=doc.tldr,
                    highlight_tag=doc.tags[0] if doc.tags else "Engineering",
                    page_path=f"{doc.date_folder}/{doc.slug}/index.html",
                )
            )

    reflection.groups = [g for g in reflection.groups if g.talks]
    return reflection

