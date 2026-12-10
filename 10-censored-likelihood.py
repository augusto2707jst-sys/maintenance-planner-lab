r"""Small-sample likelihood. Write the likelihood for a small sample. Show why an observed failure at \(t\) contributes the density \(f(t)\), while a right-censored observation contributes \(S(t)\), under independent censoring."""

from math import exp, isclose, prod

# Illustration using the six synthetic components from the Kaplan–Meier example.
# Independent exponential lifetimes share a constant rate (per operating hour).
# Censoring is independent and its distribution does not involve the rate.
# For an exact failure, P(t <= T < t + dt) / dt tends to f(t).
# For a component last seen running at t, the recorded event is T > t.
# That event has probability S(t). Only factors involving the rate are kept.
rows = [(2, True), (3, False), (4, True)] + [(6, False)] * 3
exposure = sum(hours for hours, _ in rows)
failures = sum(failed for _, failed in rows)
rate_hat = failures / exposure  # maximizes d*log(rate) - rate*exposure


def likelihood(rate):
    return prod((rate if failed else 1) * exp(-rate * hours)
                for hours, failed in rows)


assert (failures, exposure) == (2, 27)
assert isclose(likelihood(rate_hat), (2 / 27) ** 2 * exp(-2))
assert likelihood(rate_hat / 2) < likelihood(rate_hat) > likelihood(2 * rate_hat)
print(f"{failures} failures over {exposure} component-hours")
print(f"Estimated rate: {rate_hat:.6f} per hour")
print(f"Likelihood at estimated rate: {likelihood(rate_hat):.8f} h^-2")
