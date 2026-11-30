from pathlib import Path
from promptly_research.market_watch import audit_observations


def test_demo_observations_are_schema_valid_but_synthetic():
    path = Path(__file__).parents[1]/"data/market_observations_demo.csv"
    result = audit_observations(path)
    assert result["valid"] is True
    assert result["row_count"] == 5
    assert result["evidence_types_present"] == ["synthetic_demo"]
    assert len(result["changes"]) == 2
