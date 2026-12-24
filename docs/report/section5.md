## 5. Experimental Analysis of the Performance

### 5.1 Experimental Method

We evaluated the performance of the heuristic algorithm using randomly generated point sets ranging from 10 to 1,000 points.

For each input size from 10 to 500, we performed 60 measurements. For 1,000 points, we performed 30 measurements. A total of 390 measurements were included in the final analysis.

The execution time was measured using Python's `time.perf_counter()` function. The time required to generate the input points was excluded from the measurements.

The heuristic algorithm was tested with its default parameters: alpha = 1/90, maximum iterations = 10, and candidate limit = 256.

### 5.2 Statistical Analysis

For each input size, we calculated the mean execution time, sample standard deviation, and a 90% confidence interval using Student's t-distribution.

The confidence interval is expressed as:

[a − b, a + b]

where a is the mean execution time and b is the margin of error.

The relative margin of error (b/a) was calculated to determine whether the confidence intervals were sufficiently narrow.

### 5.3 Experimental Results

| Input Size | Trials | Mean Time (s) | 90% Confidence Interval (s) | b/a |
|---:|---:|---:|---:|---:|
| 10 | 60 | 0.001385 | [0.001275, 0.001494] | 0.0791 |
| 25 | 60 | 0.027941 | [0.025994, 0.029888] | 0.0697 |
| 50 | 60 | 0.019033 | [0.018482, 0.019585] | 0.0290 |
| 100 | 60 | 0.064395 | [0.062920, 0.065871] | 0.0229 |
| 250 | 60 | 0.397767 | [0.389426, 0.406108] | 0.0210 |
| 500 | 60 | 1.410827 | [1.377917, 1.443738] | 0.0233 |
| 1000 | 30 | 4.220715 | [4.073971, 4.367458] | 0.0348 |

All input sizes satisfied the required condition of b/a < 0.1.

The execution time generally increased with the input size. However, the mean execution time for 25 points was higher than that for 50 points. The number of operations performed during greedy insertion and local search depends on the point distribution and polygon structure. These factors may explain the difference, although their individual effects were not measured.

The algorithm processed 1,000 points in approximately 4.22 seconds on average.

### 5.4 Regression Analysis

We used a power-law model to estimate the relationship between input size and execution time:

T(n) = cnᵏ

After taking the logarithm of both sides, we applied linear regression:

log T(n) = log c + k log n

The estimated parameters were:

- c = 4.8081 × 10⁻⁵
- k = 1.6399
- R² = 0.9634

The resulting runtime model was:

T(n) = 4.8081 × 10⁻⁵ × n¹·⁶³⁹⁹

![Runtime analysis](../../results/plots/runtime_loglog.png)

*Figure: Measured execution times, 90% confidence intervals, and fitted runtime model.*

The R² value indicates that the model fits the logarithmic measurements well. The estimated exponent suggests subquadratic runtime growth within the tested input range. However, this experimental result does not establish the theoretical worst-case time complexity of the algorithm.
