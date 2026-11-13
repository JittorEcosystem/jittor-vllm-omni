# 测试与验证

```bash
python tools/run_host_tests.py   # 仅宿主契约
python tools/check_package.py    # pin 一致性 + 导入 + 构建产物检查
```

宿主契约覆盖：`compatibility.json` 与 `jittor_vllm_omni/pins.py` 的 pin 一致、包可导入、版本描述与 pin 相符。设备侧结论不在这里产生，见[验证状态](validation.md)。
