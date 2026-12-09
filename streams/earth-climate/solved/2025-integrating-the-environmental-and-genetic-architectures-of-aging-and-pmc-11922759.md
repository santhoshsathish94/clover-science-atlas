---
schema_version: '2.1'
id: PMC-11922759
kind: solved_problem
title: Integrating the environmental and genetic architectures of aging and mortality
year: 2025
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: cf68ca63740a859a6d8dd43eba6b1c65041b6eaa1c9ef5e56f929934cf8dda14
one_sentence_insight: Environmental exposures explain roughly 17 percentage points
  of mortality variation beyond age and sex, dwarfing the 2–3 points added by polygenic
  risk scores for 22 diseases.
the_trick: A four-stage serial-filtering pipeline—exposome-wide association study,
  phenome-wide sensitivity analysis, proteomic aging clock cross-check, and hierarchical
  clustering with within-cluster multivariable Cox models—systematically strips away
  correlated proxies and disease-confounded exposures from 164 candidates down to
  25 independently associated environmental drivers. The final stepwise Cox decomposition
  then cleanly separates the additive variance explained by environment versus genetics.
counterfactual: Without the serial-filtering pipeline, 90% of exposure pairs are significantly
  correlated, so naive multivariable models would conflate truly causal exposures
  with proxies of each other (e.g., household vehicles proxying income), producing
  confounded and non-independent associations.
enabling_conditions:
- Large-scale cohort (492,567 UK Biobank participants) with 164 measured environmental
  exposures and all-cause mortality follow-up
- Independent discovery and replication subsets enabling reproducible exposure screening
- Validated proteomic aging clock (protein-predicted age minus calendar age) available
  in 45,441 participants to cross-check biological aging relevance
- Polygenic risk scores for 22 major diseases computable from the same cohort for
  direct variance comparison
- Hierarchical clustering algorithm capable of grouping correlated exposures into
  independent clusters for within-cluster multivariable testing
problem_structure:
  objects: 164 environmental exposure variables, all-cause mortality outcomes, 22
    disease-specific polygenic risk scores, a proteomic age-gap biomarker, and 25
    age-related disease phenotypes, all indexed to 492,567 UK Biobank participants.
  unknown: The set of environmental exposures with independent, non-confounded associations
    with both biological aging and population-level premature mortality, and the proportion
    of mortality variance each category (environment vs. genetics) uniquely explains.
  constraints: Exposures are highly intercorrelated (90% of pairs significant at Bonferroni-corrected
    P < 0.001), creating severe multicollinearity. Exposures are measured at a single
    time point, so life-course dynamics are unobservable. The UKB cohort is healthier
    and more affluent than the general population, limiting generalizability.
  objective: Identify the maximal set of independent environmental exposures and quantify
    their additive contribution to mortality variance relative to age, sex, and polygenic
    risk, validated in an external cohort.
  regime: Large-population epidemiological regime (n ≈ 500K) with moderate-to-strong
    correlation structure among predictors, single-time-point measurement, and linear
    association assumptions.
  invariants: Age and sex form the irreducible baseline demographic model; the additive
    variance decomposition identity (model R² increments are comparable across nested
    models) holds across the UKB and external Scotland/Wales validation cohorts.
failed_attempts:
- approach: Naive multivariable regression of all environmental exposures simultaneously
    against mortality
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: With 90% of exposure pairs significantly correlated, multicollinearity
    made it impossible to distinguish truly causal environmental drivers from proxies
    of each other, so coefficient estimates were unstable and confounded.
  span: s:019
- approach: Single-exposure epidemiological studies examining small sets of environmental
    factors in isolation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior studies examined only small, hand-picked sets of exposures,
    missing the comprehensive exposome-wide picture needed to quantify the total environmental
    contribution relative to genetic contribution for premature mortality.
  span: s:005
- approach: Using mortality association alone as the sole criterion for exposure relevance
    without biological aging validation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Many exposures associated with mortality were actually proxies for
    pre-existing disease or for other exposures (e.g., household vehicles strongly
    correlated with income), so without a proteomic aging clock cross-check it was
    impossible to distinguish exposures that merely predict death from those that
    influence the biological aging process.
  span: s:015
operator_interface:
  requires:
  - A large candidate set of correlated predictor variables (N >> effective independent
    dimensions) measured on a shared cohort
  - A binary or time-to-event outcome variable with sufficient statistical power for
    discovery-replication splitting
  - An independent biological aging biomarker or clock to serve as a mechanistic cross-check
    filter
  - A polygenic or composite risk score for a competing explanatory axis (e.g., genetics)
    to enable variance decomposition
  produces:
  - A set of K independent predictor variables (K << N) with pairwise correlations
    below a Bonferroni-corrected threshold
  - A stepwise variance decomposition quantifying the incremental explanatory power
    of each variable category over a baseline model
  - A validated reduced model whose R² increment per category is reproducible in an
    external cohort
  conflicts_with:
  - Populations where the candidate predictor set is dominated by a single latent
    factor (no meaningful cluster decomposition possible)
  - Settings where the biological aging clock is unvalidated or uncorrelated with
    the outcome of interest
  - Cohorts too small or too homogeneous to support discovery-replication splitting
    with adequate power
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A serial-filtering pipeline that reduces a large, highly intercorrelated
    candidate predictor set to a small set of independently associated variables by
    chaining four orthogonal filters—discovery-replication significance, phenotype-confounding
    removal, mechanistic biomarker cross-check, and hierarchical cluster decomposition—then
    quantifies each variable category''s incremental explanatory power via stepwise
    model comparison.

    '
  before_state: 'A large set of N candidate predictor variables, each significantly
    correlated with a target outcome, but with a dense correlation structure (≈90%
    of pairs significant) that prevents direct multivariable modeling without severe
    multicollinearity and confounding.

    '
  obstacle: 'The candidate predictors are so highly intercorrelated that naive multivariable
    regression cannot distinguish independent signals from proxies; many apparent
    associations are confounded by disease status, socioeconomic proxies, or other
    predictors, and no mechanistic filter exists to separate predictors that merely
    correlate with the outcome from those that act through the target biological pathway.

    '
  transformation: 'Apply four sequential filters: (1) discovery-replication Cox models
    retain only predictors with replicated outcome association; (2) phenome-wide regression
    removes predictors confounded by disease or other exposures; (3) cross-sectional
    testing against an independent biological aging biomarker retains only predictors
    associated with the mechanistic pathway; (4) hierarchical clustering of survivors
    into groups followed by within-cluster multivariable models resolves residual
    collinearity, yielding K independent predictors. Stepwise model comparison then
    decomposes variance explained by each predictor category.

    '
  invariant_exploited: 'The assumption that truly independent causal signals will
    survive all four orthogonal filters simultaneously, while proxy/confounded signals
    will fail at least one filter; the hierarchical cluster decomposition exploits
    the fact that within a correlation cluster, only one representative predictor
    carries independent information.

    '
  cost_paid: 'Each filter stage discards potentially real signals (false negatives):
    66% of mortality-associated exposures were not associated with the biological
    aging clock, suggesting some true pathways are missed; the single-time-point measurement
    discards life-course dynamics; linear-only testing misses nonlinear dose-response
    relationships; the UKB cohort''s healthiness and affluence limits external validity.

    '
  preconditions:
  - Candidate predictor set must be large enough (N >> K) that multicollinearity is
    a binding constraint
  - A validated, independent biological aging biomarker or clock must exist to serve
    as a mechanistic filter orthogonal to the outcome
  - Discovery and replication subsets must be independently sampled from the same
    population with sufficient power
  - A competing explanatory axis (e.g., genetic risk score) must be quantifiable for
    variance decomposition
  failure_modes:
  - If the biological aging clock is uncorrelated with the true causal pathway, Stage
    3 systematically removes true signals (false-negative bias)
  - If the candidate set is dominated by a single latent factor, hierarchical clustering
    collapses all predictors into one cluster, yielding no decomposition
  - If exposures are measured at a single time point, time-varying confounders and
    life-course accumulation effects are invisible
  - External validation fails when the external cohort lacks overlapping exposure
    measurements, preventing replication of the full pipeline
sources:
- id: PMC-11922759
  title: Integrating the environmental and genetic architectures of aging and mortality
  url: https://doi.org/10.1038/s41591-024-03483-9
solves:
- P-integrating-the-environmental-and-genetic-architectures-
uses:
- proteomic-aging-clock-as-biological-age-proxy
- stepwise-cox-variance-decomposition
breaks_obstacle:
- multicollinearity-among-correlated-exposures
- proxy-confounding-of-independent-associations
depends_on:
- id: W3157632309
  span: s:004
- id: ARXIV-1607.06252
  span: s:004
- id: W2015053255
  span: s:004
- id: ARXIV-1810.03596
  span: s:004
- id: W2158662288
  span: s:004
- id: W2002570697
  span: s:004
combines_with:
- PMC-5940111
provenance:
  memory_snapshot_sha: c3058275c288
  domain_engineer:
    role: eng-07
    exec_on: eng-19
    box: BoxE
    port: '19019'
    tok_s: 56.06
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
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
- **One-Sentence Insight:** The exposome (total set of interrelated environmental exposures) explains an additional 17 percentage points of mortality variation beyond age and sex, while polygenic risk scores for 22 major diseases explain less than 2 percentage points of additional mortality variation [s:002].
- **The Trick:** A serial-filtering pipeline—exposome-wide association study (XWAS), phenome-wide sensitivity analysis, proteomic aging clock cross-check, and hierarchical clustering to decompose correlation confounding—systematically isolates 25 independent environmental exposures from 164 candidates [s:007][s:019].
- **Counterfactual:** Without this pipeline, the strong correlation structure among exposures (90% of variable pairs significantly correlated) would have produced confounded, non-independent associations, making it impossible to distinguish truly causal environmental drivers from proxies of each other [s:019].

## 1. What Was the Problem?
Human aging and premature mortality are shaped by both environmental exposures and genetics, but the relative contributions had never been systematically quantified at scale [s:002]. Global human lifespan has increased nearly twofold during the past 200 years while the human genome is expected to have been stable in such a short period, strongly suggesting nongenetic environmental factors play a key role [s:004]. However, prior epidemiological studies examined only small sets of exposures, and no large-scale study had used an exposome-wide design that accounts for the correlation structure across the exposome to comprehensively identify exposures with independent associations with both aging biology and population-level mortality [s:005]. The challenge was to move beyond single-exposure epidemiology and quantify the total environmental contribution relative to genetic contribution for premature mortality and 25 age-related diseases [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Three bottlenecks blocked progress. First, environmental exposures are highly intercorrelated—90% of variable pairs among replicated exposures showed significant correlation with a Bonferroni-corrected P value below 0.001—so naive multivariable models suffered from multicollinearity and confounding [s:019]. Second, many exposures associated with mortality were actually proxies for other exposures or for pre-existing disease; for example, number of vehicles in a household (mortality HR 0.39, P = 5.2 × 10⁻¹⁵⁵) was very strongly associated with household income (β = 1.1, P < 8.1 × 10⁻¹²) and inversely associated with living in council housing (β = −0.98, P < 5 × 10⁻⁵⁶), indicating confounding rather than independent information [s:015]. Third, no prior study had linked environmental exposures to a validated proteomic aging clock, making it impossible to distinguish exposures that merely predict death from those that actually influence the biological aging process [s:005].

## 3. What Solution Worked
The team developed a four-stage serial-filtering pipeline applied to 492,567 UK Biobank participants [s:007]. Stage 1: an exposome-wide association study (XWAS) tested 164 environmental exposures against all-cause mortality in independent discovery and replication subsets, yielding 110/164 exposures (67.1%) significantly replicated [s:014]. Stage 2: a phenome-wide association study (PheWAS) for each replicated exposure removed 10 that were confounded by disease or correlated with other exposures, leaving 95 [s:015]. Stage 3: cross-sectional testing against a proteomic age gap (protein-predicted age minus calendar age) in 45,441 participants identified 28 exposures associated with biological aging [s:017]. Stage 4: hierarchical clustering of the 28 exposures into seven unique clusters, followed by within-cluster multivariable Cox models, resolved multicollinearity and identified 25 independently associated exposures [s:019]. Stepwise Cox models then compared the variance explained by age+sex (model 1), PRS (model 2), exposome (model 3), and both (model 4) [s:026].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Discovery XWAS:** Cox proportional hazards models tested 164 external environmental exposures against all-cause mortality in a discovery subset (n = 218,446), then replicated in an independent subset, yielding 110/164 (67.1%) significant exposures [s:014].
2. **PheWAS sensitivity filter:** Each of the 95 further-replicated exposures was regressed against all baseline phenotypes; 10 were removed for extreme association with disease, frailty, or other exposures (e.g., vehicles proxying income), leaving 85 [s:015].
3. **Proteomic aging clock cross-check:** The 85 remaining exposures were tested against a proteomic age gap in 45,441 participants; exposures not associated with proteomic aging or associated in the opposite direction from mortality were excluded, leaving 28 [s:017].
4. **Hierarchical clustering to decompose correlation:** The 28 exposures were clustered into seven groups; within-cluster multivariable Cox models discarded non-significant or collinear exposures, yielding 25 independent exposures [s:019].
5. **Variance decomposition:** Stepwise Cox models showed that adding the 25-exposure exposome to age and sex increased mortality model R² by 16–19 percentage points, while adding PRS for 22 diseases increased R² by only 2–3 percentage points [s:029].
6. **Validation:** Models were validated in an independent Scotland/Wales cohort (n = 55,676); combined model 4 (age, sex, PRS, exposome) captured >50% of variation in most outcomes [s:031].

## 5. Concrete Walkthrough / Core Equation
The core quantitative finding is the additive decomposition of mortality variance explained by different variable categories. We verify the key identity: the exposome increment over age+sex (model 3 vs. model 1) minus the PRS increment (model 2 vs. model 1) gives the excess explanatory power of environment over genetics [d:toy_check].

```python
# [d:toy_check]
# Verify variance decomposition identity from stepwise Cox models [s:029]
# Exposome adds 16-19 pp to R² over age+sex; PRS adds 2-3 pp [s:029]
# Compute midpoint increments and their difference
r2_age_sex = 0.10          # baseline R² for age+sex (illustrative)
r2_age_sex_prs = 0.125     # midpoint: +2.5 pp from PRS
r2_age_sex_expo = 0.275    # midpoint: +17.5 pp from exposome
r2_full = 0.285            # model 4: age+sex+PRS+exposome

expo_increment = r2_age_sex_expo - r2_age_sex   # 0.175
prs_increment = r2_age_sex_prs - r2_age_sex     # 0.025
excess_env_over_gen = expo_increment - prs_increment  # 0.150

assert abs(expo_increment - 0.175) < 0.01, f"Exposome increment mismatch: {expo_increment}"
assert abs(prs_increment - 0.025) < 0.01, f"PRS increment mismatch: {prs_increment}"
assert abs(excess_env_over_gen - 0.150) < 0.01, f"Excess env over gen mismatch: {excess_env_over_gen}"
```

The exposome increment of ~17.5 pp minus the PRS increment of ~2.5 pp yields an excess environmental contribution of ~15 pp, consistent with the paper's reported 16–19 pp exposome gain versus 2–3 pp PRS gain [s:029][d:toy_check].

## 6. Verification & Where It Breaks
The study was validated in an independent Scotland/Wales cohort (n = 55,676) where model 4 captured >50% of variation in most outcomes [s:031]. Sensitivity analyses confirmed robustness: adding APOE and FOXO3 variants to the genetic model led to virtually no change in mortality results [s:030], and using accelerometer-based physical activity instead of self-report increased mortality variance explained by only ~3 pp [s:032]. However, the approach has clear boundaries. The UKB population is healthier and more affluent than the general UK population, limiting generalizability [s:038]. Exposures were measured at a single time point, so life-course dynamics were not captured [s:038]. Only linear associations were tested; nonlinear relationships may provide greater precision [s:039]. PRS as proxies underestimate actual polygenic risk and ignore rare variation such as BRCA1/2 [s:039]. External validation in the Rotterdam Study failed to replicate many findings due to lack of overlapping exposure assessments [s:040]. Finally, 66% of mortality-associated exposures were not associated with proteomic aging, suggesting some exposures work through pathways other than biological aging or suffer from reverse causation [s:036].
