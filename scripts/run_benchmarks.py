#!/usr/bin/env python3
"""
run_benchmarks.py

This script orchestrates the execution of the IoT IDS benchmark.  It can
run a small smoke test (for continuous integration) or the full suite of
experiments across multiple datasets, models and evaluation splits.  Results
are written to JSON under `results/metrics/` and plots under
`results/figures/`.

The actual evaluation logic resides in `src/bench/` and `src/eval/`.  See
those modules for details on metrics and splits.

Example usage:

```bash
python scripts/run_benchmarks.py --smoke
python scripts/run_benchmarks.py --all
```
"""
import argparse
import json
from pathlib import Path
import random
import numpy as np

def run_smoke_test(results_dir: Path) -> None:
    """Run a minimal benchmark to verify that the pipeline is functional.

    This placeholder function generates a synthetic result with random
    metrics.  Replace it with actual evaluation once the model and data
    modules are implemented.
    """
    print("[SMOKE] Running a synthetic smoke test...")
    results_dir.mkdir(parents=True, exist_ok=True)
    metrics = {
        "dataset": "synthetic_smoke",
        "model": "dummy",
        "roc_auc": random.uniform(0.5, 1.0),
        "pr_auc": random.uniform(0.5, 1.0),
        "f1_macro": random.uniform(0.3, 1.0),
        "latency_ms": random.uniform(1.0, 10.0)
    }
    out_file = results_dir / "smoke_test.json"
    with out_file.open("w") as f:
        json.dump(metrics, f, indent=2)
    print(f"[SMOKE] Results written to {out_file}")


def run_full_benchmark(results_dir: Path) -> None:
    """Run the full benchmark across all datasets and models.

    This function is a placeholder.  It should load processed datasets,
    instantiate baseline models, run evaluations for each split and write
    metrics to JSON files.  For now it produces a dummy result.
    """
    print("[BENCH] Running full benchmark (placeholder)...")
    results_dir.mkdir(parents=True, exist_ok=True)
    dummy_results = {
        "dataset": "placeholder",
        "model": "placeholder_model",
        "roc_auc": 0.0,
        "pr_auc": 0.0,
        "f1_macro": 0.0,
        "latency_ms": 0.0
    }
    out_file = results_dir / "placeholder.json"
    with out_file.open("w") as f:
        json.dump(dummy_results, f, indent=2)
    print(f"[BENCH] Placeholder results written to {out_file}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run IoT IDS benchmarks")
    parser.add_argument("--all", action="store_true", help="Run the full benchmark suite")
    parser.add_argument("--smoke", action="store_true", help="Run a minimal smoke test")
    parser.add_argument("--out", default="results/metrics", help="Directory to store result JSON files")
    args = parser.parse_args()
    results_dir = Path(args.out)
    if args.smoke:
        run_smoke_test(results_dir)
    if args.all:
        run_full_benchmark(results_dir)
    if not args.smoke and not args.all:
        parser.error("Please specify --smoke or --all")


if __name__ == "__main__":
    main()