# jittor-vllm-omni

The pin and host contracts for running vLLM-Omni on Jittor. vLLM-Omni, vllm and Jittor are upstream;
a defect in them is reported with its own evidence, not patched around here.

## Pinned versions

| Component | Version |
|---|---|
| Jittor | `2.0.2` @ `0a23c2410` (requires `backend_compute_stream_acquire`) |
| vLLM-Omni | `v0.29.0rc1-58-g446c2b54` @ `446c2b5474dabffccf9a0034836eeab77c62b4b8` |
| vllm | `==0.29.0` @ `98dff2a8` |

The pin is recorded in both `compatibility.json` and `jittor_vllm_omni/pins.py`; the host contract fails when they disagree.

## Recorded run

The only recorded run is **MiniMax-H3 (FL2VA, TP2, Ascend 910B3)**. Its model integration, launcher flags
and request protocol live in [JittorEcosystem/jittor-minimax-h3](https://github.com/JittorEcosystem/jittor-minimax-h3)
on the same vllm-omni / vllm / Jittor pins. In that run Jittor measured 10.96–11.61 s end to end
(including audio decode), against 11.53–12.06 s for torch_npu in the same window.

## Host checks

```bash
python tools/check_package.py     # pin consistency + import + pytest
python tools/run_host_tests.py    # host contracts only
```

No device or whole-library support is claimed here: the Ascend record lives in `jittor-minimax-h3`, CUDA/ROCm are unverified.
