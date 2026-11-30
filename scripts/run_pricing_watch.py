from __future__ import annotations
import argparse, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from promptly_research.pricing_page_monitor import run_monitor

p = argparse.ArgumentParser(description="Monitor public pricing-page content changes; no automatic price extraction")
p.add_argument("--sources", default=str(ROOT / "data/pricing_sources.json"))
p.add_argument("--state", default=str(ROOT / "data/pricing_snapshots/latest.json"))
p.add_argument("--changes", default=str(ROOT / "data/pricing_snapshots/changes.jsonl"))
p.add_argument("--report", default=str(ROOT / "research-results/pricing_watch_report.json"))
args = p.parse_args()
report = run_monitor(args.sources, args.state, args.changes, args.report)
print(f"Checked {report['source_count']} configured sources: {report['page_content_changed_review_required']} page content change(s), {report['errors_or_skips']} skipped/error(s).")
print("Review every content-change signal manually; this does not prove a price changed.")
