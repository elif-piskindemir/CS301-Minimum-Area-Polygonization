import unittest

from src.geometry import (
    orientation,
    on_segment,
    segments_intersect,
    double_area,
    polygon_area,
    is_simple_polygon
)


class GeometryTests(unittest.TestCase):

    def test_orientation(self):
        self.assertGreater(
            orientation((0, 0), (2, 0), (0, 2)), 0
        )
        self.assertLess(
            orientation((0, 0), (0, 2), (2, 0)), 0
        )
        self.assertEqual(
            orientation((0, 0), (2, 2), (1, 1)), 0
        )

    def test_intersections(self):
        self.assertTrue(
            segments_intersect((0, 0), (2, 2), (0, 2), (2, 0))
        )
        self.assertTrue(
            segments_intersect((0, 0), (2, 0), (2, 0), (3, 0))
        )
        self.assertTrue(
            segments_intersect((0, 0), (3, 0), (1, 0), (2, 0))
        )
        self.assertFalse(
            segments_intersect((0, 0), (1, 0), (2, 0), (3, 0))
        )
        self.assertFalse(
            on_segment((0, 0), (1, 0), (2, 0))
        )

    def test_area(self):
        square = [(0, 0), (3, 0), (3, 3), (0, 3)]

        self.assertEqual(double_area(square), 18)
        self.assertEqual(polygon_area(square), 9)
        self.assertEqual(polygon_area(square[::-1]), 9)

    def test_simplicity(self):
        self.assertTrue(
            is_simple_polygon([(0, 0), (3, 0), (1, 1), (3, 3), (0, 3)])
        )
        self.assertFalse(
            is_simple_polygon([(0, 0), (3, 3), (0, 3), (3, 0)])
        )
        self.assertFalse(
            is_simple_polygon([(0, 0), (3, 0), (1, 2), (0, 0)])
        )
        self.assertFalse(
            is_simple_polygon([(0, 0), (3, 0), (1, 0), (0, 3)])
        )
        self.assertTrue(
            is_simple_polygon([(0, 0), (1, 0), (3, 0), (3, 3), (0, 3)])
        )
        self.assertFalse(
            is_simple_polygon([(0, 0), (1, 0), (2, 0)])
        )


if __name__ == "__main__":
    unittest.main()