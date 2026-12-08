"""Administrative censoring. Store one row per bearing with `observed_hours` and `event_observed`. Verify the 250 h failure-only mean and the 400 h lower bound on the eventual cohort mean."""

from typing import NamedTuple
from fractions import Fraction


class Bearing(NamedTuple):
    observed_hours: int
    event_observed: bool


# Synthetic cohort. All ten start at zero and run continuously until first
# failure or a common, preselected cutoff. No replacements or early withdrawals.
# An event at the cutoff counts as observed. Each survivor's lifetime exceeds
# its exposure, so summing exposures gives a lower bound on total lifetime.
CUTOFF_H = 500
ROWS = (
    Bearing(100, True), Bearing(200, True),
    Bearing(300, True), Bearing(400, True),
    Bearing(500, False), Bearing(500, False),
    Bearing(500, False), Bearing(500, False),
    Bearing(500, False), Bearing(500, False),
)


def main():
    assert len(ROWS) == 10
    assert all(0 < h <= CUTOFF_H and (event or h == CUTOFF_H)
               for h, event in ROWS)
    failures = [h for h, event in ROWS if event]
    survivors = [h for h, event in ROWS if not event]
    exposure = sum(row.observed_hours for row in ROWS)
    failure_mean = Fraction(sum(failures), len(failures))
    lower_bound = Fraction(exposure, len(ROWS))

    assert len(failures) == 4 and len(survivors) == 6
    assert sum(failures) == 1000 and sum(survivors) == 3000
    # Independent check by counting bearings running in each 100 h interval.
    assert exposure == 100 * (10 + 9 + 8 + 7 + 6) == 4000
    assert failure_mean == 250 and lower_bound == 400
    print(f"Failure-only mean: {failure_mean} h")
    print(f"Total exposure: {exposure} bearing-hours")
    print(f"Lower bound on eventual cohort mean: {lower_bound} h")


if __name__ == "__main__":
    main()
