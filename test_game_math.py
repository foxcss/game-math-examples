import unittest
from game_math import portal, furnaces, plan


class GameMathTests(unittest.TestCase):
    def test_negative_boundaries(self):
        self.assertEqual(portal(-241, 104), ((-31, 13), (-248, 104)))
        self.assertEqual(portal(-240, -1), ((-30, -1), (-240, -8)))

    def test_block_range(self):
        for x in range(-1024, 1025):
            _, (corner, _) = portal(x, 0)
            self.assertTrue(corner <= x < corner + 8)

    def test_iron(self):
        self.assertEqual(furnaces(15), (48, 24))
        self.assertEqual(furnaces(7.5), (24, 12))
        self.assertEqual(furnaces(1, 3), (12, 6))
        self.assertEqual(furnaces(0), (0, 0))

    def test_travel_changes_the_winner(self):
        self.assertEqual(plan(5000, 3800, 1000, 150, 5), (2, 10))
        self.assertEqual(plan(5000, 3800, 1600, 200, 10), (1, 10))
        self.assertEqual(plan(5000, 3800, 1000, 150, 7), (2, 14))
        self.assertEqual(plan(5000, 3800, 1600, 200, 12), (1, 12))

    def test_goal_and_losses(self):
        self.assertEqual(plan(50, 50, 1, 2, 1), (0, 0))
        self.assertIsNone(plan(50, 0, 1, 2, 1))
        self.assertIsNone(plan(50, 0, 1, 1, 1))

    def test_bad_inputs(self):
        with self.assertRaises(ValueError):
            furnaces(-1)
        with self.assertRaises(ValueError):
            plan(1, 0, 1, 0, 0)


if __name__ == "__main__":
    unittest.main()
