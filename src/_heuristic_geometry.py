"""Private geometry helpers for the heuristic; no dependency on brute force."""
from functools import cmp_to_key
from math import isfinite
from numbers import Integral


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def orient(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def area2(polygon):
    """Signed twice-area (exact for Python integer coordinates)."""
    return sum(cross(a, b) for a, b in edges(polygon))


def polygon_area(polygon):
    return abs(area2(polygon)) / 2


def edges(polygon):
    return zip(polygon, polygon[1:] + polygon[:1])


def normalize_points(points):
    pts = []
    for point in points:
        x, y = point
        x = int(x) if isinstance(x, Integral) else float(x)
        y = int(y) if isinstance(y, Integral) else float(y)
        if not (isfinite(x) and isfinite(y)):
            raise ValueError("Coordinates must be finite.")
        pts.append((x, y))
    if len(pts) < 3 or len(set(pts)) != len(pts):
        raise ValueError("At least three distinct points are required.")
    if all(orient(pts[0], pts[1], q) == 0 for q in pts[2:]):
        raise ValueError("All-collinear points cannot form a positive-area polygon.")
    return pts


def on_segment(a, b, p):
    return (orient(a, b, p) == 0
            and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
            and min(a[1], b[1]) <= p[1] <= max(a[1], b[1]))


def conflicting_edges(a, b, c, d):
    """True for intersections other than a single shared endpoint."""
    if (max(a[0], b[0]) < min(c[0], d[0])
            or max(c[0], d[0]) < min(a[0], b[0])
            or max(a[1], b[1]) < min(c[1], d[1])
            or max(c[1], d[1]) < min(a[1], b[1])):
        return False
    if (a == c and b == d) or (a == d and b == c):
        return True
    if a == c or a == d or b == c or b == d:
        s = a if a == c or a == d else b
        u = b if a == s else a
        v = d if c == s else c
        # Adjacent collinear edges are valid only if they do not overlap.
        return (orient(s, u, v) == 0
                and (u[0]-s[0])*(v[0]-s[0]) + (u[1]-s[1])*(v[1]-s[1]) > 0)
    o1, o2, o3, o4 = orient(a, b, c), orient(a, b, d), orient(c, d, a), orient(c, d, b)
    if ((o1 > 0 > o2 or o2 > 0 > o1)
            and (o3 > 0 > o4 or o4 > 0 > o3)):
        return True
    return ((o1 == 0 and on_segment(a, b, c)) or (o2 == 0 and on_segment(a, b, d))
            or (o3 == 0 and on_segment(c, d, a)) or (o4 == 0 and on_segment(c, d, b)))


def valid_changed_edges(new_edges, kept_edges):
    """Assumes kept edges already belong to a simple polygon."""
    for i, (a, b) in enumerate(new_edges):
        if a == b:
            return False
        for c, d in kept_edges:
            if conflicting_edges(a, b, c, d):
                return False
        for c, d in new_edges[:i]:
            if conflicting_edges(a, b, c, d):
                return False
    return True


def is_simple_polygon(polygon):
    polygon = list(polygon)
    if len(polygon) < 3 or len(set(polygon)) != len(polygon) or area2(polygon) == 0:
        return False
    es = list(edges(polygon))
    return all(not conflicting_edges(a, b, c, d)
               for i, (a, b) in enumerate(es) for c, d in es[:i])


def angular_polygon(points):
    """Guaranteed polygonization for distinct, non-all-collinear exact points.

    Sort rays about the extreme leftmost-lowest pivot, with the final ray
    traversed far-to-near so that the closing edge does not overlap it.
    """
    pivot = min(points)
    rest = [p for p in points if p != pivot]

    def dist2(p):
        return (p[0] - pivot[0])**2 + (p[1] - pivot[1])**2

    def compare(a, b):
        o = orient(pivot, a, b)
        if o:
            return -1 if o > 0 else 1
        return (dist2(a) > dist2(b)) - (dist2(a) < dist2(b))

    rest.sort(key=cmp_to_key(compare))
    k = len(rest) - 1
    while k > 0 and orient(pivot, rest[k-1], rest[-1]) == 0:
        k -= 1
    rest[k:] = reversed(rest[k:])
    result = [pivot] + rest
    if area2(result) < 0:
        result.reverse()
    return result
