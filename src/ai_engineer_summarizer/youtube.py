"""YouTube channel resolution, Atom RSS discovery, and transcript helpers."""

from __future__ import annotations

import logging
import re
import unicodedata
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

from .models import VideoItem

logger = logging.getLogger(__name__)

DEFAULT_CHANNEL_HANDLE = "@aiDotEngineer"
DEFAULT_CHANNEL_URL = "https://www.youtube.com/@aiDotEngineer"
DEFAULT_CHANNEL_ID = "UCLKPca3kwwd-B59HNr-_lvA"
DEFAULT_CHANNEL_NAME = "AI Engineer"

YOUTUBE_VIDEO_ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")
YOUTUBE_WATCH_ID_RE = re.compile(
    r"(?:youtube\.com/(?:watch\?v=|shorts/|live/)|youtu\.be/)([A-Za-z0-9_-]{11})"
)
CHANNEL_ID_PATTERNS = (
    re.compile(r'"channelId"\s*:\s*"(UC[A-Za-z0-9_-]{22})"'),
    re.compile(r'"externalId"\s*:\s*"(UC[A-Za-z0-9_-]{22})"'),
    re.compile(r"channel_id=(UC[A-Za-z0-9_-]{22})"),
    re.compile(r"youtube\.com/channel/(UC[A-Za-z0-9_-]{22})"),
)

ATOM_NS = {
    "atom": "http://www.w3.org/2005/Atom",
    "yt": "http://www.youtube.com/xml/schemas/2015",
    "media": "http://search.yahoo.com/mrss/",
}

USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


def extract_video_id(url_or_id: str) -> str | None:
    """Extract and validate an 11-character YouTube video ID."""
    candidate = (url_or_id or "").strip()
    if YOUTUBE_VIDEO_ID_RE.match(candidate):
        return candidate
    match = YOUTUBE_WATCH_ID_RE.search(candidate)
    if match:
        return match.group(1)
    return None


def slugify_title(title: str, fallback: str = "video", max_length: int = 80) -> str:
    """Convert a video title to a clean, URL-safe, filesystem-safe ASCII slug."""
    normalized = unicodedata.normalize("NFKD", title or "")
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii").lower()
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_text).strip("-")
    if len(slug) > max_length:
        slug = slug[:max_length].rsplit("-", 1)[0].strip("-") or slug[:max_length].strip("-")
    return slug or fallback


def _http_get_text(url: str, timeout: int = 20) -> str:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept-Language": "en-US,en;q=0.9",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def resolve_channel_id(channel: str = DEFAULT_CHANNEL_URL, timeout: int = 20) -> str:
    """Resolve a YouTube channel handle, URL, or ID to a canonical UC... channel ID."""
    cleaned = channel.strip()
    if re.fullmatch(r"UC[A-Za-z0-9_-]{22}", cleaned):
        return cleaned

    if cleaned.lower() in {
        "@aidotengineer",
        "aidotengineer",
        "https://www.youtube.com/@aidotengineer",
        "https://youtube.com/@aidotengineer",
    }:
        return DEFAULT_CHANNEL_ID

    if cleaned.startswith("@"):
        url = f"https://www.youtube.com/{cleaned}"
    elif cleaned.startswith("http://") or cleaned.startswith("https://"):
        url = cleaned
    else:
        url = f"https://www.youtube.com/@{cleaned}"

    html = _http_get_text(url, timeout=timeout)
    for pattern in CHANNEL_ID_PATTERNS:
        match = pattern.search(html)
        if match:
            return match.group(1)

    raise ValueError(f"Could not resolve YouTube channel ID from {channel!r}")


def parse_rss_feed(
    xml_text: str,
    days: int = 7,
    now: datetime | None = None,
    channel_handle: str = DEFAULT_CHANNEL_HANDLE,
) -> list[VideoItem]:
    """Parse YouTube Atom XML feed and filter videos published within the last `days` days."""
    reference_now = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    cutoff = reference_now - timedelta(days=days)

    root = ET.fromstring(xml_text)
    channel_title_el = root.find("atom:title", ATOM_NS)
    channel_name = (
        channel_title_el.text.strip()
        if channel_title_el is not None and channel_title_el.text
        else DEFAULT_CHANNEL_NAME
    )

    videos: list[VideoItem] = []
    for entry in root.findall("atom:entry", ATOM_NS):
        vid_el = entry.find("yt:videoId", ATOM_NS)
        title_el = entry.find("atom:title", ATOM_NS)
        pub_el = entry.find("atom:published", ATOM_NS)
        if vid_el is None or title_el is None or pub_el is None:
            continue
        if not vid_el.text or not title_el.text or not pub_el.text:
            continue

        video_id = extract_video_id(vid_el.text)
        if not video_id:
            continue

        published_at = datetime.fromisoformat(pub_el.text.strip().replace("Z", "+00:00"))
        published_utc = published_at.astimezone(timezone.utc)
        if published_utc < cutoff or published_utc > reference_now + timedelta(hours=1):
            continue

        description = ""
        thumbnail_url = f"https://i.ytimg.com/vi/{video_id}/hqdefault.jpg"
        media_group = entry.find("media:group", ATOM_NS)
        if media_group is not None:
            desc_el = media_group.find("media:description", ATOM_NS)
            if desc_el is not None and desc_el.text:
                description = desc_el.text.strip()
            thumb_el = media_group.find("media:thumbnail", ATOM_NS)
            if thumb_el is not None and thumb_el.attrib.get("url"):
                thumbnail_url = thumb_el.attrib["url"].strip()

        videos.append(
            VideoItem(
                video_id=video_id,
                title=title_el.text.strip(),
                url=f"https://www.youtube.com/watch?v={video_id}",
                published_at=published_utc,
                channel_name=channel_name,
                channel_handle=channel_handle,
                description=description,
                thumbnail_url=thumbnail_url,
            )
        )

    videos.sort(key=lambda item: item.published_at, reverse=True)
    return videos


def fetch_rss_videos(
    channel_id: str = DEFAULT_CHANNEL_ID,
    days: int = 7,
    now: datetime | None = None,
    channel_handle: str = DEFAULT_CHANNEL_HANDLE,
    timeout: int = 20,
) -> list[VideoItem]:
    """Fetch recent videos from the channel's official YouTube Atom RSS feed."""
    feed_url = f"https://www.youtube.com/feeds/videos.xml?channel_id={channel_id}"
    logger.info("Fetching YouTube RSS feed: %s", feed_url)
    xml_text = _http_get_text(feed_url, timeout=timeout)
    return parse_rss_feed(xml_text, days=days, now=now, channel_handle=channel_handle)


def _format_timestamp(seconds: float) -> str:
    total = max(0, int(seconds))
    hours, rem = divmod(total, 3600)
    minutes, secs = divmod(rem, 60)
    if hours > 0:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    return f"{minutes:02d}:{secs:02d}"


def fetch_transcript_text(video_id: str, languages: tuple[str, ...] = ("en", "en-US")) -> str | None:
    """Best-effort fetch of a timestamped YouTube transcript via youtube-transcript-api.

    Returns None gracefully if captions are disabled or cloud runner IPs are blocked.
    """
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
    except ImportError:
        logger.debug("youtube-transcript-api not installed; skipping local transcript fetch.")
        return None

    try:
        api = YouTubeTranscriptApi()
        if hasattr(api, "fetch"):
            fetched = api.fetch(video_id, languages=list(languages))
            snippets = [
                (getattr(s, "start", 0.0), getattr(s, "text", ""))
                for s in fetched
            ]
        else:
            raw = YouTubeTranscriptApi.get_transcript(video_id, languages=list(languages))
            snippets = [(entry.get("start", 0.0), entry.get("text", "")) for entry in raw]
    except Exception as exc:
        logger.warning("Local transcript fetch unavailable for %s: %s", video_id, exc)
        return None

    lines: list[str] = []
    for start, text in snippets:
        cleaned = " ".join(str(text).split())
        if cleaned:
            lines.append(f"[{_format_timestamp(float(start))}] {cleaned}")

    return "\n".join(lines) if lines else None
