---
schema_version: '2.1'
id: W2766062770
kind: solved_problem
title: 'Interest Rate Pass-Through: Mortgage Rates, Household Consumption, and Voluntary Deleveraging'
year: 2017
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ee07145273219c5d0ebdb43acbbd0273fb2b0fd78addf6ce7ca4d6329e8eb619
raw_observation:
  what_was_getting_in_the_way: Borrowers who refinance or whose rates reset are not a random group — they
    differ systematically in credit scores, loan-to-value ratios, and local housing market conditions,
    making it impossible to separate the causal effect of a payment change from confounding borrower characteristics
    or regional economic trends [s:005] [s:011].
  what_changed: The authors exploit the deterministic reset schedule of 5-year adjustable-rate mortgages
    originated 2005–2007 as a natural experiment, comparing borrowers in zip codes with high versus low
    ARM share to isolate the causal impact of a payment shock on consumption and voluntary deleveraging
    [s:001] [s:010] [s:015].
  what_moved: A $940 decrease in monthly mortgage payments per borrower produces approximately $110 in
    additional monthly car spending and roughly $744 in total household consumption, with voluntary home
    equity loan repayment rising by $7.47 per quarter after the reset [s:021] [s:009].
one_sentence_insight: When mortgage payments drop due to a rate reset, borrowers channel a large share
  into voluntary debt repayment rather than spending, and the consumption multiplier from autos to total
  spending is approximately 6.8×.
the_trick: The authors instrument the local ARM share with the historical fraction of sub-conforming-loan-limit
  transactions from 1998–2002, which predicts ARM concentration but is orthogonal to contemporaneous economic
  shocks [s:015] [s:016]. Combined with the deterministic reset date of 5-year ARMs — a known, non-chosen
  event — this creates a clean natural experiment where payment changes are exogenous to borrower selection
  and local economic confounders [s:001] [s:010].
counterfactual: Without the ARM-share instrument and the deterministic reset timing, the observed correlation
  between falling mortgage rates and rising consumption would remain confounded by endogenous refinancing
  behavior, credit-score sorting, and regional house-price cycles [s:011] [s:013].
enabling_conditions:
- Deterministic reset date exactly 60 months after origination for 5-year non-agency ARMs, making the
  payment shock a known non-chosen event [s:001]
- Parallel pre-trends in FICO scores, mortgage rates, and LTV ratios across high- and low-ARM-share zip
  codes before 2007:Q2 [s:005] [s:011]
- Valid instrument (Below CLL share 1998–2002) with strong first-stage coefficient −0.229 (SE 0.0076)
  predicting current ARM share [s:016]
- Auto spending measured as change in auto loan balance at purchase, validated against R.L. Polk & Company
  total new car sales data [s:002]
- Bartik-shock elasticity framework from Di Maggio and Kermani (2015) to extrapolate from auto spending
  to total consumption [s:017] [s:021]
problem_structure:
  objects: Borrower-level mortgage payment changes at ARM reset, zip-code-level ARM share, auto loan balance
    changes (proxy for durable consumption), home equity loan balances, store card balances, and zip-code-level
    covariates (FICO, LTV, house price growth, employment growth).
  unknown: The causal effect of a mortgage payment shock on household consumption (total and durable)
    and on voluntary deleveraging (equity loan repayment, store card balances).
  constraints: Borrowers self-select into ARM vs. FRM products based on credit quality and expectations;
    zip codes with high ARM shares also differ in house price trajectories, delinquency rates, and employment
    dynamics; the instrument must satisfy the exclusion restriction (Below CLL share affects consumption
    only through ARM share).
  objective: Identify the causal payment-to-consumption channel and decompose the marginal propensity
    to consume versus the marginal propensity to deleverage out of mortgage payment relief.
  regime: Non-agency 5-year ARM borrowers originated 2005–2007 during a period of falling interest rates
    post-2007:Q2; sample covers ~64% of HMDA originations via Lender Processing Services data.
  invariants: Pre-2007 parallel trends in FICO, mortgage rates, and LTV across high- and low-ARM-share
    zip codes; deterministic reset timing at exactly 60 months; Below CLL share from 1998–2002 is fixed
    and predates the rate decline, making it orthogonal to post-2007 shocks.
failed_attempts:
- approach: Direct comparison of ARM borrowers to FRM borrowers without controlling for selection
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: ARM borrowers have a mean FICO of 687.9 and mean origination rate of 6.06%, while FRM
    borrowers average FICO 705.1 and rate 6.30%, showing systematic differences in credit quality and
    product choice that would conflate the payment effect with pre-existing borrower characteristics [s:004]
    [s:005].
  span: s:005
- approach: Naive geographic comparison of high-ARM-share vs. low-ARM-share zip codes
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Zip codes with high ARM shares also tend to have different house price trajectories,
    delinquency rates, and employment dynamics, so a naive geographic comparison would pick up local economic
    confounders rather than the causal payment effect [s:011] [s:015].
  span: s:011
- approach: Observing correlation between falling mortgage rates and rising consumption without instrumental
    variable
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Mortgage rate changes are entangled with borrower selection, local housing market conditions,
    and macroeconomic shocks that simultaneously affect both rates and spending, making any causal claim
    from simple correlation unreliable [s:003] [s:011].
  span: s:003
operator_interface:
  requires:
  - A deterministic, non-borrower-chosen event date that shifts a payment or exposure variable for a known
    sub-population
  - A geographic or group-level exposure measure (e.g., product share) that varies across units and can
    be instrumented by a historically predictive but contemporaneously exogenous variable
  - Observable pre-treatment parallel trends in confounders across high- and low-exposure groups
  - A measurable durable-goods or single-category spending channel that can be scaled to total response
    via an externally estimated elasticity ratio
  produces:
  - Causal estimate of per-unit consumption response to an exogenous payment shock, decomposed into category-specific
    and aggregate components
  - Voluntary deleveraging response (debt paydown) as a distinct output channel alongside consumption
  conflicts_with:
  - When the treatment event is endogenously chosen by the treated unit (e.g., voluntary refinancing),
    the deterministic-timing precondition fails and the instrument loses its exclusion restriction
  - When the elasticity ratio estimated from one shock type (labor demand) does not transfer to a structurally
    different shock type (mortgage payment), the extrapolation from partial to total response is invalid
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Exploit a deterministic, non-chosen event date that shifts a key variable for a known
    sub-population, instrumented by a historically predictive but contemporaneously orthogonal predictor
    of exposure intensity, to isolate the causal effect of a payment change on multiple behavioral margins
    (consumption and debt repayment) and extrapolate from an observable category to a total aggregate
    via an externally estimated elasticity ratio.

    '
  before_state: 'A population of borrowers with heterogeneous credit quality, product choice, and local
    economic conditions, where the variable of interest (payment change) is endogenously correlated with
    unobserved confounders (credit scores, local housing cycles, selection into product type), making
    any naive comparison between treated and untreated groups confounded.

    '
  obstacle: 'The treated sub-population is non-randomly selected: borrowers who experience a payment reset
    differ systematically from those who do not in observable and unobservable dimensions (credit quality,
    product choice, regional economic trajectory), so the causal effect of the payment change on behavior
    cannot be separated from these confounders by simple comparison or regression alone.

    '
  transformation: '(1) Identify a deterministic event date (fixed reset schedule) that produces a known,
    non-chosen payment change for a specific sub-population. (2) Construct a geographic or group-level
    exposure measure (e.g., product share by zip code). (3) Instrument this exposure with a historically
    predictive variable from a prior period that is orthogonal to contemporaneous shocks (Below CLL share
    from 1998–2002 predicting ARM share post-2007). (4) Run a difference-in-differences design centered
    on the deterministic event date, comparing high- vs. low-exposure groups. (5) Measure the response
    in a directly observable spending category (auto loan balance change). (6) Extrapolate to total consumption
    using an externally estimated elasticity ratio between the observable category and aggregate spending.

    '
  invariant_exploited: 'The deterministic reset schedule creates a known, non-borrower-chosen timing of
    the payment shock, breaking the endogenous selection channel. The historical predictor (Below CLL
    share) is orthogonal to post-treatment economic shocks by temporal separation, satisfying the exclusion
    restriction. Pre-treatment parallel trends in confounders across exposure groups validate the difference-in-differences
    assumption.

    '
  cost_paid: '(1) The exclusion restriction of the instrument cannot be directly tested — it must be argued
    from institutional/temporal logic. (2) The extrapolation from a single observable spending category
    to total consumption relies on an elasticity ratio estimated from a structurally different shock (labor
    demand), introducing a transferability assumption. (3) The sample is restricted to a specific product
    type and origination window, limiting external validity to other rate environments or product structures.
    (4) Attrition through foreclosure or prepayment introduces potential selection bias that is documented
    but not fully eliminated.

    '
  preconditions:
  - A deterministic, non-borrower-chosen event date that produces a measurable payment change for a known
    sub-population
  - A geographic or group-level exposure measure that varies across units and can be instrumented by a
    historically predictive, contemporaneously exogenous variable
  - Observable pre-treatment parallel trends in key confounders across high- and low-exposure groups
  - At least one spending category that is directly measurable and can be scaled to total response via
    an externally estimated elasticity ratio
  failure_modes:
  - If the treatment event is endogenously chosen (e.g., voluntary refinancing), the deterministic-timing
    precondition fails and the instrument cannot isolate a causal channel
  - If the historical instrument is correlated with post-treatment local shocks (e.g., early-2000s construction
    booms predicting post-2007 demand), the exclusion restriction is violated
  - If pre-treatment trends in confounders diverge across exposure groups, the difference-in-differences
    estimate is biased
  - If the elasticity ratio from the external shock type does not transfer to the current shock type,
    the extrapolation from partial to total consumption response is invalid
  - If attrition (foreclosure, prepayment) is correlated with the treatment effect, selection bias contaminates
    the estimate
sources:
- id: W2766062770
  title: 'Interest Rate Pass-Through: Mortgage Rates, Household Consumption, and Voluntary Deleveraging'
  url: https://doi.org/10.1257/aer.20141313
solves:
- P-interest-rate-pass-through-mortgage-rates-household-cons
uses:
- heterogeneous-agent-distribution
breaks_obstacle:
- aggregate-response-opaque-under-heterogeneous-balance-sheets
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 996c2d852bcd
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 66.58
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-17
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-19
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Borrowers with ARMs differ systematically from FRM borrowers — mean FICO 687.9 vs. 705.1, mean origination rate 6.06% vs. 6.30% — and high-ARM-share zip codes diverge from low-ARM-share zip codes in observable characteristics after 2007:Q2, making it difficult to isolate the causal effect of a payment change from borrower sorting or regional economic trends [s:004] [s:011] [s:013].
- **What Changed:** The authors exploit the deterministic reset schedule of 5-year adjustable-rate mortgages originated 2005–2007 as a natural experiment, comparing borrowers in zip codes with high versus low ARM share to isolate the causal impact of a payment shock on consumption and voluntary deleveraging [s:001] [s:010] [s:015].
- **What Moved:** A $940 decrease in monthly mortgage payments per borrower produces approximately $110 in additional monthly car spending and roughly $744 in total household consumption, with voluntary home equity loan repayment rising by 7.465 (SE 2.574) one quarter after the reset [s:021] [s:009].
- **One-Sentence Insight:** When mortgage payments drop due to a rate reset, borrowers channel a large share of the relief into voluntary debt repayment — home equity loan repayment rises by 7.465 (SE 2.574) one quarter after reset — while also increasing car spending by $110, which extrapolates to $744 in total household consumption [s:009] [s:021].
- **The Trick:** Instrument the local ARM share with the percentage of house transactions below 1.25× the conforming loan limit during 1998–2002, which predicts ARM concentration but is orthogonal to contemporaneous economic shocks, thereby cleanly identifying the causal payment-to-consumption channel [s:015] [s:016].
- **Counterfactual:** Without the ARM-share instrument and the deterministic reset timing, the relationship between falling mortgage rates and rising consumption would remain confounded by the divergence in observable characteristics across high- and low-exposure zip codes that begins after 2007:Q2 [s:011] [s:013].

## 1. What Was the Problem?

The central question is how changes in mortgage interest rates transmit to real household behavior — specifically consumption spending and debt repayment — and whether borrowers use payment relief to consume more or to pay down debt voluntarily [s:001]. The sample consists of non-agency borrowers with 5-year ARMs that had a 10-year interest-only period and a reset date exactly 60 months after origination, meaning the payment change at reset is a known, deterministic event rather than a borrower choice [s:001]. ARM borrowers in the sample have a mean FICO of 687.9 and mean origination rate of 6.06%, while FRM borrowers average FICO 705.1 and rate 6.30%, showing systematic differences in credit quality and product choice that complicate any simple comparison [s:004]. The authors needed to measure not just whether consumption responds, but how much of the payment relief flows to durable goods (new car purchases measured via auto loan balance changes) versus voluntary deleveraging (repayment of home equity lines and store card balances) [s:002] [s:007]. Understanding this decomposition matters because the paper quantifies how much of the $940 payment decrease flows to car spending ($110) versus total consumption ($744) versus voluntary equity loan repayment (7.465 one quarter after reset) [s:021] [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental identification challenge is that borrowers who hold ARMs are not exchangeable with those who hold FRMs — they differ in FICO scores, loan-to-value ratios, and the types of mortgages they originally chose [s:004] [s:005]. ARM borrowers average FICO 687.9 with mean origination rate 6.06% and mean LTV 76.06%, while FRM borrowers average FICO 705.1 with rate 6.30% and LTV 74.23%, showing systematic differences in credit quality and leverage [s:004]. Furthermore, zip codes with high ARM shares also tend to have different house price trajectories, delinquency rates, and employment dynamics, so a naive geographic comparison would pick up local economic confounders rather than the causal payment effect [s:011] [s:015]. The authors show that prior to the rate decline, high- and low-exposure zip codes exhibit parallel trends in FICO scores, mortgage interest rates, and LTV ratios, but diverge after 2007:Q2 when interest rate indices begin falling rapidly [s:005] [s:013]. Without an instrument that shifts ARM exposure exogenously, the sorting of borrowers into ARM products and the correlation between ARM share and local economic conditions would make any causal claim unreliable [s:015] [s:016].

## 3. What Solution Worked

The authors deploy a difference-in-differences design centered on the deterministic reset date of 5-year ARMs, combined with an instrumental variable strategy that uses the historical share of below-conforming-loan-limit transactions (1998–2002) to instrument for current zip-code ARM share [s:001] [s:015]. The first-stage regression shows that Below CLL predicts ARM share with a coefficient of −0.229 (standard error 0.0076), confirming strong instrument relevance [s:016]. The second stage links instrumented ARM share to changes in mortgage interest rates (coefficient −0.0113, SE 0.0007), mortgage delinquency growth (−0.302, SE 0.0570), house price growth (0.008, SE 0.005), auto sales growth (0.029, SE 0.012), and employment growth (0.008, SE 0.007) [s:016]. For the consumption response, the authors measure new car spending as the change in auto loan balance at the time of purchase, validated against R.L. Polk & Company total new car sales data [s:002]. For voluntary deleveraging, they use Equifax data on store card spending and home equity loan balances, finding that equity loan repayment rises by 7.465 (SE 2.574) one quarter after reset and 7.767 (SE 2.912) two quarters after reset [s:009]. To extrapolate from auto spending to total consumption, they borrow the Bartik-shock elasticity framework from Di Maggio and Kermani (2015), estimating that auto sales growth is 2.3 times as responsive to labor demand shocks as total consumption, while total consumption responds at 0.7× the shock [s:017] [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify the natural experiment:** 5-year non-agency ARMs originated 2005–2007 have a known reset date exactly 60 months after origination, producing a deterministic, large change in monthly payments that is not borrower-chosen [s:001].
2. **Establish parallel pre-trends:** Show that high-ARM-share and low-ARM-share zip codes follow similar trajectories in FICO scores, mortgage rates, and LTV ratios before the rate decline begins in 2007:Q2, satisfying the difference-in-differences assumption [s:005] [s:011].
3. **Instrument ARM exposure:** Use the fraction of house transactions below 1.25× the conforming loan limit during 1998–2002 as an instrument for current zip-code ARM share, exploiting the fact that sub-conforming lending in the early 2000s predicted ARM concentration but is unrelated to post-2007 economic shocks [s:015].
4. **Measure the payment shock:** At reset, borrowers experience a large drop in monthly payments — the distribution of payment changes is centered on negative values, with a $940 decrease in monthly mortgage payments per borrower [s:001] [s:021].
5. **Track durable consumption:** Measure new car spending as the change in auto loan balance at purchase, finding a $110 increase in monthly car spending per borrower in response to the payment decrease [s:002] [s:021].
6. **Track voluntary deleveraging:** Using Equifax data, observe that home equity loan repayment rises by 7.465 (SE 2.574) one quarter after reset, growing to 7.767 (SE 2.912) two quarters after, while store card spending also increases modestly [s:009].
7. **Extrapolate to total consumption:** Apply the Bartik-shock elasticity ratio — auto sales respond 2.3× more than total consumption to labor demand shocks — to scale the $110 auto spending increase into a $744 total consumption increase, using the fact that auto sales represent about 4.5% of household consumption [s:017] [s:021].
8. **Validate external validity:** Confirm that descriptive statistics for FRMs and ARMs in the broader Lender Processing Services dataset (covering about 64% of HMDA originations) are consistent with the BlackBox Logic sample, supporting generalizability [s:003] [s:004].

## 5. Concrete Walkthrough / Core Equation

The core extrapolation formula converts observed auto spending into total consumption using the Bartik elasticity ratio and the auto share of total consumption [d:toy_check]. The formula from the paper is: ΔTotal Consumption = (1 / Auto Share) × (β_TotalCons / β_CarSales) × ΔCar Spending [s:021]. With auto share = 0.045, β_TotalCons = 0.7, β_CarSales = 2.3, and ΔCar Spending = $110, the result is $744 [s:021].

```python
# [d:toy_check]
import numpy as np

# Parameters from Di Maggio et al. (2017) [s:021]
auto_share = 0.045          # auto sales as fraction of total consumption
beta_total_cons = 0.7       # Bartik elasticity for total consumption
beta_car_sales = 2.3        # Bartik elasticity for car sales
delta_car_spending = 110.0  # $ increase in monthly car spending per borrower

# Core extrapolation formula
# ΔTotal Consumption = (1 / auto_share) × (β_total_cons / β_car_sales) × ΔCar Spending
total_consumption_response = (1.0 / auto_share) * (beta_total_cons / beta_car_sales) * delta_car_spending

# Verify the identity matches the paper's reported $744
assert np.isclose(total_consumption_response, 744.0, atol=1.0), \
    f"Expected ~744, got {total_consumption_response:.2f}"

# Also verify the multiplier structure
multiplier = (1.0 / auto_share) * (beta_total_cons / beta_car_sales)
assert np.isclose(multiplier, 744.0 / 110.0, atol=0.01), \
    f"Multiplier mismatch: {multiplier:.4f} vs {744.0/110.0:.4f}"

print(f"Total consumption response: ${total_consumption_response:.0f}")
print(f"Consumption multiplier: {multiplier:.2f}x")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The identification rests on several verifiable conditions and has clear boundary conditions. First, the parallel-trends assumption is supported by the pre-2007 convergence of FICO scores, mortgage rates, and LTV ratios across high- and low-ARM-share zip codes, but any divergence in unobserved local demand shocks after 2007:Q2 would bias the estimates [s:005] [s:013]. Second, the instrument (Below CLL share from 1998–2002) must be excludable — it should affect consumption only through ARM share, not through other channels — and the first-stage coefficient of −0.229 with SE 0.0076 is extremely strong, but the exclusion restriction cannot be directly tested [s:015] [s:016]. Third, the consumption extrapolation assumes the Bartik elasticity ratio (auto sales respond 2.3× more than total consumption) estimated from labor demand shocks also applies to mortgage payment shocks, which is a non-trivial assumption since the underlying behavioral mechanisms differ [s:017] [s:021]. Fourth, the sample covers only non-agency borrowers with 5-year ARMs originated 2005–2007, so the results may not generalize to fixed-rate refinancing episodes, agency ARMs, or different rate environments [s:003] [s:004]. Finally, attrition through foreclosure, bankruptcy, or prepayment could introduce selection bias, though the authors document attrition patterns by current LTV and show that paid-off loans cluster around a median LTV of 78%, suggesting strategic rather than random exit [s:006].
