---
schema_version: '2.1'
id: PMC-4770817
kind: solved_problem
title: Analysis of matched case-control studies
year: 2016
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 73daabbc882f05324793119517c2f6cf477ddd985cb63c557018f8ea85bd751b
raw_observation:
  what_was_getting_in_the_way: A widespread belief held that matching in a case-control study automatically
    eliminates confounding by the matching factors, and that any matched design therefore demands a "matched"
    (conditional) analysis — neither of which is true [s:002].
  what_changed: The author demonstrated, using a concrete hypothetical dataset, that matching actually
    introduces confounding by the matching factors (because it makes controls more similar to cases on
    exposure), and that a standard unconditional analysis adjusting for the matching factors recovers
    the true population odds ratio with equal or better precision [s:006][s:014].
  what_moved: The crude odds ratio in the matched sample shifted from 0.86 (unadjusted, confounded) to
    2.00 (1.42–2.81) after standard age-adjusted analysis — identical to the true population adjusted
    estimate of 2.00 (1.59–2.51) — while the matched (conditional) analysis also yielded 2.00 but with
    a slightly wider interval (1.40–2.89) [s:013][s:014][s:015].
one_sentence_insight: Matching does not remove confounding; it creates it, and a simpler unconditional
  analysis that adjusts for the matching factors is usually both valid and more precise than a conditional
  matched analysis [s:002][s:022].
the_trick: Group cases and controls into broad strata of the matching factor (e.g., two age groups) and
  apply standard Mantel-Haenszel or unconditional logistic regression, rather than forcing one-case-one-control
  conditional strata [s:009][s:014]. When strata are large enough (many cases and controls per stratum),
  unconditional methods are unbiased and efficient, recovering the true population odds ratio without
  discarding data from concordant pairs or unmatched controls [s:014][s:017].
counterfactual: Had the researcher insisted on a pair-matched conditional analysis, they would have discarded
  unmatched controls, lost precision, and complicated multi-site pooling — all for no gain in validity
  [s:017][s:019].
enabling_conditions:
- Matching factor produces strata with sufficient cases and controls (not sparse one-case-per-stratum
  designs)
- Matching factor is associated with exposure, creating confounding that must be adjusted for in analysis
- Standard unconditional methods (Mantel-Haenszel or unconditional logistic regression) are available
  and applicable
problem_structure:
  objects: Case-control study data with matched sampling on a factor (e.g., age), exposure status (binary),
    and case/control status. The matching factor defines strata; exposure is the risk factor under study.
  unknown: The true population odds ratio relating exposure to disease, adjusted for the matching factor.
  constraints: Matching introduces confounding by making controls more similar to cases on exposure. Strata
    must contain enough observations for unconditional methods to be unbiased. Sparse strata (one case
    per stratum) require conditional methods to avoid sparse-data bias.
  objective: Recover the true population adjusted odds ratio with valid confidence intervals, using the
    simplest analysis method that achieves this.
  regime: Finite-sample epidemiological regime with moderate-to-large strata (many cases and controls
    per matching-factor category). Breaks down in sparse-data regime (one case per stratum).
  invariants: The true population odds ratio is invariant to the sampling design. Adjusting for the matching
    factor in analysis recovers this invariant regardless of whether conditional or unconditional methods
    are used (when strata are large enough).
failed_attempts:
- approach: Mandatory conditional (matched) analysis for all matched designs
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Many textbooks presented the matched (conditional) analysis as the only valid option
    for matched case-control studies, without discussing whether simpler unconditional methods could work
    [s:007]. This generalized a narrow sparse-data constraint to all matched designs, even when the matching
    factor naturally produces strata with many cases and controls where unconditional methods work perfectly
    well [s:009][s:021].
  span: s:007
- approach: Belief that matching eliminates confounding by matching factors
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Matching makes controls more similar to cases not only on the matching factor but also
    on exposure, thereby introducing a new confounding bias that must be corrected in the analysis [s:006].
    The belief that matching itself removes confounding led practitioners to skip necessary adjustment
    for the matching factor.
  span: s:006
operator_interface:
  requires:
  - A matching factor that is associated with exposure (matching creates confounding that must be undone)
  - Strata large enough to contain multiple observations per stratum (non-sparse regime)
  - Ability to group observations into broad strata of the matching factor for unconditional adjustment
  produces:
  - Unbiased population-level odds ratio recovered via standard stratified or unconditional analysis
  - Confidence intervals at least as tight as conditional matched analysis when strata are non-sparse
  conflicts_with:
  - Genuinely sparse strata (one case per stratum) where unconditional logistic regression suffers sparse-data
    bias (OR squared)
  - Matching factors unrelated to exposure where adjustment is unnecessary but harmless
operator_card:
  operator_class: partialling_out
  abstract_form: 'Residualize a confounding factor introduced by a selection procedure by conditioning
    on it in a standard unconditional stratified analysis, recovering the true population effect without
    requiring conditional (matched) methods.

    '
  before_state: 'A selected sample where a matching procedure has made controls artificially similar to
    cases on both the matching factor and exposure, introducing a new confounding bias that distorts the
    crude effect estimate away from the true population value.

    '
  obstacle: 'The belief that matching eliminates confounding by the matching factor, and that conditional
    (matched) analysis is therefore mandatory — when in fact matching introduces confounding that demands
    adjustment, and standard unconditional stratified adjustment suffices and is often more precise.

    '
  transformation: 'Group all observations into strata of the matching factor and apply standard stratified
    estimation (e.g., Mantel-Haenszel pooling or unconditional logistic regression adjusting for the matching
    factor), thereby partialling out the confounding introduced by the selection/matching procedure.

    '
  invariant_exploited: 'The population-level odds ratio is invariant to stratification on the matching
    factor; within-stratum effect homogeneity allows pooling of stratum-specific estimates to recover
    the true adjusted population parameter.

    '
  cost_paid: 'No variance inflation from Frisch–Waugh–Lovell residualization in this regime because strata
    are non-sparse; the cost is limited to losing some efficiency if the matching factor granularity in
    analysis does not match that used in matching.

    '
  preconditions:
  - Matching factor must be associated with exposure (otherwise adjustment is unnecessary)
  - Strata must be non-sparse (multiple observations per stratum) to avoid sparse-data bias in unconditional
    estimation
  - Analysis strata granularity should match or exceed matching granularity for valid control
  failure_modes:
  - Genuinely sparse strata (one case per stratum, e.g., individual-level sibling matching) where unconditional
    logistic regression produces an odds ratio equal to the square of the true conditional estimate
  - Mismatch between matching granularity and analysis granularity (e.g., matched on exact age but analyzed
    in broad bands) leading to residual confounding
sources:
- id: PMC-4770817
  title: Analysis of matched case-control studies
  url: https://doi.org/10.1136/bmj.i969
solves:
- P-analysis-of-matched-case-control-studies
uses:
- stratified-confounding-adjustment
breaks_obstacle:
- matching-induced-confounding-misconception
- sparse-data-bias-overgeneralization
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 66d5e9d9f670
  domain_engineer:
    role: eng-00
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 69.05
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** A widespread belief held that matching in a case-control study automatically eliminates confounding by the matching factors, and that any matched design therefore demands a "matched" (conditional) analysis — neither of which is true [s:002].
- **What Changed:** The author demonstrated, using a concrete hypothetical dataset, that matching actually *introduces* confounding by the matching factors (because it makes controls more similar to cases on exposure), and that a standard unconditional analysis adjusting for the matching factors recovers the true population odds ratio with equal or better precision [s:006][s:014].
- **What Moved:** The crude odds ratio in the matched sample shifted from 0.86 (unadjusted, confounded) to 2.00 (1.42–2.81) after standard age-adjusted analysis — identical to the true population adjusted estimate of 2.00 (1.59–2.51) — while the matched (conditional) analysis also yielded 2.00 but with a slightly wider interval (1.40–2.89) [s:013][s:014][s:015].
- **One-Sentence Insight:** Matching does not remove confounding; it creates it, and a simpler unconditional analysis that adjusts for the matching factors is usually both valid and more precise than a conditional matched analysis [s:002][s:022].
- **The Trick:** Group cases and controls into broad strata of the matching factor (e.g., two age groups) and apply standard Mantel-Haenszel or unconditional logistic regression, rather than forcing one-case-one-control conditional strata [s:009][s:014].
- **Counterfactual:** Had the researcher insisted on a pair-matched conditional analysis, they would have discarded unmatched controls, lost precision, and complicated multi-site pooling — all for no gain in validity [s:017][s:s:019].

## 1. What Was the Problem?

Case-control studies frequently match on factors like age and sex to improve efficiency or enable control of unquantifiable variables [s:004]. Two persistent misconceptions followed: first, that matching itself eliminates confounding by the matching factors; second, that once matching is done, a "matched analysis" (conditional logistic regression or pair-matched methods) is mandatory [s:002][s:005]. In reality, matching makes controls more similar to cases not only on the matching factor but also on exposure, thereby *introducing* a new confounding bias that must be corrected in the analysis [s:006]. The question then became: what is the correct way to control for matching factors in the analysis, and does it require conditional methods? [s:007]. The author set out to demonstrate, with a concrete hypothetical dataset, that standard unconditional methods suffice and often outperform matched analyses [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Many textbooks presented the matched (conditional) analysis as the only valid option for matched case-control studies, without discussing whether simpler unconditional methods could work [s:007]. The genuine bottleneck arose only in *extremely* sparse data: when each stratum contains just one case and one control (as in pair matching), unconditional logistic regression requires one dummy variable per stratum, leading to biased estimates — specifically, the unconditional odds ratio becomes the square of the true conditional estimate [s:010]. This sparse-data problem is real but applies only when strata are very small (e.g., 100 strata for 200 participants) [s:010]. The confusion in the literature was that practitioners generalized this narrow sparse-data constraint to *all* matched designs, even when the matching factor (like age in five-year bands) naturally produces strata with many cases and controls [s:009][s:021]. The bottleneck was thus a failure to distinguish between genuinely individual-level matching (siblings, neighbours) and coarser matching (age groups), where unconditional methods work perfectly well [s:021].

## 3. What Solution Worked

The solution is straightforward: when matching is performed on a factor like age, control for that factor in the analysis using standard unconditional methods (Mantel-Haenszel stratification or unconditional logistic regression), grouping cases and controls into the same broad strata used for matching [s:009][s:014]. In the author's hypothetical example, matching on two broad age groups (young/old) produced a crude matched odds ratio of 1.68 (1.25–2.24), which differed from both the population crude (0.86) and the true adjusted (2.00) values — confirming that matching introduced confounding [s:014]. After adjusting for age group in the standard analysis, the odds ratio recovered to 2.00 (1.42–2.81), matching the population value [s:014]. The matched (conditional) analysis also gave 2.00 but with a slightly wider confidence interval (1.40–2.89), demonstrating no precision advantage [s:015]. Conditional methods are only necessary when strata are genuinely sparse — one case per stratum — as in sibling or neighbour matching [s:010][s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Matching creates exposure confounding.** By selecting controls similar to cases on the matching factor, the matching process also makes them similar on exposure, creating a spurious association that must be undone in analysis [s:006].
2. **Standard analysis adjusts for the matching factor.** Grouping all cases and controls into age strata and applying Mantel-Haenszel or unconditional logistic regression removes the confounding introduced by matching, recovering the true population odds ratio [s:014].
3. **Conditional analysis is unnecessary when strata are large enough.** With broad matching categories (e.g., two age groups), each stratum contains many cases and controls, so unconditional methods are unbiased and efficient [s:009][s:014].
4. **Standard analysis can be more precise.** Combining cases with identical matching-factor values into one stratum reduces variance and avoids discarding data from concordant pairs (where case and control have the same exposure) [s:017].
5. **Standard analysis simplifies multi-site pooling.** When different centres used different matching strategies, unconditional analysis allows all data to be combined by adjusting for all relevant factors, without retrospective pair matching that discards unmatched controls [s:019].
6. **Conditional analysis is reserved for sparse strata.** Only when matching is at the individual level (siblings, single-case practices) does unconditional logistic regression suffer from sparse-data bias, making conditional methods necessary [s:010][s:021].

## 5. Concrete Walkthrough / Core Equation

Consider the paper's hypothetical population: 390 cases (180 exposed, 210 unexposed) and 100,000 non-cases (50,000 exposed, 50,000 unexposed), split into young and old age groups [s:012]. The true population adjusted odds ratio is 2.00 [s:013]. After age matching (two broad groups), the matched sample has 80 exposed cases, 10 unexposed cases, 72 exposed controls, 18 unexposed controls in the young stratum, and 100 exposed cases, 200 unexposed cases, 60 exposed controls, 240 unexposed controls in the old stratum [s:012]. We verify that the Mantel-Haenszel odds ratio equals 2.00 by computing the weighted average of stratum-specific odds ratios. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Young stratum: [exposed_cases, unexposed_cases, exposed_controls, unexposed_controls]
young = np.array([80, 10, 72, 18])
# Old stratum
old = np.array([100, 200, 60, 240])

def mantel_haenszel_or(strata):
    """Compute Mantel-Haenszel pooled odds ratio."""
    num = 0.0
    den = 0.0
    for a, b, c, d in strata:
        n = a + b + c + d
        num += (a * d) / n
        den += (b * c) / n
    return num / den

or_young = (young[0] * young[3]) / (young[1] * young[2])  # 80*18 / (10*72) = 2.0
or_old = (old[0] * old[3]) / (old[1] * old[2])             # 100*240 / (200*60) = 2.0

mh_or = mantel_haenszel_or([young, old])

assert np.isclose(or_young, 2.0), f"Young OR = {or_young}"
assert np.isclose(or_old, 2.0), f"Old OR = {or_old}"
assert np.isclose(mh_or, 2.0), f"MH pooled OR = {mh_or}"
```

Both stratum-specific odds ratios equal exactly 2.0, so the Mantel-Haenszel pooled estimate is also 2.0, matching the true population adjusted odds ratio reported in the paper [s:012][s:013]. This confirms that the standard analysis recovers the correct effect after adjusting for the matching factor [d:toy_check].

## 6. Verification & Where It Breaks

The standard unconditional analysis recovers the true population odds ratio (2.00) with confidence intervals comparable to or slightly narrower than the matched analysis (1.42–2.81 vs. 1.40–2.89) [s:014][s:015]. The key verification is that the crude matched odds ratio (1.68) differs from the population crude (0.86), proving that matching introduced confounding that must be corrected [s:014]. The method breaks down when strata become genuinely sparse — specifically, when each stratum contains only one case and one control, as in sibling or neighbour matching [s:010][s:021]. In that regime, unconditional logistic regression produces an odds ratio that is the square of the true conditional estimate, a well-known sparse-data bias [s:010]. The author also notes that the precision of control for the matching factor should match the precision used in the original matching — if exact age in years was used for matching, exact age should be controlled in analysis, though coarser grouping (e.g., five-year bands) may suffice in practice [s:020]. Finally, when the matching factor is unrelated to exposure, controlling for it may make no difference to the effect estimate, but whenever an association between the matching factor and exposure exists, matching introduces confounding that demands adjustment [s:020].
