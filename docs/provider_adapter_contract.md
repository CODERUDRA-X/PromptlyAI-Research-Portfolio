# Provider adapter contract

The evaluation harness deliberately does not hide provider SDK details. Implement one thin adapter per provider/model family and emit one JSONL record per benchmark case. At minimum, records should include:

```json
{
  "case_id": "JSON-001",
  "response": "{\"invoice_id\":\"INV-0001\",\"total\":107.38}",
  "adapter": "provider_adapter",
  "evidence_type": "real_provider_run",
  "provider": "provider-name",
  "model": "model-id",
  "model_version": "provider-version-or-snapshot",
  "run_id": "2026-10-23T00:00Z-seed-1",
  "request_latency_ms": 421.2,
  "ttft_ms": 110.4,
  "input_tokens": 180,
  "output_tokens": 24
}
```

`src/promptly_research/streaming_adapter.py` provides a provider-neutral stream collector. It expects the provider function to yield text chunks lazily; some SDKs buffer internally, so inspect provider semantics before interpreting TTFT. Populate token usage from the provider's usage response, not from guesses.

Keep secrets in environment variables or the CI secret store. Never commit API keys. Store raw prompts/responses only when permitted, and redact any sensitive data before public release.

For Phase 2, store judge scores and rationales only after a judge prompt has been calibrated against human labels. The harness accepts optional `judge_factuality_1to5`, `judge_relevance_1to5`, and `judge_completeness_1to5` fields but does not generate or validate them automatically.
