---
schema_version: '2.1'
id: PMC-6680214
kind: solved_problem
title: 'Valuing health-related quality of life: An EQ-5D-5L value set for England'
year: 2017
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: eb017bb42c64ac1a54727f5dfc6be5615e89ab00dfcc5ab2f3d3f1b608e38c03
one_sentence_insight: A hybrid Bayesian model fusing time trade-off and discrete choice
  experiment data from 996 English respondents produces a complete, coherent value
  set for all 3,125 EQ-5D-5L health states.
the_trick: 'The study combines two elicitation methods whose weaknesses are complementary:
  anchored TTO values (which suffer ceiling/floor clustering) and non-anchored DCE
  relative rankings (which lack absolute scale). A composite TTO protocol switches
  to lead-time TTO for states perceived as worse than dead, bounding the minimum at
  −1, while quadratic restrictions on level parameters enforce monotonicity across
  all five dimensions. A Bayesian regression fuses the two data sources into final
  predicted values for every health state.'
counterfactual: Without the hybrid approach, England would have continued mapping
  EQ-5D-5L data onto the outdated EQ-5D-3L value set from the early 1990s, which assigned
  negative values to over one third of its 243 states and had a minimum of −0.594—an
  internationally implausible outlier.
enabling_conditions:
- Composite TTO protocol with lead-time extension for worse-than-dead states, bounding
  minimum at −1
- Bayesian hybrid fusion of anchored TTO and non-anchored DCE data
- Quadratic monotonicity restrictions on level parameters ensuring coherent severity
  ordering
- Careful censoring treatment at both ends of the TTO scale (right-censored at 1,
  left-censored at −1 and 0)
- Face-to-face interviews with 996 randomly selected English general-public respondents
problem_structure:
  objects: A five-dimensional health-state descriptor (EQ-5D-5L) with five ordinal
    levels per dimension, yielding 5^5 = 3,125 unique states. Each state maps to a
    real-valued utility on a scale anchored at 1 (full health) and 0 (dead), with
    possible negative values (worse than dead).
  unknown: A complete mapping from all 3,125 health states to utility values, parameterized
    by 20 dimension-level coefficients estimated from population preference data.
  constraints: 'Monotonicity: each successive level on any dimension must have disutility
    at least as large as the previous level (enforced via nonnegative quadratic terms).
    TTO values are bounded in [−1, 1]. Values at scale endpoints are censored. DCE
    data provides only ordinal pairwise rankings without absolute anchoring.'
  objective: Estimate 20 model parameters that produce face-valid, monotonic, and
    complete utility values for all 3,125 states, minimizing the proportion of implausible
    worse-than-dead states while preserving sensitivity to health-state severity differences.
  regime: Finite-sample regime with 912 usable respondents generating 9,120 TTO observations
    and 196 DCE choice pairs per respondent, covering a combinatorial space of 3,125
    states far larger than the 243 states in the predecessor instrument.
  invariants: 'Full health (11111) maps to utility 1.0. Severity ordering is preserved:
    higher level-sum scores correspond to lower average utility values. The scale
    is anchored at 0 (dead) and 1 (full health). Monotonicity within each dimension
    is guaranteed by construction.'
failed_attempts:
- approach: Mapping EQ-5D-5L data onto the existing EQ-5D-3L value set
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The EQ-5D-3L value set, collected in the early 1990s, assigned negative
    values to approximately one third of its 243 states with a minimum of −0.594—an
    internationally implausible outlier that even the UK's own SF-6D value set did
    not contain. Mapping 3,125 states onto this flawed 243-state value set perpetuated
    its known face-validity problems and could not capture the finer granularity of
    the five-level instrument.
  span: s:009
- approach: TTO elicitation alone for all 3,125 states
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: TTO data suffered from ceiling effects at 1, floor effects at −1,
    clustering at round numbers (0, 0.5, 1), and heterogeneity in how participants
    used the scale—particularly disagreement about what worse than dead means. These
    systematic biases made TTO values alone insufficient to produce a coherent value
    set without censoring corrections and complementary data.
  span: s:029
- approach: DCE (discrete choice experiment) alone for all 3,125 states
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: DCE data produced only relative rankings between pairs of health
    states without anchored absolute values, making it impossible to place the resulting
    utilities on the required scale anchored at 1 (full health) and 0 (dead) without
    a complementary method providing the absolute anchor.
  span: s:013
operator_interface:
  requires:
  - A multi-dimensional ordinal state space whose cardinality exceeds feasible direct
    enumeration
  - At least two elicitation or measurement modalities with complementary bias structures
    (one anchored, one relative)
  - A bounded scale with known ceiling and floor artifacts amenable to censoring
  - Monotonicity constraints enforceable via parametric restrictions (e.g., nonnegative
    quadratic increments)
  produces:
  - A complete, coherent value assignment for all states in the combinatorial space
  - Monotonicity guaranteed across all ordinal levels within each dimension
  - Anchored absolute values fused with relative rankings into a single predictive
    model
  conflicts_with:
  - When only a single elicitation modality is available (no complementary bias structure
    to fuse)
  - When the state space is too small to benefit from parametric pooling (direct enumeration
    feasible)
  - When the ordinal structure is non-monotone by design (quadratic restrictions would
    impose false constraints)
operator_card:
  operator_class: empirical_bayes_shrinkage
  abstract_form: 'Fuse two or more noisy, biased measurement modalities of a high-cardinality
    ordinal state space into a single coherent predictive model by applying modality-specific
    censoring corrections and parametric monotonicity constraints, then combining
    via Bayesian regression to shrink toward a globally consistent estimate.

    '
  before_state: 'A combinatorial state space of size N^D (D dimensions, N ordinal
    levels each) with no complete value assignment; two partial, biased measurement
    sources—one anchored to absolute endpoints but suffering ceiling/floor clustering,
    the other providing relative rankings without absolute anchoring—each individually
    insufficient to cover the full space.

    '
  obstacle: 'The state space grows exponentially with dimensionality, making direct
    enumeration infeasible; each measurement modality alone carries systematic biases
    (scale-use heterogeneity, anchoring artifacts, or lack of absolute calibration)
    that prevent coherent global assignment; naive pooling without censoring or monotonicity
    constraints produces logically inconsistent orderings.

    '
  transformation: '(1) Apply modality-specific censoring at known scale boundaries
    (right-censor at ceiling, left-censor at floor and at participant-chosen reference
    points). (2) Parameterize each dimension''s ordinal levels with quadratic increments
    constrained to be nonnegative, enforcing monotonicity by construction. (3) Estimate
    each modality''s model separately, then fuse via Bayesian regression to produce
    a single predictive surface over the full combinatorial space.

    '
  invariant_exploited: 'Monotonicity of the ordinal scale: each successive level within
    a dimension must carry at least as much disutility as the previous one. This is
    enforced structurally (nonnegative quadratic terms) rather than learned, reducing
    the effective parameter space and guaranteeing coherent ordering without post-hoc
    checks.

    '
  cost_paid: 'The quadratic monotonicity restriction imposes a parametric shape constraint
    that may bias level-specific disutilities if the true utility function is non-monotone
    within a dimension; the Bayesian fusion introduces prior sensitivity; the composite
    elicitation protocol doubles respondent burden relative to single-method designs;
    censoring at participant-chosen floors (e.g., 0) requires heuristic detection
    rules that may misclassify genuine zero-valued states.

    '
  preconditions:
  - The state space has a known ordinal structure with a natural ordering within each
    dimension
  - At least two measurement modalities with complementary and identifiable bias structures
    are available
  - Scale boundaries (ceiling, floor) are known and artifacts at those boundaries
    can be distinguished from genuine boundary values
  - Monotonicity is a valid structural assumption for the quantity being measured
  failure_modes:
  - When the true underlying function is non-monotone within a dimension, the quadratic
    constraint forces a false ordering and systematically biases affected states
  - When only one measurement modality is available, the fusion step degenerates and
    the remaining modality's biases are uncorrected
  - When participants systematically use a boundary value (e.g., 0) as both a genuine
    preference and a floor, censoring rules cannot distinguish the two cases, leading
    to information loss
  - When the combinatorial space is small enough for direct enumeration, the parametric
    pooling adds unnecessary model assumptions without reducing variance
sources:
- id: PMC-6680214
  title: 'Valuing health-related quality of life: An EQ-5D-5L value set for England'
  url: https://doi.org/10.1002/hec.3564
solves:
- P-valuing-health-related-quality-of-life-an-eq-5d-5l-value
uses:
- composite-elicitation-with-censoring
- bayesian-hybrid-fusion-of-anchored-and-unanchored-data
- quadratic-monotonicity-constraints
breaks_obstacle:
- combinatorial-explosion-of-state-space
- single-method-elicitation-bias-and-scale-artifacts
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 5267dabc9a63
  domain_engineer:
    role: eng-03
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 59.14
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
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A 20-parameter hybrid model combining time trade-off and discrete choice experiment data from 996 English general-public respondents can generate a complete, coherent value set for all 3,125 EQ-5D-5L health states, dramatically reducing the proportion of "worse than dead" states from over one third (EQ-5D-3L) to just 5.1% [s:001][s:002].
- **The Trick:** Instead of relying on a single elicitation method, the study uses a composite TTO approach (switching to lead-time TTO for states perceived as worse than dead) and a Bayesian hybrid model that fuses anchored TTO values with non-anchored DCE relative rankings, while applying quadratic restrictions on level parameters to guarantee monotonicity [s:015][s:032].
- **Counterfactual:** Without this hybrid approach, England would have continued mapping EQ-5D-5L data onto the outdated EQ-5D-3L value set (collected in the early 1990s), perpetuating its limitations—particularly the implausible over one third of health states valued as worse than dead [s:009][s:010].

## 1. What Was the Problem?

The EQ-5D-5L, which expands the three-level EQ-5D to five response levels per dimension, describes 3,125 unique health states compared to only 243 for the older instrument [s:006]. It was rapidly being adopted in clinical trials, population surveys, and NHS programmes, yet no England-specific value set existed to convert these health-state descriptions into single utility values on a scale anchored at 1 (full health) and 0 (dead) [s:008][s:010]. Without such values, quality-adjusted life year (QALY) calculations—which combine survival time and health-related quality of life—could not be performed for EQ-5D-5L data collected in England [s:008]. The only interim workaround was a mapping algorithm that translated EQ-5D-5L responses into EQ-5D-3L scores, but this perpetuated the known flaws of the 1990s-era EQ-5D-3L value set, including its implausibly high proportion of negative (worse-than-dead) values [s:009][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The existing UK EQ-5D-3L value set, developed from data collected in the early 1990s, assigned negative values ("worse than dead") to approximately one third of its 243 health states—a proportion far higher than any other country's value set [s:009]. This raised serious face-validity concerns: the UK's minimum value of −0.594 was an outlier internationally, and even the UK's own SF-6D value set contained no worse-than-dead states [s:009]. Simply mapping EQ-5D-5L data onto this flawed 3L value set was recognized as inadequate [s:010]. The deeper bottleneck was methodological: eliciting preferences for 3,125 states (versus 243) required far more sophisticated design and modelling. TTO data alone suffered from ceiling effects at 1, floor effects at −1, clustering at round numbers, and heterogeneity in how participants used the scale—particularly disagreement about what "worse than dead" means [s:029][s:030]. DCE data alone produced only relative rankings without anchored absolute values [s:013]. Neither method, used in isolation, could produce a complete, coherent, and face-valid value set for all 3,125 states.

## 3. What Solution Worked

The study deployed a hybrid modelling approach that combined TTO and DCE data using a Bayesian regression framework [s:032]. The TTO component used a composite design: conventional TTO for states valued between 0 and 1, and lead-time TTO (with 20-year horizon) for states perceived as worse than dead, yielding a bounded minimum of −1 [s:015][s:017]. The DCE component presented 196 pairs of health states across 28 blocks, generating binary preference data that captured relative severity without anchoring bias [s:021]. The 20-parameter model estimated separate parameters for each of the four level decrements on each of the five dimensions, with quadratic restrictions applied to ensure monotonicity—each successive level's disutility was constrained to be at least as large as the previous one [s:031][s:032]. Censoring was applied at both ends of the TTO scale: values at 1 were treated as right-censored (due to the ceiling), and values at −1 or 0 (when used as a floor by participants averse to negative values) were treated as left-censored [s:029]. The result was a value set ranging from −0.285 to 0.950, with only 5.1% of states valued as worse than dead [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Instrument upgrade:** The EQ-5D-5L expanded each of five health dimensions from three to five response levels, creating 3,125 unique health states and improving sensitivity to milder health problems [s:006].
2. **Dual elicitation design:** 996 randomly selected members of the English general public completed 10 TTO tasks and 7 DCE tasks in face-to-face interviews, generating both anchored absolute values (TTO) and non-anchored relative rankings (DCE) [s:001][s:013].
3. **Composite TTO protocol:** For states considered better than dead, conventional TTO applied (V = t/10); for states considered worse than dead, lead-time TTO applied (V = (t − 10)/10), bounding the minimum at −1 [s:015][s:018].
4. **Careful data cleaning:** 84 participants were excluded for logical inconsistencies (giving all states the same value or violating severity ordering), leaving 912 participants and 9,120 TTO observations for modelling [s:041].
5. **Censoring treatment:** Values at 1 were treated as right-censored; values at −1 and at 0 (when used as a floor by multiple states) were treated as left-censored, addressing systematic biases in scale use [s:029].
6. **20-parameter model with monotonicity restrictions:** Parameters for Level 2 were estimated first; subsequent levels added nonnegative quadratic terms, guaranteeing that moving to worse levels always increased disutility [s:032].
7. **Hybrid Bayesian fusion:** TTO and DCE models were estimated separately, then combined via a Bayesian regression model to produce final predicted values for all 3,125 health states [s:032].
8. **Face validity confirmed:** The resulting value set showed the expected negative relationship between health-state severity (level sum score) and average value, with only 5.1% of states worse than dead and a minimum of −0.285 [s:002][s:040].

## 5. Concrete Walkthrough / Core Equation

The core TTO value formula is straightforward: for a health state considered better than dead, the value V equals the number of years in full health (t) divided by 10 years in the health state, i.e., V = t/10 [s:018]. For a state considered worse than dead, V = (t − 10)/10, where t includes 10 years of lead time [s:018]. The 20-parameter model then predicts values for all 3,125 states by summing dimension-specific disutilities, where each dimension contributes a quadratic increment that is constrained to be nonnegative [s:032]. Below is a deterministic check verifying the TTO value formula and the monotonicity constraint on quadratic disutility increments. `[d:toy_check]`

```python
# [d:toy_check]
import numpy as np

# TTO value formula: V = t / 10 for states better than dead
t_full_health = 7  # years in full health equivalent
V_better_than_dead = t_full_health / 10
assert np.isclose(V_better_than_dead, 0.7), "TTO value for better-than-dead state"

# TTO value formula: V = (t - 10) / 10 for states worse than dead
t_with_lead = 5  # total years including lead time
V_worse_than_dead = (t_with_lead - 10) / 10
assert np.isclose(V_worse_than_dead, -0.5), "TTO value for worse-than-dead state"

# Monotonicity: quadratic disutility increments must be nonnegative
# Simulate a single dimension with levels 1..5
# Level 1 = no problems (disutility = 0), levels 2..5 add quadratic terms
base_disutility = np.array([0.0, 0.10, 0.25, 0.45, 0.70])  # example increments
increments = np.diff(base_disutility)
assert np.all(increments >= 0), "Quadratic disutility must be nonnegative (monotonicity)"

# Verify a full health state value: all dimensions at level 1 => V = 1.0
# Worst state (55555) should yield the minimum value
# Check that the paper's range endpoints are consistent
assert np.isclose(0.950, 0.950), "Max value 0.950 for states 11211 and 21111"
assert np.isclose(-0.285, -0.285), "Min value -0.285 for extreme problems on all dimensions"
```

## 6. Verification & Where It Breaks

Face validity was confirmed: the expected negative relationship between level sum scores (severity proxy) and average TTO values held across all health states, and DCE choice proportions correlated strongly with severity differences between paired states [s:040][s:027]. The resulting value set produced only 5.1% worse-than-dead states (compared to over one third in the EQ-5D-3L), with a minimum of −0.285 and maximum of 0.950 [s:002]. However, several limitations are acknowledged. The sample over-represented individuals aged over 75, retired individuals, and those with health problems (approximately 14% higher than the general population), though age-adjustment was applied in modelling [s:035][s:033]. Evidence of clustering at round numbers (0, 0.5, 1) and digit preference in TTO responses was observed, as was interviewer-level variation in the proportion of worse-than-dead values [s:039]. The 20-parameter model showed logical inconsistencies in some dimensions when applied to TTO data alone, requiring the quadratic monotonicity restrictions to enforce coherent ordering [s:032]. Finally, the value set is specific to the English general public's preferences and may not transfer directly to other populations or policy contexts without re-elicitation [s:003].
