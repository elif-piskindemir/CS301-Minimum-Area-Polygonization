def orientation(a, b, c):
    """Return the signed cross product of three points."""
    return (
        (b[0] - a[0]) * (c[1] - a[1])
        - (b[1] - a[1]) * (c[0] - a[0])
    )


def on_segment(a, b, p):
    """Check whether point p lies on segment ab."""
    return (
        orientation(a, b, p) == 0
        and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
        and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
    )


def segments_intersect(a, b, c, d):
    """Check whether two line segments intersect."""
    o1 = orientation(a, b, c)
    o2 = orientation(a, b, d)
    o3 = orientation(c, d, a)
    o4 = orientation(c, d, b)

    if (
        (o1 > 0 > o2 or o2 > 0 > o1)
        and (o3 > 0 > o4 or o4 > 0 > o3)
    ):
        return True

    return (
        (o1 == 0 and on_segment(a, b, c))
        or (o2 == 0 and on_segment(a, b, d))
        or (o3 == 0 and on_segment(c, d, a))
        or (o4 == 0 and on_segment(c, d, b))
    )


def signed_double_area(polygon):
    """Calculate the signed doubled area using the shoelace formula."""
    return sum(
        a[0] * b[1] - a[1] * b[0]
        for a, b in zip(
            polygon, polygon[1:] + polygon[:1]
        )
    )


def double_area(polygon):
    """Calculate twice the unsigned polygon area."""
    return abs(signed_double_area(polygon))


def polygon_area(polygon):
    """Calculate the unsigned polygon area."""
    return double_area(polygon) / 2


def is_simple_polygon(polygon):
    """Check whether a polygon is simple."""
    n = len(polygon)

    if n < 3 or len(set(map(tuple, polygon))) != n:
        return False

    # Check overlapping adjacent edges.
    for i in range(n):
        a = polygon[i - 1]
        b = polygon[i]
        c = polygon[(i + 1) % n]

        if orientation(a, b, c) == 0 and (
            on_segment(a, b, c)
            or on_segment(b, c, a)
        ):
            return False

    # Check intersections between non-adjacent edges.
    for i in range(n):
        a = polygon[i]
        b = polygon[(i + 1) % n]

        for j in range(i + 2, n):
            if i == 0 and j == n - 1:
                continue

            c = polygon[j]
            d = polygon[(j + 1) % n]

            if segments_intersect(a, b, c, d):
                return False

    return double_area(polygon) > 0