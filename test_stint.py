"""Timed race fuel worksheet. Python 3.8+, standard library only."""
from fractions import Fraction
from math import ceil
from unittest import TestCase


def plan(minutes, seconds, litres, reserve=1, tank=60):
    """Return race laps, starting fuel target and minimum top-up (litres).
    Clock expiry at the line ends the race. No automatic extra or formation lap.
    """
    time, pace, burn, spare, capacity = (Fraction(str(x)) for x in
                                         (minutes, seconds, litres, reserve, tank))
    if min(time, pace, burn, capacity) <= 0 or spare < 0:
        raise ValueError("Use positive inputs and non-negative reserve laps.")
    laps = ceil(60 * time / pace)
    target = ceil((laps + spare) * burn * 10) / 10
    return laps, target, round(max(0, target - float(capacity)), 1)


class StintTests(TestCase):
    def test_boundary(self):
        self.assertEqual(plan(30, 90, 2.6), (20, 54.6, 0))
        self.assertEqual(plan(30, 89, 2.6), (21, 57.2, 0))

    def test_capacity(self):
        self.assertEqual(plan(60, 100, 2.4, 1, 80), (36, 88.8, 8.8))

    def test_round_once(self):
        self.assertEqual(plan(30, 90, 2.601, 0), (20, 52.1, 0))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            plan(30, 0, 2.6)


if __name__ == "__main__":
    for pace in (88, 89, 90, 91, 92):
        laps, target, extra = plan(30, pace, 2.6, 1, 55)
        print(f"{pace}s  {laps} laps  {target:.1f} L required  {extra:.1f} L short")
