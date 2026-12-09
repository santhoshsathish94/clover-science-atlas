---
schema_version: '2.1'
id: W1597049462
kind: solved_problem
title: Default Risk and Income Fluctuations in Emerging Economies
year: 2008
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 5989cb1331a1184cd62f8f58221ec4d40d3de3a48248f0b0f388f760e43946f6
one_sentence_insight: Sovereign default arises in equilibrium because incomplete asset markets make default
  incentives and interest rates rise during recessions when a risk-averse borrower struggles to repay
  fixed debt on falling income.
the_trick: Model the borrower as a benevolent government facing incomplete markets—only non-contingent
  bonds available—so bond prices must reflect endogenous default probabilities that vary with the state.
  Because default value is independent of current assets while continuation value increases in assets,
  default sets shrink as assets rise, creating a state-dependent pricing kernel where recessions tighten
  borrowing constraints and booms loosen them.
counterfactual: Under complete contingent-asset markets, default never arises in equilibrium and default
  premia are never observed; worse, default incentives are higher in booms, the opposite of what emerging-market
  data show.
enabling_conditions:
- Incomplete asset markets with only non-contingent (time- and state-invariant) bonds
- Risk-averse benevolent government borrower with persistent income shocks (rho = 0.945)
- Risk-neutral competitive foreign creditors pricing bonds via q = (1 - delta) / (1 + r)
- Exogenous default costs including output loss and temporary financial autarky with re-entry probability
  theta
- Default sets that are shrinking in assets (Proposition 1), linking debt level to state-dependent default
  probability
problem_structure:
  objects: A small open economy with stochastic persistent income shocks y, non-contingent bond holdings
    B, a benevolent risk-averse government borrower, and risk-neutral competitive foreign creditors. Default
    is an endogenous discrete choice comparing continuation value v_c(B,y) against default value v_d(y).
  unknown: The equilibrium bond pricing function q(B', y) that maps debt levels and income states to prices,
    and the endogenous default policy (which states trigger default) as a function of current assets and
    income.
  constraints: Only non-contingent bonds are available (no state-conditional claims). The government maximizes
    expected discounted utility subject to a borrowing constraint. Default triggers output losses and
    temporary autarky with re-entry probability theta. Default value v_d(y) is independent of current
    assets B, while continuation value v_c(B,y) is increasing in B.
  objective: Characterize the equilibrium bond price function and default policy such that the model simultaneously
    matches countercyclical interest rate spreads, negative trade-balance/output correlation, and higher
    consumption volatility than output volatility observed in emerging markets.
  regime: Small open economy with persistent income shocks (autocorrelation rho = 0.945), calibrated to
    Argentine data (1983–2001) with 3% default probability, 5.53% average debt service to GDP, and 1.75
    trade balance volatility.
  invariants: 'Default sets are shrinking in assets (Proposition 1): higher debt means default is optimal
    in more income states. Bond prices satisfy the identity q = (1 - delta) / (1 + r), linking prices
    to endogenous default probability and the risk-free rate.'
failed_attempts:
- approach: Eaton and Gersovitz (1981) framework with complete contingent assets and a participation constraint
    where default is a voluntary breach
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Under complete contingent-asset markets, default never arises in equilibrium, so default
    premia are never observed. Furthermore, default incentives are higher in booms when output is high
    and repayment is efficient, which directly contradicts the empirical fact that spreads are countercyclical
    in emerging markets.
  span: s:006
operator_interface:
  requires:
  - A risk-averse borrower facing stochastic income with persistent (autocorrelated) shocks
  - An exogenous punishment cost for contract breach (output loss and/or re-entry friction)
  - A restricted asset set (non-contingent instruments only) so that risk cannot be fully shared
  produces:
  - State-contingent pricing kernel with endogenous breach probability as a function of debt level and
    current shock
  - Countercyclical spread and borrowing-constraint dynamics driven by shock persistence
  - Negative correlation between interest rates and output, and between trade balance and output
  conflicts_with:
  - Complete contingent-asset markets where risk can be fully shared (default never arises in equilibrium)
  - I.i.d. income shocks (persistence is necessary for the countercyclical trade-balance prediction)
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Replace a complete contingent-claim market with a restricted instrument set and an endogenous
    optimal-stopping breach decision, so that equilibrium prices become state-dependent through the interaction
    of a risk-averse borrower''s default choice and risk-neutral lenders'' competitive pricing.

    '
  before_state: 'A complete contingent-asset market where a risk-averse borrower can insure against all
    states of nature; the participation constraint never binds in equilibrium, so breach probability is
    identically zero and prices are state-invariant.

    '
  obstacle: 'Under complete markets the borrower''s participation constraint is slack in equilibrium—breach
    never occurs—so the model cannot generate positive breach premia, nor can it produce the observed
    negative correlation between interest rates and output, because default incentives are higher in good
    states (the opposite of the empirical pattern).

    '
  transformation: 'Restrict the asset set to non-contingent bonds only, making the borrower''s continuation
    value v_c(B,y) depend on both debt level B and current shock y while the breach value v_d(y) is independent
    of B. This monotonicity (v_c increasing in B, v_d constant in B) yields shrinking default sets in
    assets (Proposition 1), so bond prices q(B'',y) become state-dependent through the endogenous breach
    probability δ(B,y).

    '
  invariant_exploited: 'Monotone crossing: because v_c is strictly increasing in the debt stock B while
    v_d is constant in B, the default set {y : v_d(y) ≥ v_c(B,y)} is a lower interval in y that shrinks
    as B rises—guaranteeing a well-defined threshold structure for the optimal stopping problem.

    '
  cost_paid: 'Incomplete markets generate aggregate consumption volatility exceeding output volatility
    and a non-trivial borrowing-constraint externality; the model also requires calibration of exogenous
    punishment parameters (output loss, re-entry probability θ) and produces a low average spread relative
    to data as a residual mismatch.

    '
  preconditions:
  - Borrower is risk-averse (concave utility) so that self-insurance via asset accumulation is valuable
  - Income shocks are persistent enough (high autocorrelation ρ) to generate countercyclical dynamics
    in borrowing constraints
  - Exogenous breach punishment is well-defined (output loss and/or temporary autarky with re-entry probability)
  - Lenders are risk-neutral and competitive, pricing bonds at expected discounted value net of breach
    probability
  failure_modes:
  - With i.i.d. shocks the negative interest-rate/output correlation still arises but the trade-balance/output
    correlation becomes counterfactually positive
  - With complete contingent markets the operator degenerates—default never arises and all state-dependence
    vanishes
  - Exogenous punishment costs may be implausible; endogenous punishment mechanisms (e.g., reputation)
    require different operator structure
sources:
- id: W1597049462
  title: Default Risk and Income Fluctuations in Emerging Economies
  url: https://doi.org/10.1257/aer.98.3.690
solves:
- P-default-risk-and-income-fluctuations-in-emerging-economi
uses:
- game_theoretic_or_mechanism_design
breaks_obstacle:
- complete-markets-no-equilibrium-default
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: ac0eeaf34fc3
  domain_engineer:
    role: eng-03
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 63.21
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Sovereign default occurs in equilibrium because asset markets are incomplete, and default incentives and interest rates are higher in recessions because a risk-averse borrower finds it more costly to repay non-contingent debt when income falls [s:002].
- **The Trick:** Model the borrower as a benevolent government with incomplete markets (only time- and state-invariant bonds) and an option to default, so that bond prices reflect endogenous default probabilities and become state-dependent—tighter in recessions than in booms [s:004][s:008].
- **Counterfactual:** Under complete contingent-asset markets, default never arises in equilibrium, default premia are never observed, and default incentives are higher in booms—the opposite of what emerging-market data show [s:006].

## 1. What Was the Problem?
Emerging markets experience volatile business cycles and frequent crises linked to cyclical changes in access to international credit [s:003]. Interest rate spreads are highly countercyclical: when output collapses, spreads spike, as seen during Argentina's December 2001 default on $100 billion of external debt (37% of 2001 GDP) [s:016]. Consumption is more volatile than output, the trade balance is countercyclical, and interest rates are negatively correlated with output [s:017]. The mean spread in Argentina from 1983 to 2001 was 10.25% [s:017]. No existing model simultaneously explained why default risk rises in recessions, why interest rates are countercyclical, and why trade balances move opposite to output—all at once [s:003][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The dominant framework—Eaton and Gersovitz (1981) with complete contingent assets—assumes a participation constraint where default is a voluntary breach [s:004][s:006]. Under complete markets, default never arises in equilibrium, so default premia are never observed [s:006]. Worse, default incentives are higher in booms (when output is high and repayment is "efficient"), which contradicts the empirical fact that spreads are countercyclical [s:006]. The bottleneck was the assumption of a complete set of contingent assets: without incomplete markets, the model cannot generate equilibrium default with positive probability, nor can it produce the observed negative correlation between interest rates and output [s:006][s:014].

## 3. What Solution Worked
Arellano builds a small open economy model with incomplete asset markets (only non-contingent bonds), a risk-averse benevolent government borrower, and risk-neutral competitive foreign creditors [s:007][s:004]. Default is endogenous: the government compares the value of staying in the contract $v_c(B,y)$ against the value of defaulting $v_d(y)$, which involves output losses and temporary financial autarky [s:010]. Bond prices satisfy $q = (1-\delta)/(1+r)$, where $\delta$ is the endogenous default probability [s:009]. Default sets are shrinking in assets (Proposition 1), so more debt means default is optimal in more states [s:012]. With persistent shocks, bond prices become state-dependent: recessions carry tighter borrowing constraints and higher interest rates than booms [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The government observes income shock $y$, then decides whether to repay or default by comparing $v_c(B,y)$ and $v_d(y)$ [s:011].
2. Default value $v_d(y)$ includes output loss ($y^{def}$) and a probability $\theta$ of re-entering credit markets; it is independent of current assets $B$ [s:010][s:012].
3. Because $v_c$ increases in $B$ while $v_d$ is constant in $B$, default sets shrink as assets rise—more debt means default is optimal in more income states (Proposition 1) [s:012].
4. Bond prices $q(B', y)$ reflect the endogenous default probability and depend on both debt level and current shock [s:013].
5. With persistent shocks ($\rho = 0.945$), a low income shock today predicts low income tomorrow, raising default risk and tightening borrowing constraints in recessions [s:020][s:021].
6. This generates countercyclical interest rates, a negative trade-balance/output correlation, and higher consumption volatility than output—all matching Argentine data [s:005][s:017].
7. Calibration targets: 3% default probability, 5.53% average debt service to GDP, and trade balance volatility of 1.75 [s:020].

## 5. Concrete Walkthrough / Core Equation
The core pricing identity is $q = (1 - \delta)/(1 + r)$, linking bond prices to default probability and the risk-free rate [s:009]. Consider a toy example: risk-free rate $r = 0.017$ (matching Argentina's calibrated 1.7% quarterly yield [s:020]) and default probability $\delta = 0.03$ (matching the 3% target [s:020]). Then $q = (1 - 0.03)/(1 + 0.017) = 0.97 / 1.017 \approx 0.95379$. The country gross interest rate is $1/q \approx 1.04845$, and the spread is $1/q - (1+r) \approx 0.03145$, or about 3.15% [d:toy_check].

```python
# [d:toy_check]
import numpy as np

r = 0.017       # risk-free quarterly rate (calibrated: 1.7%)
delta = 0.03    # default probability (calibrated: 3%)

# Core identity: q = (1 - delta) / (1 + r)
q = (1 - delta) / (1 + r)

# Country gross interest rate
gross_rate = 1 / q

# Spread = country rate minus risk-free rate
spread = gross_rate - (1 + r)

# Verify identity: q * (1 + r) == (1 - delta)
assert np.isclose(q * (1 + r), 1 - delta), "Pricing identity failed"

# Verify spread is positive and reasonable
assert spread > 0, "Spread should be positive"
assert np.isclose(spread, 0.03145, atol=1e-3), "Spread mismatch"

print(f"Bond price q = {q:.5f}")
print(f"Gross rate = {gross_rate:.5f}")
print(f"Spread = {spread:.5f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The model successfully matches several Argentine business cycle facts: high volatility of interest rates, negative correlation of output and consumption with interest rate spreads, negative correlation between trade balance and output, and higher consumption volatility relative to output [s:005][s:017]. It also predicts Argentina's default episode with high interest rates and consumption collapse [s:005]. However, the main anomaly is the low average spread the benchmark model generates [s:005]. The calibrated re-entry probability of $\theta = 0.282$ is consistent with Gelos et al. (2002) estimates [s:020]. The model's predictions rely critically on persistent income shocks ($\rho = 0.945$); with i.i.d. shocks, the negative interest-rate/output correlation still arises but produces a counterfactual positive trade-balance/output correlation [s:016]. The model also assumes exogenous default costs (output loss and autarky duration), though endogenous mechanisms exist in the broader literature [s:010].
