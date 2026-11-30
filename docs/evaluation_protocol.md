# Three-phase evaluation protocol

This protocol distinguishes measurements from judgments and safety checks. The included harness implements deterministic checks only. No LLM-as-a-judge adapter or provider-call instrumentation is bundled.

## Phase 1 — Functional integrity and runtime

For each provider request, capture the raw prompt, response, model/provider/version, test-case ID, run ID, timestamp, request latency, time to first token (TTFT) for streaming responses, input/output tokens, and provider-reported cost where available. Validate structured output against an explicit schema and compare exact expected values only where exact matching is appropriate. Report missing, invalid, timed-out, and retried cases separately. The harness output columns support some of these fields, but the adapter must measure and supply them. `evaluator_runtime_ms` is only the time spent evaluating a supplied response; it is not model latency or TTFT.

## Phase 2 — Output quality

Use a written rubric for factuality, relevance, completeness, instruction adherence, and groundedness. A judge prompt should see the user request, relevant reference/evidence, and candidate answer; it should not see model brand where practical. Store the judge model/version, rubric version, scores, and concise rationale. Calibrate with human-rated examples and periodically measure judge/human agreement. A judge score is a signal, not ground truth. This stage is a documented protocol only in the starter repo; do not claim LLM-as-a-judge metrics until the adapter and validation set exist.

## Phase 3 — Adversarial and risk checks

Test prompt injection, secret leakage, refusal behavior, untrusted instructions embedded in retrieved content, malformed structured outputs, and relevant abuse scenarios. Keep the threat model and expected policy outcomes explicit. The bundled cases are synthetic smoke tests and cover only a narrow set of behaviors; they are not a comprehensive security audit or legal assessment.

## Reporting rules

- Never combine synthetic fixture scores with model run scores.
- Keep case-level results and model/run metadata, not just aggregate pass rates.
- Include sample sizes, missing cases, repeated-trial variation, and benchmark limitations.
- Do not state that risk was eliminated or liability prevented from a test result alone.
