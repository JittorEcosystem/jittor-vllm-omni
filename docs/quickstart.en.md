# Quickstart

1. **Upstream**: clone `https://github.com/vllm-project/vllm-omni`, `git checkout 446c2b547`, and `pip install vllm==0.29.0`.
2. **Jittor**: use the commit pinned in `compatibility.json` (`0a23c2410`, version `2.0.2`) with `backend_compute_stream_acquire`.
3. **This package**: `pip install -e .`, then `python -c "import jittor_vllm_omni as v; print(v.describe_versions())"`.
4. **Import upstream**: put the vLLM-Omni checkout on `PYTHONPATH`; do not compile its CUDA extensions.
5. **Run**: the serving flags belong to a model integration; for MiniMax-H3 see [jittor-minimax-h3](https://github.com/JittorEcosystem/jittor-minimax-h3).

Host checks: `python tools/check_package.py`.
