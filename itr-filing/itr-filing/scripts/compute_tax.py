#!/usr/bin/env python3
"""
Income tax calculator — Income-tax Act, 2025 (AY 2026-27).

Handles slab tax, s156 rebate with marginal relief, surcharge with marginal
relief, and 4% cess, for both the new regime (s202) and the old regime.

Capital gains taxed at special rates (s196/197/198) are kept separate from
slab income, because they are: they don't get the s156 rebate, they don't get
Chapter VIII deductions, and their surcharge is capped at 15%.

Usage:
  python3 compute_tax.py --regime new --total-income 1450000
  python3 compute_tax.py --regime old --total-income 1450000 --age 65
  python3 compute_tax.py --compare --gross-salary 1800000 \
      --deductions-80c 150000 --home-loan-interest 200000
  python3 compute_tax.py --regime new --total-income 900000 \
      --stcg-equity 200000 --ltcg-equity 300000
"""

import argparse

CESS = 0.04

NEW_SLABS = [
    (400000, 0.00),
    (800000, 0.05),
    (1200000, 0.10),
    (1600000, 0.15),
    (2000000, 0.20),
    (2400000, 0.25),
    (float("inf"), 0.30),
]

OLD_SLABS_BASE = [
    (250000, 0.00),
    (500000, 0.05),
    (1000000, 0.20),
    (float("inf"), 0.30),
]

STCG_EQUITY_RATE = 0.20      # s196
LTCG_RATE = 0.125            # s197 / s198
LTCG_EQUITY_EXEMPTION = 125000  # s198(2)(a)

SURCHARGE_BANDS = [
    (5000000, 0.00),
    (10000000, 0.10),
    (20000000, 0.15),
    (50000000, 0.25),
    (float("inf"), 0.37),
]
SURCHARGE_CAP_NEW = 0.25     # new regime caps at 25%
SURCHARGE_CAP_SPECIAL = 0.15  # capital gains / dividends cap


def old_slabs(age):
    """Senior citizens get a higher basic exemption."""
    slabs = list(OLD_SLABS_BASE)
    if age >= 80:
        slabs[0] = (500000, 0.00)
        slabs = [s for s in slabs if s[0] > 500000 or s[1] == 0.00]
        slabs = [(500000, 0.00), (1000000, 0.20), (float("inf"), 0.30)]
    elif age >= 60:
        slabs[0] = (300000, 0.00)
    return slabs


def slab_tax(income, slabs):
    tax, lower = 0.0, 0.0
    for upper, rate in slabs:
        if income > lower:
            tax += (min(income, upper) - lower) * rate
            lower = upper
        else:
            break
    return tax


def basic_exemption(regime, age):
    if regime == "new":
        return 400000
    return 500000 if age >= 80 else (300000 if age >= 60 else 250000)


def rebate(regime, slab_income, tax_on_slab):
    """s156. Old: 12,500 up to 5L. New: 60,000 up to 12L, with marginal relief."""
    if regime == "old":
        return min(tax_on_slab, 12500.0) if slab_income <= 500000 else 0.0

    if slab_income <= 1200000:
        return min(tax_on_slab, 60000.0)
    # s156(2)(b) marginal relief: tax cannot exceed income above 12L
    excess = slab_income - 1200000
    if tax_on_slab > excess:
        return tax_on_slab - excess
    return 0.0


def surcharge(regime, total_income, tax_normal, tax_special):
    """Surcharge with the new-regime 25% cap and the 15% cap on special-rate income."""
    rate = 0.0
    for threshold, r in SURCHARGE_BANDS:
        if total_income <= threshold:
            rate = r
            break

    if rate == 0.0:
        return 0.0, 0.0

    normal_rate = min(rate, SURCHARGE_CAP_NEW) if regime == "new" else rate
    special_rate = min(rate, SURCHARGE_CAP_SPECIAL)

    sur = tax_normal * normal_rate + tax_special * special_rate

    # Marginal relief: (tax + surcharge) increase cannot exceed the income
    # increase above the threshold.
    prev = 0.0
    for threshold, _ in SURCHARGE_BANDS:
        if total_income > threshold:
            prev = threshold
        else:
            break
    if prev > 0:
        base_tax = tax_normal + tax_special
        excess_income = total_income - prev
        if base_tax + sur - excess_income > base_tax:
            # cap surcharge so total doesn't exceed threshold-tax + excess income
            sur = min(sur, max(0.0, excess_income))
    return sur, rate


def compute(regime, slab_income, age=35, stcg_equity=0, ltcg_equity=0, ltcg_other=0):
    exemption = basic_exemption(regime, age)
    slabs = NEW_SLABS if regime == "new" else old_slabs(age)

    # s196(2)/197(2)/198(3): a resident individual whose non-CG income falls
    # short of the basic exemption absorbs the shortfall against capital gains.
    shortfall = max(0.0, exemption - slab_income) if slab_income < exemption else 0.0
    stcg_t, ltcg_e_t, ltcg_o_t = stcg_equity, ltcg_equity, ltcg_other
    if shortfall > 0:
        absorb = min(shortfall, stcg_t)
        stcg_t -= absorb
        shortfall -= absorb
    if shortfall > 0:
        absorb = min(shortfall, ltcg_o_t)
        ltcg_o_t -= absorb
        shortfall -= absorb
    if shortfall > 0:
        absorb = min(shortfall, ltcg_e_t)
        ltcg_e_t -= absorb

    tax_slab = slab_tax(slab_income, slabs)
    reb = rebate(regime, slab_income, tax_slab)
    tax_slab_net = tax_slab - reb

    tax_stcg = stcg_t * STCG_EQUITY_RATE
    tax_ltcg_e = max(0.0, ltcg_e_t - LTCG_EQUITY_EXEMPTION) * LTCG_RATE
    tax_ltcg_o = ltcg_o_t * LTCG_RATE
    tax_special = tax_stcg + tax_ltcg_e + tax_ltcg_o

    total_income = slab_income + stcg_equity + ltcg_equity + ltcg_other
    sur, sur_rate = surcharge(regime, total_income, tax_slab_net, tax_special)

    subtotal = tax_slab_net + tax_special + sur
    cess = subtotal * CESS
    total = subtotal + cess

    return {
        "regime": regime,
        "slab_income": slab_income,
        "total_income": total_income,
        "tax_on_slab": tax_slab,
        "rebate_s156": reb,
        "tax_stcg_s196": tax_stcg,
        "tax_ltcg_equity_s198": tax_ltcg_e,
        "tax_ltcg_other_s197": tax_ltcg_o,
        "surcharge": sur,
        "surcharge_rate": sur_rate,
        "cess_4pct": cess,
        "total_tax": round(total),
    }


def show(r):
    print(f"\n  {'NEW REGIME (s202)' if r['regime']=='new' else 'OLD REGIME'}")
    print(f"  {'-'*46}")
    print(f"  Slab income                  {r['slab_income']:>14,.0f}")
    if r["total_income"] != r["slab_income"]:
        print(f"  Total income (incl. CG)      {r['total_income']:>14,.0f}")
    print(f"  Tax on slab income           {r['tax_on_slab']:>14,.0f}")
    if r["rebate_s156"]:
        print(f"  Less: rebate u/s 156         {-r['rebate_s156']:>14,.0f}")
    for k, label in [
        ("tax_stcg_s196", "Tax on STCG @20% (s196)"),
        ("tax_ltcg_equity_s198", "Tax on LTCG equity (s198)"),
        ("tax_ltcg_other_s197", "Tax on LTCG other (s197)"),
    ]:
        if r[k]:
            print(f"  {label:<28} {r[k]:>14,.0f}")
    if r["surcharge"]:
        label = f"Surcharge @{r['surcharge_rate']*100:.0f}%"
        print(f"  {label:<28} {r['surcharge']:>14,.0f}")
    print(f"  Health & education cess @4%  {r['cess_4pct']:>14,.0f}")
    print(f"  {'-'*46}")
    print(f"  TOTAL TAX                    {r['total_tax']:>14,.0f}")


def main():
    p = argparse.ArgumentParser(description="ITR tax calculator (Act 2025)")
    p.add_argument("--regime", choices=["new", "old"])
    p.add_argument("--compare", action="store_true",
                   help="compute both regimes and recommend")
    p.add_argument("--total-income", type=float, default=0,
                   help="slab-rate total income (after deductions)")
    p.add_argument("--gross-salary", type=float, default=0,
                   help="gross salary, for --compare (standard deduction applied)")
    p.add_argument("--other-income", type=float, default=0)
    p.add_argument("--deductions-80c", type=float, default=0,
                   help="s123 deduction, capped at 1,50,000 (old regime only)")
    p.add_argument("--deductions-80d", type=float, default=0,
                   help="s126 health insurance (old regime only)")
    p.add_argument("--nps-80ccd1b", type=float, default=0,
                   help="s124(3), capped at 50,000 (old regime only)")
    p.add_argument("--home-loan-interest", type=float, default=0,
                   help="s22, self-occupied, capped at 2,00,000 (old regime only)")
    p.add_argument("--hra-exempt", type=float, default=0,
                   help="HRA exemption (old regime only)")
    p.add_argument("--stcg-equity", type=float, default=0)
    p.add_argument("--ltcg-equity", type=float, default=0)
    p.add_argument("--ltcg-other", type=float, default=0)
    p.add_argument("--age", type=int, default=35)
    a = p.parse_args()

    cg = dict(stcg_equity=a.stcg_equity, ltcg_equity=a.ltcg_equity,
              ltcg_other=a.ltcg_other)

    if a.compare:
        if a.gross_salary:
            new_income = max(0.0, a.gross_salary - 75000) + a.other_income
            old_income = (
                max(0.0, a.gross_salary - 50000 - a.hra_exempt)
                + a.other_income
                - min(a.deductions_80c, 150000)
                - a.deductions_80d
                - min(a.nps_80ccd1b, 50000)
                - min(a.home_loan_interest, 200000)
            )
            old_income = max(0.0, old_income)
        else:
            new_income = a.total_income
            old_income = a.total_income

        rn = compute("new", new_income, a.age, **cg)
        ro = compute("old", old_income, a.age, **cg)
        show(rn)
        show(ro)

        diff = ro["total_tax"] - rn["total_tax"]
        print()
        if diff > 0:
            print(f"  => NEW regime is cheaper by Rs {diff:,.0f}")
        elif diff < 0:
            print(f"  => OLD regime is cheaper by Rs {-diff:,.0f}")
        else:
            print("  => Identical under both regimes.")
        print("\n  Note: the new regime is the DEFAULT (s202(1)). Opting into the old")
        print("  regime requires an affirmative election under s202(4). If the taxpayer")
        print("  has business income, that election can be reversed only once, ever.\n")
    else:
        if not a.regime:
            p.error("specify --regime new|old, or use --compare")
        show(compute(a.regime, a.total_income, a.age, **cg))
        print()


if __name__ == "__main__":
    main()
