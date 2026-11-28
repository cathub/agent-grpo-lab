"""Compatibility entry point for the frozen Capability v1 scorer."""

from .experiments.qwen.qwen_fewshot_experiment import EXAMPLE, main

__all__ = ["EXAMPLE", "main"]

if __name__ == "__main__":
    main()
