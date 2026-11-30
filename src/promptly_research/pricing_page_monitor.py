"""Robots-aware public web-page change monitor. It detects content changes, not price changes."""
from __future__ import annotations
import hashlib, json, re, time
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Callable
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse, urljoin
from urllib.request import Request, urlopen
import urllib.robotparser

USER_AGENT = "PromptlyAI-ResearchPortfolio-PageMonitor/0.1 (public research; respect robots.txt; contact: repo maintainer)"
HIDDEN_TAGS = {"script", "style", "noscript", "svg"}

class _VisibleText(HTMLParser):
    def __init__(self) -> None:
        super().__init__(); self.hidden = 0; self.parts: list[str] = []; self.title_parts: list[str] = []; self.in_title = False
    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        if tag in HIDDEN_TAGS: self.hidden += 1
        if tag == "title": self.in_title = True
    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag in HIDDEN_TAGS and self.hidden: self.hidden -= 1
        if tag == "title": self.in_title = False
    def handle_data(self, data: str) -> None:
        clean = re.sub(r"\s+", " ", data).strip()
        if not clean: return
        if self.in_title: self.title_parts.append(clean)
        if not self.hidden: self.parts.append(clean)

def _robots_decision(url: str, user_agent: str = USER_AGENT) -> tuple[bool, str]:
    parsed = urlparse(url)
    if parsed.scheme != "https" or not parsed.hostname:
        return False, "Only HTTPS sources are allowed"
    robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"
    rp = urllib.robotparser.RobotFileParser()
    rp.set_url(robots_url)
    try:
        req = Request(robots_url, headers={"User-Agent": user_agent})
        with urlopen(req, timeout=15) as response:
            robots_text = response.read(512_000).decode("utf-8", errors="replace")
        rp.parse(robots_text.splitlines())
    except HTTPError as exc:
        # A missing robots.txt (404) means there is no published robots rule at that path;
        # forbidden or server errors fail closed.
        if exc.code == 404:
            return True, "robots.txt returned 404; no rules published at that path"
        return False, f"robots.txt retrieval failed with HTTP {exc.code}; skipped conservatively"
    except (URLError, TimeoutError, OSError) as exc:
        return False, f"robots.txt could not be checked ({type(exc).__name__}); skipped conservatively"
    if not rp.can_fetch(user_agent, url):
        return False, "robots.txt disallows this URL for this user agent"
    return True, "robots.txt permits fetch"

def _fetch_html(url: str, user_agent: str = USER_AGENT) -> dict[str, Any]:
    req = Request(url, headers={"User-Agent": user_agent, "Accept": "text/html,application/xhtml+xml"})
    with urlopen(req, timeout=20) as response:
        final_url = response.geturl()
        raw = response.read(5_000_000)
        content_type = response.headers.get("Content-Type", "")
        charset = response.headers.get_content_charset() or "utf-8"
        status = getattr(response, "status", 200)
    if "html" not in content_type.lower():
        raise ValueError(f"Expected HTML content, received {content_type!r}")
    original_host, final_host = urlparse(url).hostname, urlparse(final_url).hostname
    if final_host != original_host:
        raise ValueError(f"Cross-host redirect rejected: {original_host} -> {final_host}")
    parser = _VisibleText()
    parser.feed(raw.decode(charset, errors="replace"))
    text = re.sub(r"\s+", " ", " ".join(parser.parts)).strip()
    if not text:
        raise ValueError("No visible text extracted; JavaScript-rendered content may not be supported")
    return {"final_url": final_url, "status_code": status, "title": " ".join(parser.title_parts), "visible_text": text}

def run_monitor(sources_path: str | Path, state_path: str | Path, changes_path: str | Path,
                report_path: str | Path, *, fetcher: Callable | None = None,
                robots_checker: Callable | None = None, now: datetime | None = None,
                request_delay_seconds: float = 1.0) -> dict[str, Any]:
    sources_path, state_path, changes_path, report_path = map(Path, (sources_path, state_path, changes_path, report_path))
    sources = json.loads(sources_path.read_text(encoding="utf-8"))
    if state_path.exists():
        state = json.loads(state_path.read_text(encoding="utf-8"))
    else:
        state = {"sources": {}}
    previous = state.setdefault("sources", {})
    fetcher = fetcher or _fetch_html
    robots_checker = robots_checker or _robots_decision
    now = now or datetime.now(timezone.utc)
    checked_at = now.astimezone(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    results: list[dict[str, Any]] = []
    events: list[dict[str, Any]] = []
    ids: set[str] = set()
    for index, source in enumerate(sources):
        source_id = source.get("id", "").strip()
        url = source.get("url", "").strip()
        if not source_id or source_id in ids:
            results.append({"source_id": source_id, "status": "invalid_source", "error": "source id missing or duplicated"}); continue
        ids.add(source_id)
        parsed = urlparse(url)
        if parsed.scheme != "https" or parsed.hostname != source.get("allowed_host"):
            results.append({"source_id": source_id, "status": "rejected_url", "error": "URL must be HTTPS and match configured allowed_host"}); continue
        allowed, reason = robots_checker(url, USER_AGENT)
        if not allowed:
            results.append({"source_id": source_id, "status": "skipped_robots_or_policy", "reason": reason}); continue
        try:
            page = fetcher(url, USER_AGENT)
            if urlparse(page["final_url"]).hostname != parsed.hostname:
                raise ValueError("Cross-host redirect rejected")
            normalized = page["visible_text"]
            digest = hashlib.sha256(normalized.encode("utf-8")).hexdigest()
            prior = previous.get(source_id)
            if not prior:
                status = "baseline_created"
            elif prior.get("content_sha256") == digest:
                status = "unchanged"
            else:
                status = "page_content_changed_review_required"
                event = {"checked_at": checked_at, "source_id": source_id, "name": source.get("name", source_id),
                         "url": url, "previous_sha256": prior.get("content_sha256"), "current_sha256": digest,
                         "event_type": status, "manual_review_required": True,
                         "interpretation": "Page text changed; this is not proof that a price changed."}
                events.append(event)
            previous[source_id] = {"name": source.get("name", source_id), "url": url,
                "checked_at": checked_at, "content_sha256": digest, "title": page.get("title", ""),
                "last_status": status, "http_status": page.get("status_code", 200),
                "visible_text_character_count": len(normalized), "robots_note": reason}
            results.append({"source_id": source_id, "name": source.get("name", source_id), "status": status,
                "checked_at": checked_at, "title": page.get("title", ""), "url": url})
        except Exception as exc:
            results.append({"source_id": source_id, "name": source.get("name", source_id), "status": "fetch_failed",
                "checked_at": checked_at, "error": f"{type(exc).__name__}: {exc}", "url": url})
        if request_delay_seconds > 0 and index < len(sources) - 1:
            time.sleep(request_delay_seconds)
    state_payload = {"generated_at_utc": checked_at, "sources": previous,
        "caveat": "Hashes normalized visible text only. Page content changes can be unrelated to price; humans must verify each signal."}
    state_path.parent.mkdir(parents=True, exist_ok=True)
    state_path.write_text(json.dumps(state_payload, indent=2, ensure_ascii=False), encoding="utf-8")
    changes_path.parent.mkdir(parents=True, exist_ok=True)
    changes_path.touch(exist_ok=True)
    if events:
        with changes_path.open("a", encoding="utf-8") as f:
            for event in events: f.write(json.dumps(event, ensure_ascii=False) + "\n")
    report = {"generated_at_utc": checked_at, "source_count": len(sources),
        "baseline_created": sum(r.get("status") == "baseline_created" for r in results),
        "unchanged": sum(r.get("status") == "unchanged" for r in results),
        "page_content_changed_review_required": sum(r.get("status") == "page_content_changed_review_required" for r in results),
        "errors_or_skips": sum(r.get("status") in {"fetch_failed", "skipped_robots_or_policy", "rejected_url", "invalid_source"} for r in results),
        "results": results, "change_events": events,
        "caveat": "This workflow monitors page-content changes only. It does not extract or validate prices, run in real time, or imply vendor terms allow every use; review each site policy and every change signal."}
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    return report
