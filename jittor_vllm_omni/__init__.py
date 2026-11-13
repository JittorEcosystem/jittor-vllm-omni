"""Pinned vLLM-Omni on Jittor.

vLLM-Omni and its vllm dependency are consumed as they are; Jittor's compat
layer stands in for PyTorch.  This package owns the pin, the host checks that
keep the pin honest, and nothing upstream: a defect in vLLM-Omni, vllm or
Jittor is reported with its own evidence, not patched around here.
"""

from . import pins

__version__ = "2.0.0.dev1"

__all__ = [
    "compatibility",
    "describe_versions",
    "pins",
]

compatibility = pins.compatibility
describe_versions = pins.describe_versions
