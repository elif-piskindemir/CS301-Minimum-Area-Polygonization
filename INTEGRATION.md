# Member 2 integration

Copy the `src/`, `tests/` and `docs/` contents into the existing repository, preserving paths. These are new files; do not remove any other files. Main branch's performance test already imports `from src.heuristic import heuristic`, so no experiment changes are required.

Public interface:

    from src.heuristic import heuristic
    polygon, area = heuristic(points)

The polygon is a list of coordinate tuples, with implicit closure (no repeated first point). The area is a float. The expected input is a list of distinct integer (x,y) tuples as returned by `src.generator.generate_points`.
Optional parameters: `alpha=1/90, max_iterations=10, candidate_limit=256`.
The private `_heuristic_geometry.py` avoids conflicting with Member 1's future `geometry.py`; align shared geometry interfaces after their implementation lands.

Test from the repository root:

    python -m pytest tests/test_heuristic.py -v

Or with standard library only:

    python -m unittest discover -s tests -p test_heuristic.py -v

Member 3 can run the existing benchmark:

    python -m experiments.performance_test --sizes 10 25 50 100 250 500 --trials 30

Member 1 can use the returned area to compare against the exact optimum (heuristic area / optimal area for minimization). The ratio is empirical, not a proven bound.
The source is independently written, inspired by arXiv:2106.14728, not copied from poLYG.

The remote repository was inspected but not modified. Review files before committing them into your own branch.
