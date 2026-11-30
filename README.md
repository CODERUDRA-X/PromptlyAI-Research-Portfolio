# PromptlyAI Research Portfolio

**Historical strategic R&D documentation · Independent Applied AI Research Workbench**

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB)
![Streamlit](https://img.shields.io/badge/Dashboard-Streamlit-FF4B4B)
![License](https://img.shields.io/badge/License-MIT-green)

This repository brings together historical portfolio material associated with a strategic R&D internship and a separately developed, executable research toolkit. The independent toolkit is not a reproduction of Promptly AI's private production systems.

> **Evidence policy:** synthetic fixtures, illustrative cost assumptions, selected source-linked public disclosures and page-content observations are distinct evidence classes. None should be substituted for another.

## Independent research workbench

| Workstream | Artifact / capability | Evidence boundary |
|---|---|---|
| LLM evaluation | `eval_harness.py`; structured output, extraction, refusal and forbidden-marker checks | Included outputs are hand-authored, not live model responses |
| Inference economics | `tokenomics.py`; routing and caching scenario arithmetic | Example rates are invented, not current provider pricing |
| Market observations | `market_watch.py`; schema auditing and comparable-metric visualization | Included market observations are synthetic |
| Funding intelligence | `funding_tracker.py`; selected source-linked rounds | Selected sample, not a market-wide estimate |
| Pricing monitor | `pricing_page_monitor.py`; robots-aware page-content baselines and change review | Content changes are not confirmed price changes |
| Streaming adapter | Latency and metadata collection interface | No measured provider latency established by fixture runs |
| Voice consent | Attestation challenge, expiry and replay checks | Not production-grade identity verification or a legal guarantee |
| B2B workflow | Evidence-constrained drafting with human review | No claim of automated outreach outcomes |

Core implementation lives in [`src/promptly_research/`](src/promptly_research/); see [`tests/`](tests/), [`benchmarks/`](benchmarks/), [`docs/`](docs/) and [`research-results/`](research-results/).

## Recorded local demonstration

These results were reported by a local run on Windows, Python 3.14.3 (1 December 2026 IST), before the final dashboard patch. Re-run the commands below to regenerate the evidence.

| Check | Reported result |
|---|---|
| Original software unit tests | 20 passed in 0.30 s |
| Evaluation fixture | 93 passed / 7 failed out of 100 hand-authored outputs |
| Cost scenario | $4.00 baseline vs $0.7936 routed; 80.16% illustrative savings |
| Synthetic market audit | 5 rows; zero validation issues |
| Selected funding sample | 2 rounds; $304M reported total; underlying sources require review |
| Page-content monitor | 2 baselines created; 1 robots/policy skip |

The fixture failures are useful for testing evaluator behavior. The 93% score is **not** model accuracy; the savings figure is **not** measured financial savings. The funding total is not independently re-verified by running the analysis script.

## Quick start (Windows PowerShell)

```powershell
py -m venv .venv
$python = ".\.venv\Scripts\python.exe"
& $python -m pip install -e ".[dev,dashboard]"
& $python -m pip check
& $python -m pytest -q
& $python -m streamlit run app.py --server.address 127.0.0.1
```

Open <http://127.0.0.1:8501>. The dashboard reads local evidence files; it does not need a model API key for the included demonstration.

## Reproduce the included experiments

From the repository root, with the environment above:

```powershell
& $python scripts/run_evaluation.py --benchmark benchmarks/synthetic_benchmark.jsonl --outputs benchmarks/fixtures/deterministic_demo_outputs.jsonl --csv research-results/demo_fixture_results.csv --summary research-results/demo_fixture_summary.json
& $python scripts/run_cost_simulation.py --config config/rate_card.example.json --output research-results/illustrative_cost_scenario.json
& $python scripts/audit_market_data.py --input data/market_observations_demo.csv --output research-results/demo_market_audit.json
& $python scripts/run_funding_analysis.py
```

Optional network-dependent page monitoring (respect source terms and robots policies):

```powershell
& $python scripts/run_pricing_watch.py
```

The monitor reports page-content changes for manual review. It does not automatically extract or verify live prices.

## Historical strategic R&D portfolio

The earlier portfolio describes testing-protocol design, risk analysis, comparative pricing research, funding analysis and business audits. Its claims are historical and are not independently established by the new toolkit.

- [Testing protocol](Reports/Testing_Protocol.md)
- [Critical audit findings](Reports/Critical_Audit_Findings.md)
- [Market audits and business strategy](market-audits-%26-business-strategy/)
- [Historical dashboard assets](assets/)
- [Original README in repository history](https://github.com/CODERUDRA-X/PromptlyAI-Research-Portfolio/blob/e24d137/README.md)

The earlier references to a 30-tool protocol, a 6x cost advantage, avoided legal exposure and funding coverage should not be treated as verified outcomes without the underlying contemporaneous evidence and permission to disclose it. Historical reports and assets are retained, subject to publication rights and confidentiality review.


### Historical Research Dashboard Previews

The following dashboards document earlier strategic R&D work. They are historical artifacts and are separate from the independently developed research workbench.

#### Comparative Pricing & Cost Moat Analysis

<div align="center">
  <img src="./assets/Screenshot%202025-11-05%20174246.png" width="95%" alt="Historical Cost Moat Analysis Dashboard"/>
</div>

#### AI Funding Intelligence & Sector Heatmap

<div align="center">
  <img src="./assets/Screenshot%202025-11-05%20174329.png" width="95%" alt="Historical AI Funding Heatmap"/>
</div>

---


### Historical Research Dashboard Previews

The following dashboards document earlier strategic R&D work. They are historical artifacts and are separate from the independently developed research workbench.

#### Comparative Pricing & Cost Moat Analysis

<div align="center">
  <img src="./assets/Screenshot%202025-11-05%20174246.png" width="95%" alt="Historical Cost Moat Analysis Dashboard"/>
</div>

#### AI Funding Intelligence & Sector Heatmap

<div align="center">
  <img src="./assets/Screenshot%202025-11-05%20174329.png" width="95%" alt="Historical AI Funding Heatmap"/>
</div>

---


## Research roadmap

- Add real provider adapters and repeatable model experiments.
- Record actual token usage, quality, latency and dated provider rate cards.
- Expand the funding sample with deduplication and explicit inclusion criteria.
- Improve statistical comparisons and reproducibility.
- Review security, consent persistence, source permissions and deployment requirements before production use.

## License

See [LICENSE](LICENSE) for the repository's MIT license. Third-party material and historical employer/client work may have separate rights and disclosure restrictions.
