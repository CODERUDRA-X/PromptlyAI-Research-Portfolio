#!/usr/bin/env python3
import argparse, csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from promptly_research.eval_harness import read_jsonl, evaluate_dataset, summarize


def main():
    p = argparse.ArgumentParser(description="Evaluate supplied JSONL outputs against JSONL benchmark cases")
    p.add_argument("--benchmark", required=True)
    p.add_argument("--outputs", required=True)
    p.add_argument("--csv", required=True)
    p.add_argument("--summary", required=True)
    args = p.parse_args()
    results = evaluate_dataset(read_jsonl(args.benchmark), read_jsonl(args.outputs))
    out = Path(args.csv); out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(results[0].keys()) if results else ["case_id"])
        writer.writeheader(); writer.writerows(results)
    summary = summarize(results)
    summary["benchmark_path"] = args.benchmark
    summary["outputs_path"] = args.outputs
    summary["csv_path"] = args.csv
    Path(args.summary).parent.mkdir(parents=True, exist_ok=True)
    Path(args.summary).write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
