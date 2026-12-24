import tempfile
import unittest
from pathlib import Path

from experiments.quality_test import (
    run_quality_test,
    validate_solution
)
from src.brute_force import brute_force


class QualityHarnessTests(unittest.TestCase):

    def test_pipeline_with_exact_solver_as_control(self):

        with tempfile.TemporaryDirectory() as directory:

            raw, summary = run_quality_test(
                brute_force,
                [3, 4, 5],
                2,
                output_dir=directory
            )

            self.assertEqual(len(raw), 6)

            self.assertTrue(
                all(row["area_ratio"] == 1 for row in raw)
            )

            self.assertTrue(
                all(row["mean_ratio"] == 1 for row in summary)
            )

            self.assertTrue(
                (Path(directory) / "quality_raw.csv").is_file()
            )

            self.assertTrue(
                (Path(directory) / "quality_results.csv").is_file()
            )

    def test_valid_nonoptimal_example(self):

        points = [
            (0, 0), (6, 0), (6, 6), (0, 6), (2, 1)
        ]

        polygon = [points[i] for i in [0, 4, 1, 2, 3]]

        _, candidate2 = validate_solution(
            points, (polygon, 33)
        )

        _, optimal2 = validate_solution(
            points, brute_force(points)
        )

        self.assertAlmostEqual(
            candidate2 / optimal2, 33 / 21
        )

    def test_invalid_polygon_and_area(self):

        p = [(0, 0), (3, 0), (3, 3), (0, 3)]

        for result in [
            p[:3],
            [p[0], p[2], p[1], p[3]],
            (p, 100)
        ]:
            with self.assertRaises(ValueError):
                validate_solution(p, result)


if __name__ == "__main__":
    unittest.main()