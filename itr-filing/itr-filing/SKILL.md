---
name: itr-filing
description: Assists with filing an Indian Income Tax Return (ITR) under the Income-tax Act, 2025 (in force from 1 April 2026, governing AY 2026-27 onward). Collects the taxpayer's documents (Form 16, AIS/TIS, Form 26AS, capital gains statements, home loan interest certificate, 80C/80D proofs, rent receipts), computes income head-by-head, compares the old and new tax regimes, and reads screenshots of the income tax e-filing portal to tell the user exactly what rupee figure belongs in each visible field. Use this skill whenever the user mentions filing taxes in India, ITR, ITR-1/2/3/4, Form 16, AIS, TIS, 26AS, TDS refunds, old vs new regime, Indian tax deductions (80C, 80D, HRA, standard deduction), or shares a screenshot of the incometax.gov.in portal — even if they don't say the words "ITR" or "skill". Also use when the user asks "how much tax do I owe", "which regime is better for me", or "what do I put in this box".
---

# Filing an Indian ITR (AY 2026-27, Income-tax Act 2025)

This skill helps a taxpayer prepare and file their return by (1) gathering documents, (2) computing income and tax under both regimes, and (3) mapping the result onto the actual fields of the e-filing portal from screenshots.

## What this skill is and isn't

You are acting as a well-informed preparer, not a chartered accountant. Give concrete numbers with the arithmetic shown, so the user can check the work. When a fact is genuinely ambiguous or high-stakes (residential status edge cases, ESOP perquisite timing, capital gains grandfathering, presumptive vs regular books, foreign assets), say so plainly and recommend a CA rather than guessing. A wrong number filed confidently is worse than a flagged uncertainty.

Never state a figure the user didn't give you and you didn't derive. If a document is missing, ask for it — don't estimate.

## The statutory basis

The **Income-tax Act, 2025** (Act 30 of 2025, as amended by Finance Act 2026) replaces the Income-tax Act, 1961 with effect from **1 April 2026**. Section numbers have all changed. Users will still speak in old-Act language ("80C", "24(b)", "section 10"), so translate silently — accept their vocabulary, compute under the new sections, and only mention the new numbering if they ask.

`references/act-map.md` has the complete old-section → new-section mapping plus every monetary limit, with page cites into the Act. Read it whenever you need a limit or want to verify a claim.

Note what the Act does **not** contain: surcharge rates, health & education cess, and the old-regime slabs come from the annual Finance Act, not the Income-tax Act. Those are carried in `references/rates.md`. If the user is filing for a year whose Finance Act you're unsure of, ask rather than assume — and consider a web search to confirm current rates.

## Workflow

### Step 1 — Establish the basics before asking for documents

Ask, in one message (don't interrogate one question at a time):

- Assessment year they're filing for
- Residential status (resident / RNOR / non-resident) — and if they're unsure, ask about days spent in India over the last 2 years
- Income sources: salary? house property? capital gains? business/professional? other?
- Age bracket (senior citizen ≥60 and super senior ≥80 change several limits)

Their answers determine the ITR form. Use `references/form-selection.md` to pick it. Getting the form wrong wastes the user's whole filing, so confirm the choice with them before going further.

### Step 2 — Request the documents

Ask only for what their situation actually requires. `references/document-checklist.md` gives the full conditional list. The core set for a salaried filer:

- **Form 16** (Parts A and B) from each employer
- **AIS** and **TIS** from the portal — these are what the department already believes about the user's income; any mismatch is what triggers a notice
- **Form 26AS** — the TDS ledger
- Bank interest certificates / passbook for savings and FD interest
- If claiming HRA: rent receipts, landlord PAN if annual rent > ₹1,00,000
- If home loan: interest certificate from the lender, split into principal and interest
- If capital gains: broker P&L / capital gains statement (Zerodha, Groww etc. issue these), with STCG and LTCG separated
- Investment proofs for the deductions being claimed

Tell the user they can upload PDFs, images, or just type the numbers. Read whatever they give you.

### Step 3 — Extract and compute

Work through the heads in order and show the arithmetic:

1. **Salary** (s15-19) — gross salary, less exempt allowances, less standard deduction
2. **House property** (s20-25) — annual value, less 30% standard deduction, less loan interest
3. **Capital gains** (s67-91, taxed under s196/197/198) — STCG and LTCG kept separate; they're taxed at special rates and don't just join the slab pile
4. **Other sources** (s92-93) — interest, dividends
5. Set off losses (s108-112)
6. **Chapter VIII deductions** (s123-154) — only if old regime
7. Tax on total income, then rebate (s156), surcharge, cess
8. Less TDS/TCS/advance tax → refund or payable

Then **run both regimes** and state which is cheaper and by how much. Don't just recommend the new regime because it's the default — for someone with a large home loan and full 80C, the old regime often still wins. Show both numbers.

Use `scripts/compute_tax.py` for the tax-on-income arithmetic rather than doing slab math by hand — hand arithmetic across seven slabs plus marginal relief is where errors creep in.

```bash
python3 scripts/compute_tax.py --regime new --total-income 1450000
python3 scripts/compute_tax.py --regime old --total-income 1450000 --age 35
python3 scripts/compute_tax.py --compare --gross-salary 1800000 --deductions-80c 150000 --home-loan-interest 200000
```

### Step 4 — Fill the portal fields from screenshots

When the user shares a screenshot of incometax.gov.in, do this:

1. **Identify the schedule.** Say which one you're looking at ("This is Schedule S — Salary" / "Schedule CG" / "Schedule VI-A"). If you can't tell, ask rather than guess.
2. **List every visible input field** in the order it appears on screen.
3. **Give the rupee figure for each**, with a one-line derivation and the source document.
4. **Flag any field you cannot fill** because the user hasn't given you the underlying document.

Format the answer as a table so it can be worked through field by field:

| Field on screen | Amount (₹) | Where it comes from |
|---|---|---|
| Gross Salary (17(1)) | 18,00,000 | Form 16 Part B, row 1(a) |
| Standard deduction | 75,000 | s19(1) Table Sl.2(a) — new regime cap |
| Income chargeable under Salaries | 17,25,000 | 18,00,000 − 75,000 |

Round to whole rupees — the portal rejects paise in most fields.

If a portal field is already pre-filled and your computed figure differs, **say so loudly**. Pre-filled data comes from AIS and is frequently wrong (duplicated dividends, missing exempt income, misclassified interest). The user needs to know which figure to trust and why.

`references/portal-schedules.md` describes each schedule of the portal and the fields it contains, so you can orient quickly from a partial screenshot.

## Things that go wrong

These are the recurring failure modes worth being alert to:

- **AIS mismatch.** If the user's figures don't reconcile with AIS, the return will be flagged. Reconcile before filing, and if AIS is genuinely wrong, tell them to file feedback on the AIS portal rather than silently filing a different number.
- **Regime lock-in.** Under s202(4), a person *with business income* who opts out of the new regime can switch back only once, ever. For salaried people there's no lock-in — they can choose afresh each year. Don't let a business-income user opt out casually.
- **The new regime is the default.** Under s202(1), if the user does nothing, they're taxed at the new slabs. Opting into the old regime is the affirmative act, and for business income it must be done *before* the s263(1) due date.
- **STCG on equity is now 20%**, not 15% (s196). LTCG is 12.5% (s197/198), with the first ₹1,25,000 of equity LTCG exempt (s198(2)(a)).
- **Losses under house property can't be set off against other heads in the new regime** (s202(2)(b)(ii)). This alone often decides the regime question for someone with a let-out property.
- **Deadline.** Ask when they're filing. Late filing forfeits the right to carry forward most losses.

## Reference files

- `references/act-map.md` — old section → new section, and every monetary limit with Act page cites. Read this whenever you need to state a limit.
- `references/rates.md` — slabs, surcharge, cess, capital gains rates, rebate and marginal relief.
- `references/document-checklist.md` — conditional document list, keyed to income source.
- `references/form-selection.md` — which ITR form applies.
- `references/portal-schedules.md` — the e-filing portal's schedules and their fields.
- `scripts/compute_tax.py` — slab/rebate/surcharge/cess calculator, both regimes.
