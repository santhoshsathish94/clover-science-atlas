---
schema_version: '2.1'
id: W2920871702
kind: solved_problem
title: Best practice guidance for linear mixed-effects models in psychological science
year: 2020
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: a5b4ffd7dff12c64f4ac2bcd5a0b8b1ce0c51cff05b3bf7058970866c17b93aa
one_sentence_insight: Linear mixed-effects models unify fixed and random effects into
  one framework, but inconsistent reporting across 400 papers threatens future synthesis
  of psychological findings.
the_trick: Simultaneously estimate fixed effects (the experimental manipulations of
  interest) and random effects (variance attributable to participants, items, or other
  sampling units) within a single model, thereby accounting for correlated observations
  in repeated-measures designs without aggregating data. Random intercepts capture
  baseline differences between sampling units while random slopes capture unit-specific
  sensitivity to experimental conditions, and the variance-covariance structure ties
  them together.
counterfactual: Without jointly modeling fixed and random effects, researchers must
  aggregate data into means and apply ANOVA, which either ignores item-level variation
  (producing the language-as-fixed-effect fallacy) or ignores participant-level variation,
  leading to inflated Type I error rates and spurious experimental conclusions.
enabling_conditions:
- Repeated-measures or multi-stage sampling design where observations are correlated
  within participants or items
- Ability to estimate variance components for random intercepts and random slopes
  simultaneously
- Adoption of a standardized reporting format for complete model outputs including
  all variance components, correlations, and fixed-effect estimates
problem_structure:
  objects: Observational data indexed by participants and items (or other sampling
    units), each observation carrying a continuous or binary outcome, a set of fixed-effect
    predictors (experimental conditions, continuous covariates), and membership labels
    identifying the sampling unit.
  unknown: The fixed-effect coefficients (population-level experimental effects) and
    the variance-covariance parameters governing random intercepts, random slopes,
    and their correlations across sampling units.
  constraints: Observations within the same participant or item are correlated and
    must not be treated as independent; random intercepts must sum to zero by construction;
    the variance-covariance structure must be positive semi-definite; model choices
    at each analytic decision point are not unique, creating a garden of forking paths.
  objective: Unbiased estimation of fixed effects while correctly partitioning variance
    into sampling-unit-level and residual components, achieving proper Type I error
    control and enabling reproducible, synthesizable reporting.
  regime: Finite-sample regime typical of psychological experiments with moderate
    numbers of participants and items (tens to hundreds), where asymptotic approximations
    for variance components may be unreliable and where the ratio of observations
    to parameters is not large.
  invariants: The grand mean across all observations is preserved; random intercept
    deviations sum to zero; the total variance decomposes additively into random-effect
    variance and residual variance; fixed-effect estimates are invariant to the parameterization
    of the random-effects structure when the model is correctly specified.
failed_attempts:
- approach: By-participants ANOVA (F1 analysis) — averaging over items and comparing
    participant means
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Aggregating over items and ignoring random variation among stimulus
    items means significant effects may be driven by uncontrolled item-level variation
    rather than genuine experimental effects, a problem termed the language-as-fixed-effect
    fallacy.
  span: s:029
- approach: By-items ANOVA (F2 analysis) — averaging over participants and comparing
    item means
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: By-items regression analyses fail to account for random between-participants
    differences, reversing the confounding problem of F1 analyses and leaving participant-level
    variance unmodeled.
  span: s:031
- approach: Quasi-F ratio (minF') combining F1 and F2 analyses
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: While minF' achieves good Type I error control, it cannot naturally
    handle continuous predictors and cannot model complex random-effects structures
    such as random slopes or correlated variance components across conditions.
  span: s:031
operator_interface:
  requires:
  - Observations are grouped by at least one sampling unit (participant, item, cluster)
    inducing within-group correlation
  - A fixed-effects design matrix is specified for the experimental manipulations
    of interest
  - Random-effects structure (intercepts and/or slopes) is specified for each grouping
    factor
  - Sufficient observations per grouping unit to estimate unit-level variance components
  produces:
  - Simultaneous fixed-effect estimates and variance-component estimates for all grouping
    factors
  - Variance-covariance structure of random slopes and intercepts across conditions
  - Standardized reporting template enabling downstream meta-analytic synthesis
  conflicts_with:
  - Grouping factors with too few levels to reliably estimate variance components
  - Designs where all grouping-factor levels are exhaustively sampled (no random sampling
    assumption)
  - Situations where the random-effects distribution is severely non-Gaussian without
    transformation
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Decompose total variance into a fixed-effects signal subspace and
    a random-effects nuisance subspace per grouping factor, estimating both simultaneously
    so that fixed-effect inference is orthogonalized against unit-level heterogeneity
    without discarding within-unit observations.

    '
  before_state: 'A dataset of correlated observations indexed by multiple grouping
    factors (e.g., repeated measures within units), where between-unit variability
    acts as a confounding nuisance and prior approaches either aggregate away within-unit
    information or treat unit effects as fixed parameters consuming degrees of freedom.

    '
  obstacle: 'When observations are correlated within sampling units, ignoring unit-level
    random variation inflates Type I error (the language-as-fixed-effect fallacy);
    aggregating to unit means to remove correlation destroys within-unit information
    and cannot naturally handle continuous predictors or complex crossed random-effects
    structures.

    '
  transformation: 'Augment the fixed-effects linear predictor with unit-specific random
    intercepts and/or random slopes drawn from a common distribution, then jointly
    estimate fixed-effect coefficients and variance-covariance components of the random
    effects via (RE)ML, thereby partialling out unit-level nuisance variance while
    retaining all observations at the individual-trial level.

    '
  invariant_exploited: 'Orthogonal decomposition of total variance into between-unit
    and within-unit components; the random-effects distribution absorbs unit-level
    heterogeneity so that fixed-effect estimates are invariant to which particular
    units were sampled (generalizability across the sampling frame).

    '
  cost_paid: 'Estimation of additional variance-covariance parameters (one or more
    per grouping factor), increasing model complexity and computational cost; risk
    of overfitting when grouping factors have few levels; reliance on distributional
    assumptions (typically Gaussian random effects) whose violation inflates standard
    errors.

    '
  preconditions:
  - At least one grouping factor with a random sample of levels (not exhaustive enumeration)
  - Sufficient observations per grouping level to identify unit-level variance (rule
    of thumb ≥ 5–6 levels, more for slopes)
  - Correctly specified random-effects structure matching the sampling design (crossed
    vs. nested)
  - Conditional independence of observations given random and fixed effects
  failure_modes:
  - Singular fit when the random-effects structure is over-parameterized relative
    to the data (e.g., maximal random structure with few levels)
  - Biased variance-component estimates when the Gaussian random-effects assumption
    is severely violated
  - Garden-of-forking-paths multiplicity: different defensible choices of random-effects
      structure yield materially different fixed-effect inferences, undermining reproducibility
      without standardized reporting
  - Computational non-convergence for complex crossed structures with large datasets
    or near-boundary variance estimates
sources:
- id: W2920871702
  title: Best practice guidance for linear mixed-effects models in psychological science
  url: https://doi.org/10.1016/j.jml.2020.104092
solves:
- P-best-practice-guidance-for-linear-mixed-effects-models-i
uses:
- variance-components-decomposition
- random-effects-parameterization
- mixed-effects-fixed-random-separation
breaks_obstacle:
- language-as-fixed-effect-fallacy
- aggregated-observations-information-loss
- correlated-observations-ignored
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7b3c2cabffb0
  domain_engineer:
    role: eng-00
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 63.36
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-14
    box: BoxD
    score: 4
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Linear mixed-effects models (LMMs) are becoming the default analytical approach in psychological science, but a survey of 163 researchers and a review of 400 published papers reveal a proliferation of differences in practice—especially in how models are built, how effects are evaluated, and most worryingly, how models are reported—creating enormous future difficulties for consolidating or synthesizing research findings [s:005].
- **The Trick:** The key move is to simultaneously model both fixed effects (the experimental manipulations of interest) and random effects (variance attributable to sampling units like participants and items), thereby accounting for correlated observations in repeated-measures and multi-stage sampling designs without aggregating data and losing information [s:007][s:032].
- **Counterfactual:** Without LMMs, researchers must rely on aggregated ANOVA approaches (F1/F2 analyses) that suffer from the language-as-fixed-effect fallacy, where significant effects may actually be driven by uncontrolled variation among stimulus items rather than genuine experimental effects [s:029].

## 1. What Was the Problem?
The use of Linear Mixed-effects Models (LMMs) is set to dominate statistical analyses in psychological science and may become the default approach to analyzing quantitative data [s:005]. PubMed citations for "Linear Mixed Models" rose from under 100 in 2003 to just under 700 by 2013, reflecting this rapid growth [s:026]. However, this popularity has been matched by a proliferation of differences in practice [s:005]. A survey of researchers (n=163) revealed substantive concerns among psychologists using or planning to use LMMs and an absence of agreed standards [s:005]. A quasi-systematic review of 400 papers published between 2013 and 2016 showed variation in how models are built, how effects are evaluated, and—most worryingly—how models are reported [s:005][s:008]. Unless this diversity is recognized and checked, the field shall reap enormous difficulties in the future when attempts are made to consolidate or synthesize research findings [s:005]. Variation in current reporting practices will make meta-analysis or systematic review of findings near impossible [s:026].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Historically, the dominant approach for repeated measures data in psychology was to aggregate observations—averaging reaction times by participant or by item, then comparing means using Analysis of Variance (ANOVA) in by-participants (F1) or by-items (F2) analyses [s:028]. A series of analyses dating back over 50 years showed these approaches suffer important limitations [s:028]. As Clark (1973) noted, researchers seeking to estimate experimental effects must account for random differences in outcome values both between participants and between items [s:028]. Ignoring random variation among stimulus items can mean significant effects are observed and interpreted as experimental effects when they are in fact due to uncontrolled variation amongst items—termed the "language-as-fixed-effect fallacy" [s:029]. The remedy of combining F1 and F2 into a quasi-F ratio (minF') performs well for Type I error control but suffers two critical limitations: it cannot handle continuous predictors naturally, and it cannot model complex random-effects structures [s:029][s:031]. Lorch and Myers (1990) demonstrated that by-items regression analyses reverse the problem by failing to account for random between-participants differences [s:031].

## 3. What Solution Worked
LMMs allow researchers to estimate fixed effects while properly taking into account the random variance associated with participants, items, or other sampling units [s:026][s:032]. Random intercepts and random slopes variance estimates tell us how much of the overall error variance is accounted for by variation between sampling units, and what the estimated difference is for a given sampling unit [s:032]. The paper presents a set of best practice guidance focusing on the reporting of LMMs, with the intention of supporting a step-change in reporting standards [s:005]. The authors emphasize that there is no single correct way to implement an LMM, and that choices made during analysis comprise one path, however justified, amongst multiple alternatives [s:008]. To ensure future utility of findings, the community must adopt a standard format for reporting complete model outputs [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Specify the data structure:** LMMs are warranted when data are collected according to a multi-stage sampling or repeated measures design, where correlations exist across conditions because the same participants or associated participants are involved [s:007].
2. **Model random intercepts:** Calculate the grand mean across all participants' responses, then account for variation between participants in their average performance (e.g., differences in aphasia severity leading to different average naming accuracy) [s:013].
3. **Model random slopes:** Account for random differences between sampled participants in their response to experimental conditions by specifying random slopes for the effect of interest (e.g., cue type), gauging how the effect differs across participants [s:015][s:016].
4. **Estimate variance-covariance structure:** The model output provides variance in slopes associated with each condition and correlations between them (e.g., high positive correlations of 0.94–0.99 between cue type conditions) [s:019][s:020].
5. **Interpret continuous predictors:** For continuous fixed effects (e.g., word length in phonemes), model both random intercepts and random slopes, and optionally model their covariance—revealing, for example, that participant intercept variance (SD = 1.259) is much larger than slope variance for length (SD = 0.135) [s:022].
6. **Report completely:** Adopt a standard format for reporting complete model outputs, including all variance components, correlations, and fixed effect estimates, to enable future synthesis [s:005][s:008].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example with 3 participants and 4 cue conditions, modeling a random intercept for participant. Let participant accuracies be: P1 = [0.8, 0.7, 0.9, 0.8], P2 = [0.4, 0.3, 0.5, 0.4], P3 = [0.6, 0.5, 0.7, 0.6]. The grand mean is the average of all 12 observations. Each participant's random intercept is their mean deviation from the grand mean. The random intercept variance is the variance of these three deviations. This captures how much participants differ in overall accuracy, independent of the cue type effect. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy data: 3 participants, 4 cue conditions
P1 = np.array([0.8, 0.7, 0.9, 0.8])
P2 = np.array([0.4, 0.3, 0.5, 0.4])
P3 = np.array([0.6, 0.5, 0.7, 0.6])

# Grand mean
grand_mean = np.mean(np.concatenate([P1, P2, P3]))

# Participant means
p_means = np.array([P1.mean(), P2.mean(), P3.mean()])

# Random intercepts (deviations from grand mean)
random_intercepts = p_means - grand_mean

# Random intercept variance (sample variance, ddof=1)
ri_variance = np.var(random_intercepts, ddof=1)

# Verify: sum of random intercepts equals zero (by construction)
assert np.allclose(np.sum(random_intercepts), 0.0), "Random intercepts should sum to zero"

# Verify: variance is positive and reflects participant differences
assert ri_variance > 0, "Random intercept variance should be positive"
assert np.allclose(ri_variance, 0.04), f"Expected variance ~0.04, got {ri_variance}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The paper's example data from Meteyard and Bose (2018) demonstrates that random intercept variance (SD = 1.259 for participant intercepts) is much larger than random slope variance for continuous predictors like word length (SD = 0.135), indicating participants show much more variation in overall accuracy than in how accuracy is affected by word length [s:022]. For frequency, the correlation between random slopes and participant intercepts is large and negative (-0.84), meaning participants with higher accuracy show a reduced effect of frequency [s:025]. The approach breaks down when researchers fail to account for the variance-covariance structure appropriately—for instance, ignoring correlations between random slopes across conditions (which can be as high as 0.94–0.99) [s:020]. The proliferation of alternate findings arising from variation in choices at each analytic decision point is crystallized by Gelman and Loken (2013) in the metaphor "the garden of forking paths"—multiple analytic steps make variation in observed results more likely, even when reasonable researchers make defensible choices [s:034]. Without standardized reporting, meta-analysis and systematic review become near impossible [s:026].
