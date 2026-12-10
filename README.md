# NVIDIA Dynamo Disaggregated LLM Serving Studio

> Architect disaggregated Prefill vs Decode GPU pools, KV-cache aware smart routing, NIXL RDMA KV-block transfers, and SLA-driven dynamic worker scaling across H100/B200 clusters.

- **Live Interactive Studio**: https://talaripradeep.info/tools/nvidia-dynamo-serving/
- **Production Study Guide**: https://talaripradeep.info/tools/nvidia-dynamo-serving/learn.html
- **Visual Flow Workspace**: https://talaripradeep.info/studios/flow/?studio=nvidia-dynamo-serving
- **Portfolio Hub (360 Studios)**: https://talaripradeep.info/studios/

## Quickstart & Local Verification

```bash
git clone https://github.com/Pradeeptalari14/tp-nvidia-dynamo-serving.git
cd tp-nvidia-dynamo-serving
python3 -m pip install pytest
PYTHONPATH=. pytest -v
```

## Security & Governance
- 100% SHA-pinned GitHub Actions CI (`persist-credentials: false`, least-privilege `contents: read`, job timeouts)
- Dependabot alerts & automated security updates enabled
- Real-time telemetry & interactive sandbox available in the live studio above
