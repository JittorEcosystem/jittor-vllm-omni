# Jittor vLLM-Omni

[中文](README.md) · [Docs](docs/index.md)

The **Jittor + jittor-compat** integration for a pinned **vLLM-Omni**: upstream vLLM-Omni and vllm are
used as they are and Jittor's compat layer stands in for PyTorch. This repository owns the pin, the
host contracts and the documentation.

## Versions and state

| Component | Pinned version |
|---|---|
| vLLM-Omni | `v0.29.0rc1-58-g446c2b54` / `446c2b547` |
| vLLM | `0.29.0` / `98dff2a81` |
| Jittor core | `2.0.2` / `0a23c2410` (local integration commit) |
| jittor-compat | `2.0.2` / `0a23c2410` (local integration commit) |
| This package | `2.0.0.dev1` (development) |

Acceptance is grounded in the records bound to this source on the [support page](docs/support.en.md)
and the [validation page](docs/validation.en.md).

Jittor must carry the cross-thread compute-stream handoff (`backend_compute_stream_acquire`); without
it vLLM-Omni's VAE decode returns noise.

## Getting started

1. Follow the [quickstart](docs/quickstart.en.md) for the upstream checkout and dependencies: vLLM-Omni at the pinned commit, vllm `==0.29.0`, Jittor at the commit above.
2. Import upstream vLLM-Omni through `PYTHONPATH` without compiling its CUDA extensions; check versions with this package's `pins`.
3. Run the host checks to confirm the pin and the package:

```bash
python tools/check_package.py
python tools/run_host_tests.py
```

## Documentation

| I want to | Entry |
|---|---|
| install and run upstream | [Quickstart](docs/quickstart.en.md) |
| see which scenarios and devices are claimed | [Support](docs/support.en.md) |
| see the pin and the evidence | [Validation](docs/validation.en.md) |
| run the host contracts | [Testing](docs/testing.en.md) |
| move the pin or maintain this repo | [Development](docs/development.en.md) |

## Repository layout

```text
jittor_vllm_omni/  pin and version guard
tests/             host contracts (pin consistency, package import)
tools/             host tests and packaging checks
support/           support declaration and case template
docs/              user and maintainer documentation
```

Each downstream project keeps its own repository; general compute fixes go to Jittor, public Torch semantics go to compat. This repository owns only the pin, the host contracts and the documentation; upstream defects are reported with evidence.

[License](LICENSE.txt) · [Upstream vLLM-Omni](https://github.com/vllm-project/vllm-omni)
