
import numpy as np
from scipy import stats


def calculate_statistics(times, confidence=0.90):
    times = np.asarray(times, dtype=float)

    if len(times) < 2:
        raise ValueError("At least two measurements are required.")

    if np.any(~np.isfinite(times)) or np.any(times < 0):
        raise ValueError("Invalid runtime measurements.")

    sample_size = len(times)
    mean = np.mean(times)
    std = np.std(times, ddof=1)

    t_value = stats.t.ppf(
        (1 + confidence) / 2,
        df=sample_size - 1
    )

    margin = t_value * std / np.sqrt(sample_size)

    lower_bound = mean - margin
    upper_bound = mean + margin

    relative_margin = margin / mean if mean > 0 else float("inf")

    return {
        "trials": sample_size,
        "mean_time": float(mean),
        "std_time": float(std),
        "confidence_level": confidence,
        "ci_lower": float(lower_bound),
        "ci_upper": float(upper_bound),
        "margin_of_error": float(margin),
        "b_over_a": float(relative_margin),
        "meets_requirement": bool(relative_margin < 0.1)
    }

