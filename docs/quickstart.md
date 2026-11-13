# 快速开始

1. **上游**：clone `https://github.com/vllm-project/vllm-omni`，`git checkout 446c2b547`；`pip install vllm==0.29.0`。
2. **Jittor**：使用 `compatibility.json` 里 pin 的提交（`0a23c2410`，版本 `2.0.2`），并确保带 `backend_compute_stream_acquire`。
3. **本包**：`pip install -e .`，然后 `python -c "import jittor_vllm_omni as v; print(v.describe_versions())"`。
4. **导入上游**：把 vLLM-Omni checkout 放进 `PYTHONPATH`，不要编译它的 CUDA 扩展。
5. **运行**：具体的服务启动参数属于模型集成；MiniMax-H3 见 [jittor-minimax-h3](https://github.com/JittorEcosystem/jittor-minimax-h3)。

宿主检查：`python tools/check_package.py`。
