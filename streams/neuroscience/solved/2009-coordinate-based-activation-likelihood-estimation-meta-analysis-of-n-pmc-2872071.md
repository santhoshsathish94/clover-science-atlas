---
schema_version: '2.1'
id: PMC-2872071
kind: solved_problem
title: 'Coordinate‐based activation likelihood estimation meta‐analysis of neuroimaging data: A random‐effects
  approach based on empirical estimates of spatial uncertainty'
year: 2009
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 51aae4c431c294159bf6282567d84ee77e2fe511621a8bfce3d656e9c2daaf60
raw_observation:
  what_was_getting_in_the_way: The Gaussian kernel width for each reported focus was set subjectively
    by the analyst, ignoring the two real sources of spatial uncertainty — between-subject variability
    and between-template variability from different normalisation pipelines [s:006]. The permutation test
    also shuffled individual foci anywhere in the brain including deep white matter, and tested whether
    foci clustered together (fixed-effects) rather than whether experiments converged (random-effects)
    [s:007].
  what_changed: The authors empirically measured between-subject and between-template variance using 21
    subjects scanned under nine normalisation approaches, then set each focus's Gaussian width from those
    measurements scaled by the study's sample size [s:008]. They also shifted the null hypothesis from
    random clustering of individual foci to random spatial association between entire experiments, preserving
    each study's internal focus structure as fixed [s:017].
  what_moved: A simulated dataset where one study contributed 10 tightly clustered foci in the inferior
    parietal lobe produced a spurious significant cluster under the old fixed-effects ALE but was correctly
    rejected (p > 0.05) by the revised random-effects approach, while the real finger-tapping meta-analysis
    yielded virtually identical significant activations under both methods [s:034][s:032].
one_sentence_insight: Modeling spatial uncertainty empirically and testing convergence across experiments
  rather than across foci eliminates spurious clusters driven by single studies while retaining genuine
  cross-study convergence.
the_trick: Build a model activation (MA) map per experiment by convolving each focus with a sample-size-scaled
  Gaussian whose width is derived from empirically measured between-subject and between-template variance,
  then permute the spatial positions of entire MA maps — not individual foci — against a grey-matter-constrained
  null distribution. This preserves each study's internal focus geometry as a fixed unit, so a single
  study with many foci cannot manufacture a false cluster by chance alone.
counterfactual: Without the random-effects shift, any single study reporting many closely spaced foci
  could dominate the meta-analysis and produce a false-positive cluster, as demonstrated in the first
  simulated dataset where classical ALE falsely detected inferior parietal lobe convergence [s:034]. Without
  the empirical kernel widths, the analyst's subjective smoothing choice would remain disconnected from
  actual spatial uncertainty, making results irreproducible across analysts.
enabling_conditions:
- Empirical quantification of between-subject variance (EDsub) and between-template variance (EDtemp)
  from multi-subject, multi-template neuroimaging data
- Availability of grey-matter tissue probability maps to constrain the permutation space anatomically
- Computational capacity for ~10^11 permutation iterations (approximately one day)
- Sample size N reported for each included study to scale the Gaussian kernel per focus
problem_structure:
  objects: A set of published neuroimaging experiments, each contributing a collection of reported activation
    foci (MNI coordinates). Each focus is modeled as a 3D Gaussian probability distribution whose width
    depends on the study's sample size and empirically measured variance components. The union of all
    convolved foci forms an ALE score map over brain voxels.
  unknown: A voxel-wise statistical map identifying brain regions where activation foci converge across
    experiments more than expected by chance, with calibrated false-positive control at the experiment
    level rather than the focus level.
  constraints: Each experiment's internal focus structure must be preserved as a fixed unit during permutation
    (random-effects constraint). The permutation space is restricted to grey matter (anatomical constraint).
    The Gaussian kernel width for each focus is determined by FWHM = √(EDsub²/N + EDtemp²), coupling uncertainty
    to sample size (empirical scaling constraint).
  objective: Maximize specificity (reject spurious clusters driven by single studies) while preserving
    sensitivity (detect genuine cross-study convergence), under a random-effects inference model that
    generalizes beyond the specific studies analyzed.
  regime: Meta-analytic regime with tens of published studies, each containing tens to hundreds of foci,
    aggregated over a whole-brain voxel grid (~1mm³ resolution). The permutation null requires ~10^11
    iterations to adequately sample, placing this in a computationally intensive regime.
  invariants: Each experiment's set of foci and their relative spatial arrangement is invariant under
    permutation — only the experiment's global position changes. The grey-matter mask is fixed across
    all permutations. The empirical variance estimates EDsub and EDtemp are treated as known constants
    derived from external calibration data.
failed_attempts:
- approach: Subjective analyst-chosen Gaussian kernel width for modeling spatial uncertainty of each focus
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The analyst set a single smoothing parameter to match "average" smoothing, but this conflated
    two distinct and quantifiable sources of spatial uncertainty — between-subject variance and between-template
    variance — into one arbitrary number, making results irreproducible and disconnected from actual data
    variability [s:006].
  span: s:006
- approach: Fixed-effects permutation test shuffling individual foci independently across the whole brain
    volume
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Because the permutation redistributed individual foci independently, a single study reporting
    many foci in a small region could generate a significant cluster even if no other study replicated
    that finding, violating the goal of identifying convergence across the literature as a whole [s:007][s:034].
  span: s:007
- approach: Anatomically unconstrained permutation space including deep white matter
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The permutation test redistributed foci anywhere in the brain including deep white matter
    where true activations rarely occur, biasing the null distribution and distorting the statistical
    threshold [s:007].
  span: s:007
operator_interface:
  requires:
  - A set of discrete focal observations, each attributable to a distinct contributing unit (experiment/study)
  - A measurable or estimable within-unit spatial dispersion and a between-unit dispersion floor
  - A constrained support mask defining the admissible region for permutation
  - Known sample size per contributing unit to scale uncertainty
  produces:
  - A voxel-wise union-probability map where each unit contributes exactly one model-activation map
  - A random-effects null distribution testing convergence across units rather than within-unit clustering
  - Sample-size-weighted spatial precision (larger units yield tighter kernels)
  conflicts_with:
  - When contributing units are not independently identifiable (e.g., all foci pooled without provenance)
  - When the constrained support mask excludes regions where genuine signal may occur
  - When within-unit dispersion is non-isotropic or spatially non-stationary and cannot be modeled as
    a scalar FWHM
operator_card:
  operator_class: randomized_or_monte_carlo_sampling
  abstract_form: 'Replace a fixed-effects permutation test over individual observations with a random-effects
    permutation test over entire unit-level model-activation maps, where each map is constructed by convolving
    unit-specific observations with empirically calibrated, sample-size-scaled isotropic kernels within
    a constrained support mask.

    '
  before_state: 'A collection of discrete focal observations from multiple contributing units, each focus
    modeled as a Gaussian kernel with a single user-chosen width; a permutation null that redistributes
    individual foci independently across an unconstrained domain; a fixed-effects inference model where
    any single unit can dominate the test statistic by contributing many tightly clustered foci.

    '
  obstacle: '(1) The kernel width is a free subjective parameter disconnected from the actual sources
    of spatial uncertainty (within-unit variance and between-unit variance). (2) The permutation null
    shuffles individual observations independently, so a single unit with many co-located observations
    can generate a spurious significant cluster (fixed-effects fallacy). (3) The permutation space includes
    regions where observations cannot physically occur, distorting the null distribution.

    '
  transformation: 'Three-step operator: (a) Empirically estimate within-unit dispersion (EDsub) and between-unit
    dispersion floor (EDtemp) from calibration data; compute per-focus FWHM = sqrt(EDsub²/N + EDtemp²)
    where N is the unit''s sample size, combining the two variance components via Pythagorean addition
    for Gaussian kernels. (b) Construct one model-activation map per contributing unit by convolving its
    foci with these sample-size-scaled Gaussians, then compute the union across units. (c) Replace the
    observation-level permutation with a unit-level permutation: relocate each unit''s entire model-activation
    map to a random position within a constrained support mask, preserving internal focus structure, and
    test whether the observed union exceeds this random-effects null.

    '
  invariant_exploited: 'Pythagorean additivity of independent Gaussian variances: the total spatial uncertainty
    decomposes into a sample-size-dependent within-unit component (EDsub²/N) and a sample-size-independent
    between-unit floor (EDtemp²), so that as N → ∞ the kernel converges to the irreducible between-unit
    variance. The unit-level permutation preserves each unit''s internal spatial structure as a fixed
    block, making the test sensitive to cross-unit convergence rather than within-unit clustering.

    '
  cost_paid: 'Requires 10¹¹ permutation iterations (vs. ~10⁴ in the fixed-effects approach) because each
    iteration yields only a single ALE statistic under the null, demanding approximately one day of computation.
    Requires a dedicated calibration dataset (21 subjects × 9 normalisation pipelines) to estimate EDsub
    and EDtemp. Assumes isotropic Gaussian kernels; non-isotropic or spatially non-stationary dispersion
    is not captured.

    '
  preconditions:
  - Each observation must be attributable to a distinct contributing unit with a known sample size N
  - A calibration dataset must exist or be constructible to empirically estimate within-unit and between-unit
    dispersion
  - A constrained support mask must be definable to restrict the permutation space to physically admissible
    regions
  - Spatial dispersion within each unit must be approximately isotropic and stationary at the scale of
    the kernel
  failure_modes:
  - If the calibration dataset is unrepresentative of the meta-analytic corpus, EDsub and EDtemp are biased,
    yielding systematically over- or under-smoothed kernels
  - If a single unit contributes a very large number of foci spanning a wide region, its model-activation
    map becomes diffuse and may not be meaningfully relocatable as a rigid block
  - If true signal occurs outside the constrained support mask, genuine convergence is excluded from both
    the observed statistic and the null, reducing sensitivity
  - The isotropic Gaussian assumption fails when spatial uncertainty is elongated or multi-modal, leading
    to mis-calibrated kernels
sources:
- id: PMC-2872071
  title: 'Coordinate‐based activation likelihood estimation meta‐analysis of neuroimaging data: A random‐effects
    approach based on empirical estimates of spatial uncertainty'
  url: https://doi.org/10.1002/hbm.20718
solves:
- P-coordinate-based-activation-likelihood-estimation-meta-a
uses:
- empirical-variance-estimation
- sample-size-scaled-kernel-convolution
- study-level-permutation-null
breaks_obstacle:
- subjective-arbitrary-smoothing-parameter
- fixed-effects-inference-allows-single-unit-dominance
- unconstrained-null-space-includes-impossible-regions
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a58d3466bc56
  domain_engineer:
    role: eng-15
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 60.48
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
    exec_on: eng-02
    box: BoxA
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
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** The size of the Gaussian probability distributions used to model each reported focus had to be manually specified by the user, making it subjective and disconnected from actual spatial uncertainty [s:006]. Additionally, the permutation test was anatomically unconstrained, including deep white matter where true activations rarely occur, and the statistical test assessed clustering of individual foci (fixed-effects) rather than clustering across experiments (random-effects) [s:007].
- **What Changed:** The authors empirically measured between-subject and between-template variance using 21 subjects scanned under nine different spatial normalisation approaches, then used those measurements to set the Gaussian kernel width for each focus based on the study's sample size [s:008]. They also shifted the null hypothesis from random clustering of foci to random spatial association between experiments, preserving each study's internal focus structure as fixed [s:017].
- **What Moved:** Specificity increased dramatically — a simulated dataset where one study contributed 10 tightly clustered foci in the inferior parietal lobe produced a spurious significant cluster under the old fixed-effects ALE but was correctly rejected (p > 0.05) by the revised random-effects approach [s:034]. Sensitivity was preserved: the real finger-tapping meta-analysis yielded virtually identical significant activations under both methods [s:032].
- **One-Sentence Insight:** Modeling spatial uncertainty empirically and testing convergence across experiments rather than across foci eliminates spurious clusters driven by single studies while retaining genuine cross-study convergence [s:003].
- **The Trick:** Build a model activation (MA) map per experiment by convolving each focus with a sample-size-scaled Gaussian, then permute the spatial positions of entire MA maps (not individual foci) against a grey-matter-constrained null distribution [s:019].
- **Counterfactual:** Without the random-effects shift, any single study reporting many closely spaced foci could dominate the meta-analysis and produce a false-positive cluster, as demonstrated in the first simulated dataset [s:034].

## 1. What Was the Problem?
Coordinate-based meta-analyses of neuroimaging data aggregate reported activation foci (MNI coordinates from published studies) to identify brain regions where multiple experiments converge [s:004]. The standard ALE algorithm treats each focus as a Gaussian probability distribution and computes voxel-wise union probabilities, then tests whether the observed clustering exceeds chance via permutation [s:005]. However, three conceptual problems undermined the validity of results. First, the Gaussian kernel width was set subjectively by the user to match "average" smoothing, ignoring the actual sources of spatial uncertainty: between-subject variability and between-template variability from different normalisation pipelines [s:006]. Second, the permutation test redistributed individual foci anywhere in the brain including deep white matter, biasing the null distribution [s:007]. Third, the statistical inference tested whether individual foci clustered together (fixed-effects), meaning results could only generalize to the specific studies analyzed, not to the broader population of possible studies [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was that ALE conflated two distinct sources of spatial uncertainty — between-subject variance (due to small sample sizes) and between-template variance (due to different spatial normalisation strategies) — into a single arbitrary smoothing parameter chosen by the analyst [s:006]. No prior study had provided quantitative empirical estimates of these two variance components. The fixed-effects inference model compounded this: because the permutation test shuffled individual foci independently, a single study reporting many foci in a small region could generate a significant cluster even if no other study replicated that finding [s:007]. This meant ALE results could be dominated by one or a few studies, violating the goal of identifying convergence across the literature as a whole [s:034]. The anatomically unconstrained permutation space (including white matter) further distorted the null distribution, since true activations are predominantly located in grey matter [s:007].

## 3. What Solution Worked
The authors introduced three concrete changes to the ALE algorithm [s:008]. First, they empirically quantified between-subject variance (EDsub) and between-template variance (EDtemp) by analyzing fMRI data from 21 subjects processed through nine different spatial normalisation approaches, measuring the Euclidean distances between corresponding local maxima across subjects and across templates [s:014]. These empirical estimates were converted into Gaussian FWHM values using the formula FWHM = √(EDsub²/N + EDtemp²), where N is the study's sample size, so larger studies receive tighter (more informative) kernels [s:016]. Second, they constructed a model activation (MA) map for each experiment by convolving its foci with these sample-size-scaled Gaussians, then computed ALE scores as the union of MA maps across experiments [s:018]. Third, they replaced the old focus-level permutation with a study-level permutation: entire MA maps were randomly relocated within a grey-matter-constrained analysis space, testing the null hypothesis of random spatial association between experiments rather than between individual foci [s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Empirical variance estimation:** 21 subjects performed a hand-motor task; each dataset was normalized using nine different spatial normalisation approaches, producing 189 single-subject analyses [s:009]. For 16 functionally defined brain regions, the average Euclidean distance between corresponding local maxima across subjects (EDsub) ranged from 7.6 mm to 17.6 mm depending on region [s:026]. The average Euclidean distance between group-level maxima across the nine normalisation approaches (EDtemp) ranged from 4.3 mm to 8.4 mm [s:029].
2. **Sample-size-scaled uncertainty model:** Each focus's Gaussian FWHM was computed as √(EDsub²/N + EDtemp²), where N is the study's sample size [s:016]. The average FWHM across all experiments in the finger-tapping meta-analysis was 10.2 ± 0.4 mm [s:030]. Larger studies (more subjects) yield smaller FWHM values, giving them higher localising power in the meta-analysis [s:042].
3. **Grey-matter-constrained analysis space:** ALE scores were computed only within a grey-matter shell defined by >10% probability of grey matter based on ICBM tissue probability maps, excluding white matter from both the analysis and the permutation space [s:018].
4. **Random-effects permutation:** Each experiment's MA map was sampled at a randomly chosen location within the grey-matter mask, preserving the internal spatial structure of each study's foci [s:019]. This required 10¹¹ iterations (rather than ~10,000 full-volume iterations in the old approach) because each iteration yields only a single ALE value under the null [s:020].
5. **Validation on real data:** The finger-tapping meta-analysis (38 papers, 73 experiments, 883 foci) produced results virtually identical to classical ALE, confirming preserved sensitivity [s:021]. Significant clusters included motor cortex, premotor cortices, somatosensory cortices, cerebellum, and thalamus bilaterally [s:031].
6. **Validation on simulated data:** In the first simulation (25 studies, one with 10 extra foci in IPL), classical ALE falsely detected IPL convergence while the revised approach correctly rejected it (p > 0.05) [s:034]. In the second simulation (4 large-sample studies vs. 21 small-sample studies), the revised approach produced more confined activations reflecting the higher precision of larger studies [s:035].

## 5. Concrete Walkthrough / Core Equation
The core formula computes the FWHM of the Gaussian kernel for each focus based on between-subject variance (EDsub), between-template variance (EDtemp), and the study's sample size N [s:016]. The formula is: FWHM = √(EDsub²/N + EDtemp²). This combines the two variance components using Pythagoras' rule for Gaussian kernels, with the between-subject component scaled inversely by sample size [s:016]. Below is a deterministic verification of this identity using concrete values from the paper. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Empirical estimates from the paper (averaged across regions)
EDsub = 11.0  # mm, between-subject variance (approximate average) [s:026]
EDtemp = 6.0  # mm, between-template variance (approximate average) [s:029]

# Case 1: Small study with N=10 subjects
N_small = 10
FWHM_small = np.sqrt(EDsub**2 / N_small + EDtemp**2)

# Case 2: Large study with N=30 subjects
N_large = 30
FWHM_large = np.sqrt(EDsub**2 / N_large + EDtemp**2)

# Verify: larger study yields smaller FWHM (tighter kernel)
assert FWHM_small > FWHM_large, "Larger studies must have smaller FWHM"

# Verify: FWHM is always >= EDtemp (template variance is the floor)
assert FWHM_small >= EDtemp, "FWHM must be at least EDtemp"
assert FWHM_large >= EDtemp, "FWHM must be at least EDtemp"

# Verify Pythagorean combination: FWHM^2 = EDsub^2/N + EDtemp^2
assert np.isclose(FWHM_small**2, EDsub**2/N_small + EDtemp**2)
assert np.isclose(FWHM_large**2, EDsub**2/N_large + EDtemp**2)

# Verify: as N -> infinity, FWHM -> EDtemp
N_huge = 10**6
FWHM_huge = np.sqrt(EDsub**2 / N_huge + EDtemp**2)
assert np.isclose(FWHM_huge, EDtemp, atol=0.01)
```
[d:toy_check]

## 6. Verification & Where It Breaks
The revised ALE was validated on both real and simulated data. On real finger-tapping data (38 papers, 73 experiments, 883 foci), the revised algorithm produced results virtually identical to classical ALE — no activation appeared in one method but not the other, and peak locations did not diverge [s:032]. This confirms that the more rigorous random-effects approach does not sacrifice sensitivity [s:036]. On simulated data, the revised approach demonstrated higher specificity: it correctly rejected a spurious cluster in the inferior parietal lobe that classical ALE falsely detected when driven by a single study's 10 foci [s:034]. It also correctly weighted larger studies more heavily, producing more confined activations when four large-sample studies (N=30) reported tightly clustered foci versus 21 small-sample studies (N=4) with more variable foci [s:035]. However, the permutation procedure requires 10¹¹ iterations to adequately sample the null distribution, which takes approximately one day of computation [s:020]. The empirical variance estimates (EDsub, EDtemp) were derived from a single motor task in 21 subjects; while the authors note that between-subject variability was similar across all nine normalisation approaches tested [s:039], region-specific non-stationary variances are not yet incorporated, though the authors note this would be straightforward to add [s:040]. The model also assumes isotropic normal distributions of spatial displacements, which may not hold for all brain regions [s:015].
