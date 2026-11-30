import json, sys
from datetime import datetime, timezone
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from promptly_research.pricing_page_monitor import run_monitor

def _setup(tmp_path):
    src = tmp_path / "sources.json"
    src.write_text(json.dumps([{"id":"example","name":"Example Pricing","url":"https://example.com/pricing","allowed_host":"example.com"}]), encoding="utf-8")
    return src, tmp_path / "latest.json", tmp_path / "changes.jsonl", tmp_path / "report.json"

def test_first_run_creates_baseline_without_price_claim(tmp_path):
    sources,state,changes,report = _setup(tmp_path)
    def robots(url, agent): return True, "test permit"
    def fetch(url, agent): return {"final_url":url,"status_code":200,"title":"Pricing","visible_text":"Plans Basic 10 Pro 20"}
    result = run_monitor(sources,state,changes,report,fetcher=fetch,robots_checker=robots,now=datetime(2026,10,23,tzinfo=timezone.utc),request_delay_seconds=0)
    assert result["baseline_created"] == 1
    assert result["page_content_changed_review_required"] == 0
    assert "does not extract or validate prices" in result["caveat"]
    assert changes.read_text(encoding="utf-8") == ""

def test_detects_content_change_and_appends_review_event(tmp_path):
    sources,state,changes,report = _setup(tmp_path)
    robots = lambda url, agent: (True, "test permit")
    first = lambda url, agent: {"final_url":url,"status_code":200,"title":"Pricing","visible_text":"Plans Basic 10"}
    second = lambda url, agent: {"final_url":url,"status_code":200,"title":"Pricing","visible_text":"Plans Basic 12"}
    run_monitor(sources,state,changes,report,fetcher=first,robots_checker=robots,request_delay_seconds=0)
    result = run_monitor(sources,state,changes,report,fetcher=second,robots_checker=robots,request_delay_seconds=0)
    assert result["page_content_changed_review_required"] == 1
    event = json.loads(changes.read_text(encoding="utf-8").strip())
    assert event["manual_review_required"] is True
    assert "not proof that a price changed" in event["interpretation"]

def test_robots_disallow_skips_fetch(tmp_path):
    sources,state,changes,report = _setup(tmp_path)
    def forbidden(url, agent): return False, "robots disallow"
    def fail_fetch(*args): raise AssertionError("must not fetch when disallowed")
    result = run_monitor(sources,state,changes,report,fetcher=fail_fetch,robots_checker=forbidden,request_delay_seconds=0)
    assert result["errors_or_skips"] == 1
    assert result["results"][0]["status"] == "skipped_robots_or_policy"

def test_rejects_http_and_wrong_host_sources(tmp_path):
    sources,state,changes,report = _setup(tmp_path)
    sources.write_text(json.dumps([{"id":"bad","name":"Bad","url":"http://evil.example/pricing","allowed_host":"example.com"}]), encoding="utf-8")
    result = run_monitor(sources,state,changes,report,fetcher=lambda *a: (_ for _ in ()).throw(AssertionError()),robots_checker=lambda *a: (True,""),request_delay_seconds=0)
    assert result["results"][0]["status"] == "rejected_url"
