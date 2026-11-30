import json
from pathlib import Path
import pytest
from promptly_research.tokenomics import simulate_costs


def load_config():
    path = Path(__file__).parents[1]/"config/rate_card.example.json"
    return json.loads(path.read_text(encoding="utf-8"))


def test_scenario_is_math_consistent():
    result = simulate_costs(load_config())
    assert result["baseline_premium_only_usd"] > result["routed_total_usd"] > 0
    assert result["evidence_type"] == "illustrative_assumptions"
    assert 0 < result["estimated_savings_pct"] < 100


def test_invalid_share_rejected():
    config = load_config(); config["cache_hit_rate"] = 1.2
    with pytest.raises(ValueError):
        simulate_costs(config)


def test_non_illustrative_rate_card_requires_sources():
    config = load_config(); config["illustrative_only"] = False
    with pytest.raises(ValueError):
        simulate_costs(config)
