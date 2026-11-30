# Public AI Funding Tracker — methodology and evidence boundary

## Scope

This starter dataset contains two selected, publicly reported AI-related funding rounds, not Promptly AI internal/company data and not a full-market census. It demonstrates reproducible source capture and a funding heatmap pipeline. Amounts are reported round amounts, not valuations, revenue, grant amounts, or the author's/employee's impact.

| Company | Included amount | What the source actually says |
|---|---:|---|
| Sarvam AI | USD 234M | Company announcement says the first close of a USD 300M Series B was USD 234M, announced 15 June 2026: https://www.sarvam.ai/announcing-series-b |
| Emergent | USD 70M | Reuters reported a USD 70M Series B on 20 January 2026: https://www.reuters.com/world/india/indian-ai-startup-emergent-raises-70-million-round-led-by-softbank-2026-01-20/ |

USD-to-INR conversion uses ₹94.6986/USD, shown in the MSEI RBI Reference Rate archive for 22 October 2026: https://www.msei.in/markets/Currency/Historical-Data/RBIReferenceRateArchives. This one common rate is for visual comparability only. It is not a transaction-date conversion or bank settlement rate.

## What the total means

The sum is the sum of disclosed round amounts for the selected, distinct rounds present in this file only. It must not be described as total Indian GenAI funding, all Promptly AI research coverage, or investments personally secured. The selected rounds are sufficiently large to demonstrate an “over ₹8 crore” threshold, but that threshold alone is not a meaningful research finding.

## Update protocol

1. Add one row per distinct announced funding round.
2. Prefer primary company/investor announcements. Use reputable secondary reporting when no primary release can be found.
3. Record announcement date, amount, currency, whether the amount is a first close or full round, source type, accessed date, and source URL.
4. Never sum a company’s lifetime funding total together with its already-counted component rounds.
5. Check source claims manually before changing `evidence_status`; this script validates the record structure, not truthfulness of sources.
