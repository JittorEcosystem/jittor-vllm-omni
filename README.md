# Jittor vLLM-Omni

[English](README.en.md) · [使用文档](docs/index.md)

为固定版本的 **vLLM-Omni** 提供 **Jittor + jittor-compat** 集成。上游 vLLM-Omni 与 vllm 原样使用，Jittor 的 compat 层顶替 PyTorch；本仓维护 pin、宿主契约与文档。

## 版本与状态

| 组件 | 配套版本 |
|---|---|
| vLLM-Omni | `v0.29.0rc1-58-g446c2b54` / `446c2b547` |
| vLLM | `0.29.0` / `98dff2a81` |
| Jittor core | `2.0.2` / `0a23c2410`（本地集成提交） |
| jittor-compat | `2.0.2` / `0a23c2410`（本地集成提交） |
| 本 adapter | `2.0.0.dev1`（开发版） |

当前验收以[支持范围](docs/support.md)和[验证状态](docs/validation.md)中绑定当前源码的记录为准。Jittor 必须带跨线程 compute-stream 交接（`backend_compute_stream_acquire`），否则 vLLM-Omni 的 VAE 解码会解出噪声。

## 开始使用

1. 按[快速开始](docs/quickstart.md)准备上游 checkout 与依赖：vLLM-Omni 固定在上表 commit，vllm 用 `==0.29.0`，Jittor 使用上表提交。
2. 通过 `PYTHONPATH` 导入上游 vLLM-Omni，不编译它的 CUDA 扩展；用本仓的 `pins` 核对版本。
3. 运行宿主检查，确认 pin 与包状态：

```bash
python tools/check_package.py
python tools/run_host_tests.py
```

## 文档

| 我要做什么 | 入口 |
|---|---|
| 安装并跑通上游 | [快速开始](docs/quickstart.md) |
| 查询当前支持的场景与设备 | [支持范围](docs/support.md) |
| 查看选定的 pin 与执行证据 | [验证状态](docs/validation.md) |
| 运行宿主契约 | [测试与验证](docs/testing.md) |
| 升级 pin 或维护本仓 | [开发与维护](docs/development.md) |

## 仓库结构

```text
jittor_vllm_omni/   pin 与版本守卫
tests/              宿主契约（pin 一致性、包导入）
tools/              宿主测试与打包检查
support/            支持声明与场景模板
docs/               面向使用者与维护者的文档
```

每个下游项目独立维护一个仓库；通用计算能力修回 Jittor，Torch 公共语义修回 compat。本仓只维护 pin、宿主契约与文档，上游缺陷带证据单独报告。

[许可证](LICENSE.txt) · [官方 vLLM-Omni](https://github.com/vllm-project/vllm-omni)
