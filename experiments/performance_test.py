
import argparse
import random
import time
from pathlib import Path

import pandas as pd

from src.generator import generate_points
from experiments.statistical_analysis import calculate_statistics


def run_performance_test(
    algorithm,
    input_sizes,
    trials=30,
    seed=42,
    output_dir="results"
):
    raw_results = []
    summary_results = []

    rng = random.Random(seed)

    for n in input_sizes:
        execution_times = []

        print(f"\nTesting input size: {n}")

        for trial in range(trials):
            instance_seed = rng.randrange(2**32)

            points = generate_points(
                n,
                seed=instance_seed
            )

            start_time = time.perf_counter()

            algorithm(points)

            end_time = time.perf_counter()

            elapsed_time = end_time - start_time
            execution_times.append(elapsed_time)

            raw_results.append({
                "input_size": n,
                "trial": trial + 1,
                "seed": instance_seed,
                "execution_time": elapsed_time
            })

        statistics = calculate_statistics(execution_times)

        summary_results.append({
            "input_size": n,
            **statistics
        })

        print(f"Mean time: {statistics['mean_time']:.8f} s")
        print(f"b/a: {statistics['b_over_a']:.4f}")
        print(f"Requirement met: {statistics['meets_requirement']}")

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    raw_df = pd.DataFrame(raw_results)
    summary_df = pd.DataFrame(summary_results)

    raw_df.to_csv(
        output_dir / "performance_raw.csv",
        index=False
    )

    summary_df.to_csv(
        output_dir / "performance_results.csv",
        index=False
    )

    return raw_df, summary_df

if __name__ == "__main__":
    from src.heuristic import heuristic

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--sizes",
        nargs="+",
        type=int,
        default=[10, 25, 50, 100, 250, 500]
    )

    parser.add_argument("--trials", type=int, default=30)

    args = parser.parse_args()

    run_performance_test(
        heuristic,
        input_sizes=args.sizes,
        trials=args.trials
    )