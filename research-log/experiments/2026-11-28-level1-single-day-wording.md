# Level 1 single-day wording diagnostic

2026-11-28. UNVERIFIED treatment outcomes. No inference or training ran during preparation.

Hypothesis: explicit single-day wording changes date argument accuracy on the two reproduced Meta failures. This targeted train-only probe is descriptive. It cannot establish generalization or isolate a platform effect.

Control: day1-v1/l1-train, 10 tasks, historical and local reproduction 8/10, task-04 and task-08 both used January 1 as the start. Treatment: day1-v1/l1-train/single-day-wording-v1. Exact replacement user prompts: `Get spend for meta on 2025-01-02 only.` and `Get conversions for meta on 2025-01-02 only.` Keep the other eight prompts, system prompt, expected tool arguments and day1-v1 verifier fixed.

Run from the treatment source revision on Apple Silicon:
```sh
../agent-grpo-lab/.venv/bin/python -m src.qwen_evaluation --single-day-wording --output-dir "qwen-level1-single-day-$(date +%Y%m%d-%H%M%S)"
```

Defaults: mlx-community/Qwen2.5-0.5B-Instruct-4bit, MLX backend, 128 max tokens, temperature 0, top-p 1, seed 0, one sample per task. Record Git HEAD, checkpoint and MLX dependency versions from the executing Mac with the result. Compare per-task transitions, raw date arguments, and overall pass rate using rollouts.jsonl and summary.json. Treatment artifacts and hashes are pending execution.
