"""The next eight hours of an 800-hour-old component

*Conditional risk.* Implement `failure_probability(age_h, horizon_h, shape, scale_h)`.
Evaluate the change in cumulative hazard using `-expm1(-delta_hazard)` for the final probability.
Test zero horizon and the exponential special case.

Synthetic example. Operating age, forecast horizon and scale are in hours;
shape is dimensionless. Assume a two-parameter Weibull lifetime, continuous
operation, known parameters and survival to the stated age without renewal.
Run with Python 3: python 04-conditional-risk.py
"""

from math import exp, expm1, isclose, isfinite, log1p


def failure_probability(age_h, horizon_h, shape, scale_h):
    """Return P(T <= age + horizon | T > age) for a Weibull lifetime."""
    if not all(isfinite(x) for x in (age_h, horizon_h, shape, scale_h)):
        raise ValueError("Inputs must be finite.")
    if min(age_h, horizon_h) < 0 or min(shape, scale_h) <= 0:
        raise ValueError("Age and horizon must be nonnegative; shape and scale must be positive.")
    if horizon_h == 0:
        return 0.0
    if shape == 1:
        delta_hazard = horizon_h / scale_h
    elif age_h == 0:
        delta_hazard = (horizon_h / scale_h) ** shape
    else:
        # H(a+h)-H(a) = H(a) * ((1+h/a)**shape - 1).
        delta_hazard = (age_h / scale_h) ** shape * expm1(shape * log1p(horizon_h / age_h))
    return -expm1(-delta_hazard)


if __name__ == "__main__":
    aged = failure_probability(800, 8, 2, 1000)
    new = failure_probability(0, 8, 2, 1000)
    # For shape 2, the increments are (808^2 - 800^2)/1000^2 and 8^2/1000^2.
    assert isclose(aged, 1 - exp(-12864 / 1000000), rel_tol=1e-12)
    assert isclose(new, 1 - exp(-64 / 1000000), rel_tol=1e-12)
    for age in (0, 800, 1600):
        assert failure_probability(age, 0, 2, 1000) == 0
        assert isclose(failure_probability(age, 8, 1, 1000), 1 - exp(-0.008))
    print(f"Next 8 operating hours at age 800 h: {aged:.6%}")
    print(f"First 8 operating hours: {new:.6%}")
    print(f"Conditional risk ratio (aged / new): {aged / new:.2f}")
