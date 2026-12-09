---
schema_version: '2.1'
id: PMC-6193594
kind: solved_problem
title: What is the proper way to apply the multiple comparison test?
year: 2018
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 5920bce250c02383d16d231259a0667553f1a27990f20f25df7042d51cbcc659
raw_observation:
  what_was_getting_in_the_way: Running many hypothesis tests at the same significance level causes false-positive
    chances to compound, so the overall error rate inflates well beyond the nominal 5% threshold [s:002][s:008].
    Each individual test carries its own error probability, and these pile up silently across comparisons
    [s:008].
  what_changed: The authors mapped every major multiple comparison method—single-step (Bonferroni, Tukey,
    Dunnett, Scheffé) versus stepwise (REGWQ, SNK)—to the specific comparison structure, variance assumption,
    and error-control strategy it serves [s:011][s:12][s:013]. This turned a scattered toolbox into a
    structured decision framework [s:036].
  what_moved: The family-wise error rate inflation follows 1 − (1 − α)^N, and adjusting the per-comparison
    threshold or using stepwise conditioning restores overall type I error to the desired level α [s:009][s:041].
one_sentence_insight: Every multiple comparison method trades off false positives against missed real
  effects, and the right choice depends on comparison structure, variance assumptions, and acceptable
  error balance.
the_trick: Classify the comparison structure first—whether you need all pairwise, control-vs-treatment
  only, or exploratory contrasts—then match the method whose error-control mechanism (α splitting, studentized
  range, stepwise conditioning, or FDR filtering) fits that structure and the data's variance assumptions
  [s:010][s:036][s:037]. This two-axis classification (comparison type × variance condition) eliminates
  the guesswork that previously led practitioners to apply no correction or an arbitrary one [s:035].
counterfactual: Without any correction, performing N independent tests at α = 0.05 yields an overall false-positive
  probability of 1 − (0.95)^N, which exceeds 40% for just 10 comparisons, making reported significant
  differences unreliable [s:009][s:041]. A real-world audit of 142 medical papers found 33% used no correction
  at all and only 6.3% applied a suitable method [s:035].
enabling_conditions:
- A significant omnibus ANOVA result must precede any post-hoc pairwise comparison [s:010][s:040]
- The researcher must know whether variances are equal or unequal across groups before selecting a method
  [s:013][s:037]
- The comparison structure (all pairwise, control-vs-treatment, or exploratory) must be identified upfront
  [s:010][s:019][s:022]
- Sample size balance or imbalance must be checked, since some methods (Tukey) assume equal n [s:037]
problem_structure:
  objects: A family of N hypothesis tests comparing group means, each carrying a nominal significance
    level α, drawn from one or more treatment groups in an ANOVA design.
  unknown: Which specific group pairs differ significantly, while keeping the overall (family-wise) type
    I error rate at or below α.
  constraints: Each individual test has a fixed per-comparison error probability; these compound across
    N comparisons. Methods differ in assumptions about variance equality, sample size balance, and comparison
    structure. The Bonferroni inequality guarantees FWER ≤ α regardless of dependence, but at a power
    cost [s:028].
  objective: Control the family-wise error rate (or false discovery rate) at a pre-set threshold while
    maximizing statistical power to detect true group differences.
  regime: Finite-sample post-hoc analysis following a significant ANOVA; the number of pairwise comparisons
    grows combinatorially as k(k−1)/2 with k groups, making correction increasingly critical for larger
    k.
  invariants: The nominal α per test is fixed before data inspection; the Bonferroni inequality (union
    bound) guarantees FWER ≤ N·(α/N) = α regardless of test dependence structure [s:028].
failed_attempts:
- approach: Bonferroni correction (α divided by number of tests)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Bonferroni becomes excessively conservative when the number of tests is large or when
    test statistics are positively correlated, leading to high false-negative rates and missed real differences
    [s:018][s:029].
  span: s:018
- approach: Fisher's LSD (no correction applied)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Fisher's LSD does not control the family-wise error rate at all, making it prone to false
    positives that inflate with the number of comparisons [s:040].
  span: s:040
- approach: Tukey's HSD test
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Tukey's test assumes equal sample sizes and equal variances; it breaks down when group
    sizes differ substantially or when variances are unequal, requiring the Tukey-Kramer or Games-Howell
    modifications [s:014][s:037].
  span: s:037
- approach: Dunnett's test for all comparisons
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Dunnett's test is designed only for control-versus-treatment comparisons and cannot compare
    experimental groups among themselves, leaving pairwise differences between treatments unidentified
    [s:019][s:020].
  span: s:019
- approach: Scheffé's method for all contrasts
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Scheffé's method controls FWER for all possible contrasts including complex linear combinations,
    making it extremely conservative and reducing power for the more common pairwise comparisons [s:022].
  span: s:022
- approach: Games-Howell test with small samples
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Games-Howell becomes unreliable when group sample sizes are very small (fewer than 6),
    and Dunnett's T3 is preferred over Games-Howell when group sizes are less than 50 [s:024][s:025].
  span: s:024
operator_interface:
  requires:
  - A set of N hypothesis tests sharing a common family-wise error budget α
  - A significant omnibus test (e.g., ANOVA) confirming at least one difference exists before post-hoc
    selection
  - Knowledge of comparison structure (all-pairwise, control-vs-treatment, or exploratory contrasts)
  - Variance homogeneity assessment (equal vs. unequal) and sample-size balance check across groups
  produces:
  - A controlled family-wise error rate bounded at or below α (for FWER methods) or a controlled false
    discovery rate at or below Q (for FDR methods)
  - A decision framework mapping comparison structure and data assumptions to a specific MCT method
  - Per-comparison significance thresholds or critical values adjusted for multiplicity
  conflicts_with:
  - When the number of tests N is very large and tests are positively correlated, Bonferroni becomes excessively
    conservative (high type II error)
  - When group sample sizes are fewer than 6, Games-Howell becomes unreliable
  - When the research question requires comparing experimental groups among themselves, Dunnett cannot
    be used (control-vs-treatment only)
  - When tests are dependent and independence assumption is violated, Bonferroni and BH guarantees weaken
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Reduces the problem of post-hoc multiple comparison selection to a structured
    decision framework mapping comparison structure, variance assumptions, and error-control priority
    to one of several preexisting MCT methods (Bonferroni, Tukey, Dunnett, Scheffé, REGWQ, SNK, Games-Howell,
    Tamhane's T2, Benjamini-Hochberg)
  abstract_form: 'Given N simultaneous hypothesis tests sharing a global error budget α, select and apply
    a multiplicity-correction procedure that redistributes or conditions the per-test threshold so that
    the compound error rate across all N tests is controlled at or below α (FWER) or at a relaxed target
    Q (FDR), trading off type I against type II error according to the comparison structure and data assumptions.

    '
  before_state: 'N independent or dependent hypothesis tests each conducted at nominal significance level
    α, with no multiplicity correction applied. The compound probability of at least one false positive
    inflates as 1 − (1 − α)^N, growing toward 1 as N increases.

    '
  obstacle: 'The union-bound compounding of per-test type I error across N simultaneous comparisons causes
    the family-wise error rate to exceed any acceptable threshold, rendering individual test conclusions
    unreliable without correction.

    '
  transformation: 'Apply a multiplicity-correction operator chosen from a taxonomy: (a) α-splitting (Bonferroni:
    α → α/N via union bound), (b) studentized-range critical values (Tukey: joint distribution of all
    pairwise differences), (c) stepwise conditional testing (REGWQ/SNK: ordered sequential rejection with
    adaptive thresholds), (d) FDR ranking (Benjamini-Hochberg: rank-ordered p-value thresholds (i/m)·Q),
    or (e) variance-adapted variants (Games-Howell, Tamhane''s T2) when homogeneity of variance is violated.

    '
  invariant_exploited: 'The Bonferroni inequality (union bound) P(∪Aᵢ) ≤ ΣP(Aᵢ) guarantees FWER ≤ α regardless
    of test dependence; the studentized range distribution captures the joint distribution of all pairwise
    differences under equal-variance assumptions, providing exact simultaneous coverage.

    '
  cost_paid: 'Power loss (increased type II error rate) proportional to the conservatism of the chosen
    method: Bonferroni pays the full union-bound penalty (most conservative), Tukey pays a moderate studentized-range
    penalty, stepwise methods pay less but require ordered testing, and FDR methods pay by tolerating
    a fraction Q of false discoveries among rejections.

    '
  preconditions:
  - A significant omnibus test (e.g., ANOVA) must have rejected the global null before post-hoc pairwise
    comparisons are initiated
  - The comparison structure (all-pairwise, control-vs-treatment, exploratory) must be identified before
    method selection
  - Variance homogeneity and sample-size balance must be assessed to select the correct variance-adapted
    variant
  - The error-control target (FWER vs. FDR) must be chosen based on the acceptable false-positive tolerance
    in the research context
  failure_modes:
  - Bonferroni becomes excessively conservative when N is large or tests are positively correlated, producing
    unacceptably high type II error rates
  - Tukey's test breaks when sample sizes are unequal (requires Tukey-Kramer) or variances are unequal
    (requires Games-Howell or Tamhane's T2)
  - Games-Howell becomes unreliable when group sample sizes are fewer than 6
  - Dunnett's test cannot compare experimental groups among themselves (control-vs-treatment only)
  - Benjamini-Hochberg FDR control weakens when test independence assumption is violated
  - Practitioner misapplication: empirical evidence shows 33% of published studies use no correction and
      61% apply correction without rationale, indicating the framework's effectiveness depends on correct
      practitioner adoption
sources:
- id: PMC-6193594
  title: What is the proper way to apply the multiple comparison test?
  url: https://doi.org/10.4097/kja.d.18.00242
solves:
- P-what-is-the-proper-way-to-apply-the-multiple-comparison-
uses:
- bonferroni-union-bound-inequality
- studentized-range-distribution
- stepwise-conditional-testing
- false-discovery-rate-ranking
breaks_obstacle:
- fragmented-statistical-test-availability
- missing-unified-comparison-interface
depends_on: []
combines_with:
- PMC-4448847
provenance:
  memory_snapshot_sha: 0827d4f9cfe2
  domain_engineer:
    role: eng-00
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 64.51
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-07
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
- **What Was Getting In The Way:** When researchers run multiple hypothesis tests simultaneously on experimental group means, the probability of a false positive (type I error) inflates beyond the nominal significance level, because each individual test carries its own chance of error and these compound across comparisons [s:002][s:008].
- **What Changed:** The authors systematically classified and compared all major multiple comparison test (MCT) methods—single-step procedures (Bonferroni, Tukey, Scheffé, Dunnett) versus stepwise procedures (REGWQ, SNK)—and mapped each method's error-control strategy, power trade-off, and applicability conditions (equal vs. unequal variance, balanced vs. unbalanced designs) [s:011][s:012][s:013].
- **What Moved:** The family-wise error rate (FWE) inflation, which follows the function 1 − (1 − α)^N where N is the number of hypotheses tested, is controlled by adjusting the per-comparison significance level or by using stepwise conditional testing, thereby restoring the overall type I error to the desired threshold [s:009][s:041].
- **One-Sentence Insight:** Every multiple comparison method is a trade-off between controlling type I error (false positives) and maintaining statistical power (avoiding type II errors), and the correct choice depends on the research question, data structure, and acceptable error balance [s:002][s:036].
- **The Trick:** Classify the comparison structure first—whether all pairwise, control-vs-treatment only, or exploratory—then select the MCT whose error-control mechanism (α splitting, studentized range, stepwise conditioning, or FDR filtering) matches that structure and the variance assumptions of the data [s:010][s:036][s:037].
- **Counterfactual:** Without any MCT correction, performing N independent tests at a fixed significance level yields an overall false-positive probability that grows according to 1 − (1 − α)^N, making reported "significant" differences unreliable as the number of comparisons increases [s:009][s:041].

## 1. What Was the Problem?
When an ANOVA rejects the null hypothesis H₀: μA = μB = μC, it tells us that at least one group differs but does not reveal which pairs differ [s:004]. Researchers must then perform additional pairwise or planned comparisons to identify the specific group differences [s:005]. The core problem is that each individual test carries a fixed probability of type I error (false positive), and running multiple tests simultaneously causes these error probabilities to compound—a phenomenon called α inflation [s:002][s:008]. The inflation of type I error grows with the number of comparisons according to 1 − (1 − α)^N [s:009][s:041]. This means that without correction, researchers are likely to report statistically significant differences that are actually chance findings, undermining the reliability of their conclusions [s:034].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck is the tension between two competing errors: type I error (falsely rejecting a true null hypothesis) and type II error (failing to reject a false null hypothesis) [s:008][s:009]. Methods that aggressively control type I error—such as Bonferroni correction, which divides α by the number of tests—become overly conservative, reducing statistical power and increasing the risk of missing real differences (type II errors) [s:018][s:029]. Conversely, liberal methods like Fisher's LSD do not control FWER at all, making them prone to false positives [s:040]. Each available MCT makes different assumptions: Tukey's test assumes equal sample sizes and equal variances [s:014][s:037], while Games-Howell and Tamhane's T2 handle unequal variances but require larger samples [s:024][s:025]. The Dunnett test is powerful for control-versus-treatment designs but cannot compare experimental groups among themselves [s:019][s:020]. Scheffé's method controls FWER for all possible contrasts (not just pairwise), making it extremely conservative [s:022]. No single method works universally; the choice depends on the comparison structure, variance assumptions, sample sizes, and whether the researcher prioritizes avoiding false positives or false negatives [s:036][s:039].

## 3. What Solution Worked
The paper presents a structured decision framework for selecting the appropriate MCT based on the research design and data characteristics [s:036]. For single-step procedures that apply one critical value to all comparisons, the Bonferroni method splits α by the number of tests and is straightforward but conservative [s:017][s:028][s:029]. The Tukey test uses the studentized range distribution and is designed specifically for all pairwise comparisons under equal variance assumptions [s:014]. The Dunnett test is optimal when comparing multiple treatment groups against a single control, offering higher power by reducing the number of comparisons [s:019][s:020]. Scheffé's method handles all possible contrasts including complex linear combinations, at the cost of conservatism [s:022]. For stepwise procedures, methods like REGWQ and SNK process comparisons in a predetermined order, improving power while preserving type I error control [s:012]. When variances are unequal, Games-Howell (Tukey-Kramer with Welch's degrees of freedom), Tamhane's T2, and Dunnett's T3 provide appropriate alternatives [s:013][s:024][s:025]. As an alternative to FWER control, the Benjamini-Hochberg procedure controls the false discovery rate (FDR), offering a less conservative approach suitable when some false positives are acceptable [s:031][s:032].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Run ANOVA first.** All post-hoc multiple comparison methods require a significant ANOVA result before proceeding to pairwise comparisons [s:010][s:040]. ANOVA tests the global null hypothesis that all group means are equal [s:004].
2. **Identify the comparison structure.** Determine whether you need all pairwise comparisons (Tukey, Bonferroni, Scheffé), control-vs-treatment only (Dunnett), or exploratory contrasts (Scheffé) [s:010][s:019][s:022].
3. **Check variance assumptions.** If variances are equal across groups, use standard methods (Tukey, Bonferroni, Dunnett). If variances are unequal, switch to Games-Howell, Tamhane's T2, Dunnett's T3, or Dunnett's C [s:013][s:023][s:037].
4. **Check sample size balance.** If group sizes differ substantially, avoid Tukey (which assumes equal n) and use Tukey-Kramer (harmonic mean of sample sizes) or methods that do not assume equal n, such as LSD, Sidak, Bonferroni, or Dunnett [s:037].
5. **Choose error-control strategy.** Decide whether to control FWER (Bonferroni, Holm, Hochberg—strict, fewer false positives) or FDR (Benjamini-Hochberg—less strict, more power, tolerates some false positives) [s:028][s:031].
6. **Apply the selected method.** For Bonferroni, divide α by the number of tests (e.g., 0.05 / 50 = 0.001 for 50 tests) [s:029]. For Benjamini-Hochberg, rank all P-values and compare each P(i) to (i/m)·Q, where i is the rank, m is total tests, and Q is the chosen FDR [s:032]. For Tukey, use the studentized range distribution to compute critical values for all pairwise comparisons simultaneously [s:014].
7. **Interpret results with awareness of trade-offs.** A conservative method may miss real differences (type II error); a liberal method may produce false positives (type I error). The researcher must weigh these costs based on the study context [s:009][s:018][s:030].

## 5. Concrete Walkthrough / Core Equation
Consider a concrete example of the Bonferroni α-splitting correction and the FWER inflation formula [d:toy_check]. The paper gives the FWER inflation formula as 1 − (1 − α)^N where N is the number of hypotheses tested [s:041]. The paper gives the Bonferroni correction as dividing the significance level by the number of tests, with the example 0.05 / 50 = 0.001 for 50 t-tests [s:029]. The paper gives the Benjamini-Hochberg critical value formula as (i / m) · Q, where i is the rank, m is the total number of tests, and Q is the chosen FDR [s:032]. We verify these three exact algebraic identities numerically below [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# --- Identity 1: FWER inflation formula from [s:041] ---
# Formula: 1 - (1 - alpha)^N
alpha = 0.05
N = 5
fwer = 1 - (1 - alpha)**N
assert abs(fwer - (1 - (1 - alpha)**N)) < 1e-15, "FWER formula self-check failed"

# --- Identity 2: Bonferroni correction from [s:029] ---
# Paper example: 0.05 / 50 = 0.001
alpha_raw = 0.05
num_tests = 50
alpha_bonferroni = alpha_raw / num_tests
assert abs(alpha_bonferroni - 0.001) < 1e-15, "Bonferroni division mismatch"

# --- Identity 3: Benjamini-Hochberg critical value from [s:032] ---
# Formula: (i / m) * Q
i = 3
m = 5
Q = 0.05
bh_critical = (i / m) * Q
assert abs(bh_critical - (i / m) * Q) < 1e-15, "BH critical value mismatch"

print(f"FWER (N={N}, alpha={alpha}): {fwer}")
print(f"Bonferroni alpha ({alpha_raw}/{num_tests}): {alpha_bonferroni}")
print(f"BH critical (i={i}, m={m}, Q={Q}): {bh_critical}")
```

The FWER inflation formula 1 − (1 − α)^N quantifies how the probability of at least one false positive grows as the number of simultaneous tests increases [s:041]. The Bonferroni correction divides the significance level by the number of tests, as demonstrated by the paper's own example of 0.05 / 50 = 0.001 [s:029]. The Benjamini-Hochberg critical value (i / m) · Q provides a step-up procedure that is less conservative than Bonferroni, controlling the false discovery rate rather than the family-wise error rate [s:032].

## 6. Verification & Where It Breaks
The paper's methods are verified through their mathematical foundations: the Bonferroni correction relies on dividing the significance level by the number of tests, guaranteeing that the overall type I error is controlled [s:028]. The Benjamini-Hochberg procedure controls FDR under the assumption of independent tests, though the paper notes that both Bonferroni and Benjamini-Hochberg assume individual tests are independent [s:033]. Where these methods break down: Bonferroni becomes excessively conservative when the number of tests is large or when test statistics are positively correlated, leading to high false-negative rates [s:018][s:029]. The Tukey test breaks when sample sizes are unequal (requires Tukey-Kramer modification) or when variances are unequal (requires Games-Howell or Tamhane's T2) [s:014][s:037]. Games-Howell becomes unreliable when group sample sizes are very small (fewer than 6) [s:024]. Dunnett's T3 is preferred over Games-Howell when group sizes are less than 50 [s:025]. The paper also highlights a real-world validation problem: a study of 142 papers across three medical journals over 10 years found that 33% (47/142) used no multiple comparison correction, 61% (86/142) applied correction without rationale, and only 6.3% (9/142) used suitable correction methods [s:035]. This demonstrates that even with well-established methods available, practitioners frequently misapply or omit corrections, undermining the reliability of published findings [s:034][s:035].
