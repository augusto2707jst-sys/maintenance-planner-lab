r"""Hand-calculated Kaplan–Meier fixture. Use failures at hours 2 and 4, a censoring at 3, and administrative censoring of the remaining three at 6. Expected survival after the two failures: \(5/6\) and \(5/8\)."""

from fractions import Fraction

# Six synthetic components enter service at hour zero. Censoring is independent
# of failure time. Each pair gives observed hours and whether failure occurred.
rows = [(2, True), (3, False), (4, True)] + [(6, False)] * 3
at_risk = len(rows)
survival = Fraction(1)
curve = {}
for hour in sorted({time for time, _ in rows}):
    failures = rows.count((hour, True))
    censored = rows.count((hour, False))
    survival *= Fraction(at_risk - failures, at_risk)
    curve[hour] = survival
    print(f"{hour} h: at risk={at_risk}, failures={failures}, "
          f"censored={censored}, estimated survival={survival}")
    at_risk -= failures + censored

assert at_risk == 0
assert curve == {2: Fraction(5, 6), 3: Fraction(5, 6),
                 4: Fraction(5, 8), 6: Fraction(5, 8)}
