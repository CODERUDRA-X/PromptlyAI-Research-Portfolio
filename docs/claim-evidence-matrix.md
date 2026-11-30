# Claim-to-evidence matrix

Use this file before publishing résumé/LinkedIn metrics. A technically impressive title cannot substitute for an evidence trail. For each quantitative or causal claim, keep the source, method, denominator, date, and limitations.

| Existing claim | Evidence needed before public use | Current repository status | Safer wording until verified |
|---|---|---|---|
| “3-Phase Research Protocol” | Versioned protocol, test taxonomy, expected outcomes, reproducible run logs, reviewer sign-off | Deterministic harness covers a narrow set of functional/output and risk-marker checks; quality-judge stage is documented but not implemented | “Developed a reproducible evaluation harness covering structured-output checks, expected-content checks, refusal signals, and forbidden-marker detection.” |
| “30+ tools evaluated” | List of tools/versions, test dates, standardized cases, raw outputs, exclusions, and comparable scores | No 30-tool result set is bundled | Keep the number only if an auditable internal record exists; otherwise remove the count |
| “6x Cost Moat” | Dated source-linked price sheet; normalized user/credit/token units; representative workload; cache/routing assumptions; sensitivity analysis; actual usage validation | Only an illustrative cost simulator is bundled; sample rates are invented | “Built a configurable cost simulator for model routing and caching; real cost advantage remains to be validated against dated provider rates and workload traces.” |
| “Legal Liability Audit” / “prevented corporate liability” | Legal counsel or compliance review scope; risk register; jurisdiction and use case; control ownership; decisions and outcomes | A signed challenge proof of concept exists; it is not legal advice or identity verification | “Prototyped consent-sensitive workflow checks and documented misuse risks/technical limitations.” Do not claim liability was prevented. |
| “Real-time Price Watch Bot” | Source-specific compliant ingestion, deployment logs, schedule, change alerts, monitoring, tests against known price changes | Robots-aware weekly page-content change monitor is implemented, with GitHub Actions persistence; no automated structured price extraction or real-time monitoring | “Built a weekly, source-allowlisted pricing-page change monitor that flags content changes for human review; it does not automatically verify price changes.” |
| “₹8 Cr+ Gen-AI funding tracked” | Named rounds, amounts/currency/date, primary sources, inclusion criteria, de-duplication, source links and a reproducible total | Two selected public funding rounds are source-linked and reproducibly aggregated; sample is not market-wide and must be expanded for a broad tracker | “Built a source-linked funding tracker and heatmap for selected publicly reported AI rounds; the current sample covers two rounds and is not a market-wide total.” |
| “AI-driven lead generation with Clay/Smartlead/API integration” | Actual provider/CRM API calls, test environment, authorization, logs, failure handling, rate-limit strategy, human approval process | Deterministic draft generator only; no CRM integration or sending | “Built a human-reviewed outreach drafting workflow constrained to user-supplied evidence.” |

## Minimum evidence bundle for each public result

- Dataset, collection date, provenance and license/terms notes.
- Code version/commit, configuration and reproducible command.
- Raw case-level outputs (redacted if needed), metrics and failed cases.
- A clear statement of sample size and what the test does not measure.
- For business metrics: denominator, baseline, time range, cost assumptions, and whether the result was measured or simulated.

A synthetic fixture is useful to test your measurement system, not to substantiate a claim about a real company or production model. Never invent an NDA explanation to justify why evidence is absent.
