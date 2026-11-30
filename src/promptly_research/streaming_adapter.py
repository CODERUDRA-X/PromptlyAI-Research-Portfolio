"""Provider-neutral helper for recording latency from a streaming generation callable.

The caller must integrate an actual provider SDK and pass its text-chunk iterator.
This module makes no network calls and does not measure model quality.
"""
from __future__ import annotations
import time
from collections.abc import Callable, Iterable
from typing import Any


def capture_stream(
    prompt: str,
    generate_chunks: Callable[[str], Iterable[str]],
    *,
    case_id: str,
    provider: str,
    model: str,
    model_version: str = "",
    run_id: str = "",
    usage: dict[str, int] | None = None,
) -> dict[str, Any]:
    """Consume a streaming text iterator and capture TTFT/request latency.

    `generate_chunks` should make the actual provider request only when the iterator
    is consumed (the usual pattern for a streaming SDK). If an SDK buffers its full
    response before yielding the first chunk, the resulting TTFT will reflect that
    SDK behavior rather than true server-side first-token timing.
    """
    start = time.perf_counter()
    iterator = iter(generate_chunks(prompt))
    try:
        first_chunk = next(iterator)
    except StopIteration:
        elapsed = (time.perf_counter() - start) * 1000
        raise ValueError("Provider stream returned no text chunks")
    first_token_ms = (time.perf_counter() - start) * 1000
    if not isinstance(first_chunk, str):
        raise TypeError("Provider chunks must be strings")
    chunks = [first_chunk]
    for chunk in iterator:
        if not isinstance(chunk, str):
            raise TypeError("Provider chunks must be strings")
        chunks.append(chunk)
    latency_ms = (time.perf_counter() - start) * 1000
    usage = usage or {}
    return {
        "case_id": case_id,
        "response": "".join(chunks),
        "adapter": "provider_adapter",
        "evidence_type": "real_provider_run",
        "provider": provider,
        "model": model,
        "model_version": model_version,
        "run_id": run_id,
        "request_latency_ms": round(latency_ms, 3),
        "ttft_ms": round(first_token_ms, 3),
        "input_tokens": usage.get("input_tokens", ""),
        "output_tokens": usage.get("output_tokens", ""),
    }
