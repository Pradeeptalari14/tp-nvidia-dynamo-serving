"""NVIDIA Dynamo Disaggregated Prefill/Decode Capacity & KV-Cache Transfer Model."""


def estimate_disaggregated_metrics(prefill_gpus: int, decode_gpus: int, kv_hit_rate: float = 0.72) -> dict:
    if prefill_gpus < 1 or decode_gpus < 1:
        raise ValueError("prefill_gpus and decode_gpus must be >= 1")
    kv_hit_rate = max(0.0, min(0.99, kv_hit_rate))
    ttft_ms = round(max(18.0, (145.0 / prefill_gpus) * (1.0 - kv_hit_rate * 0.65) + 12.0), 1)
    itl_ms = round(max(6.5, 34.0 / (decode_gpus ** 0.35)), 1)
    throughput_tok_s = int(decode_gpus * 420 * (1.0 + kv_hit_rate * 0.35))
    return {
        "prefill_gpus": prefill_gpus,
        "decode_gpus": decode_gpus,
        "ttft_p99_ms": ttft_ms,
        "itl_p99_ms": itl_ms,
        "throughput_tok_s": throughput_tok_s,
    }
