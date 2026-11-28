# Level 1 single-day wording diagnostic

2026-11-28. Treatment was subsequently run by the user on their Mac. No weight updates were performed.

Hypothesis: explicit single-day wording changes date argument accuracy on the two reproduced Meta failures. This targeted train-only probe is descriptive. It cannot establish generalization or isolate a platform effect.

Control: day1-v1/l1-train, 10 tasks, historical and local reproduction 8/10, task-04 and task-08 both used January 1 as the start. Treatment: day1-v1/l1-train/single-day-wording-v1. Exact replacement user prompts: `Get spend for meta on 2025-01-02 only.` and `Get conversions for meta on 2025-01-02 only.` Keep the other eight prompts, system prompt, expected tool arguments and day1-v1 verifier fixed.

Run from the treatment source revision on Apple Silicon:
```sh
../agent-grpo-lab/.venv/bin/python -m src.qwen_evaluation --single-day-wording --output-dir "qwen-level1-single-day-$(date +%Y%m%d-%H%M%S)"
```

Defaults: mlx-community/Qwen2.5-0.5B-Instruct-4bit, MLX backend, 128 max tokens, temperature 0, top-p 1, seed 0, one sample per task. Record Git HEAD, checkpoint and MLX dependency versions from the executing Mac with the result. Compare per-task transitions, raw date arguments, and overall pass rate using rollouts.jsonl and summary.json. Treatment raw artifacts and hashes have not been collected.

## User-run results

VERIFIED against the terminal output supplied in chat, at the summary level. The original wording reproduction (`qwen-level1-repro-20261128-085429`) passed 8/10 with two `wrong_arguments` failures. The verbatim control rollouts supplied in chat show task-04 and task-08 both used 2025-01-01 as the start and 2025-01-02 as the end. The treatment (`qwen-level1-single-day-20261128-090301`) reported 100.0% and `Failures: {}`. With the ten-task suite this is 10/10, including both target tasks. Source revision: `01447b81060b64930792448c5a24e7e5bb7ffa0e`, inferred from the fast-forward output and the branch update sequence. Treatment raw outputs, exact checkpoint revision, MLX versions, UTC timestamps and artifact hashes were not supplied. One sample per task; evidence is limited to these fixtures.

## Follow-up: original wording, stochastic sampling

Status: user run completed. Use the original Level 1 training prompts for task-04 and task-08, with the original Qwen system prompt, checkpoint and verifier. The local probe instantiates one QwenAgent with max_tokens=128, temperature=0.7, top_p=1.0 and seed=0, then calls agent.sample(task.prompt) eight times per task, in order 04 then 08, and grades each raw output using verify(raw, task). No training. Record raw outputs, verifier statuses and per-task counts when supplied. A group with 1–7 successes exhibits within-prompt binary reward variation for this draw; 0/8 alone does not establish zero probability of success.

### Stochastic probe results

VERIFIED against user-pasted terminal output. One sequential draw of eight samples per original prompt. Task-04 passed 1/8 and had mixed binary rewards. Task-08 passed 0/8. Combined 1/16, with 1/2 informative groups. No model update occurred. This draw does not estimate stable success rates or establish that task-08 cannot succeed.

The following compact snapshot preserves every reported action's fields, Markdown wrapper and verifier status. Dates below are January 2025 and platform is Meta for every row. JSON spacing is omitted. Source is the pasted terminal text; native logs, exact timestamps, runtime versions and artifact hashes were not supplied.

| Task | Sample | Tool | Start–end day | Markdown fenced | Verifier status |
| --- | ---: | --- | --- | --- | --- |
| 04 | 1 | get_ad_spend | 02–02 | no | success |
| 04 | 2 | get_ad_spend | 01–01 | yes | invalid_json |
| 04 | 3 | get_ad_spend | 01–02 | yes | invalid_json |
| 04 | 4 | get_conversions | 01–01 | no | wrong_tool |
| 04 | 5 | get_ad_spend | 02–02 | yes | invalid_json |
| 04 | 6 | get_ad_spend | 01–02 | no | wrong_arguments |
| 04 | 7 | get_ad_spend | 01–02 | no | wrong_arguments |
| 04 | 8 | get_ad_spend | 01–02 | no | wrong_arguments |
| 08 | 1 | get_conversions | 01–02 | no | wrong_arguments |
| 08 | 2 | get_conversions | 01–02 | no | wrong_arguments |
| 08 | 3 | get_conversions | 01–02 | no | wrong_arguments |
| 08 | 4 | get_conversions | 01–02 | no | wrong_arguments |
| 08 | 5 | get_conversions | 01–02 | no | wrong_arguments |
| 08 | 6 | get_conversions | 01–02 | no | wrong_arguments |
| 08 | 7 | get_conversions | 01–02 | yes | invalid_json |
| 08 | 8 | get_conversions | 01–01 | no | wrong_arguments |

Task-04 sample 5 has correct action fields inside a Markdown fence. Its strict reward remains zero. All eight task-08 samples use the wrong start date, including the one with a fence. Next question: does within-prompt variation recur across more seeds and balanced dates, platforms and metrics under the same verifier?

## Three-seed follow-up at temperature 0.7

VERIFIED from the supplied terminal transcript. Original prompts, scorer and decoding settings from the previous probe; one loaded QwenAgent, reset MLX RNG to 1, 2, then 3 before each pair of eight-sample groups, task-04 then task-08. No training. Source SHA and runtime versions for this run were not reported. Native local output filename and run timestamps were not supplied.

| Seed | task-04 | task-08 |
| --- | ---: | ---: |
| 1 | 2/8 | 1/8 |
| 2 | 2/8 | 3/8 |
| 3 | 1/8 | 3/8 |

Totals 5/24 and 7/24, respectively. All six groups have mixed strict rewards. Across 48 draws: 12 successes, 25 wrong_arguments, 10 invalid_json, 1 wrong_tool. The seed-0 result for task-08 remains 0/8. This follow-up establishes repeated mixed rewards for these two original training prompts under this sampling configuration. It does not establish a relative difficulty ranking or predict training gains.

Supplied attachment SHA-256: `19da0b18a220ade23b22eab487eaa4d4dc44e6061fec9fc9da437ced785f744e`. Terminal output excerpt follows.

~~~text
seed=1 task-04: Get spend for meta from 2025-01-02 through 2025-01-02.

  1: wrong_arguments | '{\n  "tool": "get_ad_spend",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-01",\n    "end_date": "2025-01-01"\n  }\n}'

  2: wrong_arguments | '{\n  "tool": "get_ad_spend",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-01",\n    "end_date": "2025-01-01"\n  }\n}'

  3: wrong_arguments | '{\n  "tool": "get_ad_spend",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-01",\n    "end_date": "2025-01-01"\n  }\n}'

  4: wrong_arguments | '{\n  "tool": "get_ad_spend",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-01",\n    "end_date": "2025-01-02"\n  }\n}'

  5: invalid_json | '\`\`\`json\n{\n  "tool": "get_ad_spend",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-02",\n    "end_date": "2025-01-02"\n  }\n}\n\`\`\`'

  6: success | '{\n  "tool": "get_ad_spend",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-02",\n    "end_date": "2025-01-02"\n  }\n}'

  7: success | '{\n  "tool": "get_ad_spend",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-02",\n    "end_date": "2025-01-02"\n  }\n}'

  8: wrong_arguments | '{\n  "tool": "get_ad_spend",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-01",\n    "end_date": "2025-01-01"\n  }\n}'

  Passed: 2/8



seed=1 task-08: Get conversions for meta from 2025-01-02 through 2025-01-02.

  1: wrong_arguments | '{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-01",\n    "end_date": "2025-01-02"\n  }\n}'

  2: success | '{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-02",\n    "end_date": "2025-01-02"\n  }\n}'

  3: invalid_json | '\`\`\`json\n{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-02",\n    "end_date": "2025-01-02"\n  }\n}\n\`\`\`'

  4: wrong_arguments | '{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-01",\n    "end_date": "2025-01-02"\n  }\n}'

  5: wrong_arguments | '{"tool": "get_conversions", "arguments": {"platform": "meta", "start_date": "2025-01-01", "end_date": "2025-01-02"}}'

  6: wrong_arguments | '{"tool": "get_conversions", "arguments": {"platform": "meta", "start_date": "2025-01-01", "end_date": "2025-01-02"}}'

  7: invalid_json | '\`\`\`json\n{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-02",\n    "end_date": "2025-01-02"\n  }\n}\n\`\`\`'

  8: wrong_arguments | '{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-01",\n    "end_date": "2025-01-02"\n  }\n}'

  Passed: 1/8



seed=2 task-04: Get spend for meta from 2025-01-02 through 2025-01-02.

  1: success | '{\n  "tool": "get_ad_spend",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-02",\n    "end_date": "2025-01-02"\n  }\n}'

  2: invalid_json | '\`\`\`json\n{\n  "tool": "get_ad_spend",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-01",\n    "end_date": "2025-01-01"\n  }\n}\n\`\`\`'

  3: wrong_arguments | '{"tool": "get_ad_spend", "arguments": {"platform": "meta", "start_date": "2025-01-01", "end_date": "2025-01-02"}}'

  4: wrong_arguments | '{\n  "tool": "get_ad_spend",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-01",\n    "end_date": "2025-01-02"\n  }\n}'

  5: invalid_json | '\`\`\`json\n{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-02",\n    "end_date": "2025-01-02"\n  }\n}\n\`\`\`'

  6: success | '{\n  "tool": "get_ad_spend",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-02",\n    "end_date": "2025-01-02"\n  }\n}'

  7: wrong_tool | '{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-02",\n    "end_date": "2025-01-02"\n  }\n}'

  8: wrong_arguments | '{"tool": "get_ad_spend", "arguments": {"platform": "meta", "start_date": "2025-01-01", "end_date": "2025-01-01"}}'

  Passed: 2/8



seed=2 task-08: Get conversions for meta from 2025-01-02 through 2025-01-02.

  1: success | '{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-02",\n    "end_date": "2025-01-02"\n  }\n}'

  2: wrong_arguments | '{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-01",\n    "end_date": "2025-01-01"\n  }\n}'

  3: invalid_json | '\`\`\`json\n{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-02",\n    "end_date": "2025-01-02"\n  }\n}\n\`\`\`'

  4: wrong_arguments | '{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-01",\n    "end_date": "2025-01-02"\n  }\n}'

  5: wrong_arguments | '{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "google",\n    "start_date": "2025-01-01",\n    "end_date": "2025-01-02"\n  }\n}'

  6: wrong_arguments | '{"tool": "get_conversions", "arguments": {"platform": "meta", "start_date": "2025-01-01", "end_date": "2025-01-02"}}'

  7: success | '{"tool": "get_conversions", "arguments": {"platform": "meta", "start_date": "2025-01-02", "end_date": "2025-01-02"}}'

  8: success | '{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-02",\n    "end_date": "2025-01-02"\n  }\n}'

  Passed: 3/8



seed=3 task-04: Get spend for meta from 2025-01-02 through 2025-01-02.

  1: wrong_arguments | '{"tool": "get_ad_spend", "arguments": {"platform": "meta", "start_date": "2025-01-01", "end_date": "2025-01-02"}}'

  2: success | '{\n  "tool": "get_ad_spend",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-02",\n    "end_date": "2025-01-02"\n  }\n}'

  3: invalid_json | '\`\`\`json\n{\n  "tool": "get_ad_spend",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-02",\n    "end_date": "2025-01-02"\n  }\n}\n\`\`\`'

  4: invalid_json | '\`\`\`json\n{\n  "tool": "get_ad_spend",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-02",\n    "end_date": "2025-01-02"\n  }\n}\n\`\`\`'

  5: wrong_arguments | '{\n  "tool": "get_ad_spend",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-01",\n    "end_date": "2025-01-02"\n  }\n}'

  6: invalid_json | '\`\`\`json\n{\n  "tool": "get_ad_spend",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-02",\n    "end_date": "2025-01-02"\n  }\n}\n\`\`\`'

  7: wrong_arguments | '{\n  "tool": "get_ad_spend",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-01",\n    "end_date": "2025-01-01"\n  }\n}'

  8: wrong_arguments | '{"tool": "get_ad_spend", "arguments": {"platform": "meta", "start_date": "2025-01-01", "end_date": "2025-01-01"}}'

  Passed: 1/8



seed=3 task-08: Get conversions for meta from 2025-01-02 through 2025-01-02.

  1: wrong_arguments | '{"tool": "get_conversions", "arguments": {"platform": "meta", "start_date": "2025-01-01", "end_date": "2025-01-02"}}'

  2: wrong_arguments | '{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-01",\n    "end_date": "2025-01-02"\n  }\n}'

  3: success | '{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-02",\n    "end_date": "2025-01-02"\n  }\n}'

  4: wrong_arguments | '{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-01",\n    "end_date": "2025-01-02"\n  }\n}'

  5: success | '{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-02",\n    "end_date": "2025-01-02"\n  }\n}'

  6: wrong_arguments | '{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-01",\n    "end_date": "2025-01-01"\n  }\n}'

  7: success | '{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-02",\n    "end_date": "2025-01-02"\n  }\n}'

  8: invalid_json | '\`\`\`json\n{\n  "tool": "get_conversions",\n  "arguments": {\n    "platform": "meta",\n    "start_date": "2025-01-01",\n    "end_date": "2025-01-01"\n  }\n}\n\`\`\`'

  Passed: 3/8
~~~
