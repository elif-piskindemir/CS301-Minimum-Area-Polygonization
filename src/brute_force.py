from itertools import permutations
from src.geometry import double_area, is_simple_polygon


def brute_force(points):
    points = [tuple(p) for p in points]
    n = len(points)

    if n < 3 or len(set(points)) != n:
        raise ValueError("At least 3 distinct points are required.")

    best_polygon = None
    best_area2 = None

    # Fix the first point to avoid cyclic duplicates.
    first = points[0]

    for order in permutations(range(1, n)):

        # Avoid checking the reversed version of the same polygon.
        if order[0] > order[-1]:
            continue

        polygon = [first] + [points[i] for i in order]

        # Skip invalid polygons.
        if not is_simple_polygon(polygon):
            continue

        area2 = double_area(polygon)

        # Update the best solution.
        if best_area2 is None or area2 < best_area2:
            best_polygon = polygon
            best_area2 = area2

    if best_polygon is None:
        raise ValueError("No simple nonzero-area polygon exists.")

    return best_polygon, best_area2 / 2