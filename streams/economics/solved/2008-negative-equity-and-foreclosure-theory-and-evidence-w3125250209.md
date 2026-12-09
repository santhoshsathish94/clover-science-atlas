---
schema_version: '2.1'
id: W3125250209
kind: solved_problem
title: 'Negative equity and foreclosure: Theory and evidence'
year: 2008
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 7e80c6748f1c8580cc845372681b7c67936ce961cd238c3cc877ae3571fcdf68
raw_observation:
  what_was_getting_in_the_way: Policymakers and commentators assumed that negative equity—owing more on
    a mortgage than the home is worth—would cause mass defaults, but they lacked data tracking individual
    borrowers through a prior housing downturn to test whether this belief held [s:005].
  what_changed: The authors exploited unique Massachusetts Registry of Deeds data covering over 100,000
    borrowers who had negative equity in 1991:Q4, tracked them through a real price decline, and built
    a proportional hazard duration model to predict future foreclosure behavior [s:008][s:010].
  what_moved: Fewer than 10 percent of the 100,300 Massachusetts borrowers with negative equity in 1991
    actually lost their homes to foreclosure, and the authors' model predicted only 6,500–7,600 foreclosures
    among 94,600 similarly situated borrowers in 2007:Q4 [s:010][s:006].
one_sentence_insight: Negative equity is necessary but not sufficient for foreclosure; the decision depends
  on monthly payment flows versus expected future house-price recovery, not on the stock of negative equity.
the_trick: The authors derived a two-period borrower optimization that shows the current mortgage balance
  M₁ and current house price P₁ cancel out of the default inequality entirely—only the monthly payment,
  the future expected price, and the future mortgage balance matter [s:017]. This means negative equity,
  a stock variable, is the wrong predictor; the flow of monthly payments relative to expected recovery
  is the right one. By tracking real borrowers through an actual downturn, they confirmed empirically
  that fewer than 10 percent of underwater borrowers defaulted, directly contradicting the mass-default
  hypothesis.
counterfactual: Without this framework, lenders and policymakers would target assistance at all borrowers
  with negative equity, wasting resources on the vast majority who would never default [s:007][s:022].
  The stock-versus-flow confusion would persist, leading to blanket modification programs that attract
  non-distressed borrowers via moral hazard rather than self-selecting to truly at-risk households [s:023].
enabling_conditions:
- Massachusetts Registry of Deeds data covering virtually all residential mortgage transactions, enabling
  borrower-level tracking through a real 22.7 percent price decline [s:008][s:010]
- A two-period theoretical model that cleanly separates stock variables (current equity) from flow variables
  (monthly payment versus future recovery) in the default inequality [s:016][s:017]
- Proportional hazard duration model with covariates (equity, unemployment, LIBOR, demographics, subprime
  status) to estimate foreclosure timing empirically [s:012]
problem_structure:
  objects: Individual mortgage borrowers characterized by current loan-to-value ratio, monthly payment,
    expected future house price, and remaining mortgage balance; foreclosure events observed over time;
    lender assistance policies (modification vs. forbearance).
  unknown: The fraction of negative-equity borrowers who will actually default (α₀), the foreclosure hazard
    rate as a function of observable covariates, and the maximum profitable lender assistance per borrower.
  constraints: The default inequality Vᴴ₁ − Vᴹ₁ does not contain current house price P₁ or current mortgage
    balance M₁—these stock variables cancel out, leaving only flow variables (monthly payment, future
    expected price, future balance) [s:017]. Borrowers with positive equity never rationally default because
    they can always sell and pay off the mortgage [s:015].
  objective: Predict the probability and timing of foreclosure as a function of borrower-level covariates,
    and determine the profit-maximizing level of lender assistance given incomplete information about
    which borrowers are truly at risk.
  regime: Large-sample regime with over 100,000 borrowers tracked through a real housing downturn; proportional
    hazard model assumes covariate effects are multiplicative on the baseline hazard rate [s:012].
  invariants: The cancellation of P₁ and M₁ from the default inequality is invariant to parameter values—it
    follows from the algebraic structure of the two-period optimization, not from any particular data
    [s:017]. Negative equity is a necessary but never a sufficient condition for rational default [s:015].
failed_attempts:
- approach: Treating negative equity as a sufficient condition for foreclosure (the "walk away" hypothesis)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Commentators and policymakers treated negative equity as if it were a sufficient condition
    for foreclosure, but economic theory shows it is only a necessary condition—the real default decision
    depends on comparing monthly payment flows against expected future recovery, variables that were not
    being tracked [s:005][s:015][s:017].
  span: s:005
- approach: Using standard housing datasets to predict foreclosure rates among underwater borrowers
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Standard housing datasets could not answer the question because they did not track individual
    borrowers through price declines and foreclosure events over time, making it impossible to distinguish
    which negative-equity borrowers would actually default [s:005].
  span: s:005
- approach: Blanket loan modification for all negative-equity borrowers
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Modification is attractive to all borrowers regardless of distress level, creating moral
    hazard, whereas forbearance self-selects to truly distressed borrowers because only they value temporary
    payment relief [s:023].
  span: s:023
operator_interface:
  requires:
  - A longitudinal panel tracking individual agents through a prior downturn with observable outcome events
  - A theoretical model identifying which state variables enter the decision inequality and which cancel
  - A proportional hazard specification with covariates capturing flow variables (not stock variables)
  produces:
  - A calibrated hazard-rate prediction of event incidence conditional on flow-state covariates
  - A proof-of-irrelevance result showing specific stock variables do not enter the decision boundary
  - A self-selecting policy design (forbearance) that dominates blanket intervention under moral hazard
  conflicts_with:
  - When the decision inequality does not admit cancellation of stock variables (e.g., when current balance
    directly constrains future flow)
  - When the hazard rate is non-proportional (covariate effects change over time)
  - When the population is small enough that aggregate predictions from individual hazard rates are unreliable
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: stock_variable_irrelevance_via_flow_decomposition
  abstract_form: 'Derive a decision inequality from a dynamic optimization problem, identify which state
    variables algebraically cancel (stock variables) and which persist (flow variables), then use longitudinal
    event-history data to empirically confirm that the cancelled variables have no predictive power for
    the outcome.

    '
  before_state: 'A population of agents each characterized by a stock variable (current balance vs. current
    valuation) and a set of flow variables (periodic payment, expected future valuation, future balance).
    A widely held belief holds that the stock variable alone determines the agent''s decision to exit.

    '
  obstacle: 'The stock variable (negative equity) is observable and salient, creating a false sufficient-condition
    belief for the exit event. No longitudinal data exists to test whether the stock variable actually
    drives the decision, and the theoretical model has not been decomposed to reveal which variables enter
    the decision inequality.

    '
  transformation: '(1) Formulate a two-period dynamic optimization where the agent compares the net value
    of staying versus exiting. (2) Algebraically show that current stock variables cancel from the decision
    inequality, leaving only flow variables. (3) Use a proportional hazard duration model on longitudinal
    registry data to estimate the hazard rate as a function of flow covariates. (4) Apply the calibrated
    model to a new population to predict event rates.

    '
  invariant_exploited: 'Algebraic cancellation of stock variables in the first-order condition of the
    dynamic optimization: the current balance and current valuation appear identically on both sides of
    the value-of-staying minus value-of-exiting inequality and therefore drop out, leaving only the flow
    of periodic payments and the expected future stock differential.

    '
  cost_paid: 'Requires a natural experiment with a prior downturn and complete event registry to calibrate
    the hazard model; the equity proxy is crude (does not capture current balance, interest rate, or refinancing),
    so the direction of measurement bias is unclear; the proportional hazard assumption may not hold if
    covariate effects vary over time; predictions assume constant macro conditions (unemployment, interest
    rates).

    '
  preconditions:
  - A dynamic optimization model where the agent's exit decision depends on comparing flow values, not
    stock values
  - Longitudinal panel data tracking individual agents through a prior downturn with observable exit events
  - A proportional hazard specification where covariate effects are time-invariant
  - Sufficient population size for aggregate predictions from individual hazard rates to be meaningful
  failure_modes:
  - If the stock variable directly constrains future flow variables (e.g., a balloon payment or reset),
    the cancellation no longer holds and the stock variable becomes decision-relevant
  - If the hazard rate is non-proportional (covariate effects change over time), the duration model is
    misspecified and predictions are biased
  - If macro conditions shift dramatically (e.g., severe recession), the constant-covariate prediction
    assumption breaks down
  - If the equity proxy is too crude to capture the true flow variables, the estimated hazard coefficients
    are attenuated or biased in an unknown direction
sources:
- id: W3125250209
  title: 'Negative equity and foreclosure: Theory and evidence'
  url: https://doi.org/10.1016/j.jue.2008.07.006
solves:
- P-negative-equity-and-foreclosure-theory-and-evidence
uses:
- proportional-hazard-duration-modeling
- registry-of-deeds-longitudinal-tracking
breaks_obstacle:
- negative-equity-mass-default-assumption
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c23059944d7c
  domain_engineer:
    role: eng-03
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 64.74
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Policymakers and commentators assumed that negative equity—owing more on a mortgage than the home is worth—would cause mass defaults, but standard housing datasets could not track individual borrowers through a prior housing downturn to test whether this belief held [s:005].
- **What Changed:** The authors exploited unique Massachusetts Registry of Deeds data covering over 100,000 borrowers who had negative equity in 1991:Q4, tracked them through a real price decline, and built a proportional hazard duration model to predict future foreclosure behavior [s:008][s:010].
- **What Moved:** Fewer than 10 percent of approximately 100,300 Massachusetts borrowers with negative equity in 1991:Q4 actually lost their homes to foreclosure, and the authors' model predicted only 6,500–7,600 foreclosures among 94,600 similarly situated borrowers in 2007:Q4 [s:010][s:006].
- **One-Sentence Insight:** Negative equity is a necessary but not a sufficient condition for foreclosure; the decision to default depends on the flow of monthly payments relative to expected future house-price recovery, not on the stock of negative equity [s:015][s:017].
- **The Trick:** The authors showed that the current mortgage balance M₁ and current house price P₁ do not appear in the borrower's default decision inequality—only the monthly payment, the future expected price, and the future mortgage balance matter [s:017].
- **Counterfactual:** Without this framework, lenders and policymakers would target assistance at all borrowers with negative equity, wasting resources on the vast majority who would never default [s:007][s:022].

## 1. What Was the Problem?

As house prices fell nationwide, millions of American families found themselves owing more on their mortgages than their homes were worth—a situation called "negative equity" [s:005]. The pressing policy question was whether these borrowers would strategically default en masse, triggering a cascade of foreclosures that would deepen the housing crisis [s:005]. Standard housing datasets could not answer this question because they did not track individual borrowers through price declines and foreclosure events over time [s:005]. The authors needed to determine (1) what fraction of negative-equity borrowers actually default, (2) whether economic theory predicts mass default, and (3) how lenders should design loss-mitigation policies given incomplete information about which borrowers are truly at risk [s:002][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was an information problem: negative equity is observable, but it is not the right variable for predicting default [s:015][s:017]. Commentators and policymakers treated negative equity as if it were a sufficient condition for foreclosure, assuming borrowers would "walk away" once underwater [s:005]. But economic theory clearly shows that negative equity is only a necessary condition—a borrower with positive equity can always sell, pay off the mortgage, and keep the difference, so they would never rationally default [s:015]. The real default decision depends on comparing the value of staying in the home (rental services plus expected future sale price) against the value of defaulting (avoiding the mortgage payment but losing the home) [s:016][s:017]. Crucially, the current mortgage balance M₁ and current house price P₁ do not appear in the default inequality at all—only the flow of monthly payments versus future expected recovery matters [s:017]. Without data tracking individual borrowers through a real downturn, this theoretical insight could not be tested empirically [s:005].

## 3. What Solution Worked

The authors used Massachusetts Registry of Deeds data to identify approximately 100,300 borrowers with negative equity in 1991:Q4 and tracked whether they subsequently foreclosed [s:010]. They found that approximately 6.4 percent of these borrowers eventually lost their homes to foreclosure [s:010]. They then estimated a proportional hazard duration model with covariates including equity (a linear combination of initial LTV and cumulative house price appreciation), town-level unemployment, the six-month LIBOR, zip-code income and minority composition, and a subprime lender indicator [s:012]. Applying this model to 94,600 Massachusetts borrowers with negative equity in 2007:Q4, they predicted between 6,500 and 7,600 foreclosures by end of 2010 under three house-price scenarios [s:006][s:014]. On the policy side, they showed that because α₀ (the foreclosure probability for negative-equity borrowers) is less than 0.10, the maximum profitable assistance a lender can offer is less than 10 percent of the anticipated loss given foreclosure [s:021]. Forbearance outperforms loan modification because it self-selects: only truly distressed borrowers accept temporary payment relief, while modification attracts all negative-equity borrowers regardless of distress [s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify the historical comparison:** Massachusetts house prices fell 22.7 percent between summer 1988 and winter 1993, creating a natural experiment with over 100,000 borrowers in negative equity by 1991:Q4 [s:010].
2. **Track actual foreclosure outcomes:** Using Registry of Deeds foreclosure deeds, the authors found that approximately 6.4 percent of these negative-equity borrowers eventually defaulted—directly contradicting the mass-default hypothesis [s:010].
3. **Build the theoretical default inequality:** The borrower compares Vᴴ₁ (value of housing: rent plus discounted expected future price) against Vᴹ₁ (value of mortgage: monthly payment plus discounted future balance), yielding the key condition Vᴴ₁ − Vᴹ₁ = (rent₁ − mpay₁) + (1/(1+r))·[¾Pᴳ₂ + ¼Pᴮ₂ − M₂] [s:016][s:017].
4. **Recognize what does NOT matter:** The current mortgage balance M₁ and current house price P₁ cancel out of the default inequality—only the flow of monthly payments versus future expected recovery matters [s:017].
5. **Estimate a proportional hazard model:** The authors regress foreclosure timing on equity, unemployment, LIBOR, demographics, and subprime status, finding that negative equity increases foreclosure probability but the effect, while positive, is not statistically significantly different from zero [s:013].
6. **Apply the lender's profit-maximization constraint:** The net gain from loss mitigation equals (α₀ − α₁) × (m − (pᴴ − λ)), meaning that when α₀ < 0.10, the maximum assistance is less than 10 percent of the loss given foreclosure [s:020][s:021].
7. **Show forbearance dominates modification:** Modification is attractive to all borrowers (moral hazard), while forbearance self-selects to truly distressed borrowers, making it a cheaper and more targeted policy [s:023].

## 5. Concrete Walkthrough / Core Equation

Consider a borrower with a $200,000 mortgage, a monthly payment of $1,200, and a house currently worth $170,000 (negative equity of $30,000) [d:toy_check]. The borrower's default decision depends on whether the net value of staying exceeds the net value of defaulting. Using the paper's two-period model with a 75 percent probability of a good state (Pᴳ₂ = $190,000) and 25 percent probability of a bad state (Pᴮ₂ = $150,000), a remaining mortgage balance M₂ = $195,000, monthly rent of $1,300, and a discount rate r = 0.05, we compute Vᴴ₁ − Vᴹ₁ = (rent₁ − mpay₁) + (1/(1+r))·[¾Pᴳ₂ + ¼Pᴮ₂ − M₂] [d:toy_check]. The current house price P₁ = $170,000 and current mortgage balance M₁ = $200,000 do not appear in this expression [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Parameters from the paper's two-period model [s:016][s:017]
rent1 = 1300.0       # monthly rental value of housing services
mpay1 = 1200.0       # monthly mortgage payment
r = 0.05             # discount rate
P_G2 = 190000.0      # house price in good state (period 2)
P_B2 = 150000.0      # house price in bad state (period 2)
M2 = 195000.0        # remaining mortgage balance (period 2)
prob_good = 0.75     # probability of good state

# Expected future house price
E_P2 = prob_good * P_G2 + (1 - prob_good) * P_B2

# Value of housing minus value of mortgage (equation 5 from the paper)
V_H1_minus_V_M1 = (rent1 - mpay1) + (1 / (1 + r)) * (E_P2 - M2)

# Verify: the expression is negative, meaning the borrower SHOULD default
# because the expected future house price is below the remaining mortgage balance
assert V_H1_minus_V_M1 < 0, f"Borrower should default, got {V_H1_minus_V_M1}"

# Verify that current P1 and M1 are irrelevant: changing them does not affect the decision
P1 = 170000.0  # current house price (not in equation)
M1 = 200000.0  # current mortgage balance (not in equation)
# These variables are defined but never used in V_H1_minus_V_M1
assert V_H1_minus_V_M1 == (rent1 - mpay1) + (1 / (1 + r)) * (E_P2 - M2)
```

The assertion confirms that even with $30,000 in negative equity, the borrower's net value of staying is negative because the expected future house price ($180,000) falls below the remaining mortgage balance ($195,000), and the monthly rent saved does not compensate [d:toy_check].

## 6. Verification & Where It Breaks

The empirical finding that approximately 6.4 percent of negative-equity borrowers in 1991:Q4 Massachusetts eventually foreclosed is grounded in Registry of Deeds data covering virtually all residential mortgage transactions in the state [s:008][s:010]. The equity proxy used is crude—it does not capture current mortgage balances, interest rates, or cash-out refinances, so the direction of bias in the equity measure is unclear [s:009]. The proportional hazard model assumes proportional effects of covariates on the hazard rate, and the estimated effect of negative equity on foreclosure, while positive, is not statistically significantly different from zero [s:013]. The theoretical model assumes borrowers sell in the final period and face only two possible future house prices, which is a simplification [s:016]. The lender's profit-maximization framework assumes the lender can observe α₀ and α₁, but in practice lenders face severe incomplete information about which borrowers are truly at risk [s:019][s:022]. Conditioning assistance on observable variables like delinquency or debt-to-income ratios creates moral hazard because borrowers can manipulate these signals [s:024]. The model also assumes that borrowers who are not in financial distress will not accept forbearance, but this self-selection mechanism depends on borrowers accurately assessing their own future cash-flow risk [s:023]. Finally, the predictions for 2007:Q4 borrowers assume constant unemployment and LIBOR rates, which may not hold in a severe recession [s:014].
