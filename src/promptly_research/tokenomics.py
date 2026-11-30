"""Assumption-driven token cost simulator; it makes no provider-pricing claims."""
from __future__ import annotations
from typing import Any


def _cost_usd(requests: float, input_tokens: float, output_tokens: float, rates: dict[str, float]) -> float:
    return requests * ((input_tokens * rates["input_usd_per_million"] / 1_000_000) +
                       (output_tokens * rates["output_usd_per_million"] / 1_000_000))


def simulate_costs(config: dict[str, Any]) -> dict[str, Any]:
    if config.get("illustrative_only", True) is not True:
        if not config.get("rate_card_source_url") or not config.get("rate_card_accessed_on"):
            raise ValueError("Non-illustrative rate cards require rate_card_source_url and rate_card_accessed_on")
    n = int(config["requests"])
    if n <= 0:
        raise ValueError("requests must be positive")
    easy_share = float(config["easy_request_share"])
    cache_rate = float(config["cache_hit_rate"])
    if not 0 <= easy_share <= 1 or not 0 <= cache_rate <= 1:
        raise ValueError("easy_request_share and cache_hit_rate must be in [0, 1]")
    token_cfg = config["average_tokens_per_request"]
    input_tokens = float(token_cfg["input"])
    output_tokens = float(token_cfg["output"])
    economy = config["rates"]["economy"]
    premium = config["rates"]["premium"]
    for name, rate in (("economy", economy), ("premium", premium)):
        if float(rate["input_usd_per_million"]) < 0 or float(rate["output_usd_per_million"]) < 0:
            raise ValueError(f"{name} rates cannot be negative")

    # Baseline: every request uses premium model; no caching.
    baseline_cost = _cost_usd(n, input_tokens, output_tokens, premium)
    # Scenario: the cache avoids a configured fraction of calls; remaining easy/hard calls route separately.
    misses = n * (1 - cache_rate)
    easy = misses * easy_share
    hard = misses - easy
    economy_cost = _cost_usd(easy, input_tokens, output_tokens, economy)
    premium_cost = _cost_usd(hard, input_tokens, output_tokens, premium)
    routed_cost = economy_cost + premium_cost
    savings = baseline_cost - routed_cost
    return {
        "scenario_name": config.get("scenario_name", "unnamed scenario"),
        "evidence_type": "illustrative_assumptions" if config.get("illustrative_only", True) else "source-documented-rate-card",
        "requests": n,
        "average_input_tokens": input_tokens,
        "average_output_tokens": output_tokens,
        "easy_request_share": easy_share,
        "cache_hit_rate": cache_rate,
        "baseline_premium_only_usd": round(baseline_cost, 8),
        "routed_economy_spend_usd": round(economy_cost, 8),
        "routed_premium_spend_usd": round(premium_cost, 8),
        "routed_total_usd": round(routed_cost, 8),
        "estimated_savings_usd": round(savings, 8),
        "estimated_savings_pct": round((savings / baseline_cost * 100), 4) if baseline_cost else 0.0,
        "baseline_to_routed_cost_multiple": round((baseline_cost / routed_cost), 4) if routed_cost else None,
        "assumptions": config.get("assumptions", []),
        "caveat": "Scenario arithmetic only. Result changes with actual rate cards, cacheability, retries, context length, quality fallbacks, and traffic mix.",
    }
