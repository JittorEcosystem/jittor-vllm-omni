# jittor-vllm-omni

在 Jittor 上运行 vLLM-Omni 的**固定版本（pin）**与宿主契约。本仓只管 pin、宿主检查和文档：
vLLM-Omni、vllm 和 Jittor 都是上游，上游缺陷带证据单独报告，不在这里打补丁。

## 固定版本

| 组件 | 版本 |
|---|---|
| Jittor | `2.0.2` @ `0a23c2410`（需要 `backend_compute_stream_acquire` 能力） |
| vLLM-Omni | `v0.29.0rc1-58-g446c2b54` @ `446c2b5474dabffccf9a0034836eeab77c62b4b8` |
| vllm | `==0.29.0` @ `98dff2a8` |

pin 同时写在 `compatibility.json` 与 `jittor_vllm_omni/pins.py`，两者必须一致；由宿主契约检查。

## 已记录的运行

目前唯一有记录的运行是 **MiniMax-H3（FL2VA，TP2，Ascend 910B3）**，其模型集成、启动参数和请求协议在
[JittorEcosystem/jittor-minimax-h3](https://github.com/JittorEcosystem/jittor-minimax-h3)，
与本仓使用同一组 vllm-omni / vllm / Jittor pin。该运行中 Jittor 端到端（含音频解码）为
10.96–11.61 s，同窗口 torch_npu 为 11.53–12.06 s。

## 宿主检查

```bash
python tools/check_package.py     # pin 一致性 + 导入 + pytest
python tools/run_host_tests.py    # 仅宿主契约
```

这里不声明任何设备或整库支持：Ascend 的运行记录在 `jittor-minimax-h3`，CUDA/ROCm 未验证。
