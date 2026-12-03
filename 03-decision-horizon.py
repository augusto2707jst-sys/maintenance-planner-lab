"""A maintenance ranking expires when the horizon changes.

Crossing failure curves. Evaluate both cumulative distributions at 8 h and
24 h. Test hours 2 and 10 explicitly using the convention "failure at or
before the horizon."

Synthetic remaining lifetimes in operating hours. The failure cost is equal
for both components. Each has two possible failure ages, represented below.
Run: python 03-decision-horizon.py
"""
from fractions import Fraction

lifetimes = {
    "A": [(2, Fraction(1, 5)), (100, Fraction(4, 5))],
    "B": [(10, Fraction(3, 5)), (100, Fraction(2, 5))],
}


def failure_risk(component, horizon_hours):
    return sum(p for hour, p in lifetimes[component] if hour <= horizon_hours)


if __name__ == "__main__":
    for outcomes in lifetimes.values():
        assert sum(p for _, p in outcomes) == 1
    for hour, expected in [(1, (0, 0)), (2, (20, 0)), (8, (20, 0)),
                           (10, (20, 60)), (24, (20, 60)), (100, (100, 100))]:
        a, b = (100 * failure_risk(name, hour) for name in ("A", "B"))
        assert (a, b) == expected
        print(f"{hour} h: A {a}%, B {b}%")
