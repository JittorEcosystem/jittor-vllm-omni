"""What this integration is pinned to.

The upstream stack is vLLM-Omni on its own exact vllm dependency, on the
Jittor framework commit the Ascend validation was recorded against. The
versions are recorded once here and mirrored in ``compatibility.json``; the
host contract fails when they disagree.
"""

import json
import pathlib

PACKAGE = "jittor-vllm-omni"
MODULE = "jittor_vllm_omni"
VERSION = "2.0.0.dev1"

FRAMEWORK_REPOSITORY = "https://github.com/Jittor/jittor"
FRAMEWORK_COMMIT = "0a23c2410cf3571e15200466b4caf4019f90d8cf"
FRAMEWORK_VERSION = "2.0.2"

#: vLLM-Omni's VAE decode hands work between two Python threads; the framework
#: must expose the compute-stream acquire for it to run at all.
REQUIRED_FRAMEWORK_CAPABILITY = "backend_compute_stream_acquire"

VLLM_OMNI_REPOSITORY = "https://github.com/vllm-project/vllm-omni"
VLLM_OMNI_COMMIT = "446c2b5474dabffccf9a0034836eeab77c62b4b8"
VLLM_OMNI_DESCRIBE = "v0.29.0rc1-58-g446c2b54"
VLLM_REPOSITORY = "https://github.com/vllm-project/vllm"
VLLM_COMMIT = "98dff2a81d747d1dba01a47f939f48c3526d4206"
VLLM_RELEASE = "0.29.0"

#: The only pipeline this repository has a recorded run for.  The model
#: integration itself (weights, launcher flags, request protocol) belongs to
#: JittorEcosystem/jittor-minimax-h3; this package only pins and checks the
#: upstream stack those runs were made on.
VALIDATED_MODEL = "MiniMaxAI/MiniMax-H3"
VALIDATED_DEVICE = "Ascend 910B3 (TP2)"


def compatibility():
    path = pathlib.Path(__file__).resolve().parents[1] / "compatibility.json"
    return json.loads(path.read_text(encoding="utf-8"))


def describe_versions():
    return {
        "framework": FRAMEWORK_VERSION,
        "framework_commit": FRAMEWORK_COMMIT,
        "vllm_omni": VLLM_OMNI_DESCRIBE,
        "vllm_omni_commit": VLLM_OMNI_COMMIT,
        "vllm": VLLM_RELEASE,
        "validated_model": VALIDATED_MODEL,
        "validated_device": VALIDATED_DEVICE,
    }
