import unittest
from itertools import permutations

from src.brute_force import brute_force
from src.generator import generate_points
from src.geometry import is_simple_polygon, polygon_area


class BruteForceTests(unittest.TestCase):

    def test_triangle(self):
        p = [(0, 0), (3, 0), (0, 3)]
        polygon, area = brute_force(p)

        self.assertEqual(area, 4.5)
        self.assertEqual(set(polygon), set(p))

    def test_square(self):
        p = [(0, 0), (3, 3), (0, 3), (3, 0)]
        polygon, area = brute_force(p)

        self.assertEqual(area, 9)
        self.assertTrue(is_simple_polygon(polygon))

    def test_interior_point(self):
        p = [(0, 0), (6, 0), (6, 6), (0, 6), (2, 1)]
        polygon, area = brute_force(p)

        self.assertEqual(area, 21)
        self.assertEqual(set(polygon), set(p))

    def test_unsymmetrized_reference(self):
        p = generate_points(6, seed=42, coordinate_limit=100)

        expected = min(
            polygon_area(q)
            for q in permutations(p)
            if is_simple_polygon(q)
        )

        polygon, area = brute_force(p)

        self.assertTrue(is_simple_polygon(polygon))
        self.assertEqual(area, expected)

    def test_invalid_inputs(self):
        invalid_inputs = [
            [(0, 0), (1, 1)],
            [(0, 0), (1, 1), (0, 0)],
            [(0, 0), (1, 1), (2, 2)]
        ]

        for p in invalid_inputs:
            with self.subTest(p=p), self.assertRaises(ValueError):
                brute_force(p)


if __name__ == "__main__":
    unittest.main()