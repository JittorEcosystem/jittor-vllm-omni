# Testing

```bash
python tools/run_host_tests.py   # host contracts only
python tools/check_package.py    # pin consistency + import + artifact checks
```

The host contracts cover: the pin in `compatibility.json` agrees with `jittor_vllm_omni/pins.py`, the package imports, and the version description matches the pin. Device claims are not produced here; see [Validation](validation.en.md).
