# CS301-Minimum-Area-Polygonization
Minimum Area Polygonization
# CS301 - Minimum Area Polygonization

## Project Description

This project aims to find a simple polygon with the minimum possible area using a given set of points. We use a brute force algorithm to find the optimal solution and a heuristic algorithm to obtain a solution in a shorter time.

The algorithms will be compared in terms of running time and solution quality.

## Requirements

- Python 3.12
- NumPy
- Pandas
- SciPy
- Matplotlib
- pytest

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Running the Project

Generate random points:

```bash
python -m src.generator
```

Visualize generated points:

```bash
python -m experiments.visualization
```

Run the tests:

```bash
python -m pytest
```

After the heuristic algorithm is integrated, run the performance experiments:

```bash
python -m experiments.performance_test --sizes 10 25 50 100 250 500 --trials 30
```

Analyze the collected results:

```bash
python -m experiments.regression_analysis
```

## Project Structure

- `src/`: Algorithms and random instance generator
- `experiments/`: Experimental analysis and visualization
- `tests/`: Test cases
- `data/`: Input data
- `results/`: Experiment results and graphs
- `docs/`: Project report and presentation
