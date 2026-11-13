"""The pin lives in two places; the host contract keeps them identical."""

import json
from pathlib import Path

from jittor_vllm_omni import pins

ROOT = Path(__file__).resolve().parents[1]


def _compat():
    return json.loads((ROOT / "compatibility.json").read_text(encoding="utf-8"))


def test_package_name_and_version_match_json():
    data = _compat()
    assert data["package"]["name"] == pins.PACKAGE
    assert data["package"]["version"] == pins.VERSION


def test_framework_pin_matches_json():
    data = _compat()
    framework = data["framework_source"]
    assert framework["commit"] == pins.FRAMEWORK_COMMIT
    assert framework["version"] == pins.FRAMEWORK_VERSION
    assert framework["required_capability"] == pins.REQUIRED_FRAMEWORK_CAPABILITY


def test_vllm_omni_pin_matches_json():
    data = _compat()
    upstream = data["upstream"]["vllm_omni"]
    assert upstream["commit"] == pins.VLLM_OMNI_COMMIT
    assert upstream["describe"] == pins.VLLM_OMNI_DESCRIBE
    assert upstream["repository"] == pins.VLLM_OMNI_REPOSITORY


def test_vllm_pin_matches_json():
    data = _compat()
    upstream = data["upstream"]["vllm"]
    assert upstream["commit"] == pins.VLLM_COMMIT
    assert upstream["release"] == pins.VLLM_RELEASE
    assert upstream["repository"] == pins.VLLM_REPOSITORY


def test_source_contract_matches_pins():
    data = _compat()
    (contract,) = data["source_contracts"]
    constants = contract["constants"]
    assert constants["FRAMEWORK_COMMIT"] == pins.FRAMEWORK_COMMIT
    assert constants["FRAMEWORK_VERSION"] == pins.FRAMEWORK_VERSION
    assert constants["VLLM_OMNI_COMMIT"] == pins.VLLM_OMNI_COMMIT
    assert constants["VLLM_RELEASE"] == pins.VLLM_RELEASE


def test_describe_versions_reports_the_pin():
    described = pins.describe_versions()
    assert described["framework_commit"] == pins.FRAMEWORK_COMMIT
    assert described["vllm_omni_commit"] == pins.VLLM_OMNI_COMMIT
    assert described["vllm"] == pins.VLLM_RELEASE
    assert described["validated_model"] == pins.VALIDATED_MODEL
