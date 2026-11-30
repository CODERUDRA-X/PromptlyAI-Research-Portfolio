from __future__ import annotations
import argparse, csv, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from promptly_research.funding_tracker import analyze_funding_rounds

parser = argparse.ArgumentParser(description="Analyze source-linked public AI funding rounds")
parser.add_argument("--input", default=str(ROOT / "data/verified_funding_rounds.csv"))
parser.add_argument("--summary", default=str(ROOT / "research-results/public_funding_sample_summary.json"))
parser.add_argument("--rounds-csv", default=str(ROOT / "research-results/public_funding_sample_rounds.csv"))
args = parser.parse_args()
result = analyze_funding_rounds(args.input)
Path(args.summary).parent.mkdir(parents=True, exist_ok=True)
Path(args.summary).write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
fields = list(result["rounds"][0].keys()) if result["rounds"] else []
with Path(args.rounds_csv).open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields); writer.writeheader(); writer.writerows(result["rounds"])
print(f"Validated {result['round_count']} selected public rounds; sample total ${result['reported_amount_usd_m_sample_total']:.1f}M; approximate INR equivalent ₹{result['amount_inr_crore_approx_sample_total']:,.1f} crore.")
print("This is a selected source-linked sample, not a market-wide total.")
if result["problems"]:
    print(json.dumps(result["problems"], indent=2)); raise SystemExit(1)
