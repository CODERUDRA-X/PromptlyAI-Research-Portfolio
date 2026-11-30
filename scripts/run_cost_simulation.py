#!/usr/bin/env python3
import argparse, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from promptly_research.tokenomics import simulate_costs

p = argparse.ArgumentParser(description="Run an assumption-driven token cost scenario")
p.add_argument("--config", required=True); p.add_argument("--output", required=True)
a = p.parse_args()
config = json.loads(Path(a.config).read_text(encoding="utf-8"))
result = simulate_costs(config)
out = Path(a.output); out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps(result, indent=2))
