"""Evaluate local Qwen on the existing Level 1 training split."""
import argparse
from dataclasses import replace
from pathlib import Path
from .evaluation import EvaluationMetadata, evaluate, write_evaluation
from .qwen_agent import DEFAULT_MODEL, GenerationParameters, QwenAgent
from .scenarios import build_suite


def run(agent, output_dir, *, single_day_wording=False):
    tasks = [task.legacy for task in build_suite('train') if task.level == 1]
    dataset_version = 'day1-v1/l1-train'
    if single_day_wording:
        for index in (3, 7):
            task = tasks[index]
            tasks[index] = replace(task, prompt=task.prompt.replace(
                'from 2025-01-02 through 2025-01-02', 'on 2025-01-02 only'))
        dataset_version += '/single-day-wording-v1'
    metadata = EvaluationMetadata(agent.model_id, agent.sampling_parameters(),
                                  dataset_version, 'day1-v1')
    rollouts, summary = evaluate(tasks, agent.sample, metadata)
    write_evaluation(output_dir, rollouts, summary)
    return rollouts, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--model', default=DEFAULT_MODEL)
    parser.add_argument('--max-tokens', type=int, default=128)
    parser.add_argument('--temperature', type=float, default=0.0)
    parser.add_argument('--top-p', type=float, default=1.0)
    parser.add_argument('--seed', type=int, default=0)
    parser.add_argument('--output-dir', type=Path, default=Path('qwen-evaluation-output'))
    parser.add_argument('--single-day-wording', action='store_true',
                        help='Use explicit single-day wording for task-04 and task-08')
    args = parser.parse_args()
    if args.single_day_wording and args.output_dir == Path('qwen-evaluation-output'):
        args.output_dir = Path('qwen-level1-single-day-output')
    agent = QwenAgent(args.model, GenerationParameters(
        args.max_tokens, args.temperature, args.top_p, args.seed))
    _, summary = run(agent, args.output_dir, single_day_wording=args.single_day_wording)
    print(f"Success rate: {summary['task_success_rate']:.1%}")
    print(f"Failures: {summary['failure_category_counts']}")
    print(f'Logs: {args.output_dir}')


if __name__ == '__main__':
    main()
