"""When does age change the priority order?

Age-ordering tests. Fix scale at 1,000 h and horizon at 8 h. For shapes
0.7, 1 and 2, assert the predicted ordering for ages 200 and 800 h.
Label plots in operating hours.

Synthetic lifetimes follow a two-parameter Weibull model with zero location.
Within each comparison, components differ only in surviving operating age.
They operate continuously without intervention over the next shift.
Run: python 05-age-ordering.py
Optional plot: install matplotlib, then run python 05-age-ordering.py --plot
"""

import argparse
import math

SCALE_H = 1000
SHIFT_H = 8
SHAPES = (0.7, 1, 2)


def shift_risk(age_h, shape):
    """P(T <= age + shift | T > age) from the cumulative hazard increment."""
    end_hazard = ((age_h + SHIFT_H) / SCALE_H) ** shape
    start_hazard = (age_h / SCALE_H) ** shape
    return -math.expm1(-(end_hazard - start_hazard))


def check_ordering():
    print("Shape   Risk at 200 h   Risk at 800 h")
    for shape in SHAPES:
        young, old = (shift_risk(age, shape) for age in (200, 800))
        for age, risk in ((200, young), (800, old)):
            survival_now = math.exp(-((age / SCALE_H) ** shape))
            survival_end = math.exp(-(((age + SHIFT_H) / SCALE_H) ** shape))
            assert math.isclose(risk, 1 - survival_end / survival_now, abs_tol=1e-14)
        if shape == 1:
            assert math.isclose(young, old, abs_tol=1e-14)
            assert math.isclose(old, -math.expm1(-SHIFT_H / SCALE_H))
        elif shape < 1:
            assert young > old
        else:
            assert young < old
        print(f"{shape:5g}   {young:13.5%}   {old:13.5%}")


def plot_risk():
    import matplotlib.pyplot as plt

    ages = range(200, 801)
    fig, ax = plt.subplots()
    for shape in SHAPES:
        ax.plot(ages, [100 * shift_risk(age, shape) for age in ages],
                label=f"Shape {shape:g}")
    ax.set(xlabel="Surviving age (operating hours)",
           ylabel="Conditional failure probability in next 8 operating hours (%)")
    ax.legend()
    fig.tight_layout()
    fig.savefig("05-age-ordering.png")
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compare synthetic Weibull survivors.")
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    check_ordering()
    if args.plot:
        plot_risk()
