r"""A replacement part can carry risk of its own

Break-even intervention cost. Compute \((p_\text{keep}-p_\text{replace})C_f-C_p-C_d\). Test the base case at +R$100, the downtime case at −R$50, and equality at the break-even point.
"""

from fractions import Fraction

# Synthetic one-shift model. Each option incurs at most one failure,
# with the same loss in BRL. Replacement and extra downtime costs are
# certain, separate BRL amounts. Minimize expected cost over this shift.
P_KEEP = Fraction(25, 100)
P_REPLACE = Fraction(4, 100)
FAILURE = 10_000
INSTALL = 2_000


def net_benefit(downtime=0, replacement_risk=P_REPLACE):
    """Expected savings in BRL from replacing instead of keeping."""
    keep = P_KEEP * FAILURE
    replace = INSTALL + downtime + replacement_risk * FAILURE
    return keep - replace


if __name__ == "__main__":
    avoided_loss = (P_KEEP - P_REPLACE) * FAILURE
    limit = avoided_loss - INSTALL
    assert avoided_loss == 2100 and limit == 100
    for downtime, expected in [(0, 100), (150, -50), (limit, 0)]:
        benefit = net_benefit(downtime)
        assert benefit == avoided_loss - INSTALL - downtime == expected
        print(f"Downtime cost (BRL): {downtime}, net benefit (BRL): {benefit}")
    assert net_benefit(replacement_risk=0) == 500
    print(f"Break-even total intervention cost (BRL): {avoided_loss}")
