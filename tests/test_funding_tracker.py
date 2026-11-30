import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from promptly_research.funding_tracker import analyze_funding_rounds

def test_public_funding_sample_is_source_linked_and_over_threshold():
    result = analyze_funding_rounds(ROOT / "data/verified_funding_rounds.csv")
    assert result["valid"] is True
    assert result["round_count"] == 2
    assert result["reported_amount_usd_m_sample_total"] == 304.0
    assert result["amount_inr_crore_approx_sample_total"] > 8
    assert all(row["source_url"].startswith("https://") for row in result["rounds"])

def test_inr_conversion_uses_explicit_unit_formula():
    result = analyze_funding_rounds(ROOT / "data/verified_funding_rounds.csv")
    sarvam = next(row for row in result["rounds"] if row["company"] == "Sarvam AI")
    assert sarvam["amount_inr_crore_approx"] == round(234 * 94.6986 / 10, 4)

def test_duplicate_round_rows_are_flagged(tmp_path):
    source = (ROOT / "data/verified_funding_rounds.csv").read_text(encoding="utf-8")
    lines = source.strip().splitlines()
    p = tmp_path / "duplicates.csv"
    p.write_text(source + lines[1] + "\n", encoding="utf-8")
    result = analyze_funding_rounds(p)
    assert result["valid"] is False
    assert any(p["field"] == "round_identity" for p in result["problems"])
