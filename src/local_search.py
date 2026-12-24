"""Bounded best-improvement vertex-relocation local search."""
from heapq import nsmallest
from ._heuristic_geometry import (
    area2, cross, edges, is_simple_polygon, valid_changed_edges, conflicting_edges,
)


def local_search(polygon, max_iterations=10, candidate_limit=256):
    """Relocate one vertex at a time, accepting only simple smaller polygons."""
    if not isinstance(max_iterations, int) or max_iterations < 0:
        raise ValueError("max_iterations must be a nonnegative integer.")
    if not isinstance(candidate_limit, int) or candidate_limit < 1:
        raise ValueError("candidate_limit must be a positive integer.")
    polygon = [tuple(p) for p in polygon]
    if not is_simple_polygon(polygon):
        raise ValueError("Local search requires a simple polygon.")
    if area2(polygon) < 0:
        polygon.reverse()
    n = len(polygon)
    current = area2(polygon)
    if n == 3:
        return polygon

    for _ in range(max_iterations):
        candidates = []
        es = list(edges(polygon))
        for i, v in enumerate(polygon):
            prev, nxt = polygon[(i-1) % n], polygon[(i+1) % n]
            # Reconnecting prev to nxt must not intersect any edge that
            # survives the move. At most one conflicting edge can be removed
            # by the destination insertion.
            conflicts = []
            for j, (a, b) in enumerate(es):
                if j not in (i, (i-1) % n) and conflicting_edges(prev, nxt, a, b):
                    conflicts.append(j)
                    if len(conflicts) > 1:
                        break
            if len(conflicts) > 1:
                continue
            removal = cross(prev, nxt) - cross(prev, v) - cross(v, nxt)
            for j, a in enumerate(polygon):
                b = polygon[(j+1) % n]
                if j in (i, (i-1) % n) or (conflicts and j != conflicts[0]):
                    continue
                delta = removal + cross(a, v) + cross(v, b) - cross(a, b)
                if delta < 0 and current + delta > 0:
                    candidates.append((delta, i, j))

        # Test at most candidate_limit of the cheapest algebraic moves.
        for delta, i, j in nsmallest(candidate_limit, candidates):
            v = polygon[i]
            prev, nxt = polygon[(i-1) % n], polygon[(i+1) % n]
            a, b = es[j]
            removed = {i, (i-1) % n, j}
            kept = [e for k, e in enumerate(es) if k not in removed]
            new = [(prev, nxt), (a, v), (v, b)]
            if not valid_changed_edges(new, kept):
                continue
            candidate = polygon[:i] + polygon[i+1:]
            candidate.insert(candidate.index(a) + 1, v)
            candidate_area = area2(candidate)
            if 0 < candidate_area < current:
                polygon = candidate
                current = candidate_area
                break
        else:
            break

    return polygon
