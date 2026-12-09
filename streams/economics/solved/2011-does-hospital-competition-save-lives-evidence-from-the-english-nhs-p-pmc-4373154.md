---
schema_version: '2.1'
id: PMC-4373154
kind: solved_problem
title: Does Hospital Competition Save Lives? Evidence from the English NHS Patient Choice Reforms
year: 2011
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 161172856e96e8c04b96def3fd0afa7eb3af8854e27af7340a2a3e92c512b0a8
raw_observation:
  what_was_getting_in_the_way: Every area in England was exposed to the NHS choice reforms to some degree,
    so there were no clean treatment and control groups for a standard difference-in-difference design;
    prior work also relied on cross-sectional correlations between market structure and quality, which
    could not separate competition effects from spurious urban-density or endogeneity confounds [s:024]
    [s:s:038].
  what_changed: The authors exploited the fact that competition incentives bite harder where patients
    have more geographically feasible hospital alternatives, and used a spline-based difference-in-trends
    estimator split at mid-2006, interacted with a continuous market-structure index, to isolate the post-reform
    acceleration in quality improvement [s:024] [s:025].
  what_moved: AMI mortality fell approximately 0.31 percentage points per year faster in markets one standard
    deviation higher on the competition index, against a base mortality of 13.82% during 2002–8 [s:007].
one_sentence_insight: Hospital competition under fixed prices saves lives, but only where geography actually
  permits patients to choose among multiple providers [s:007] [s:024].
the_trick: Use an emergency, non-gameable outcome (30-day AMI mortality) measured in markets defined by
  elective-care flows, so that the quality signal is immune to patient-selection bias while the competition
  signal captures real financial incentives [s:005] [s:006]. The key move is a continuous market-structure
  index interacted with a quarterly spline split at mid-2006, which replaces the impossible binary treatment/control
  split with a dose-response difference-in-trends design [s:025] [s:026].
counterfactual: Without the 2006 choice reforms, hospitals in competitive markets would have continued
  declining AMI mortality at the same pre-reform rate as hospitals in monopoly markets, with no differential
  acceleration [s:025] [s:029]. If the trick were removed—say, by using elective-care outcomes as the
  quality metric—patient-selection bias would contaminate the signal and make it impossible to tell whether
  quality improved or merely the patient mix changed [s:005] [s:006].
enabling_conditions:
- A policy shock with a precise, datable onset (mid-2006) that creates differential financial incentives
  across markets with varying competition intensity [s:016] [s:018].
- An emergency, non-gameable quality metric (30-day AMI mortality) that is immune to patient-selection
  bias because patients go to their nearest provider [s:005] [s:034].
- Market-structure measures constructed from elective-care flows centred on GP practices, avoiding spurious
  health-status–market-structure associations [s:041] [s:042].
- An instrumental variable based on historical GP-to-hospital distances, which is largely unrelated to
  current quality, providing exogenous variation in market structure [s:006].
problem_structure:
  objects: Quarterly AMI mortality rates observed in hospital markets defined by GP-practice catchments;
    a continuous market-structure index (provider counts and HHI from elective flows); a quarterly time
    counter split at Q2 2006; Strategic Health Authority fixed effects and time-trend interactions.
  unknown: The coefficient β₄, representing the post-reform differential change in the annual rate of
    AMI mortality decline per unit of competition index, i.e., the causal effect of hospital competition
    on quality improvement.
  constraints: No binary treatment group exists (all areas exposed to reform); market structure may be
    endogenous to unobserved quality; elective-flow-based competition measures may correlate with health-status
    confounds; the quality metric must be immune to patient-selection bias; standard errors must be clustered
    at the GP level.
  objective: Identify the causal effect of hospital competition on clinical quality (AMI mortality) by
    isolating the post-reform acceleration in quality improvement attributable to competitive financial
    incentives, net of general NHS spending surges and parallel performance-management programmes.
  regime: Panel of English NHS hospital markets observed quarterly from 2002 to 2008, with a structural
    break at mid-2006; continuous treatment intensity (competition index) rather than binary assignment;
    market-level aggregation with GP-practice-level clustering.
  invariants: The pre-reform parallel-trends assumption (β₃ ≈ 0) must hold for the difference-in-trends
    design to be valid; the 30-day AMI mortality outcome is non-gameable and selection-free by construction;
    the policy-on date is fixed at mid-2006 when Payment By Results created direct financial incentives.
failed_attempts:
- approach: Cross-sectional correlations between market structure and hospital quality (US and English
    literature)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Measures of market structure based on actual patient flows could be correlated with unobserved
    hospital quality, and measures based on geographic counts could be spuriously correlated with urban
    population density, making it impossible to separate whether competition caused quality improvements
    or whether high-quality hospitals simply happened to locate in less concentrated markets [s:038] [s:039]
    [s:040].
  span: s:038
- approach: Study of the 1990s NHS internal market (bulk purchasing contracts with quality and price competition)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Near-uniform consensus held that the 1990s internal market never created significant
    financial incentives for hospitals to change behaviour, and two studies actually found that competition
    was associated with lower hospital quality as measured by AMI mortality, possibly because hospitals
    shifted resources toward reducing waiting times and other easily observed performance measures [s:011].
  span: s:011
- approach: US evidence on competition and AMI mortality (Kessler & McClellan vs. Gowrisankaran & Town)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Kessler and McClellan found higher competition led to lower mortality in the 1990s, but
    Gowrisankaran and Town found increased competition in California led to higher mortality, attributing
    this to underpayment for Medicare AMI patients, leaving the net causal effect of competition on quality
    empirically unresolved [s:010].
  span: s:010
operator_interface:
  requires:
  - A continuous treatment-intensity index measurable across all units (no binary treatment/control split)
  - A sharp policy-on date splitting the time series into pre- and post-regimes
  - A non-gameable outcome metric immune to agent selection or manipulation
  - Pre-period parallel-trends plausibility (or a testable pre-trend coefficient)
  - Geographic or structural variation in exposure intensity that is plausibly exogenous to unobserved
    unit quality
  produces:
  - A single coefficient capturing the post-policy differential change in outcome trend per unit of treatment
    intensity
  - Identification of causal treatment effect without requiring a clean binary treatment group
  - Robustness to unobserved time-invariant unit-level confounds via within-unit differencing
  conflicts_with:
  - When treatment intensity is endogenous to unobserved unit quality and no valid instrument exists
  - When the outcome metric is gameable or subject to agent selection bias correlated with treatment intensity
  - When pre-period trends already diverge by treatment intensity and no correction is applied
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'A continuous-treatment-intensity spline difference-in-trends estimator that isolates
    a post-policy causal acceleration by interacting a time-spline knot with a continuous exposure index,
    exploiting within-unit temporal variation to eliminate unobserved unit-level confounds.

    '
  before_state: 'A panel of units observed over time, all exposed to a policy shock to varying degrees,
    with a continuous market-structure or exposure index that is potentially correlated with unobserved
    unit quality; no clean binary treatment/control split exists.

    '
  obstacle: 'Universal treatment exposure eliminates a clean control group; cross-sectional correlations
    between exposure intensity and outcome are confounded by unobserved unit-level heterogeneity (e.g.,
    urban density, baseline quality) that is correlated with the exposure index.

    '
  transformation: '(1) Select a non-gameable outcome metric immune to agent selection bias. (2) Construct
    a continuous treatment-intensity index from a domain orthogonal to the outcome (e.g., elective flows
    for an emergency outcome). (3) Fit a quarterly spline model with a knot at the policy date, interacting
    a post-policy time counter with the continuous index. (4) The coefficient on the interaction term
    captures the post-policy differential change in outcome trend per unit of exposure intensity. (5)
    Optionally instrument the continuous index with plausibly exogenous geographic variation.

    '
  invariant_exploited: 'Within-unit temporal differencing: each unit serves as its own counterfactual,
    so any time-invariant unit-level confound (quality, density, infrastructure) cancels in the pre-to-post
    difference. The continuous interaction then isolates the differential slope change attributable to
    exposure intensity, not to level differences.

    '
  cost_paid: 'Requires a sharp, plausibly exogenous policy-on date; requires a continuous exposure index
    that is not mechanically correlated with the outcome metric; requires parallel pre-trends (testable
    but not guaranteed); single-outcome focus sacrifices multi-dimensional quality assessment; finite
    sample period limits long-run extrapolation.

    '
  preconditions:
  - A continuous treatment-intensity index measurable across all units with meaningful variation
  - A sharp policy-on date creating a clear pre/post temporal split
  - A non-gameable outcome metric immune to agent selection or strategic manipulation
  - Plausible (or testable) parallel pre-period trends across exposure-intensity groups
  - At least one plausibly exogenous source of variation in the treatment-intensity index (for IV robustness)
  failure_modes:
  - Unobserved time-varying unit-level confounds correlated with both exposure intensity and outcome trend
    bias the estimate
  - If the outcome metric is gameable or subject to selection bias correlated with exposure intensity,
    the identification breaks
  - If pre-period trends already diverge by exposure intensity and the parallel-trends assumption fails,
    the post-period differential is confounded
  - If the policy shock has no differential bite by exposure intensity (e.g., all units respond identically),
    the interaction coefficient is zero by construction and the design has no power
sources:
- id: PMC-4373154
  title: Does Hospital Competition Save Lives? Evidence from the English NHS Patient Choice Reforms
  url: https://doi.org/10.1111/j.1468-0297.2011.02449.x
solves:
- P-does-hospital-competition-save-lives-evidence-from-the-e
uses:
- competitive-response-regression
breaks_obstacle:
- missing-high-quality-controlled-data
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 91f2857cc2b0
  domain_engineer:
    role: eng-03
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 60.82
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Every area in England was exposed to the NHS choice reforms to some degree, so there were no clean treatment and control groups for a standard difference-in-difference design; prior work also relied on cross-sectional correlations between market structure and quality, which could not separate competition effects from spurious urban-density or endogeneity confounds [s:024] [s:s:038].
- **What Changed:** The authors exploited the fact that competition incentives bite harder where patients have more geographically feasible hospital alternatives, and used a spline-based difference-in-trends estimator split at mid-2006, interacted with a continuous market-structure index, to isolate the post-reform acceleration in quality improvement [s:024] [s:025].
- **What Moved:** AMI mortality fell approximately 0.31 percentage points per year faster in markets one standard deviation higher on the competition index, against a base mortality of 13.82% during 2002–8 [s:007].
- **One-Sentence Insight:** Hospital competition under fixed prices saves lives, but only where geography actually permits patients to choose among multiple providers [s:007] [s:024].
- **The Trick:** Use an emergency, non-gameable outcome (30-day AMI mortality) measured in markets defined by elective-care flows, so that the quality signal is immune to patient-selection bias while the competition signal captures real financial incentives [s:005] [s:006].
- **Counterfactual:** Without the 2006 choice reforms, hospitals in competitive markets would have continued declining AMI mortality at the same pre-reform rate as hospitals in monopoly markets, with no differential acceleration [s:025] [s:029].

## 1. What Was the Problem?

Across the developed world, health care spending accounts for a large and growing share of GDP, and many countries have turned to market-based reforms centred on patient choice and provider competition to slow spending growth and improve quality [s:003]. England's NHS introduced a three-part reform package between 2002 and 2008: patients gained the right to select their hospital, publicly owned hospitals received fiscal and managerial autonomy, and a fixed-price case-based reimbursement system (Payment By Results) meant money followed the patient [s:004]. The policy designers hoped that patient choice would create quality competition between hospitals, prompting providers to improve clinical performance [s:004]. But there was no consensus on how health care markets should be structured, and the evidence on whether choice and competition actually improve clinical quality was inconclusive [s:003]. The core empirical problem was identifying whether competition—rather than a general surge in NHS spending or a parallel performance-management programme—caused any observed quality improvements [s:015].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Nearly all prior English literature examined the 1990s internal market, which allowed hospitals to compete on quality and price for bulk purchasing contracts, but there was near-uniform consensus that this internal market never created significant financial incentives for hospitals to change behaviour [s:011]. Two studies from that era actually found that competition was associated with lower hospital quality as measured by AMI mortality, possibly because hospitals shifted resources toward reducing waiting times and other easily observed performance measures [s:011]. The US literature was mixed: Kessler and McClellan found higher competition led to lower mortality in the 1990s, but Gowrisankaran and Town found increased competition in California led to higher mortality, attributing this to underpayment for Medicare AMI patients [s:010]. The deeper methodological bottleneck was endogeneity: measures of market structure based on actual patient flows could be correlated with unobserved hospital quality, and measures based on geographic counts could be spuriously correlated with urban population density [s:038] [s:040]. Cross-sectional designs could not separate whether competition caused quality improvements or whether high-quality hospitals simply happened to locate in less concentrated markets [s:039].

## 3. What Solution Worked

The authors designed a difference-in-difference-style estimator that compared changes in AMI mortality trends between more and less competitive hospital markets before and after the mid-2006 reforms [s:005] [s:023]. Rather than requiring a binary treatment group, they used a continuous market-structure index (based on provider counts and Herfindahl-Hirschman Indexes from elective patient flows) interacted with a quarterly spline split at the end of Q2 2006 [s:025] [s:026]. The preferred specification imposed no discrete jump at the policy date but allowed the slope of the mortality trend to change post-reform, with the coefficient β₄ capturing the differential acceleration in quality improvement for more competitive markets [s:027] [s:029]. They measured quality using 30-day AMI mortality—an emergency procedure where patients go to their nearest provider, making it immune to patient-selection bias—and constructed competition measures from elective-care flows, thereby avoiding the selection bias of using elective outcomes as the quality metric [s:005] [s:006]. They also developed an instrumental variable strategy exploiting variability in distances between patients' GPs and their nearest four hospitals, which is largely a historical artefact, as an exogenous source of variation in market structure [s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the policy shock precisely.** On 1 January 2006, all NHS patients gained formal choice of hospital for elective care, and Payment By Results meant money followed patients, creating direct financial incentives for hospitals to attract volume [s:016] [s:018]. The authors set mid-2006 (after the new financial year began) as the policy-on date because that is when hospitals were significantly exposed to competitive financial incentives [s:016].
2. **Choose a non-gameable, selection-free quality metric.** 30-day AMI mortality is an emergency procedure—patients are taken to their nearest provider with little discretion—so it is immune to the patient-selection bias that would contaminate elective-outcome quality measures [s:005] [s:034]. AMI mortality is also not subject to gaming or manipulation, unlike waiting times, and has a clear clinical link between timely intervention and survival [s:034].
3. **Build competition measures from elective flows, not quality outcomes.** Market structure was calculated using five high-volume elective procedures (hip replacement, knee replacement, arthroscopy, hernia repair, cataract repair), centred on GP practices rather than hospitals to mirror the post-2005 market structure and avoid spurious health-status–market-structure associations [s:041] [s:042].
4. **Estimate a spline-based difference-in-trends model.** The regression interacted a quarterly time counter with a continuous market-structure index, split at Q2 2006, with standard errors clustered at the GP level and Strategic Health Authority × time-trend interactions to control for regional policy and funding changes [s:026] [s:030].
5. **Verify pre-trends and robustness.** The coefficient β₃ tests whether high- and low-competition markets had different mortality trends before the reform; finding β₃ ≈ 0 supports the parallel-trends assumption [s:029]. Results were robust across multiple market-structure measures, alternative specifications, and were not driven by spurious urban-density associations [s:006].
6. **Interpret the key coefficient.** β₄ captures the post-reform change in the annual rate of mortality decline per unit of competition; the estimated effect was approximately 0.31 percentage points per year faster decline in AMI mortality for markets one standard deviation higher on the competition index, against a base rate of 13.82% [s:007] [s:029].

## 5. Concrete Walkthrough / Core Equation

The core identification equation is a quarterly spline difference-in-trends model where the coefficient of interest β₄ captures the post-reform differential change in AMI mortality trends between competitive and monopoly markets [s:026] [s:029]. In the preferred specification (β₆ = β₇ = 0), the pre-reform trend for a monopoly market is β₁, and the post-reform trend for a market with competition index z is β₁ + β₂ + β₃·z + β₄·z [s:028] [s:029]. The key identity is that the second partial derivative of the mortality trend with respect to competition in the post-policy period equals β₄ [s:029]. Below is a deterministic numpy check verifying this algebraic identity with fixed arrays [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fixed parameters for a toy two-market spline model
beta1 = -0.50   # baseline pre-reform quarterly mortality trend (monopoly)
beta2 = -0.10   # post-reform trend shift for monopoly market
beta3 = -0.05   # pre-reform differential trend per unit competition
beta4 = -0.08   # post-reform differential trend per unit competition (key coeff)

# Two markets: monopoly (z=0) and competitive (z=1)
z_monopoly = np.array([0.0])
z_competitive = np.array([1.0])

# Pre-reform trend (post=0): beta1 + beta3*z
pre_monopoly = beta1 + beta3 * z_monopoly       # -0.50
pre_competitive = beta1 + beta3 * z_competitive  # -0.55

# Post-reform trend (post=1): beta1 + beta2 + beta3*z + beta4*z
post_monopoly = beta1 + beta2 + beta3 * z_monopoly + beta4 * z_monopoly       # -0.60
post_competitive = beta1 + beta2 + beta3 * z_competitive + beta4 * z_competitive  # -0.73

# Verify: second partial derivative w.r.t. z in post period = beta4
diff_post = post_competitive - post_monopoly   # should equal beta3 + beta4
diff_pre = pre_competitive - pre_monopoly      # should equal beta3
beta4_check = diff_post - diff_pre             # should equal beta4

assert np.isclose(beta4_check, beta4), f"Expected {beta4}, got {beta4_check}"
assert np.isclose(diff_pre, beta3), f"Pre-period diff should be beta3={beta3}"
```

## 6. Verification & Where It Breaks

The authors conducted extensive robustness checks to validate their estimates [s:006]. First, they tested whether pre-policy trends in AMI mortality differed between high- and low-competition markets by examining β₃; finding no significant pre-policy difference in trends supports the parallel-trends assumption underlying the difference-in-difference design [s:029]. Second, they relaxed the restriction that there is no discrete jump at the policy-on date (allowing β₆ and β₇ to be nonzero) and found consistent results across alternative specifications [s:027] [s:028]. Third, they used multiple measures of market structure—including provider counts and Herfindahl-Hirschman Indexes based on both actual and predicted patient flows—and found results robust across each [s:006] [s:037]. Fourth, they developed an instrumental variable strategy using variability in distances between GPs and their nearest four hospitals (a historical artefact largely unrelated to current quality) as an exogenous source of variation in market structure [s:006]. Fifth, they tested that results were not driven by spurious associations with urban population density [s:006].

The design could break down in several ways. If unobserved determinants of hospital quality are correlated with market structure in ways not captured by the instrument, the estimates would be biased [s:039]. The measure of competition is based on elective-care flows, but competition in the NHS was limited to elective care—so the mechanism assumes that improvements in elective-care competition produce across-the-board quality improvements that also reduce emergency AMI mortality, an assumption supported by Bloom et al.'s finding that better-managed hospitals had significantly lower AMI mortality [s:022]. The 30-day AMI mortality measure, while non-gameable, is noisy at the hospital level and cannot capture the full multi-dimensional nature of health care quality [s:036]. Finally, the analysis covers only 2002–2008, so longer-run effects of sustained competition on quality remain untested [s:031].
