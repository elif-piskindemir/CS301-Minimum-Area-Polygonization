"""Functional tests; runnable with either unittest or pytest."""
import random
import unittest
from unittest.mock import patch

from src.heuristic import heuristic
from src.greedy import greedy_polygon
from src.local_search import local_search
from src._heuristic_geometry import polygon_area, is_simple_polygon


class TestHeuristic(unittest.TestCase):
    def assert_valid(self, points, polygon, area):
        self.assertEqual(len(polygon), len(points))
        self.assertEqual(set(polygon), set(points))
        self.assertTrue(is_simple_polygon(polygon))
        self.assertGreater(area, 0)
        # Independent shoelace calculation.
        expected = abs(sum(
            a[0]*b[1] - b[0]*a[1]
            for a, b in zip(polygon, polygon[1:] + polygon[:1])
        )) / 2
        self.assertAlmostEqual(area, expected)

    def test_triangle(self):
        points = [(0, 0), (4, 0), (0, 3)]
        polygon, area = heuristic(points)
        self.assert_valid(points, polygon, area)
        self.assertEqual(area, 6)

    def test_square(self):
        points = [(0, 0), (4, 0), (4, 4), (0, 4)]
        polygon, area = heuristic(points)
        self.assert_valid(points, polygon, area)
        self.assertEqual(area, 16)

    def test_interior_point(self):
        points = [(0, 0), (4, 0), (4, 4), (0, 4), (2, 2)]
        polygon, area = heuristic(points)
        self.assert_valid(points, polygon, area)
        self.assertEqual(area, 12)

    def test_collinear_subsets(self):
        points = [(0, 0), (0, 2), (0, 4), (2, 0), (4, 0), (4, 4), (2, 2)]
        self.assert_valid(points, *heuristic(points))

    def test_random_instances(self):
        rng = random.Random(42)
        for n in (5, 10, 20, 50, 100):
            with self.subTest(n=n):
                points = list(dict.fromkeys((rng.randrange(10000), rng.randrange(10000))
                                            for _ in range(n)))
                initial = greedy_polygon(points)
                final, area = heuristic(points)
                self.assert_valid(points, final, area)
                self.assertLessEqual(area, polygon_area(initial))

    def test_fallback(self):
        points = [(0, 0), (0, 2), (0, 4), (2, 0), (4, 0), (4, 4), (2, 2)]
        with patch("src.greedy.valid_changed_edges", return_value=False):
            result = greedy_polygon(points)
        self.assert_valid(points, result, polygon_area(result))

    def test_local_search_strict_improvement(self):
        initial = [(0, 0), (8, 0), (8, 8), (0, 8), (3, 1)]
        result = local_search(initial)
        self.assert_valid(initial, result, polygon_area(result))
        self.assertLess(polygon_area(result), polygon_area(initial))

    def test_zero_iterations(self):
        points = [(0, 0), (8, 0), (8, 8), (0, 8), (3, 1)]
        initial = greedy_polygon(points)
        self.assertEqual(heuristic(points, max_iterations=0)[0], initial)

    def test_invalid_input(self):
        for points in ([], [(0, 0), (1, 1)], [(0, 0), (1, 1), (2, 2)],
                       [(0, 0), (1, 1), (1, 1)], [(0, 0), (1, 0), (0, float("nan"))]):
            with self.subTest(points=points), self.assertRaises(ValueError):
                heuristic(points)

    def test_determinism_and_no_mutation(self):
        points = [(0, 0), (7, 0), (0, 8), (2, 1), (3, 4)]
        original = points.copy()
        self.assertEqual(heuristic(points), heuristic(points))
        self.assertEqual(points, original)

    def test_self_intersection_rejected(self):
        with self.assertRaises(ValueError):
            local_search([(0, 0), (4, 4), (4, 0), (0, 4)])


if __name__ == "__main__":
    unittest.main()
