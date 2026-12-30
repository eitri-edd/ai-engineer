"""Data models for video discovery, structured Gemini summaries, and stored documents."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Optional

from pydantic import BaseModel, Field


class LearningPoint(BaseModel):
    """A single structured learning point extracted from a talk."""

    heading: str = Field(
        description="Concise, specific title for the learning point (4-10 words)."
    )
    explanation: str = Field(
        description=(
            "Detailed 2-4 sentence engineering explanation grounded in what the "
            "speaker actually demonstrated, argued, or measured."
        )
    )
    evidence_timestamp: Optional[str] = Field(
        default=None,
        description="Approximate MM:SS or HH:MM:SS timestamp where this point is discussed, if known.",
    )


class TimestampHighlight(BaseModel):
    """A notable moment or chapter in the video."""

    timestamp: str = Field(description="Timestamp in MM:SS or HH:MM:SS format.")
    topic: str = Field(description="Short chapter or moment title.")
    detail: str = Field(description="1-2 sentence summary of what happens at this point.")


class VideoSummary(BaseModel):
    """Structured learning-point summary returned by the Gemini Interactions API."""

    speakers: list[str] = Field(
        default_factory=list,
        description="Speaker names and affiliations/companies mentioned in the video or title.",
    )
    tldr: str = Field(
        description="Crisp 2-3 sentence executive summary of the talk and why it matters to AI engineers."
    )
    learning_points: list[LearningPoint] = Field(
        min_length=3,
        max_length=10,
        description="5-8 substantive, non-generic engineering learning points from the transcript.",
    )
    concepts_and_tools: list[str] = Field(
        default_factory=list,
        description="Specific models, frameworks, tools, protocols, benchmarks, or papers discussed.",
    )
    timestamps: list[TimestampHighlight] = Field(
        default_factory=list,
        description="4-8 key timestamped moments or sections from the talk.",
    )
    actionable_takeaways: list[str] = Field(
        default_factory=list,
        description="3-5 concrete practices, patterns, or pitfalls AI engineers can apply directly.",
    )
    tags: list[str] = Field(
        default_factory=list,
        description="3-6 lowercase kebab-case topic tags (e.g. coding-agents, evals, mcp, rag).",
    )
    transcript_notes: str = Field(
        default="",
        description="Brief note summarizing the scope/format of the talk (keynote, demo, workshop, podcast, short clip).",
    )


class DiscoveredVideoSchema(BaseModel):
    """Schema for a single YouTube video discovered via Gemini Google Search grounding."""

    video_id: str = Field(
        description="11-character YouTube video ID from the watch URL (e.g. DMhL3UD7x5I)."
    )
    title: str = Field(description="Exact YouTube video title.")
    published_date: str = Field(
        description="Publication date in YYYY-MM-DD format (UTC)."
    )
    url: str = Field(description="Canonical https://www.youtube.com/watch?v=<id> URL.")
    description: str = Field(
        default="",
        description="Short description or speaker summary if available from search results.",
    )


class VideoDiscoveryResponse(BaseModel):
    """Structured response for Gemini-grounded channel video discovery."""

    videos: list[DiscoveredVideoSchema] = Field(
        default_factory=list,
        description="All videos published on the target YouTube channel within the requested lookback window.",
    )


@dataclass(frozen=True)
class VideoItem:
    """Normalized metadata for a YouTube video to summarize."""

    video_id: str
    title: str
    url: str
    published_at: datetime
    channel_name: str = "AI Engineer"
    channel_handle: str = "@aiDotEngineer"
    description: str = ""
    thumbnail_url: str = ""

    @property
    def published_date(self) -> str:
        return self.published_at.strftime("%Y-%m-%d")

    @property
    def effective_thumbnail_url(self) -> str:
        if self.thumbnail_url:
            return self.thumbnail_url
        return f"https://i.ytimg.com/vi/{self.video_id}/hqdefault.jpg"


@dataclass
class SummaryDocument:
    """A persisted /<date>/<video>.md summary parsed from the repository."""

    path: Path
    relative_path: str
    date_folder: str
    slug: str
    video_id: str
    title: str
    url: str
    published_at: str
    published_date: str
    channel: str
    speakers: list[str] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)
    tldr: str = ""
    learning_points_preview: list[str] = field(default_factory=list)
    concepts_and_tools: list[str] = field(default_factory=list)
    thumbnail_url: str = ""
    model: str = ""
    method: str = ""
    summarized_at: str = ""
    reading_time_minutes: int = 3
    body_markdown: str = ""


class ReflectionStat(BaseModel):
    """A high-signal numerical metric or benchmark surfaced in a theme cluster."""

    value: str = Field(description="Short punchy metric value (e.g. '66k+ PRs', '16x', '9% → 56%').")
    label: str = Field(description="Concise metric label (3-7 words).")
    source: str = Field(default="", description="Speaker, org, or talk attribution (e.g. 'PostHog').")


class ReflectionTalkItem(BaseModel):
    """Distilled learning for a single video classified into a monthly reflection group."""

    video_id: str = Field(description="11-character YouTube video_id matching the archived talk summary.")
    title: str = Field(description="Concise talk title for slide cards.")
    published_date: str = Field(description="YYYY-MM-DD publish date.")
    speakers: str = Field(default="", description="Concise speaker and organization attribution.")
    key_learning: str = Field(
        description="Crisp 1-2 sentence distilled engineering takeaway tailored for slide cards."
    )
    highlight_tag: str = Field(
        default="",
        description="Short 2-4 word badge highlighting a launched product, tool, or core pattern.",
    )
    page_path: str = Field(
        default="",
        description="Relative HTML path to the talk detail page (e.g. '2026-12-27/slug/index.html').",
    )


class ReflectionGroup(BaseModel):
    """A thematic group classifying monthly talks with cross-talk synthesis."""

    id: str = Field(description="Lowercase kebab-case category ID (e.g. 'products', 'agentic-coding').")
    name: str = Field(description="Display group title (e.g. 'Products & Launches', 'Agentic Coding').")
    tagline: str = Field(description="One-line executive thesis summarizing the group.")
    key_takeaways: list[str] = Field(
        min_length=2,
        max_length=5,
        description="3-4 cross-talk engineering takeaways synthesized across the group.",
    )
    metrics: list[ReflectionStat] = Field(
        default_factory=list,
        description="2-3 standout quantitative benchmarks or proof points from this cluster.",
    )
    spotlight_items: list[str] = Field(
        default_factory=list,
        description="Notable products, frameworks, or patterns spotlighted in this cluster.",
    )
    talks: list[ReflectionTalkItem] = Field(
        min_length=1,
        description="Every talk from the month classified into this category.",
    )


class ReflectionMacroShift(BaseModel):
    """A top-level macro trend spanning multiple categories in the month."""

    title: str = Field(description="Concise shift title (3-7 words).")
    detail: str = Field(description="1-2 sentence synthesis grounded in the month's talks.")


class PlaybookAction(BaseModel):
    """A concrete engineering practice to adopt from the month's learnings."""

    title: str = Field(description="Actionable imperative headline (3-6 words).")
    detail: str = Field(description="1-2 sentence practice referencing relevant tools or talks.")
    category: str = Field(default="", description="Related theme category name.")


class MonthlyReflectionSchema(BaseModel):
    """Structured monthly reflection synthesized across all talks in a calendar month."""

    headline: str = Field(description="Punchy 4-8 word cover slide headline capturing the month's overarching thesis.")
    subtitle: str = Field(description="Crisp 2-sentence executive summary for the cover slide.")
    macro_shifts: list[ReflectionMacroShift] = Field(
        min_length=3,
        max_length=4,
        description="3-4 overarching shifts observed across all talks during the month.",
    )
    groups: list[ReflectionGroup] = Field(
        min_length=3,
        max_length=7,
        description=(
            "Thematic categories classifying 100% of the month's talks "
            "(e.g. Products & Launches, Agentic Coding, Agent Management, Infrastructure & Inference, Trust & Search)."
        ),
    )
    playbook: list[PlaybookAction] = Field(
        min_length=4,
        max_length=6,
        description="4-6 concrete engineering practices to apply next month.",
    )


@dataclass
class MonthlyReflectionDocument:
    """A persisted reflections/<YYYY-MM>.md monthly reflection parsed from the repository."""

    path: Path
    relative_path: str
    month_key: str
    month_label: str
    headline: str
    subtitle: str
    talk_count: int = 0
    insight_count: int = 0
    product_count: int = 0
    macro_shifts: list[dict[str, str]] = field(default_factory=list)
    groups: list[dict[str, object]] = field(default_factory=list)
    playbook: list[dict[str, str]] = field(default_factory=list)
    model: str = ""
    generated_at: str = ""
    body_markdown: str = ""

