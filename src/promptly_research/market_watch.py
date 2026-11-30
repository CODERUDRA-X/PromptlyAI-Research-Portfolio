"""Audit source-linked market observations; intentionally does not scrape websites."""
from __future__ import annotations
import csv
from collections import defaultdict
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

REQUIRED_COLUMNS = ["observed_at", "vendor", "metric_type", "value", "currency", "unit", "source_url", "evidence_type", "notes"]
ALLOWED_EVIDENCE = {"verified_primary_source", "verified_secondary_source", "synthetic_demo"}


def audit_observations(path: str | Path) -> dict[str, Any]:
    with Path(path).open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames or []
        missing = [c for c in REQUIRED_COLUMNS if c not in headers]
        if missing:
            raise ValueError(f"Missing required columns: {missing}")
        rows = list(reader)
    problems: list[dict[str, Any]] = []
    grouped: dict[tuple[str, str, str, str], list[dict[str, Any]]] = defaultdict(list)
    for line_no, row in enumerate(rows, start=2):
        try:
            date.fromisoformat(row["observed_at"])
        except (ValueError, TypeError):
            problems.append({"line": line_no, "field": "observed_at", "error": "expected YYYY-MM-DD"})
        try:
            val = float(row["value"])
            if val < 0:
                raise ValueError("negative value")
        except (ValueError, TypeError):
            problems.append({"line": line_no, "field": "value", "error": "expected non-negative number"})
            continue
        if row["evidence_type"] not in ALLOWED_EVIDENCE:
            problems.append({"line": line_no, "field": "evidence_type", "error": "unknown evidence type"})
        if not row["source_url"].strip():
            problems.append({"line": line_no, "field": "source_url", "error": "missing source URL"})
        key = (row["vendor"], row["metric_type"], row["currency"], row["unit"])
        grouped[key].append({**row, "numeric_value": val})
    changes = []
    for key, values in grouped.items():
        values.sort(key=lambda x: x["observed_at"])
        if len(values) >= 2:
            prior, latest = values[-2], values[-1]
            old, new = prior["numeric_value"], latest["numeric_value"]
            changes.append({"vendor": key[0], "metric_type": key[1], "currency": key[2], "unit": key[3],
                            "previous_date": prior["observed_at"], "latest_date": latest["observed_at"],
                            "previous_value": old, "latest_value": new,
                            "absolute_change": round(new-old, 6),
                            "percentage_change": round((new-old)/old*100, 4) if old else None,
                            "latest_source_url": latest["source_url"], "latest_evidence_type": latest["evidence_type"]})
    evidence_types = sorted({r.get("evidence_type", "") for r in rows})
    return {"input_path": str(path), "row_count": len(rows), "problems": problems, "valid": len(problems) == 0,
            "evidence_types_present": evidence_types, "changes": changes,
            "caveat": "This audit validates recorded observations only; it does not verify sources or fetch live prices.",
            "generated_at_utc": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")}
