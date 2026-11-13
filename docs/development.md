# 开发与维护

- pin 有两处：`compatibility.json` 与 `jittor_vllm_omni/pins.py`。改一处必须同步另一处，宿主契约会失败。
- 上游（vLLM-Omni、vllm、Jittor）不改；缺陷带证据报告。
- 支持/验证页面由 `support/tasks.json` 经 `tools/support_matrix.py` 生成，不手改。
- 设备结论必须来自真实执行；模型集成属于 `jittor-minimax-h3` 等模型仓。
