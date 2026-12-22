
import random
from math import gcd


def generate_points(n, seed=None, coordinate_limit=1000000):
    if n < 3:
        raise ValueError("At least 3 points are required.")

    if coordinate_limit < 1:
        raise ValueError("Coordinate limit must be positive.")

    rng = random.Random(seed)
    points = []
    used_points = set()

    while len(points) < n:
        for _ in range(1000):
            candidate = (
                rng.randint(0, coordinate_limit),
                rng.randint(0, coordinate_limit)
            )

            if candidate in used_points:
                continue

            directions = set()
            valid = True

            for x, y in points:
                dx = x - candidate[0]
                dy = y - candidate[1]

                divisor = gcd(dx, dy)
                dx //= divisor
                dy //= divisor

                if dx < 0 or (dx == 0 and dy < 0):
                    dx = -dx
                    dy = -dy

                direction = (dx, dy)

                if direction in directions:
                    valid = False
                    break

                directions.add(direction)

            if valid:
                points.append(candidate)
                used_points.add(candidate)
                break
        else:
            raise RuntimeError("Could not generate enough valid points.")

    return points


if __name__ == "__main__":
    points = generate_points(10, seed=42)

    for point in points:
        print(point)
