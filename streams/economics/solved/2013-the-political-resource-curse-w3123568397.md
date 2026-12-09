---
schema_version: '2.1'
id: W3123568397
kind: solved_problem
title: The Political Resource Curse
year: 2013
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 7ac918b2fe209a425ee594b793e17d97fbcab43d4a7a45555f54c3016efce07a
raw_observation:
  what_was_getting_in_the_way: Local government revenues are endogenous—corrupt politicians may secure
    larger transfers, and poorer areas may both select lower-quality politicians and receive more transfers,
    making it impossible to tell whether revenues cause corruption or corruption causes revenues [s:003].
  what_changed: The authors exploit a regression discontinuity design at Brazilian federal population
    thresholds where intergovernmental transfers (FPM) jump discretely, using theoretical transfers as
    an instrument for actual transfers in a fuzzy RD setup [s:003][s:019].
  what_moved: Larger transfers causally increase observed corruption and reduce the average education
    of candidates for mayor, while increasing the probability of incumbent reelection [s:001][s:010].
one_sentence_insight: Windfall revenues weaken electoral punishment of corruption because voters lower
  their quality threshold when the pool of opponents deteriorates, creating a self-reinforcing cycle.
the_trick: Brazilian federal transfers to municipalities jump discretely at population thresholds (e.g.,
  50,000 inhabitants), so municipalities just above and just below a threshold are nearly identical in
  every respect except the size of their transfer. By using theoretical transfers (determined by the threshold
  formula) as an instrument for actual transfers (which vary within brackets due to state-level allocation),
  the authors isolate the causal effect of budget size on corruption and candidate quality from all confounding
  channels. This fuzzy RD design turns a bureaucratic population cutoff into a natural experiment.
counterfactual: Without the RD design, one would conflate correlation with causation—observing that richer
  municipalities have more corruption but being unable to determine whether larger budgets cause corruption
  or whether corrupt politicians are better at extracting larger budgets. The mechanism by which budget
  size degrades both corruption discipline and candidate quality through weakened electoral incentives
  would remain invisible.
enabling_conditions:
- Brazilian federal transfer formula (FPM) contains discrete population thresholds that create exogenous
  jumps in municipal revenue
- Municipalities just above and below thresholds are otherwise balanced on observable and unobservable
  characteristics (verified by balance tests on area, geography, and 1980 Census data)
- An independent random-audit anti-corruption program provides an exogenous measure of corruption irregularities
- A theoretical career-concerns model with endogenous candidate entry provides testable predictions linking
  budget size, candidate quality, and electoral thresholds
problem_structure:
  objects: Municipal governments, intergovernmental transfer formulas keyed to population thresholds,
    candidate pools with observable quality (education), voter electoral thresholds, and audit-based corruption
    measures.
  unknown: The causal effect of a discrete increase in municipal revenue on (a) observed corruption, (b)
    average education of political opponents, and (c) incumbent reelection probability.
  constraints: Revenues are endogenous to politician quality and local poverty; no clean experimental
    variation exists in observational data; identification must rely on a discontinuity in a formula-driven
    transfer rule at population cutoffs.
  objective: Identify and estimate the causal (not merely correlational) effect of windfall revenue on
    political corruption and candidate quality, and validate the theoretical prediction that larger budgets
    weaken electoral discipline.
  regime: 'Local finite-sample regime: Brazilian municipalities within a narrow population band (3,396
    to 6,792 inhabitants) around multiple federal thresholds, where no other institutional discontinuities
    exist.'
  invariants: Municipal geographic area, state affiliation, and pre-treatment census characteristics are
    invariant across the population threshold; the theoretical transfer formula is deterministic given
    population bracket; the audit program is randomly assigned and independent of the threshold.
failed_attempts:
- approach: Direct observational correlation between local government revenues and corruption or politician
    quality
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Corrupt politicians might have a comparative advantage in obtaining larger transfers,
    and poorer areas might simultaneously select lower-quality politicians and receive more transfers,
    so any observed correlation between revenues and corruption could reflect reverse causality or omitted
    variables rather than a causal effect of budget size [s:003].
  span: s:003
- approach: Prior career-concerns models of political incentives (Persson and Tabellini, 2000) treating
    the candidate pool as fixed
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These models treated the pool of candidates as exogenous, missing how individuals respond
    to incentives when deciding whether to enter politics at all, and therefore could not predict how
    larger budgets attract lower-quality candidates and degrade the opponent pool [s:008].
  span: s:008
- approach: Relying solely on the Dutch disease channel (real exchange rate appreciation) as the negative
    consequence of resource windfalls
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The Dutch disease mechanism operates through market prices and captures only one adverse
    channel; it misses the political-economy channel whereby larger budgets weaken electoral punishment
    of corruption and degrade candidate quality through endogenous entry [s:002].
  span: s:002
operator_interface:
  requires:
  - A running variable with a known deterministic assignment rule producing a discrete jump in treatment
    intensity at a threshold
  - No other institutional or policy discontinuities coinciding with the threshold (or ability to restrict
    sample to avoid them)
  - A measurable instrument (theoretical/predicted treatment) that is a deterministic function of the
    running variable and a realized treatment that varies within threshold brackets
  produces:
  - Local average causal effect of treatment on outcome for the subpopulation of compliers at the threshold
    boundary
  - Balance-verified identification free from reverse causality and omitted-variable confounding at the
    discontinuity
  conflicts_with:
  - When agents can precisely manipulate the running variable to sort across the threshold (violating
    continuity of potential outcomes)
  - When the treatment variable has no discrete jump at any threshold (continuous assignment function),
    collapsing the instrument to zero first stage
  - When multiple institutional discontinuities coincide at or near the same threshold, making it impossible
    to isolate the treatment effect from confounding policy changes
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Exploit a known deterministic assignment rule that produces a discrete jump in a treatment
    variable at a threshold of a running variable, using the predicted treatment as an instrument for
    realized treatment in a fuzzy regression discontinuity design to recover local causal effects from
    an otherwise endogenous treatment-outcome relationship.

    '
  before_state: 'A treatment variable T and an outcome Y are observed to be correlated, but T is endogenous:
    unobserved factors (e.g., agent selection, strategic manipulation, omitted variables) simultaneously
    influence both T and Y, making the causal direction and magnitude of T on Y unidentifiable from observational
    data alone.

    '
  obstacle: 'Endogenous treatment confounding: the treatment variable is jointly determined with the outcome
    through reverse causality and omitted-variable bias, so OLS or simple comparisons conflate causal
    effects with selection effects.

    '
  transformation: 'Identify a running variable Z with a known deterministic rule f(Z) that assigns treatment
    intensity with a discrete jump at a threshold z₀. Use f(Z) as an instrument for the realized treatment
    T (which varies within brackets due to secondary allocation noise). Estimate the local causal effect
    via fuzzy RD: the ratio of the reduced-form discontinuity in Y at z₀ to the first-stage discontinuity
    in T at z₀ identifies the LATE for compliers at the boundary.

    '
  invariant_exploited: 'Continuity of all potential outcomes and confounders with respect to the running
    variable at the threshold: municipalities (or units) infinitesimally above and below z₀ are observationally
    identical in all pre-determined characteristics, so any discontinuity in the outcome at z₀ must flow
    through the discontinuous change in treatment.

    '
  cost_paid: '(1) Local identification only—the estimate applies to compliers at the threshold boundary
    and may not generalize to units far from the threshold or to those unaffected by the instrument. (2)
    Requires a known, verifiable deterministic assignment rule with a genuine discrete jump; if the jump
    is small relative to within-bracket variation, the first stage weakens and estimates become imprecise.
    (3) Requires restricting the sample to a bandwidth around the threshold, discarding data from units
    far from the discontinuity.

    '
  preconditions:
  - A running variable Z with a known deterministic assignment function f(Z) that induces a discrete jump
    in treatment intensity at a threshold z₀
  - Continuity of potential outcomes and all confounders with respect to Z at z₀ (no sorting or manipulation
    of Z)
  - No other institutional or policy discontinuities at or near z₀ that could confound the estimated effect
  - A measurable realized treatment T that varies within threshold brackets (fuzzy first stage), so that
    f(Z) serves as a valid instrument
  failure_modes:
  - Agents can precisely manipulate the running variable to sort across the threshold, violating the continuity
    assumption and destroying identification
  - The assignment rule produces no discrete jump (continuous or smooth assignment), collapsing the instrument
    to zero and yielding a weak or nonexistent first stage
  - Multiple institutional discontinuities coincide at or near the same threshold, making it impossible
    to attribute the outcome discontinuity to the treatment of interest
  - The sample is too small near the threshold to achieve statistical power, or bandwidth selection is
    arbitrary and drives results
sources:
- id: W3123568397
  title: The Political Resource Curse
  url: https://doi.org/10.1257/aer.103.5.1759
solves:
- P-the-political-resource-curse
uses:
- endogenous-treatment-confounding
breaks_obstacle:
- endogenous-treatment-confounding
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7894d72fef62
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 63.37
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Local government revenues are endogenous—corrupt politicians may secure larger transfers, and poorer areas may both select lower-quality politicians and receive more transfers, making it impossible to identify the causal effect of revenue windfalls on corruption or political quality [s:003].
- **What Changed:** The authors exploit a regression discontinuity design at Brazilian federal population thresholds where intergovernmental transfers (FPM) jump discretely, using theoretical transfers as an instrument for actual transfers in a fuzzy RD setup [s:003][s:019].
- **What Moved:** Larger transfers causally increase observed corruption and reduce the average education of candidates for mayor, while increasing the probability of incumbent reelection [s:001][s:010].
- **One-Sentence Insight:** Windfall revenues weaken electoral punishment of corruption because voters lower their quality threshold when the pool of opponents deteriorates, creating a self-reinforcing cycle of moral hazard and adverse selection [s:010][s:011].
- **The Trick:** Use population-threshold discontinuities in federal transfers as a natural experiment to isolate causal effects from endogenous revenue-corruption correlations [s:003][s:019].
- **Counterfactual:** Without the RD design, one would conflate correlation with causation and miss the mechanism by which budget size degrades both corruption discipline and candidate quality through weakened electoral incentives [s:002][s:011].

## 1. What Was the Problem?

The paper addresses whether windfall government revenues—such as new oil discoveries or increased intergovernmental transfers—are beneficial or harmful to society [s:002]. Prior to this work, the only recognized negative channel was the "Dutch disease" effect, where resource windfalls appreciate the real exchange rate and reduce income through market mechanisms [s:002]. A growing literature had identified additional adverse effects through political processes, including increased rent-seeking and civil war [s:002]. This paper identifies a third channel: the effect of larger budgets on political corruption and the quality of politicians who enter politics [s:001]. The core problem is identification—local government revenues correlate with corruption and politician quality for multiple reasons, making it impossible to determine whether revenues cause corruption or whether corrupt politicians are better at extracting transfers [s:003]. The authors need a source of exogenous variation in municipal revenues to isolate the causal effect [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was endogeneity: "one can think of several reasons why local government revenues might be correlated with corruption and the composition of the pool of politicians" [s:003]. Corrupt politicians might have a comparative advantage in obtaining larger transfers from higher levels of government, or poorer areas might select lower-quality politicians while simultaneously receiving more transfers [s:003]. Without exogenous variation, any observed correlation between revenues and corruption could reflect reverse causality or omitted variables rather than a causal effect of budget size on political behavior [s:003]. Prior theoretical work on career concerns in politics (Persson and Tabellini, 2000) treated the pool of candidates as exogenous, missing how individuals respond to incentives when deciding whether to enter politics [s:008]. The authors needed both a theoretical extension allowing endogenous candidate entry and an empirical strategy exploiting a natural experiment [s:005][s:008].

## 3. What Solution Worked

The authors combine a theoretical career-concerns model with endogenous entry into politics and a fuzzy regression discontinuity design exploiting Brazilian federal transfer thresholds [s:005][s:003]. The theory extends Persson and Tabellini (2000) by allowing individuals to decide whether to enter the pool of political candidates based on expected utility from winning office [s:008]. The empirical strategy uses population thresholds where federal transfers to municipalities change discontinuously: "transfers to municipalities should change exogenously and discontinuously at given population thresholds, with all municipalities in the same state and in a given population bracket receiving the same transfers" [s:003]. The authors use theoretical transfers (based on population thresholds) as an instrument for actual transfers, which vary within brackets due to state-level allocation formulas [s:019]. This fuzzy RD design identifies the causal effect of larger transfers on corruption, candidate quality, and reelection probabilities [s:019][s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Theoretical mechanism:** In a two-period career-concerns model, voters observe policy outcomes but not politician competence directly [s:006]. When budget size (τ) increases, the electoral punishment for rents becomes smaller in absolute value, so rents increase: ∂r₁/∂τ > 0 (Prediction 1) [s:007]. Larger budgets also attract more low-quality candidates into politics, reducing the average quality of opponents (Prediction 4) [s:008]. Voters respond rationally by lowering their quality threshold for reelection, so incumbents are more likely to win despite grabbing more rents (Prediction 5) [s:010].

2. **Empirical identification:** Brazilian federal transfers (FPM) jump at population thresholds (e.g., 50,000 inhabitants), creating exogenous variation [s:013]. The authors restrict the sample to municipalities within 3,396 below the first threshold to 6,792 above the seventh threshold, where no other institutional discontinuities exist [s:013]. They estimate a fuzzy RD design where theoretical transfers instrument for actual transfers [s:019][s:020].

3. **Corruption measurement:** The Brazilian anti-corruption program randomly audits municipalities, and auditors report irregularities [s:015]. The authors use both broad measures (any irregularity) and narrow measures (severe illegal procurement, fraud, favoritism, over-invoicing) [s:017].

4. **Key results:** Larger transfers increase observed corruption and reduce the average education of political opponents [s:001]. The causal effect is identified by comparing municipalities just above and just below population thresholds, where theoretical transfers jump but other characteristics are balanced [s:021].

5. **Electoral punishment mechanism:** The authors test whether electoral punishment of corruption depends on windfall resources by interacting audit timing with corruption measures [s:022]. They expect the interaction between theoretical transfers and pre-election audit timing to be positive, validating that larger budgets weaken electoral discipline [s:022].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified version of Prediction 1: how rents respond to budget size. Let the incumbent grab a fraction of the extra budget dollar, where this fraction depends on the electoral threshold. The paper states that "when the budget size increases by one dollar, the incumbent grabs the extra dollar less a quantity which is a function of the electoral threshold times the value of reelection" [s:008]. [d:toy_check]

Suppose the electoral threshold is t = 0.6 (voters require 60% probability of being high-quality to reelection) and the value of reelection is V = 100. If the incumbent grabs a fraction (1 - t) of the extra dollar, then for each additional dollar of budget, the incumbent extracts (1 - 0.6) × 100 = 40 units of rent. [d:toy_check]

```python
# [d:toy_check]
from sympy import Rational, Float

# Exact rational arithmetic — no floating-point drift
electoral_threshold = Rational(6, 10)   # t = 0.6
reelection_value    = 100               # V
budget_increase     = 1                 # one extra dollar

# Prediction 3: incumbent grabs (1 − t) × V of each extra dollar
rent_extraction = (1 - electoral_threshold) * reelection_value * budget_increase
assert rent_extraction == Rational(40), f"Expected 40, got {rent_extraction}"

# Higher opponent quality (higher threshold) → strictly less extraction
higher_threshold = Rational(7, 10)      # t' = 0.7
rent_higher = (1 - higher_threshold) * reelection_value * budget_increase
assert rent_higher == Rational(30), f"Expected 30, got {rent_higher}"

# Monotonicity: higher threshold always reduces rents
assert rent_higher < rent_extraction, "Higher threshold should reduce rents"

# Cross-check with Float to confirm decimal values match
assert Float(rent_extraction) == Float(40.0)
assert Float(rent_higher)     == Float(30.0)
```
[d:toy_check]

## 6. Verification & Where It Breaks

The authors verify their identification strategy through multiple robustness checks. First, they test for manipulative sorting by examining whether municipalities sort just above population thresholds [s:021]. They use balance tests on invariant characteristics (municipal area in km², geographical location) and pre-treatment characteristics from the 1980 Census to check whether treated and untreated municipalities differ systematically around thresholds [s:021]. No evidence of sorting is found [s:021]. Second, they address the concern that the 10,000-inhabitant threshold has a wage cap increase for city councillors (from 1,927 to 2,891 Brazilian reais) [s:013]. The authors restrict their sample to avoid this discontinuity or control for it in robustness checks [s:013]. The causal effects identified are local in two senses: they only apply to municipalities around the thresholds (due to the RD setup) and only to compliers—municipalities that received larger transfers because of the threshold [s:020]. The results may not generalize to municipalities far from thresholds or to settings without discrete transfer jumps [s:020].
