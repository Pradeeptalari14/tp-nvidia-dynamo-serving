import pathlib
from src.dynamo_planner import estimate_disaggregated_metrics


def test_dynamo_manifest_present():
    text = pathlib.Path("dynamo_disagg.yaml").read_text()
    assert "DisaggregatedInferenceGraph" in text
    assert "kvCacheAware: true" in text


def test_disaggregated_scaling_improves_ttft():
    small = estimate_disaggregated_metrics(2, 4, 0.5)
    large = estimate_disaggregated_metrics(8, 8, 0.8)
    assert large["ttft_p99_ms"] < small["ttft_p99_ms"]
    assert large["throughput_tok_s"] > small["throughput_tok_s"]
