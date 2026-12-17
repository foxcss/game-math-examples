"""Offline game planning examples. Run with Python 3.8 or later."""
import argparse
from fractions import Fraction
from math import ceil


def portal(x, z):
    """Return a Nether block and its lower Overworld corner."""
    nx, nz = x // 8, z // 8
    return (nx, nz), (8 * nx, 8 * nz)


def furnaces(rate, belts=1):
    """Stone and steel furnace counts for unmodified iron smelting."""
    if rate < 0 or belts < 1:
        raise ValueError("Use a nonnegative rate and at least one belt.")
    # Round each independent line separately. Spare output cannot switch belts.
    seconds_per_plate = Fraction(16, 5)
    load = Fraction(str(rate)) * seconds_per_plate
    return ceil(load) * belts, ceil(load / 2) * belts


def plan(goal, cash, payout, expenses, minutes):
    """Return (whole runs, elapsed minutes) or None for an unreachable goal."""
    if min(goal, cash, payout, expenses) < 0 or minutes <= 0:
        raise ValueError("Amounts must be nonnegative and trip time positive.")
    remaining = max(0, goal - cash)
    if not remaining:
        return 0, 0
    profit = payout - expenses
    if profit <= 0:
        return None
    runs = (remaining + profit - 1) // profit
    return runs, runs * minutes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="example")
    p = sub.add_parser("portal", help="Convert Overworld block coordinates")
    p.add_argument("x", type=int)
    p.add_argument("z", type=int)
    f = sub.add_parser("iron", help="Plan independent belts of iron plates")
    f.add_argument("rate", type=Fraction, help="Plates per second per belt")
    f.add_argument("--belts", type=int, default=1)
    r = sub.add_parser("route", help="Compare full trips in whole minutes")
    r.add_argument("goal", type=int)
    r.add_argument("cash", type=int)
    r.add_argument("--a", type=int, nargs=3, metavar=("PAYOUT", "COST", "TIME"),
                   default=(1000, 150, 5))
    r.add_argument("--b", type=int, nargs=3, metavar=("PAYOUT", "COST", "TIME"),
                   default=(1600, 200, 10))
    args = parser.parse_args()
    try:
        if args.example == "portal":
            target, corner = portal(args.x, args.z)
            print("Nether:", target, "Overworld anchor:", corner)
        elif args.example == "iron":
            stone, steel = furnaces(args.rate, args.belts)
            print(f"Stone: {stone} | Steel: {steel}")
        elif args.example == "route":
            for label, trip in (("A", args.a), ("B", args.b)):
                result = plan(args.goal, args.cash, *trip)
                print(label, "unreachable" if result is None else
                      f"{result[0]} {'run' if result[0] == 1 else 'runs'} in {result[1]} min")
        else:
            parser.print_help()
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
