# Agent GRPO Lab

A local evaluation harness for tool-using language models. Give an agent a
synthetic ads question, execute its tool calls, and score the resulting
trajectory with deterministic checks. Sample each question repeatedly to
measure how often binary rewards provide a within-question learning signal.

**Project status:** rollout collection, verification, and experiment reporting
are implemented. GRPO weight updates are future work.

## Quick start

Run the tests and the original mock benchmark with Python 3.9+ and the standard library.

```sh
python3 -m unittest discover -s tests -q
python3 -m src.benchmark
```

For local Qwen inference, use native arm64 Python 3.10+ on Apple Silicon. The
default checkpoint is Qwen2.5-0.5B-Instruct, quantized to 4-bit. The first run
downloads the checkpoint and subsequent runs use the local cache.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-mlx.txt
.venv/bin/python -m src.qwen_evaluation --output-dir qwen-evaluation-output
.venv/bin/python -m src.qwen_episodes --level 2 --output-dir qwen-level2-output
```

The first Qwen command runs the 10 Level 1 training tasks. Use `--level 3` and
a separate output directory for the chained-tool baseline. These baseline
runners write `rollouts.jsonl` and `summary.json`. Reusing an output directory
overwrites those files.

## Architecture

```mermaid
flowchart TD
    Tasks["Task suite"] --> Runner["Rollout evaluator"]
    Tasks --> Env["Environment and verifier"]
    Runner --> Agent["Qwen session or mock sampler"]
    Agent -->|"Raw JSON action"| Env
    Env -->|"Observation or terminal reward"| Runner
    Runner --> Results["Trajectories and metrics"]
```

For a cross-platform conversions question, the agent receives the question and
the available tool descriptions. It asks for each platform's conversions in
turn, sees the observations in its next input, and then submits the winning
platform. The environment checks the final answer and the required calls.
The evaluator keeps references on the scoring side and passes the raw model
output through without repair or retry.

| Responsibility | Modules |
| --- | --- |
| Tasks and data | [`benchmark.py`](src/benchmark.py) defines the 20 original single-call tasks and runs the mock benchmark. [`scenarios.py`](src/scenarios.py) builds each split, adds the multi-step tasks, and generates their deterministic data. |
| Tool execution and verification | [`tools.py`](src/tools.py) implements the original synthetic-data tools. [`verifier.py`](src/verifier.py) grades a single call. [`environment.py`](src/environment.py) tracks multi-step state, observation IDs, required calls, and terminal rewards. |
| Agent | [`mock_agent.py`](src/mock_agent.py) provides a rule-based smoke test. [`qwen_agent.py`](src/qwen_agent.py) handles MLX inference and chat formatting. [`qwen_episodes.py`](src/qwen_episodes.py) rebuilds conversation history for each multi-step action and runs the multi-step baseline. |
| Evaluation | [`evaluation.py`](src/evaluation.py) runs single-call evaluation and writes artifacts. [`episode_evaluation.py`](src/episode_evaluation.py) runs and summarizes full trajectories. [`qwen_evaluation.py`](src/qwen_evaluation.py) connects Qwen to the Level 1 evaluator. |
| Experiments | [`src/experiments/qwen`](src/experiments/qwen) contains prompt interventions and probes of saved histories. [`src/experiments/capability`](src/experiments/capability) contains versioned runners, report generators, and uncertainty estimates. |
| Reproduction | [`benchmark-configs`](benchmark-configs) contains the frozen configs and prompt diffs. [`research-log`](research-log) holds the experiment timeline, commands, and saved evidence. [`tests`](tests) covers the scoring rules, fake-backend rollouts, and experiment contracts. [`blog`](blog) holds the write-up and series outline. |

### Task levels and rewards

| Level | What the agent must do | Train / validation / test |
| --- | --- | --- |
| 1 | Emit one correct tool call for spend, conversions, or ROAS. | 10 / 5 / 5 |
| 2 | Look up values and submit an answer, such as a combined revenue total or a platform name. | 3 / 3 / 3 |
| 3 | Chain tool calls, such as passing observed revenue and spend IDs to a ROAS calculation. | 3 / 3 / 3 |

Level 2 and 3 splits use separate date windows and share scenario templates.
A successful episode earns 1. Malformed actions, invalid or missing calls,
wrong answers, and step-budget exhaustion earn 0. For repeated samples of a
question, a group is informative when it contains both a success and a failure.
The reports track that fraction because groups with identical binary rewards
provide no relative reward difference.

## Experiment results

The Capability Benchmark uses its own frozen dataset. Versions 1.1 through 1.3
use the same 640 task-and-seed pairs for comparison.

| Run | Intervention | Strict passes |
| --- | --- | --- |
| Original | Baseline prompt | 16 / 640 |
| [v1.1](benchmark-configs/README-v1.1.md) | Align tool descriptions with the executable interface | 72 / 640 |
| [v1.2](benchmark-configs/README-v1.2.md) | Specify the JSON output protocol | 88 / 640 |
| [v1.3](benchmark-configs/README-v1.3.md) | Add a rule for when to call tools and when to answer | 73 / 640 |

[v1.4](benchmark-configs/README-v1.4.md) isolates one action after the tool
results are available. In the prompt-compatible subset, adding a worked
example raised strict passes from **0/80 to 45/80**, while comparisons and
sums remained at **0/32**. This diagnostic used synthetic development states.
See the [full report](research-log/evidence/capability-v1.4/report.md) for
representative trajectories and limitations.

The versioned run guides above show the current module paths. The research
journal preserves historical commands and identifies the source revisions used.
