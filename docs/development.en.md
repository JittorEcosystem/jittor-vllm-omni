# Development

- The pin lives twice: `compatibility.json` and `jittor_vllm_omni/pins.py`. Change both together; the host contract fails otherwise.
- Do not modify upstream (vLLM-Omni, vllm, Jittor); report defects with evidence.
- The support and validation pages are rendered from `support/tasks.json` by `tools/support_matrix.py`; do not hand-edit them.
- Device claims require real execution; model integrations live in model repositories such as `jittor-minimax-h3`.
