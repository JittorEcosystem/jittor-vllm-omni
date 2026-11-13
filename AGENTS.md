# Repository rules

- Own only the pin, the host contracts and the documentation. vLLM-Omni, vllm and Jittor are
  upstream; a defect in them is reported with its own evidence, not patched around here.
- Keep `compatibility.json` and `jittor_vllm_omni/pins.py` in step; the host contract fails when they disagree.
- Do not claim a device or a whole library. The Ascend record belongs to `jittor-minimax-h3`;
  CUDA/ROCm are unverified until someone records a run.
- Never write credentials, machine addresses or device numbers here.
- Keep Chinese and English documentation paired (`X.md` / `X.en.md`).
- Stage explicit paths; do not use `git add -A`.
