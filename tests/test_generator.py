
import pytest
from itertools import combinations
from src.generator import generate_points


def test_point_count():
    points = generate_points(100, seed=42)
    assert len(points) == 100


def test_unique_points():
    points = generate_points(100, seed=42)
    assert len(set(points)) == 100


def test_reproducibility():
    first = generate_points(20, seed=42)
    second = generate_points(20, seed=42)

    assert first == second


def test_coordinate_range():
    points = generate_points(100, seed=42)

    for x, y in points:
        assert 0 <= x <= 1000000
        assert 0 <= y <= 1000000


def test_no_collinear_points():
    points = generate_points(30, seed=42)

    for a, b, c in combinations(points, 3):
        cross_product = (
            (b[0] - a[0]) * (c[1] - a[1])
            - (b[1] - a[1]) * (c[0] - a[0])
        )

        assert cross_product != 0


def test_invalid_input():
    with pytest.raises(ValueError):
        generate_points(2)
