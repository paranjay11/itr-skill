# Portal schedules — orienting from a screenshot

The e-filing portal (incometax.gov.in) organises the return into schedules. This file lets you identify which schedule a screenshot shows, and what each field wants.

When you get a screenshot: **name the schedule first**, list the fields in the order they appear, then give a rupee figure and a derivation for each. If you can't identify the schedule with confidence, ask — a wrong guess produces confidently wrong numbers in the user's actual return.

## Schedule S — Salary

| Field on screen | What goes in it |
|---|---|
| Gross Salary — 17(1) | Basic + DA + bonus + all allowances, before any exemption. **Form 16 Part B, row 1(a).** (Portal still uses old-Act "17(1)" labels; new-Act equivalent is s16.) |
| Value of perquisites — 17(2) | Company car, accommodation, ESOP perquisite, etc. Form 16 Part B, row 1(b). |
| Profits in lieu of salary — 17(3) | Termination compensation, etc. Row 1(c). |
| Less: allowances exempt u/s 10 | HRA, LTA, etc. **Zero in the new regime** — s202(2)(a) disallows Schedule III Sl. 8, 12, 13. |
| Net Salary | Gross − exempt allowances |
| Less: Deductions u/s 16 | Standard deduction (**₹75,000** new / **₹50,000** old, s19(1) Table Sl. 2) + professional tax (old regime only — disallowed in new by s202(2)(a)(iv)) |
| **Income chargeable under the head Salaries** | The result. This flows to the main computation. |

If the user has multiple employers, the portal asks for each separately. Add them; don't apply the standard deduction twice — it's a single ₹75,000 across all employment.

## Schedule HP — House Property

Per property. First asks: **self-occupied / let-out / deemed let-out**.

| Field | What goes in it |
|---|---|
| Gross rent received/receivable | Actual rent for the year. **Zero for self-occupied.** |
| Less: Municipal taxes paid | Only taxes *actually paid* during the year |
| Annual Value | Gross rent − municipal taxes. Zero for self-occupied. |
| Less: 30% of Annual Value | s22(1)(a). Automatic — no receipts needed. Zero if annual value is zero. |
| Less: Interest on borrowed capital | s22(1)(b). **Capped at ₹2,00,000 for self-occupied** (s22(2)(a)). Uncapped for let-out. **Zero in the new regime for self-occupied** (s202(2)(a)(v)). |
| Arrears/unrealised rent received | s23 — less a 30% deduction |
| **Income from house property** | Can be negative (a loss) for a let-out property |
| Co-owner details, PAN of tenant | If applicable |

A self-occupied property with a home loan produces a **loss** of up to ₹2,00,000 in the old regime. In the new regime that loss is simply unavailable — and even for a let-out property, s202(2)(b)(ii) bars setting the loss off against salary. This is very often the deciding factor in the regime comparison.

## Schedule CG — Capital Gains

Split into short-term and long-term, then by asset class. The portal is fussy here.

**Short-term, s196 (equity, STT paid):**
| Field | What goes in it |
|---|---|
| Full value of consideration | Total sale proceeds |
| Cost of acquisition | Purchase price |
| Cost of improvement | Usually zero for shares |
| Expenditure on transfer | Brokerage, STT is *not* deductible |
| **STCG** | Taxed at **20%** |

**Long-term, s198 (equity, STT paid):**
| Field | What goes in it |
|---|---|
| Full value of consideration | Sale proceeds |
| Cost of acquisition | Purchase price — note the grandfathering rule for shares held before 31 Jan 2018 |
| **LTCG** | Taxed at **12.5%** on the amount **exceeding ₹1,25,000** |

**Long-term, s197 (property, unlisted shares, gold):**
| Field | What goes in it |
|---|---|
| Full value of consideration | Sale price, or stamp duty value if higher (s78) |
| Cost of acquisition | Purchase price; **indexed** if claiming the s197(3) grandfathering route |
| Cost of improvement | With receipts |
| Deduction claimed u/s 82/85/86 etc. | Reinvestment exemptions |
| **LTCG** | 12.5% — but for property acquired before **23 Jul 2024**, compute both ways per s197(3) and use the lower |

The broker's capital gains statement usually maps directly onto these fields. Ask for it rather than reconstructing from contract notes.

## Schedule OS — Other Sources

| Field | What goes in it |
|---|---|
| Interest from savings bank | From the bank certificate. Deduction comes later, in Schedule VI-A (s153). |
| Interest from deposits (FD/RD) | Fully taxable at slab rate |
| Interest from income tax refund | Yes, this is taxable |
| Dividend income | Fully taxable at slab rate now |
| Any other income | Gifts over ₹50,000 from non-relatives, etc. |

Reconcile every line here against AIS. Interest and dividend figures are the most frequently mismatched.

## Schedule VI-A — Deductions (Chapter VIII)

**Skip this entire schedule if the user is on the new regime**, apart from the employer NPS line. s202(2)(a)(xii) disallows Chapter VIII except s124(1)/(2), s125(2), and s146.

Portal still labels these with 1961-Act numbers:

| Portal label | New section | Cap |
|---|---|---|
| 80C | s123 | ₹1,50,000 |
| 80CCD(1B) | s124(3) | ₹50,000 |
| 80CCD(2) | s124(1),(2) | 10%/14% of salary — **allowed in new regime** |
| 80D | s126 | ₹25k/₹50k per group, ₹50k overall per group |
| 80DD / 80DDB | s127 / s128 | — |
| 80E | s129 | No cap, 8 years |
| 80EE / 80EEA / 80EEB | s130 / s131 / s132 | ₹50,000 / — / — |
| 80G | s133 | 50% or 100%, with/without qualifying limit |
| 80GG | s134 | — |
| 80TTA / 80TTB | s153 | ₹10,000 / ₹50,000 (senior) |
| 80U | s154 | ₹75,000 / ₹1,25,000 |

## Schedule TDS / TCS / Taxes Paid

Mostly pre-filled from Form 26AS. **Verify against 26AS anyway** — pre-fill is not always complete, especially for TDS deducted late in the year.

| Field | Source |
|---|---|
| TDS on salary | Form 16 Part A / 26AS |
| TDS on other income | Form 16A / 26AS |
| Advance tax paid | Challan |
| Self-assessment tax | Challan |

## Part B-TI / Part B-TTI — computation summary

These are computed by the portal, not entered. Use them as a **check**: your independently computed total income and tax liability should match. If they don't, find out why before submitting — a discrepancy means either your figures or the portal's pre-fill is wrong, and it matters which.

## Schedule AL — Assets and Liabilities

Required only if total income exceeds **₹50 lakh**. Asks for cost of immovable property, jewellery, vehicles, financial assets, and liabilities.

## Schedule FA — Foreign Assets

If this schedule is in play, **stop and recommend a CA**. Errors here fall under the Black Money Act, and the penalties are severe and disproportionate to the tax involved. Don't fill it from a screenshot.
