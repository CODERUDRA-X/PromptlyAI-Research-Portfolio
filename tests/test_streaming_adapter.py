from promptly_research.streaming_adapter import capture_stream


def test_stream_collector_records_latency_and_metadata():
    def fake_stream(prompt):
        yield "hello "
        yield prompt
    row = capture_stream("world", fake_stream, case_id="x", provider="test", model="fake", usage={"input_tokens": 2, "output_tokens": 3})
    assert row["response"] == "hello world"
    assert row["ttft_ms"] >= 0
    assert row["request_latency_ms"] >= row["ttft_ms"]
    assert row["input_tokens"] == 2
    assert row["evidence_type"] == "real_provider_run"
