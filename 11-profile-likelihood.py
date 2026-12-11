"""What can eight failures tell us about wear-out?

*Profile-likelihood experiment.* Publish eight synthetic failure ages, the candidate-shape grid, the fitted scale at each point and the relative log-likelihood. Any interval derived from an asymptotic cutoff should be labelled as approximate.

Run with Python 3: python 11-profile-likelihood.py
Output is CSV on stdout. The fitted maximum and checks are reported on stderr.
Assume independent, complete lifetimes from one two-parameter Weibull
population with zero location. Ages and scale are in operating hours.
Shape and log-likelihood differences are dimensionless.
"""
import math
import sys

AGES = (12, 26, 45, 58, 80, 95, 121, 163)
LOG_AGES = tuple(map(math.log, AGES))
N = len(AGES)


def fit_scale(shape):
    # Setting the scale score to zero gives scale**shape = mean(age**shape).
    return (sum(age**shape for age in AGES) / N) ** (1 / shape)


def log_likelihood(shape, scale):
    return sum(math.log(shape / scale) + (shape - 1) * math.log(age / scale)
               - (age / scale)**shape for age in AGES)


def profile_score(shape):
    weights = [age**shape for age in AGES]
    weighted_log_age = sum(w * x for w, x in zip(weights, LOG_AGES)) / sum(weights)
    return 1 / shape + sum(LOG_AGES) / N - weighted_log_age


def main():
    # The score per observation decreases strictly: its derivative is
    # -1/shape**2 minus the weighted variance of log(age).
    low, high = 0.1, 6.0
    assert profile_score(low) > 0 > profile_score(high)
    for _ in range(60):
        mid = (low + high) / 2
        if profile_score(mid) > 0:
            low = mid
        else:
            high = mid
    best = (low + high) / 2
    peak = log_likelihood(best, fit_scale(best))
    assert abs(profile_score(best)) < 1e-12
    assert math.isclose(fit_scale(1), sum(AGES) / N)
    print("shape,scale_hours,relative_log_likelihood")
    for index in range(4, 121):
        shape = index / 20
        scale = fit_scale(shape)
        delta = log_likelihood(shape, scale) - peak
        assert delta <= 1e-10
        assert math.isclose(sum((age / scale)**shape for age in AGES), N)
        print(f"{shape:.2f},{scale:.8f},{delta:.8f}")
    delta_one = log_likelihood(1, fit_scale(1)) - peak
    print(f"MLE shape={best:.6f}, scale={fit_scale(best):.6f} h; "
          f"shape 1 relative likelihood={math.exp(delta_one):.6f}", file=sys.stderr)


if __name__ == "__main__":
    main()
