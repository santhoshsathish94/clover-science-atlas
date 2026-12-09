---
schema_version: '2.1'
id: W3123780046
kind: solved_problem
title: 'Macroprudential Policy, Countercyclical Bank Capital Buffers, and Credit Supply: Evidence from
  the Spanish Dynamic Provisioning Experiments'
year: 2017
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: d5b911068a4bab2e1ef7c85207b3ef707d912303fcb182373d9f68cc09493128
raw_observation:
  what_was_getting_in_the_way: No empirical study had ever estimated the real impact of a time-varying
    macroprudential policy on credit supply cycles because banks were all affected uniformly, leaving
    no natural variation to exploit for causal identification [s:003].
  what_changed: The authors exploited four revisions to Spain's dynamic provisioning formula (introduced
    2000, revised four times), which imposed different provisioning requirements on banks depending on
    their loan portfolio composition across six risk buckets, creating differential exposure to each policy
    shock [s:001][s:008].
  what_moved: A 1 percentage point increase in capital buffers extended credit to firms by 9 percentage
    points, increasing firm employment by 6 percentage points and survival by 1 percentage point [s:001].
one_sentence_insight: Countercyclical capital buffers built in good times smooth credit supply cycles
  and support firm performance in downturns, but only when banks hold sufficient buffers and are not constrained
  by high nonperforming loans or leverage.
the_trick: Spain's dynamic provisioning formula applied six risk buckets with different parameters to
  each bank's loan portfolio, so any policy revision hit banks with different portfolio compositions by
  different amounts—creating a deterministic, formula-driven treatment intensity that was orthogonal to
  contemporaneous firm demand [s:008][s:009]. The authors then ran a difference-in-difference design at
  the bank-firm-loan level, comparing changes in committed credit from the same bank to the same firm
  before and after each shock, with firm fixed effects absorbing demand and bank controls absorbing fundamentals
  [s:005][s:014]. The formula-determined requirement instrumented actual provisioning choices, yielding
  a strong first stage (0.711***) and a total causal effect of −0.397 on credit supply [s:022].
counterfactual: Without the formula-driven differential exposure, every bank faces the same policy shock
  simultaneously, making it impossible to separate the policy's causal effect on credit supply from aggregate
  demand shifts, monetary policy changes, or other confounders [s:003][s:012]. Without dynamic provisioning
  itself, banks would have been forced to recognize losses through specific provisions during the crisis,
  depleting capital exactly when profits were low and equity was costly, magnifying the credit crunch
  [s:010].
enabling_conditions:
- Spain's dynamic provisioning formula was deterministic and portfolio-composition-dependent, creating
  exogenous cross-bank variation in treatment intensity from the same policy change [s:008][s:009].
- Bank-firm-loan-level credit register data were available, enabling firm fixed effects to absorb firm-level
  credit demand and bank controls to absorb bank fundamentals [s:005][s:014].
- Four distinct policy revisions over time provided multiple natural experiments with different treatment
  intensities, allowing robustness checks across shocks [s:001][s:008].
- The formula was applied to pre-existing portfolios (e.g., 1998:Q4 for the 2000 introduction), ensuring
  treatment intensity was determined before the policy existed and was orthogonal to contemporaneous firm
  behavior [s:013].
problem_structure:
  objects: Bank-firm-loan relationships with committed credit amounts, bank loan portfolios partitioned
    into six risk buckets with bucket-specific provisioning parameters, and firm balance sheets including
    assets, employment, and survival status [s:005][s:008].
  unknown: The causal effect (β) of a change in countercyclical capital buffer requirements on credit
    supply, firm employment, and firm survival, identified from differential exposure to deterministic
    provisioning formula revisions [s:005][s:012].
  constraints: Treatment intensity is determined by a deterministic formula applied to pre-existing loan
    portfolios, orthogonal to contemporaneous firm demand; firm fixed effects absorb firm-level demand;
    bank controls absorb bank fundamentals; the instrument must have a strong first stage [s:013][s:014][s:022].
  objective: Identify and estimate the causal effect of countercyclical capital buffer changes on real
    economic outcomes (credit supply, employment, firm survival) using difference-in-difference with formula-driven
    instrumental variation [s:005][s:012].
  regime: Panel of Spanish banks and firms observed quarterly from 2000 through the financial crisis,
    with four policy revisions creating distinct treatment shocks; effects differ between good times (substitution
    within three quarters) and bad times (binding credit constraints) [s:006][s:007].
  invariants: The provisioning formula parameters are deterministic and publicly known; the six risk buckets
    and their parameters are fixed for each policy revision; treatment intensity for each bank is fully
    determined by its pre-existing portfolio composition and the formula, independent of firm-level conditions
    [s:008][s:009][s:013].
failed_attempts:
- approach: Uniform policy shock identification—observing aggregate lending changes after a macroprudential
    policy change that affected all banks equally
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: When all banks are affected uniformly by a policy change, any observed change in aggregate
    lending could reflect shifts in firm-level credit demand, monetary policy, or other macroeconomic
    confounders rather than the policy itself, making causal identification impossible [s:003][s:012].
  span: s:003
- approach: Simple before-after comparison of bank lending without controlling for firm demand or bank
    fundamentals
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without firm fixed effects to absorb firm-level demand and bank controls to absorb bank
    fundamentals, the estimated effect conflates the policy's impact on credit supply with changes in
    firm borrowing demand or bank-specific characteristics that correlate with both provisioning requirements
    and lending behavior [s:012].
  span: s:012
operator_interface:
  requires:
  - A deterministic formula mapping each unit's pre-existing composition to a distinct treatment intensity
    under the same policy change
  - Panel data at the unit-pair level (e.g., lender-borrower) with sufficient pre-period observations
    to compute treatment intensity orthogonal to contemporaneous outcomes
  - A policy shock that varies across units by formula but is invariant to unit-level demand or unobserved
    confounders
  produces:
  - Causal estimate of policy effect on real outcomes, identified by within-unit-pair before-after comparison
    net of unit fixed effects
  - Treatment-intensity-weighted dose-response curve linking policy magnitude to outcome magnitude
  conflicts_with:
  - When all units face identical treatment intensity (no cross-unit variation), the design collapses
    to a simple before-after comparison confounded by aggregate shocks
  - When units can freely substitute away from treated counterparts (regulatory arbitrage), the exclusion
    restriction is violated and estimates are biased toward zero
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'A deterministic, composition-dependent formula applied to pre-existing unit portfolios
    generates differential treatment intensity across units from a single uniform policy change, enabling
    difference-in-difference identification of causal effects by comparing within-unit-pair outcomes before
    and after the shock while instrumenting actual behavioral responses with the formula-determined requirement.

    '
  before_state: 'A uniform policy change affects all units simultaneously; each unit''s exposure to the
    shock is unobservable or confounded with contemporaneous demand, making it impossible to separate
    policy effects from aggregate or demand-driven variation.

    '
  obstacle: 'No natural cross-unit variation in treatment intensity exists because the policy applies
    uniformly, so any observed outcome change could reflect aggregate demand shifts, monetary conditions,
    or other confounders rather than the policy itself.

    '
  transformation: 'Apply a deterministic formula—whose parameters vary by unit composition—to each unit''s
    pre-period portfolio, producing a unit-specific treatment intensity that is (1) orthogonal to contemporaneous
    outcomes by construction (pre-period only), (2) varies across units by design, and (3) instruments
    actual behavioral responses in a second stage. Combine with a difference-in-difference regression
    at the unit-pair level with pair fixed effects absorbing demand-side confounders.

    '
  invariant_exploited: 'The formula is deterministic and depends only on pre-period portfolio composition,
    so the treatment intensity is invariant to contemporaneous demand shocks and unobserved unit-level
    confounders—creating exogenous cross-unit variation from a uniform policy change.

    '
  cost_paid: 'Requires granular unit-level portfolio composition data and a deterministic formula with
    known parameters; treatment intensity is only as good as the formula''s fidelity to actual policy
    transmission; first-stage strength depends on how much the formula-driven requirement diverges from
    actual behavioral choices; external validity limited to settings where a similar composition-dependent
    formula exists.

    '
  preconditions:
  - A deterministic, publicly specified formula maps unit composition to treatment intensity (not discretionary
    or opaque)
  - Pre-period portfolio data available before the policy shock to compute treatment intensity orthogonal
    to contemporaneous outcomes
  - Units cannot perfectly substitute away from treated counterparts (limited regulatory arbitrage)
  - Panel data at the unit-pair level with enough pre- and post-period observations
  failure_modes:
  - When all units have identical portfolio composition, treatment intensity does not vary and the design
    reduces to a confounded before-after comparison
  - When units freely substitute to untreated counterparts (regulatory arbitrage), the exclusion restriction
    fails and causal estimates are biased toward zero
  - When pre-existing buffers are too small relative to the shock magnitude, the policy channel is saturated
    and the instrument loses power
  - When the formula is endogenous to the policy (i.e., the formula itself was chosen in response to the
    same shock), the orthogonality assumption breaks
sources:
- id: W3123780046
  title: 'Macroprudential Policy, Countercyclical Bank Capital Buffers, and Credit Supply: Evidence from
    the Spanish Dynamic Provisioning Experiments'
  url: https://doi.org/10.1086/694289
solves:
- P-macroprudential-policy-countercyclical-bank-capital-buff
uses:
- deterministic-formula-differential-exposure
- bank-firm-difference-in-difference
breaks_obstacle:
- uniform-policy-shock-no-variation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: cb7de29eec41
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 60.6
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** No empirical study had ever estimated the real impact of a time-varying macroprudential policy on credit supply cycles because banks were all affected uniformly, leaving no natural variation to exploit for causal identification [s:003].
- **What Changed:** The authors exploited four revisions to Spain's dynamic provisioning formula (introduced 2000, revised four times), which imposed different provisioning requirements on banks depending on their loan portfolio composition across six risk buckets, creating differential exposure to each policy shock [s:001][s:008].
- **What Moved:** A 1 percentage point increase in capital buffers extended credit to firms by 9 percentage points, increasing firm employment by 6 percentage points and survival by 1 percentage point [s:001].
- **One-Sentence Insight:** Countercyclical capital buffers built in good times smooth credit supply cycles and support firm performance in downturns, but only when banks actually hold sufficient buffers and are not constrained by high nonperforming loans or leverage [s:007].
- **The Trick:** A difference-in-difference design comparing lending by the same bank before and after each policy shock, simultaneously to the same firm, where banks are differentially affected by the deterministic provisioning formula based on their pre-existing loan portfolios [s:005][s:012].
- **Counterfactual:** Without dynamic provisioning, banks would have been forced to recognize losses through specific provisions during the crisis, depleting capital exactly when profits were low and equity was costly, magnifying the credit crunch [s:010].

## 1. What Was the Problem?

Banking crises are recurrent phenomena that generally follow periods of strong credit growth, and their damaging real effects generated broad agreement that financial regulation needs a macroprudential dimension [s:002]. The specific problem was that credit cycles are procyclical: banks lend excessively in booms and contract sharply in downturns because of agency frictions in bank-firm relationships [s:003]. When bank balance sheets weaken during crises, credit crunches ensue, harming firms that cannot easily substitute credit [s:002]. Regulators wanted to build countercyclical capital buffers during good times that banks could draw down in bad times to mitigate credit crunches, but no empirical evidence existed on whether such time-varying macroprudential tools actually worked [s:003]. The challenge was to measure the real economic effects—credit supply, firm employment, firm survival—of a macroprudential policy intervention that varied over time and affected banks differently [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was identification: to estimate causal effects of macroprudential policy, researchers needed variation in policy exposure across banks at the same point in time, but most regulatory changes affected all banks uniformly [s:003]. Without differential exposure, any observed change in lending could reflect aggregate demand shifts, monetary policy, or other confounders rather than the policy itself [s:012]. Prior work could not separate the effect of capital requirements on credit supply from firm-level demand for credit or from bank fundamentals that might correlate with both provisioning requirements and lending behavior [s:012]. The authors needed data at the bank-firm-loan level to control for firm demand and bank characteristics simultaneously, and they needed a policy shock that was orthogonal to firm fundamentals but varied across banks based on observable portfolio composition [s:005][s:019].

## 3. What Solution Worked

The solution was to exploit Spain's dynamic provisioning system, introduced in 2000 and revised four times, which imposed formula-based provisioning requirements that varied across banks depending on their loan portfolio composition across six risk buckets [s:008][s:001]. The formula required banks to build provisions in good times (when specific provisions were below the formula-based average) and allowed drawdowns in bad times (when specific provisions exceeded the average), creating countercyclical buffers [s:004][s:009]. The authors used a difference-in-difference design comparing lending by the same bank before and after each policy shock, simultaneously to the same firm, where the treatment intensity (change in provisioning requirement) was determined by the deterministic formula applied to each bank's pre-existing loan portfolio [s:005][s:012]. They matched credit register data with firm balance sheets and firm death registers to assess effects on firm-level total assets, employment, and survival [s:005]. The key identification came from the fact that the policy shock was orthogonal to firm fundamentals (demand), as shown by robustness checks including firm fixed effects and firm characteristics [s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Formula creates differential exposure:** The dynamic provisioning formula applied six risk buckets with different parameters to each bank's loan portfolio, so banks with different portfolio compositions faced different provisioning requirements from the same policy change [s:008][s:009].
2. **Pre-period portfolio determines treatment:** For the 2000 introduction, the authors applied the formula to the 1998:Q4 loan portfolio (before the policy existed), creating a bank-specific treatment intensity scaled by total assets, orthogonal to contemporaneous firm demand [s:013].
3. **Difference-in-difference at bank-firm level:** The regression compared changes in committed credit from bank b to firm f before and after the shock, with firm fixed effects absorbing firm-level demand, and bank controls absorbing bank fundamentals [s:014].
4. **Instrumenting actual provisioning choices:** The formula-determined requirement (Dynamic Provision for 1998:Q4) instrumented the actual Dynamic Provision Funds chosen by banks during the impact period, with a first-stage coefficient of 0.711*** and second-stage coefficient of −0.558***, implying a total effect of −0.397 [s:022].
5. **Real effects emerge only in bad times:** In good times (2000 introduction), firms substituted credit from less affected banks within three quarters, showing no impact on firm assets, employment, or survival [s:006]. In bad times (crisis revisions), a 1 percentage point increase in capital buffers extended credit by 9 percentage points, increased employment by 6 percentage points, and increased survival by 1 percentage point [s:001][s:007].
6. **Composition effects matter:** Higher capital requirements in good times induced banks to supply more credit to firms with higher ex ante interest paid, leverage, and ex post default, suggesting increased risk-taking [s:006][s:007].
7. **Buffer depletion limits effectiveness:** The positive effects of countercyclical buffers were lower when banks had higher nonperforming loans and leverage ratios, suggesting a binding market constraint for weaker banks [s:007].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified two-bank example where the dynamic provisioning formula determines each bank's required provision based on its loan portfolio composition. [d:toy_check]

Bank A has a portfolio concentrated in intermediate-risk business loans (parameter b = 0.02), while Bank B has a portfolio concentrated in high-risk consumer loans (parameter b = 0.04). When the policy shock increases the provisioning parameter, Bank B faces a larger increase in required provisions per unit of credit exposure. The difference-in-difference estimator compares the change in lending from Bank A to firms it serves versus the change in lending from Bank B to the same firms, before and after the shock. The coefficient β captures how much more Bank B reduced lending relative to Bank A, identifying the causal effect of higher provisioning requirements on credit supply. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Two banks with different risk exposures
# Bank A: intermediate-risk portfolio, b_A = 0.02
# Bank B: high-risk portfolio, b_B = 0.04
# Policy shock increases provisioning parameter by delta = 0.01

b_A, b_B = 0.02, 0.04
delta = 0.01
exposure_A, exposure_B = 100, 100  # normalized credit exposure

# Change in required provisions (treatment intensity)
treatment_A = b_A * delta * exposure_A  # = 0.02
treatment_B = b_B * delta * exposure_B  # = 0.04

# Observed lending changes (before vs after shock)
# Suppose true causal effect: beta = -2.0 (lending drops 2% per 1% provision increase)
beta_true = -2.0
lending_change_A = beta_true * treatment_A  # = -0.04
lending_change_B = beta_true * treatment_B  # = -0.08

# Difference-in-difference estimate
beta_estimated = (lending_change_B - lending_change_A) / (treatment_B - treatment_A)

# Verify estimator recovers true parameter
assert np.isclose(beta_estimated, beta_true, rtol=1e-10), "DiD estimator failed"
print(f"Estimated beta: {beta_estimated:.3f}, True beta: {beta_true:.3f}")
```

## 6. Verification & Where It Breaks

The identification strategy relies on the policy shock being orthogonal to firm fundamentals, which the authors verify through robustness checks including firm fixed effects, firm characteristics, and province-industry fixed effects, all yielding similar coefficients [s:019]. The instrument (formula-determined provisioning) has a strong first stage (0.711***), avoiding weak instrument problems [s:022]. However, the approach breaks down when banks face binding market constraints: the positive effects of countercyclical buffers are lower when banks have higher nonperforming loans and leverage ratios, suggesting that weaker banks cannot use their buffers effectively [s:007]. The policy also induces unintended consequences: higher capital requirements in good times cause banks to search for yield by lending to riskier firms with higher ex ante interest paid and leverage, potentially increasing systemic risk [s:006]. Regulatory arbitrage occurs when firms shift borrowing to nonregulated entities (foreign branches in Spain were not subject to dynamic provisioning) or to less affected regulated banks [s:008]. Finally, the ex ante buffers were relatively small (approximately 1 percent of total assets and 84 percent of total provisions in 2007:Q4) compared to the crisis shock, and were almost depleted by the end of 2010, limiting their effectiveness during severe downturns [s:010][s:011].
