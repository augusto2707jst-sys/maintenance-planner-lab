"""How much risk can a 100-hour mean conceal?

Fixed-mean distributions. Generate the second support point from p. Check the
mean exactly. Reject any configuration where the implied lifetime exceeds the
selected engineering bound. Include the boundary case p = 100/199, b = 200.

Synthetic lifetimes in hours. The first outcome is 1 h with probability p.
Solving p + (1-p)b = 100 gives b = (100-p)/(1-p).
Run: python 02-fixed-mean.py
"""
from fractions import Fraction

def second_lifetime(p, maximum_hours=None):
    if not 0 <= p < 1:
        raise ValueError("Probability must lie in [0, 1).")
    b = (100 - p) / (1 - p)
    if maximum_hours is not None and b > maximum_hours:
        raise ValueError("Second lifetime exceeds the engineering bound.")
    return b

if __name__ == "__main__":
    limit = Fraction(100, 199)
    for p in [Fraction(0), Fraction(49, 100), limit, Fraction(9, 10)]:
        b = second_lifetime(p)
        assert p + (1 - p) * b == 100
        print(f"First-hour risk {p}, second lifetime {b} h")
    assert second_lifetime(limit, 200) == 200
    assert second_lifetime(Fraction(9, 10)) == 991
    try:
        second_lifetime(limit + Fraction(1, 10000), 200)
    except ValueError:
        pass
    else:
        raise AssertionError("Risk above the boundary should be rejected")
