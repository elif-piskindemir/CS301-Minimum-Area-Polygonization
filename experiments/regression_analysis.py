
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def analyze_runtime(
    input_path="results/performance_results.csv",
    output_dir="results"
):
    data = pd.read_csv(input_path)
    data = data.sort_values("input_size")

    sizes = data["input_size"].to_numpy(dtype=float)
    times = data["mean_time"].to_numpy(dtype=float)
    margins = data["margin_of_error"].to_numpy(dtype=float)

    if len(np.unique(sizes)) < 3:
        raise ValueError("At least three input sizes are required.")

    if np.any(sizes <= 0) or np.any(times <= 0):
        raise ValueError("Input sizes and times must be positive.")

    log_sizes = np.log(sizes)
    log_times = np.log(times)

    regression = linregress(log_sizes, log_times)

    k = regression.slope
    c = np.exp(regression.intercept)
    r_squared = regression.rvalue ** 2

    fitted_sizes = np.geomspace(
        sizes.min(), sizes.max(), 200
    )
    fitted_times = c * fitted_sizes ** k

    output_dir = Path(output_dir)
    plot_dir = output_dir / "plots"
    plot_dir.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.errorbar(
        sizes,
        times,
        yerr=margins,
        fmt="o",
        capsize=4,
        label="Measured Runtime"
    )

    ax.plot(
        fitted_sizes,
        fitted_times,
        label=f"T(n) = {c:.3e} * n^{k:.3f}"
    )

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Input Size (n)")
    ax.set_ylabel("Execution Time (seconds)")
    ax.set_title("Heuristic Algorithm Runtime")
    ax.grid(alpha=0.3)
    ax.legend()

    fig.tight_layout()
    fig.savefig(
        plot_dir / "runtime_loglog.png",
        dpi=300
    )
    plt.close(fig)

    results = {
        "coefficient": c,
        "exponent": k,
        "r_squared": r_squared
    }

    pd.DataFrame([results]).to_csv(
        output_dir / "regression_results.csv",
        index=False
    )

    print(f"Runtime model: T(n) = {c:.6e} * n^{k:.4f}")
    print(f"R-squared: {r_squared:.4f}")

    return results


if __name__ == "__main__":
    analyze_runtime()
