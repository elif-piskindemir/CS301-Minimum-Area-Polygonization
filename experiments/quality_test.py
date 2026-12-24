import argparse
import csv
import importlib
import json
import random

from math import isclose
from pathlib import Path
from statistics import mean, median

from src.brute_force import brute_force
from src.generator import generate_points
from src.geometry import double_area, is_simple_polygon


def validate_solution(points, result):
    """Validate the polygon and recompute its area."""

    claimed_area = None

    if isinstance(result, tuple) and len(result) == 2:
        polygon, claimed_area = result
    else:
        polygon = result

    polygon = [tuple(p) for p in polygon]

    if len(polygon) != len(points) or set(polygon) != set(points):
        raise ValueError("Polygon must use every input point exactly once.")

    if not is_simple_polygon(polygon):
        raise ValueError("Returned polygon is not simple.")

    area2 = double_area(polygon)

    if claimed_area is not None and not isclose(
        claimed_area, area2 / 2, rel_tol=1e-12, abs_tol=1e-9
    ):
        raise ValueError("Incorrect reported area.")

    return polygon, area2


def run_quality_test(
    algorithm,
    input_sizes=(3, 4, 5, 6, 7, 8),
    trials=20,
    seed=42,
    output_dir="results"
):
    if trials < 1 or not input_sizes or any(n < 3 for n in input_sizes):
        raise ValueError("Invalid test parameters.")

    rng = random.Random(seed)

    raw = []
    summary = []

    for n in input_sizes:
        ratios = []

        for trial in range(1, trials + 1):

            instance_seed = rng.randrange(2**32)
            points = generate_points(n, seed=instance_seed)

            optimal_polygon, optimal2 = validate_solution(
                points, brute_force(points)
            )

            heuristic_polygon, heuristic2 = validate_solution(
                points, algorithm(points.copy())
            )

            if heuristic2 < optimal2:
                raise AssertionError(
                    "Heuristic area is smaller than the optimum."
                )

            ratio = heuristic2 / optimal2
            ratios.append(ratio)

            raw.append({
                "input_size": n,
                "trial": trial,
                "seed": instance_seed,
                "optimal_area": optimal2 / 2,
                "heuristic_area": heuristic2 / 2,
                "area_ratio": ratio,
                "relative_gap_pct": 100 * (ratio - 1),
                "is_optimal": int(heuristic2 == optimal2),
                "points": json.dumps(points),
                "optimal_polygon": json.dumps(optimal_polygon),
                "heuristic_polygon": json.dumps(heuristic_polygon)
            })

        summary.append({
            "input_size": n,
            "trials": trials,
            "mean_ratio": mean(ratios),
            "median_ratio": median(ratios),
            "min_ratio": min(ratios),
            "max_ratio": max(ratios),
            "mean_gap_pct": 100 * (mean(ratios) - 1),
            "optimal_rate_pct": (
                100 * sum(r == 1 for r in ratios) / trials
            )
        })

        print(
            f"n={n}: mean ratio={mean(ratios):.4f}, "
            f"max={max(ratios):.4f}"
        )

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    for filename, rows in [
        ("quality_raw.csv", raw),
        ("quality_results.csv", summary)
    ]:
        with (output_dir / filename).open(
            "w", newline="", encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(
                file, fieldnames=list(rows[0])
            )
            writer.writeheader()
            writer.writerows(rows)

    return raw, summary


def plot_quality(summary, output_dir="results"):
    import matplotlib.pyplot as plt

    summary = sorted(summary, key=lambda row: row["input_size"])
    sizes = [row["input_size"] for row in summary]

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.plot(
        sizes,
        [r["mean_ratio"] for r in summary],
        "o-",
        label="Mean ratio"
    )

    ax.plot(
        sizes,
        [r["max_ratio"] for r in summary],
        "s--",
        label="Worst observed ratio"
    )

    ax.axhline(1, color="gray", linestyle=":", label="Optimal")

    ax.set(
        xlabel="Input size (n)",
        ylabel="Heuristic area / optimal area",
        title="Heuristic Solution Quality"
    )

    ax.set_xticks(sizes)
    ax.grid(alpha=0.3)
    ax.legend()

    fig.tight_layout()

    plot_dir = Path(output_dir) / "plots"
    plot_dir.mkdir(parents=True, exist_ok=True)

    fig.savefig(plot_dir / "quality_ratio.png", dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--algorithm", default="src.heuristic:heuristic"
    )
    parser.add_argument(
        "--sizes", type=int, nargs="+",
        default=[3, 4, 5, 6, 7, 8]
    )
    parser.add_argument("--trials", type=int, default=20)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output-dir", default="results")
    parser.add_argument("--no-plot", action="store_true")

    args = parser.parse_args()

    module, name = args.algorithm.split(":", 1)

    try:
        algorithm = getattr(importlib.import_module(module), name)
    except (ImportError, AttributeError) as error:
        parser.error(
            f"Cannot load {args.algorithm}: {error}. "
            "Integrate the heuristic first."
        )

    _, summary = run_quality_test(
        algorithm,
        args.sizes,
        args.trials,
        args.seed,
        args.output_dir
    )

    if not args.no_plot:
        plot_quality(summary, args.output_dir)