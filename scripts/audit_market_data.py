#!/usr/bin/env python3
import argparse, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from promptly_research.market_watch import audit_observations
p = argparse.ArgumentParser(description="Validate source-linked pricing/funding observations (no network requests)")
p.add_argument("--input", required=True); p.add_argument("--output", required=True)
a = p.parse_args()
result = audit_observations(a.input)
out = Path(a.output); out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps(result, indent=2))
if not result["valid"]:
    raise SystemExit(1)
