# CS301 - Minimum Area Polygonization

## Project Description

The goal of this project is to construct a simple polygon with the minimum possible area using a given set of points. We implemented an exact brute force algorithm and a heuristic algorithm to compare their running time and solution quality.

## Algorithms

- **Brute Force:** Examines possible polygonizations and returns the one with the minimum area.
- **Greedy Insertion:** Constructs an initial polygon by inserting points based on area change and edge length.
- **Local Search:** Improves the initial polygon by relocating vertices while preserving polygon validity.
- **Random Instance Generator:** Generates unique random points without collinear triples and supports reproducible experiments through random seeds.

## Requirements

- Python 3.12
- NumPy
- Pandas
- SciPy
- Matplotlib
- pytest

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Running the Project

Run the brute force and heuristic algorithms on the same input:

```python
from src.generator import generate_points
from src.brute_force import brute_force
from src.heuristic import heuristic

points = generate_points(8, seed=42)

optimal_polygon, optimal_area = brute_force(points)
heuristic_polygon, heuristic_area = heuristic(points)

print("Optimal area:", optimal_area)
print("Heuristic area:", heuristic_area)
```

Generate and visualize random point sets:

```bash
python -m experiments.visualization
```

Run all functional tests:

```bash
python -m pytest -v
```

## Experimental Analysis

Run a new performance experiment:

```bash
python -m experiments.performance_test --sizes 10 25 50 100 250 500 1000 --trials 30
```
The reported results were obtained using 60 trials per input size from 10 to 500 and 30 trials for 1,000 points.
Run the regression analysis:

```bash
python -m experiments.regression_analysis
```

Run the quality experiments:

```bash
python -m experiments.quality_test --sizes 3 4 5 6 7 8 --trials 20
```

Running these commands may overwrite the existing experimental results in the `results/` directory.

## Results

- 390 performance measurements across seven input sizes.
- All input sizes satisfied the 90% confidence interval requirement (b/a < 0.1).
- The heuristic processed 1,000 points in approximately 4.22 seconds on average.
- The experimental runtime model had an exponent of 1.6399 and an R² value of 0.9634.
- The heuristic found the optimal solution in 92.5% of 120 quality experiments.
- The mean heuristic area was 1.97% larger than the optimal area.
- All 29 tests passed after integration.

Detailed results and graphs are available in the `results/` directory.

## Project Structure

- `src/`: Algorithms, geometry functions, and random instance generator
- `experiments/`: Performance testing, quality testing, statistical analysis, and visualization
- `tests/`: Functional tests
- `results/`: Experimental data and graphs
- `docs/`: Project documentation and report sections
