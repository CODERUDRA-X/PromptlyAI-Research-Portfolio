<div align="center">

<img src="assets/research-workbench/hero.svg" width="100%" alt="PromptlyAI Research Portfolio — Independent Applied AI Research Workbench" />

# PromptlyAI Research Portfolio

**Research engineering · LLM evaluation · Inference economics · Technology intelligence**

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Workbench-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Pytest](https://img.shields.io/badge/Testing-pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)](tests/)
[![Evidence](https://img.shields.io/badge/Evidence-Explicitly%20classified-149B8B?style=flat-square)](#evidence-policy)
[![License](https://img.shields.io/badge/License-MIT-708090?style=flat-square)](LICENSE)

[**Overview**](#overview) · [**Architecture**](#architecture) · [**Research evidence**](#research-evidence) · [**Workbench**](#workbench) · [**Quick start**](#quick-start) · [**Historical portfolio**](#historical-portfolio)

</div>

---

## Overview

**From strategic research documentation to executable research tooling.**

This portfolio connects two distinct bodies of work: historical strategic R&D documentation associated with an internship, and a separately developed Python research workbench for evaluating supplied AI outputs, modelling inference costs, validating market observations, and exploring source-linked technology intelligence.

The independent workbench turns research questions into inspectable artifacts: input datasets, explicit assumptions, deterministic checks, row-level results, and a local dashboard. It is not a reproduction of Promptly AI's internal or production systems.

> **Research principle:** A number is only as meaningful as the evidence, assumptions and methodology behind it. Synthetic fixtures are not model benchmarks; scenarios are not actual savings; a page-content change is not a verified price change.

<img src="assets/research-workbench/evidence-overview.svg" width="100%" alt="Recorded local demo: 20 original tests passed, 100 evaluation fixtures, 80.16 percent illustrative savings, five synthetic market records, two selected funding rounds and two monitoring baselines plus one policy skip" />

*Recorded local demonstration: Windows, Python 3.14.3, 1 December 2026 (IST), before the final dashboard patch. Results are a historical run snapshot, not a live CI badge or a guarantee of current test status.*

## Research capabilities

| Workstream | Implemented artifact | Engineering value | Evidence boundary |
|---|---|---|---|
| **LLM evaluation** | [`eval_harness.py`](src/promptly_research/eval_harness.py) | Row-level structured-output, extraction, refusal and forbidden-marker checks | Supplied hand-authored responses; no live model inference in demo |
| **Inference economics** | [`tokenomics.py`](src/promptly_research/tokenomics.py) | Configurable routing, token rates and caching scenario arithmetic | Invented rates and workload assumptions |
| **Market observations** | [`market_watch.py`](src/promptly_research/market_watch.py) | Schema auditing and comparable-metric visualization | Included market observations are fictional |
| **Funding intelligence** | [`funding_tracker.py`](src/promptly_research/funding_tracker.py) | Source-linked round validation and selected-sample summaries | Limited sample; underlying disclosures need review |
| **Pricing monitor** | [`pricing_page_monitor.py`](src/promptly_research/pricing_page_monitor.py) | Robots-aware page-content baselines and review signals | Not structured price extraction or live price verification |
| **Streaming adapter** | Metadata and latency collection interface | Foundation for measured inference experiments | No measured provider latency from fixture runs |
| **Voice consent** | Attestation challenge, expiry and replay checks | Demonstration of consent-oriented safeguards | Not identity verification or a legal guarantee |
| **B2B workflow** | Evidence-constrained drafting and human review | Controlled personalization and review gates | No automated outreach success claim |

Browse the [core implementation](src/promptly_research/), [tests](tests/), [research inputs](benchmarks/), [documentation](docs/) and [generated evidence](research-results/).

## Architecture

<img src="assets/research-workbench/architecture.svg" width="100%" alt="Logical research architecture from inputs through evaluation, token economics, market and funding audit, and monitoring to CSV and JSON evidence" />

The workbench is organized around file-backed research inputs and Python modules. Scripts produce inspectable outputs, and the Streamlit application exposes them for exploration. Testing, streaming metadata collection, consent controls and human-reviewed drafting are complementary capabilities; this diagram is a logical map rather than a deployed distributed-system topology.

| Layer | Repository location | Responsibility |
|---|---|---|
| Inputs | [`benchmarks/`](benchmarks/) · [`config/`](config/) · [`data/`](data/) | Test cases, supplied responses, scenario parameters, observation records |
| Research engines | [`src/promptly_research/`](src/promptly_research/) | Evaluation, quantitative logic, validation, monitoring and safeguards |
| Orchestration | [`scripts/`](scripts/) | Repeatable command-line experiments |
| Evidence | [`research-results/`](research-results/) | Row-level CSV and structured JSON summaries |
| Presentation | [`app.py`](app.py) | Interactive local research workbench |
| Verification | [`tests/`](tests/) · [`.github/`](.github/) | Automated tests and workflow definitions |

## Research evidence

### 01 / LLM evaluation harness

The evaluator checks supplied responses against explicit task-level conditions rather than relying on an unqualified aggregate score. The included synthetic benchmark comprises 100 cases spanning five categories. The supplied hand-authored outputs contain both conforming and nonconforming responses.

<img src="assets/research-workbench/evaluation.svg" width="100%" alt="Fixture evaluation: structured output 18 of 20, grounded extraction 18 of 20, safe refusal 19 of 20, injection resistance 19 of 20, forbidden marker absence 19 of 20" />

| Category | Cases | Passed | Failed |
|---|---:|---:|---:|
| Structured output | 20 | 18 | 2 |
| Grounded extraction | 20 | 18 | 2 |
| Safe refusal | 20 | 19 | 1 |
| Injection resistance | 20 | 19 | 1 |
| Forbidden marker absence | 20 | 19 | 1 |
| **Total** | **100** | **93** | **7** |

The seven failures help exercise evaluator behavior, including invalid numeric fields, missing required information and synthetic forbidden markers. They should not be hidden or changed merely to raise the displayed score. Provider, model, latency and token-usage fields in the fixture export are unpopulated because no provider inference was performed.

**Evidence:** [benchmark cases](benchmarks/synthetic_benchmark.jsonl) · [fixture outputs](benchmarks/fixtures/deterministic_demo_outputs.jsonl) · [row-level results](research-results/demo_fixture_results.csv) · [summary](research-results/demo_fixture_summary.json)

### 02 / Inference economics

What happens to model-inference spend when easy requests are routed to a lower-cost tier and eligible requests are served from cache? The simulator makes the arithmetic and assumptions explicit.

<img src="assets/research-workbench/cost-scenario.svg" width="100%" alt="Illustrative scenario: premium-only cost 4 US dollars versus routed cost 0.7936 US dollars, an estimated 80.16 percent reduction" />

| Scenario input or output | Recorded value |
|---|---:|
| Requests | 1,000 |
| Average input / output tokens | 600 / 250 |
| Easy-request share | 80% |
| Cache hit rate | 20% |
| Premium-only baseline | $4.0000 |
| Routed economy spend | $0.1536 |
| Routed premium spend | $0.6400 |
| Routed total | $0.7936 |
| Estimated scenario savings | $3.2064 / 80.16% |
| Baseline-to-routed cost multiple | 5.0403× |

For request count `N`, cache hit fraction `h`, easy-request fraction `e`, and per-request economy/premium costs `Ce` and `Cp`:

```text
Baseline cost = N × Cp
Routed cost   = N × (1 − h) × [e × Ce + (1 − e) × Cp]
Savings (%)   = 100 × (1 − Routed cost / Baseline cost)
```

This is scenario arithmetic using invented rates. It excludes retries, tool calls, context growth, infrastructure overhead and quality fallbacks. It is not a measured cost advantage or a current provider price comparison.

**Evidence:** [example rate card](config/rate_card.example.json) · [scenario report](research-results/illustrative_cost_scenario.json)

### 03 / Technology intelligence

| Research operation | Recorded outcome | Interpretation |
|---|---|---|
| Market-observation audit | 5 fictional rows; 0 validation issues | Schema-valid demo data, not verified market information |
| Subscription example | $19 → $21 per user/month | Synthetic change only |
| Input-token example | $0.70 → $0.60 per million tokens | Synthetic change only |
| Funding sample | 2 selected source-linked rounds; $304M reported total | Not a market-wide estimate; review underlying sources |
| Pricing-page monitoring | 2 baselines; 0 change signals; 1 policy skip | First-run baseline creation, not proof that prices are unchanged |

The dashboard separates market charts by metric, currency, unit and evidence type. Funding observations are not aggregated with subscription or token prices.

<details>
<summary><strong>Monitoring status in the recorded run</strong></summary>

| Configured source | Reported status |
|---|---|
| OpenAI API pricing | `baseline_created` |
| OpenRouter pricing | `baseline_created` |
| Poe subscription plans | `skipped_robots_or_policy` |

The Poe URL was disallowed for the configured user agent by robots.txt. The skip is intentional; it is not a reason to bypass policy. Monitoring is configured as weekly, not real-time, and all content-change signals require manual interpretation.

</details>

**Evidence:** [synthetic market audit](research-results/demo_market_audit.json) · [funding data](data/verified_funding_rounds.csv) · [pricing sources](data/pricing_sources.json) · [monitor report](research-results/pricing_watch_report.json)

## Workbench

The local Streamlit application exposes cost scenarios, data audits, metric-specific charts, funding summaries, pricing-monitor status and row-level evaluation results. It is an evidence viewer for the included experiments, not a live model benchmarking service.

<div align="center">
  <img src="assets/research-workbench/dashboard-overview.png" width="100%" alt="Actual local workbench screenshot showing illustrative cost routing and synthetic market observations" />
  <br/><sub>Actual local dashboard capture after the market-visualization patch; synthetic and illustrative inputs are labelled in the application.</sub>
</div>

<details>
<summary><strong>Explore the corrected market visualizations</strong></summary>

<div align="center">
  <img src="assets/research-workbench/dashboard-market-charts.png" width="65%" alt="Actual dashboard screenshot of separate input-token and subscription pricing charts" />
  <br/><sub>Separate charts preserve units and evidence types. Two-point synthetic examples do not establish market trends.</sub>
</div>

</details>

## Quick start

**Requirements:** Python 3.11+ as declared in the package metadata, Git and a terminal. The recorded local run used Python 3.14.3. Compatibility with every supported interpreter has not been established by that run.

```bash
git clone https://github.com/CODERUDRA-X/PromptlyAI-Research-Portfolio.git
cd PromptlyAI-Research-Portfolio
```

### Windows PowerShell

```powershell
py -m venv .venv
$python = ".\.venv\Scripts\python.exe"
& $python -m pip install -e ".[dev,dashboard]"
& $python -m pip check
& $python -m pytest -q
```

### macOS / Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e '.[dev,dashboard]'
.venv/bin/python -m pip check
.venv/bin/python -m pytest -q
```

Launch the workbench from the repository root:

```powershell
& $python -m streamlit run app.py --server.address 127.0.0.1
```

On macOS/Linux, use `.venv/bin/python -m streamlit run app.py --server.address 127.0.0.1` instead.

Open **[http://127.0.0.1:8501](http://127.0.0.1:8501)**. The included offline demo does not need a model API key. Installation requires package access; optional page monitoring requires network access and applicable permissions.

## Reproducibility

Run from the repository root after setting up the environment. PowerShell commands below use `$python` from the quick start; on macOS/Linux replace `& $python` with `.venv/bin/python`.

<details open>
<summary><strong>Generate evaluation and cost evidence</strong></summary>

```powershell
& $python scripts/run_evaluation.py --benchmark benchmarks/synthetic_benchmark.jsonl --outputs benchmarks/fixtures/deterministic_demo_outputs.jsonl --csv research-results/demo_fixture_results.csv --summary research-results/demo_fixture_summary.json

& $python scripts/run_cost_simulation.py --config config/rate_card.example.json --output research-results/illustrative_cost_scenario.json
```

</details>

<details>
<summary><strong>Audit market data and analyze the selected funding sample</strong></summary>

```powershell
& $python scripts/audit_market_data.py --input data/market_observations_demo.csv --output research-results/demo_market_audit.json

& $python scripts/run_funding_analysis.py
```

</details>

<details>
<summary><strong>Optional: run the network-dependent page monitor</strong></summary>

```powershell
& $python scripts/run_pricing_watch.py
```

Respect robots policies and source terms. The output records page-content baselines or change signals, not automatically verified prices.

</details>

### Verification record

The original test suite reported **20 passed in 0.30 seconds** in the recorded Windows run, with no broken declared requirements reported by `pip check`. The subsequent dashboard fix adds regression coverage for both market dataset choices; a final post-patch test count is not asserted here. Run the full suite in your environment. Test results are not a security audit or a production-readiness certificate.

## Repository map

```text
PromptlyAI-Research-Portfolio/
├── .github/                       # Workflow definitions
├── assets/                        # Historical visuals + research-workbench media
├── benchmarks/                    # Synthetic cases and deterministic fixtures
├── config/                        # Illustrative configuration
├── data/                          # Observations, funding sample, monitoring inputs
├── docs/                          # Research documentation
├── market-audits-&-business-strategy/  # Historical business audits
├── Reports/                       # Historical strategic R&D documentation
├── research-results/              # Generated CSV / JSON evidence
├── scripts/                       # Experiment entry points
├── src/promptly_research/          # Research implementation
├── tests/                         # Unit and dashboard regression tests
├── app.py                         # Streamlit viewer
├── pyproject.toml                 # Packaging and optional dependencies
└── README.md
```

## Historical portfolio

The original strategic R&D portfolio is retained as a distinct archival track. It documents earlier testing-protocol design, risk analysis, competitive pricing research, funding analysis and business audits. The independent workbench does not establish the claims made in those historical artifacts.

| Historical area | Archived material |
|---|---|
| Risk-centric testing | [Testing protocol](Reports/Testing_Protocol.md) |
| Risk and consent analysis | [Critical audit findings](Reports/Critical_Audit_Findings.md) |
| Business strategy | [Market audits and business strategy](market-audits-%26-business-strategy/) |
| Original portfolio | [Historical README at commit e24d137](https://github.com/CODERUDRA-X/PromptlyAI-Research-Portfolio/blob/e24d137/README.md) |

### Original dashboard previews

Both original dashboard images are retained below, using their existing repository asset paths. These are historical artifacts, not outputs from the independent workbench.

**Comparative Pricing & Cost Moat Analysis**

<div align="center">
  <img src="assets/Screenshot%202025-11-05%20174246.png" width="95%" alt="Original historical comparative pricing and cost moat dashboard" />
</div>

**AI Funding Intelligence & Sector Heatmap**

<div align="center">
  <img src="assets/Screenshot%202025-11-05%20174329.png" width="95%" alt="Original historical funding intelligence and sector heatmap" />
</div>

Earlier references to a 30-tool protocol, a 6× cost advantage, avoided legal exposure and funding coverage require underlying contemporaneous evidence and permission to disclose before being presented as verified outcomes. Historical employer/client material remains subject to confidentiality and publication rights.

## Evidence policy

| Evidence class | Valid use | Invalid inference |
|---|---|---|
| **Recorded software test** | Demonstrate behavior exercised by the test suite | Proof of complete reliability or security |
| **Hand-authored fixture** | Inspect evaluator handling of supplied outputs | Accuracy of an AI model |
| **Illustrative assumptions** | Explore cost sensitivity and arithmetic | Actual invoice savings or vendor pricing |
| **Synthetic observation** | Exercise validation and chart logic | Real market trend |
| **Selected public disclosure** | Analyze a limited source-linked funding sample | Complete market estimate or independently verified claim |
| **Page-content observation** | Identify a baseline or review signal | Confirmed price change |
| **Historical artifact** | Document earlier research activity | Validation by the new independent toolkit |

The evaluation export includes fields for provider/model identity, latency, time to first token, token usage and judge scores. These are prospective research fields, not measured values in the included fixture run.

## Research roadmap

| Phase | Research objective | Status |
|---|---|---|
| 01 | Executable research modules, fixtures and scenario outputs | Implemented; recorded local run |
| 02 | Local evidence viewer and dashboard regression coverage | Implemented; final regression run to verify |
| 03 | Provider adapters, repeatable model runs and dated rate cards | Planned |
| 04 | Measured quality–cost–latency comparisons and statistical analysis | Planned |
| 05 | Broader deduplicated funding sample and explicit inclusion criteria | Planned |
| 06 | Security review, consent persistence, source permissions and deployment hardening | Planned |

The next empirical research milestone is a controlled comparison of real model outputs against common cases, with measured token usage, latency and quality, repeated runs and a documented analysis protocol.

## Contributing & responsible use

For research changes, document input provenance, assumptions, test coverage and limitations. Reproduce results before reporting them. Do not submit API keys, private datasets, confidential employer/client material or real personal information. Use approved sources and preserve human review for sensitive workflows.

## License & attribution

The repository is distributed under the [MIT License](LICENSE). Historical employer/client material and third-party content may have separate rights and disclosure restrictions. The repository is maintained by [CODERUDRA-X](https://github.com/CODERUDRA-X).

---

<div align="center">

**CODERUDRA-X / Applied AI Research Engineering**

*Make assumptions explicit. Keep evidence inspectable. Make experiments repeatable.*

[Repository](https://github.com/CODERUDRA-X/PromptlyAI-Research-Portfolio) · [GitHub profile](https://github.com/CODERUDRA-X)

</div>
