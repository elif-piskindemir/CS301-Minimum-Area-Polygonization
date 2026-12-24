"""Greedy insertion for minimum-area polygonization."""
from math import dist, isfinite

from ._heuristic_geometry import (
    angular_polygon, area2, cross, edges, normalize_points, orient,
    valid_changed_edges,
)


def greedy_polygon(points, alpha=1/90):
    """Return a valid polygon using every point once.

    Inspired by Crombez et al. (2021), Sections 2.1 and 2.3.
    Unlike the paper's global candidate search, process one point at a time
    and select the lowest-cost valid edge. Fall back to angular sorting if
    the chosen point cannot be inserted.
    """
    pts = normalize_points(points)
    if not isfinite(alpha) or alpha < 0:
        raise ValueError("alpha must be finite and nonnegative.")
    p = min(pts)
    q = min((v for v in pts if v != p), key=lambda v: (dist(p, v), v))
    r = min((v for v in pts if orient(p, q, v) != 0),
            key=lambda v: (dist(p, v) + dist(q, v), v))
    polygon = [p, q, r]
    if area2(polygon) < 0:
        polygon.reverse()

    # Area scales quadratically and length linearly; rescale the penalty.
    span = dist((min(x for x, y in pts), min(y for x, y in pts)),
                (max(x for x, y in pts), max(y for x, y in pts)))
    penalty = alpha * span
    remaining = sorted(set(pts) - set(polygon),
                       key=lambda v: (dist(p, v), v))
    current_area2 = area2(polygon)

    for v in remaining:
        es = list(edges(polygon))
        candidates = []
        for i, (a, b) in enumerate(es):
            delta = cross(a, v) + cross(v, b) - cross(a, b)
            if current_area2 + delta <= 0:
                continue
            cost = delta / 2 + penalty * (dist(a, v) + dist(v, b) - dist(a, b))
            candidates.append((cost, i, delta))

        for _, i, delta in sorted(candidates):
            a, b = es[i]
            if valid_changed_edges([(a, v), (v, b)], es[:i] + es[i+1:]):
                polygon.insert(i + 1, v)
                current_area2 += delta
                break
        else:
            return angular_polygon(pts)

    return polygon
