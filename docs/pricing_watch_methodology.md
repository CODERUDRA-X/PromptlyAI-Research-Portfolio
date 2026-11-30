# Public Pricing-Page Change Monitor

## What it does

- Reads a small allowlisted list of public HTTPS URLs from `data/pricing_sources.json`.
- Checks `robots.txt` before fetching; if rules cannot be checked, the source is skipped conservatively (a published HTTP 404 is treated as no rules at that path).
- Uses an identifiable user-agent and a delay between requests.
- Extracts visible HTML text, hashes normalized text, and stores only the hash, title, status and metadata—not a full copied page.
- Emits a review-required event when a page changes since the prior baseline.

## What it does NOT do

It is not a real-time monitor. The bundled GitHub workflow runs weekly. It does not parse price values, infer a price change, guarantee page coverage, bypass bot checks, use private endpoints, or establish that a site authorizes scraping. JavaScript-rendered pricing may not be visible to this lightweight standard-library monitor. Review each target site's terms and robots rules before enabling it; do not treat robots.txt as legal permission.

Official example URLs (configured targets may change):
- OpenAI API pricing: https://developers.openai.com/api/docs/pricing
- OpenRouter pricing: https://openrouter.ai/pricing
- Poe subscription plans: https://poe.com/subscription_plans

A page-content hash change means only that normalized visible text changed. A human must open the source, compare the relevant pricing table, record the actual changed price and date, and update a source-linked pricing observation. Keep historical data, evidence and vendor units intact.
