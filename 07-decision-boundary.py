"""Decision boundary. Plot failure probability against failure consequence. Use contours for expected net benefit in reais, show the zero contour, and handle p=0 without dividing by zero.

Equal Means, Unequal Risks | 07 December 2026 | Augusto Juan Stein Teixeira
Run python 07-decision-boundary.py with numpy==2.3.5 and matplotlib==3.10.8.

Synthetic, single 8-hour shift. At most one failure incurs a fixed loss in BRL.
Immediate intervention costs BRL 2,000 and eliminates that risk for the shift.
All other costs are equal. Choose the lower expected cost, with ties explicit.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter, StrMethodFormatter

PREVENT = 2000


def benefit(p, loss):
    """Expected cost of running minus expected cost of intervening, in BRL."""
    return p * loss - PREVENT


def break_even(p):
    """No finite failure consequence offsets prevention at zero risk."""
    if not 0 <= p <= 1:
        raise ValueError("Probability must be in [0, 1]")
    return PREVENT / p if p else float("inf")


def main():
    assert np.isinf(break_even(0))
    assert benefit(0, 30000) == -2000
    for p, loss in [(0.10, 20000), (0.25, 8000), (1, 2000)]:
        assert break_even(p) == loss
        assert benefit(p, loss) == 0
        assert benefit(p, loss - 1) < 0 < benefit(p, loss + 1)
        print(f"{p:.0%} risk | break-even BRL {loss:,}")

    risk = np.linspace(0, 0.5, 501)
    cost = np.linspace(0, 30000, 601)
    net = benefit(risk[None, :], cost[:, None])
    fig, ax = plt.subplots(figsize=(9, 6), layout="constrained")
    ax.contourf(risk, cost, net, levels=[-2000, 0, 13000],
                colors=["#fcebd8", "#d6f2ee"])
    lines = ax.contour(risk, cost, net, levels=[-1000, 1000, 3000, 6000, 10000],
                       colors="#426079", linewidths=1)
    ax.clabel(lines, fmt="%d", fontsize=9,
              manual=[(.08,12500),(.20,15000),(.25,20000),(.40,20000),(.46,26100)])
    zero = ax.contour(risk, cost, net, levels=[0], colors="#122940", linewidths=2.5)
    ax.clabel(zero, fmt="Break-even (0)", manual=[(0.16, 12500)])
    ax.scatter([0.10, 0.25], [20000, 8000], color="#122940", zorder=5)
    ax.text(.32, 26500, "Intervene", weight="bold")
    ax.text(.04, 1800, "Continue", weight="bold")
    ax.xaxis.set_major_formatter(PercentFormatter(1))
    ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    ax.set(xlabel="Failure probability over 8 hours", ylabel="Failure consequence (BRL)",
           title="Expected net benefit of prevention (BRL per shift)")
    fig.savefig("07-decision-boundary.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    main()
