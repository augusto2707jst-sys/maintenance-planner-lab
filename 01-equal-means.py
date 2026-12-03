"""Two components, 100 hours of expected life, one maintenance slot

Exact-arithmetic baseline. Represent B’s probabilities as Fraction(49, 100)
and Fraction(51, 100). Acceptance checks: both means equal 100 h, eight-hour
failure probabilities equal 0 and 0.49, and the expected net benefit of
replacing B equals R$2,900.

Synthetic lifetimes in operating hours. An in-shift failure costs BRL 10,000.
Preventive replacement costs BRL 2,000 and eliminates failure risk for 8 h.
Run: python 01-equal-means.py
"""
from fractions import Fraction

distributions = {
    "A": [(100, Fraction(1))],
    "B": [(1, Fraction(49, 100)), (Fraction(3317, 17), Fraction(51, 100))],
}

for name, outcomes in distributions.items():
    assert sum(p for hours, p in outcomes) == 1
    mean = sum(hours * p for hours, p in outcomes)
    risk = sum(p for hours, p in outcomes if hours <= 8)
    benefit = risk * 10_000 - 2_000
    assert mean == 100
    assert risk == {"A": 0, "B": Fraction(49, 100)}[name]
    assert benefit == {"A": -2000, "B": 2900}[name]
    print(f"{name}: mean {mean} h, shift risk {float(risk):.0%}, net benefit BRL {benefit}")
