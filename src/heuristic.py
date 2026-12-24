"""Public API expected by experiments/performance_test.py."""
from ._heuristic_geometry import polygon_area
from .greedy import greedy_polygon
from .local_search import local_search


def heuristic(points, alpha=1/90, max_iterations=10, candidate_limit=256):
    """Return (polygon, area), where polygon is a list of (x, y) tuples.

    The starting point is not repeated at the end; the closing edge is implicit.
    The input is not modified. The result is feasible, not necessarily optimal.
    """
    initial = greedy_polygon(points, alpha=alpha)
    final = local_search(initial, max_iterations=max_iterations,
                         candidate_limit=candidate_limit)
    return final, polygon_area(final)


# Alternative name for callers using the earlier project plan.
solve_heuristic = heuristic
