"""Aggregate selected publicly disclosed AI funding rounds with source provenance."""
from __future__ import annotations
import csv
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

REQUIRED = ["company", "announced_on", "round_type", "reported_amount_m", "reported_currency",
            "amount_note", "vertical", "geography", "source_url", "source_type", "source_accessed_on",
            "fx_usd_inr", "fx_rate_date", "fx_source_url", "evidence_status"]

def analyze_funding_rounds(path: str | Path) -> dict[str, Any]:
    """Validate and aggregate the curated CSV. INR figures are approximations at the stated FX date."""
    with Path(path).open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        missing = [col for col in REQUIRED if col not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"Missing required columns: {missing}")
        rows = list(reader)
    problems: list[dict[str, Any]] = []
    out: list[dict[str, Any]] = []
    seen: set[tuple[str, str, str]] = set()
    for line_no, row in enumerate(rows, start=2):
        key = (row["company"].strip().lower(), row["announced_on"], row["round_type"].strip().lower())
        if key in seen:
            problems.append({"line": line_no, "field": "round_identity", "error": "duplicate round record"})
        seen.add(key)
        try:
            announced = date.fromisoformat(row["announced_on"])
            accessed = date.fromisoformat(row["source_accessed_on"])
            fx_date = date.fromisoformat(row["fx_rate_date"])
            amount = float(row["reported_amount_m"])
            fx = float(row["fx_usd_inr"])
            if amount <= 0 or fx <= 0:
                raise ValueError("amount and FX rate must be positive")
        except (TypeError, ValueError) as exc:
            problems.append({"line": line_no, "field": "numeric_or_date", "error": str(exc)})
            continue
        if row["reported_currency"] != "USD":
            problems.append({"line": line_no, "field": "reported_currency", "error": "only USD records are supported by current FX conversion"})
            continue
        if not row["source_url"].startswith("https://") or not row["fx_source_url"].startswith("https://"):
            problems.append({"line": line_no, "field": "source_url", "error": "HTTPS source URLs required"})
        if row["evidence_status"] != "publicly_reported":
            problems.append({"line": line_no, "field": "evidence_status", "error": "unsupported status; mark evidence type explicitly"})
        amount_inr_crore = amount * fx / 10.0  # USD millions × INR/USD ÷ 10 = INR crore
        out.append({**row,
            "announced_year": announced.year,
            "reported_amount_usd_m": amount,
            "usd_inr_rate": fx,
            "amount_inr_crore_approx": round(amount_inr_crore, 4),
            "source_accessed_date": accessed.isoformat(),
            "fx_rate_date": fx_date.isoformat()})
    total_usd_m = sum(r["reported_amount_usd_m"] for r in out)
    total_inr_crore = sum(r["amount_inr_crore_approx"] for r in out)
    verticals: dict[str, dict[str, float | int]] = {}
    for r in out:
        item = verticals.setdefault(r["vertical"], {"round_count": 0, "reported_amount_usd_m": 0.0, "amount_inr_crore_approx": 0.0})
        item["round_count"] = int(item["round_count"]) + 1
        item["reported_amount_usd_m"] = float(item["reported_amount_usd_m"]) + r["reported_amount_usd_m"]
        item["amount_inr_crore_approx"] = float(item["amount_inr_crore_approx"]) + r["amount_inr_crore_approx"]
    return {
        "generated_at_utc": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "round_count": len(out), "reported_amount_usd_m_sample_total": round(total_usd_m, 4),
        "amount_inr_crore_approx_sample_total": round(total_inr_crore, 4),
        "verticals": {k: {**v, "reported_amount_usd_m": round(float(v["reported_amount_usd_m"]), 4),
                           "amount_inr_crore_approx": round(float(v["amount_inr_crore_approx"]), 4)} for k, v in verticals.items()},
        "rounds": out, "problems": problems, "valid": not problems,
        "methodology": "Sum of reported amounts for the selected distinct disclosed rounds in this sample only; not a market-wide total.",
        "fx_caveat": "INR equivalents use the same stated USD/INR reference rate dated 2026-10-22 for comparability, not transaction-date conversion or bank settlement rates.",
        "deduplication_caveat": "A round is counted once by company + announcement date + round type. Do not add prior funding totals to a round amount.",
    }
