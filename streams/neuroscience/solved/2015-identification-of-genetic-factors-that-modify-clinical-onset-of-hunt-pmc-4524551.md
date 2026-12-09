---
schema_version: '2.1'
id: PMC-4524551
kind: solved_problem
title: Identification of Genetic Factors that Modify Clinical Onset of Huntington’s
  Disease
year: 2015
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 25f9229d1b0e025abb66365e4612a351f9c9e110d4c0123298ef8ce6728386c2
one_sentence_insight: Residualizing age at onset on CAG length and running GWAS on
  the residual reveals two chromosome loci that shift HD onset by up to 6.1 years
  via DNA repair pathways.
the_trick: The authors computed a residual phenotype by subtracting each subject's
  CAG-predicted onset age from their actual onset age, stripping away the dominant
  genetic signal that otherwise masks all secondary variation. They then ran genome-wide
  association on this residual across cohorts totaling 4,082 subjects, which elevated
  modest modifier effects above the noise floor and yielded genome-wide significant
  loci on chromosomes 15 and 8.
counterfactual: Without residualization, the CAG-length signal dominates every statistical
  test, burying modifier loci with effect sizes of 1–6 years beneath the variance
  explained by repeat length alone. Candidate-gene studies that skipped this step
  had already failed to reach genome-wide significance, producing only weak and inconsistent
  results.
enabling_conditions:
- Fully penetrant Mendelian architecture where CAG expansion (≥40 repeats) is necessary
  and sufficient, allowing clean regression of its effect
- A calibrated log-linear model (intercept 7.01, slope −0.073) relating CAG length
  to predicted onset age, enabling precise residual computation
- Large multi-cohort aggregation (n = 4,082 in meta-analysis) providing sufficient
  power to detect modest modifier effects
- European-ancestry homogeneity reducing population stratification confounding in
  the residual phenotype
- Independent replication cohorts (GWA1+GWA2 vs. GWA3) enabling meta-analytic confirmation
  of discovered loci
problem_structure:
  objects: Individuals carrying a fully penetrant HTT CAG expansion (≥40 repeats);
    genome-wide SNP genotypes; age at motor onset as a continuous phenotype; CAG repeat
    length as the dominant covariate.
  unknown: The set of common genetic variants (SNPs) whose minor alleles shift age
    at motor onset beyond what CAG length predicts, and the biological pathways through
    which they act.
  constraints: CAG length is necessary and sufficient for disease; its effect on onset
    is log-linear and dominates variance; modifier loci must have modest effect sizes
    (1–6 years); the study population is restricted to European ancestry; genome-wide
    significance threshold is p < 5 × 10⁻⁸.
  objective: Identify genome-wide significant loci that modify residual age at motor
    onset after conditioning on CAG length, then map those loci to biological pathways
    and candidate genes.
  regime: Large-sample GWAS regime (n ≈ 4,000) with a single dominant covariate (CAG
    length) whose variance must be regressed out before secondary signals become detectable;
    effect sizes are small relative to the dominant signal.
  invariants: Every subject carries the fully penetrant CAG expansion; the CAG-length-to-onset
    relationship is monotonic and log-linear; modifier effects are additive on the
    residual scale; the two chr15 signals have opposing directions (one accelerates,
    one delays onset).
failed_attempts:
- approach: Candidate-gene studies testing pre-selected genes for association with
    HD onset age
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Candidate-gene studies relied on biased gene selection without genome-wide
    coverage, yielding weak and inconsistent results that never reached genome-wide
    significance, likely due to lack of statistical power, variable phenotype definitions,
    and population stratification.
  span: s:023
- approach: Standard GWAS design searching for alleles that increase disease risk
    in a fully penetrant Mendelian disorder
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: In a fully penetrant Mendelian disorder the causal CAG expansion
    dominates all genetic signal, masking any secondary modifier loci; without a phenotype
    that strips away the CAG-length effect, modifier loci with modest effect sizes
    remain statistically invisible.
  span: s:005
- approach: Unbiased genetic-linkage modifier searches in HD sib pairs (North America,
    Europe, Australia) and Venezuelan families
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Two prior linkage studies yielded genome-wide significant peaks (6q23-q24,
    LOD 4.05; 2p25, LOD 4.29), but none of the top association signals from the European
    GWA analysis corresponded to any of those linkage regions, indicating the linkage
    hits did not replicate as association signals.
  span: s:023
operator_interface:
  requires:
  - A known dominant causal variable with a calibrated quantitative model mapping
    it to the outcome
  - A secondary heritable or systematic factor whose effect is smaller than the dominant
    factor's variance contribution
  - Sufficient sample size so that residual variance from the secondary factor is
    detectable above noise
  produces:
  - A residual phenotype orthogonal to the dominant causal variable, isolating secondary
    modifier effects for genome-wide or large-scale association testing
  - Independent modifier signals resolvable by conditional analysis on the residual
  conflicts_with:
  - When the dominant causal variable's model is misspecified, residual retains confounded
    variance and false modifier signals emerge
  - When the secondary factor's effect is collinear with the dominant variable, residualization
    amplifies noise via variance inflation
operator_card:
  operator_class: partialling_out
  abstract_form: 'Regress out a known dominant covariate from the outcome via a calibrated
    parametric model, then test for secondary associations on the residual, thereby
    isolating weak modifier effects that are statistically invisible in the raw outcome.

    '
  before_state: 'A noisy outcome variable dominated by a single strong causal predictor
    whose variance contribution swamps all secondary sources of variation, making
    secondary signals undetectable by standard association testing.

    '
  obstacle: 'The dominant causal predictor accounts for the majority of outcome variance,
    so any secondary modifier with a modest effect size falls below the detection
    threshold of genome-wide or large-scale association tests; candidate-gene approaches
    are biased and underpowered.

    '
  transformation: 'Fit a calibrated parametric model of the outcome on the dominant
    predictor, compute the residual (actual minus predicted), then run association
    testing on the residual phenotype instead of the raw outcome, optionally followed
    by conditional analysis to resolve independent secondary signals.

    '
  invariant_exploited: 'Additive decomposition of outcome variance into a dominant
    predictable component and a residual component; the residual is orthogonal to
    the dominant predictor by construction, so any remaining association in the residual
    is attributable to secondary factors rather than the dominant cause.

    '
  cost_paid: 'Variance inflation by 1/sin²(θ) (Frisch–Waugh–Lovell) when the secondary
    modifier is partially collinear with the dominant predictor; loss of statistical
    power from discarding the dominant predictor''s information; dependence on correct
    specification of the dominant-predictor model (misspecification leaks confounded
    variance into the residual).

    '
  preconditions:
  - A well-calibrated parametric model for the dominant predictor's effect on the
    outcome exists (correct functional form and parameters)
  - The secondary modifier's effect is additive and approximately independent of the
    dominant predictor
  - Sample size is large enough that residual variance from the secondary factor exceeds
    noise floor after removing the dominant component
  failure_modes:
  - Misspecification of the dominant-predictor model leaves systematic variance in
    the residual, producing spurious modifier hits
  - If the secondary modifier is strongly collinear with the dominant predictor, residualization
    amplifies noise and the modifier becomes undetectable or produces inflated false
    positives
  - Non-linear or interaction effects between the dominant predictor and the secondary
    modifier are not captured by simple additive residualization
sources:
- id: PMC-4524551
  title: Identification of Genetic Factors that Modify Clinical Onset of Huntington’s
    Disease
  url: https://doi.org/10.1016/j.cell.2015.07.003
solves:
- P-identification-of-genetic-factors-that-modify-clinical-o
uses:
- elastic-net-penalized-regression
breaks_obstacle:
- dominant_causal_signal_masks_secondary_modifiers
- candidate_gene_bias_in_modifier_discovery
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 967fbab576ed
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 60.05
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Common genetic variants that do not cause Huntington's disease but instead shift the age at which it appears—by up to 6.1 years earlier or 1.4 years later—exist naturally on chromosome 15 and chromosome 8, proving that HD pathogenesis is modifiable in humans through DNA repair and proteostasis pathways [s:002][s:015].
- **The Trick:** Rather than searching for risk alleles that trigger disease, the authors treated every individual carrying the fully penetrant HTT CAG expansion (≥40 repeats) as a genetically sensitized background and regressed out the CAG-length effect on age at motor onset, then ran a genome-wide association on the residual—thereby isolating purely modifying variation from disease-causing variation [s:005][s:031].
- **Counterfactual:** Without this residual-phenotype strategy, the modest-effect modifier loci would have been drowned out by the dominant CAG signal, and candidate-gene studies—which had already failed to reach genome-wide significance—would have continued to yield only weak, inconsistent results [s:023].

## 1. What Was the Problem?

Huntington's disease is caused entirely by a CAG trinucleotide expansion in the HTT gene, and for individuals with 40 or more CAG repeats the expansion is necessary and sufficient to cause disease [s:004]. The length of the expanded CAG tract is the primary determinant of the rate of pathogenesis leading to motor onset, but it explains much—not all—of the variance in age at onset [s:007]. The remaining variance has a large heritable component, implying that other genetic variations modify the course of HD, yet no prior unbiased genetic study had identified a genome-wide significant modifier locus [s:023]. The clinical problem is stark: there is no disease-modifying intervention to prevent or slow onset, and death follows a median of 18 years after diagnosis [s:004]. Identifying naturally occurring genetic modifiers would open a validated therapeutic route, because any pathway that shifts onset age in humans can be specifically targeted for drug development [s:005][s:029].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous investigation of genetic modifiers of HD relied almost entirely on biased candidate-gene studies, and none identified a locus of genome-wide significance [s:023]. The findings were weak and inconsistent even for the same gene, likely reflecting lack of statistical power, variable phenotype definitions, and population stratification [s:023]. Two prior unbiased genetic-linkage modifier searches—in HD sib pairs from North America, Europe, and Australia, and in Venezuelan families—yielded genome-wide significant peaks at 6q23-q24 (LOD = 4.05) and 2p25 (LOD = 4.29), but none of the top association signals from the European GWA analysis corresponded to any of those linkage regions [s:023]. The core bottleneck was methodological: standard GWAS designs look for alleles that increase disease risk, but in a fully penetrant Mendelian disorder the causal allele (the CAG expansion) dominates all signal, masking any secondary modifiers [s:005]. Without a phenotype that strips away the CAG-length effect, modifier loci with modest effect sizes remain statistically invisible [s:007].

## 3. What Solution Worked

The authors applied a three-phase genome-wide association strategy on residual age at motor onset—the difference between each subject's actual onset age and the age predicted from CAG length using a calibrated model (intercept 7.01, slope −0.073 on natural-log-transformed onset) [s:031]. GWA1 (977 subjects) and GWA2 (974 subjects) were combined to reach an effective sample of 1,951, yielding a genome-wide significant signal on chromosome 15 [s:010]. GWA3 (2,131 subjects) independently confirmed the chr15 locus (best SNP p = 1.35 × 10⁻¹²) [s:011]. A meta-analysis of GWA1+GWA2 and GWA3 (n = 4,082) sharpened the chr15 signal to p = 4.3 × 10⁻²⁰ and revealed a second genome-wide significant locus on chr8 (p = 2.7 × 10⁻⁸) [s:012]. Conditional analysis showed two independent modifier signals on chr15 with opposing effects: one minor allele accelerates onset by up to 6.1 years and the other delays it by 1.4 years [s:015]. Pathway analysis via Setscreen, ALIGATOR, and GSEA identified 14 significant pathways clustering into DNA repair, mitochondrial fission, and oxidoreductase activity, with FAN1 (a DNA inter-strand crosslink repair nuclease) as the top chr15 candidate [s:018][s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the residual phenotype.** For each HD subject, compute predicted age at motor onset from CAG length using the established log-linear model (intercept 7.01, slope −0.073), then subtract predicted from actual onset to obtain the residual age at motor onset [s:031]. This removes the dominant CAG-length variance and isolates the heritable modifier component [s:007].
2. **Assemble large, quality-controlled cohorts.** Three sequential GWA datasets (GWA1: 977, GWA2: 974, GWA3: 2,131 unique European-ancestry subjects) were genotyped on Affymetrix 6.0 and Illumina Omni2.5 arrays, with standard QC (SNP call rate > 95%, MAF > 1%, HWE p > 1 × 10⁻⁶) and 1000 Genomes imputation [s:009][s:010][s:011].
3. **Run mixed-effect linear regression on residual onset.** Model residual age at motor onset as a function of minor allele count plus gender and ancestry covariates, then meta-analyze GWA1+GWA2 with GWA3 to reach n = 4,082 [s:012][s:032].
4. **Confirm with dichotomous extremes analysis.** Compare allele frequencies in the 20% earliest vs. 20% latest onset extremes; chr15 again reached genome-wide significance (best SNP p = 7.9 × 10⁻¹⁵), confirming the quantitative result is robust to outliers [s:013].
5. **Perform conditional analysis to resolve independent signals.** Conditioning on the top chr15 SNP (rs146353869) revealed a second independent signal (rs2140734) with an opposing effect direction, confirming two functional modifier variants at the locus [s:015].
6. **Run pathway enrichment.** Setscreen, ALIGATOR, and GSEA collectively identified 14 significant pathways (q < 0.05) clustering into DNA repair, mitochondrial fission, and oxidoreductase activity, with FAN1, ERCC3, RRM2B, and UBR5 as top candidate genes [s:018][s:024][s:025].
7. **Validate across non-motor phenotypes.** The chr15 and chr8 modifiers showed nominally significant associations with age at cognitive and psychiatric onset in the same direction as motor onset, while the chr3/MLH1 locus affected psychiatric but not cognitive onset, suggesting distinct downstream processes [s:021].

## 5. Concrete Walkthrough / Core Equation

The core phenotype model relates natural-log-transformed age at motor onset to CAG repeat length via a linear equation: ln(onset) = intercept + slope × CAG_length, with intercept = 7.01 and slope = −0.073 [s:031]. The residual age at onset is the difference between the actual onset (back-transformed to natural scale) and the predicted onset from this model [s:031]. Below is a deterministic check that the residual computation is algebraically correct for a toy subject with CAG = 42 and actual onset = 48 years. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Model parameters from [s:031]
intercept = 7.01
slope = -0.073

# Toy subject: CAG = 42, actual onset = 48 years
cag_length = 42
actual_onset = 48.0

# Predicted log-onset and back-transformed predicted onset
log_predicted = intercept + slope * cag_length
predicted_onset = np.exp(log_predicted)

# Residual = actual - predicted
residual = actual_onset - predicted_onset

# Verify: predicted onset should be exp(7.01 - 0.073*42) ≈ exp(3.944) ≈ 51.63
assert abs(predicted_onset - np.exp(3.944)) < 0.01, "Predicted onset mismatch"

# Verify residual sign: actual (48) < predicted (~51.63) → residual < 0 (earlier onset)
assert residual < 0, "Subject should have earlier-than-predicted onset"

# Verify residual magnitude
assert abs(residual - (48.0 - np.exp(3.944))) < 1e-10, "Residual calculation error"

print(f"Predicted onset: {predicted_onset:.2f} years")
print(f"Residual age at onset: {residual:.2f} years")
```

The toy subject with CAG 42 has a predicted onset of approximately 51.6 years but actually onset at 48, yielding a negative residual of about −3.6 years—meaning this individual developed symptoms earlier than CAG length alone would predict, consistent with a risk-increasing modifier allele [d:toy_check].

## 6. Verification & Where It Breaks

The chr15 locus was independently confirmed in GWA3 (p = 1.35 × 10⁻¹²) and the meta-analysis reached p = 4.3 × 10⁻²⁰, well beyond the genome-wide significance threshold of 5 × 10⁻⁸ [s:011][s:012]. The dichotomous extremes analysis, using only 40% of samples, independently reproduced the chr15 signal (p = 7.9 × 10⁻¹⁵), demonstrating robustness to outlier residuals [s:013]. Inflation factors of 1.014 (GWA1+GWA2) and 1.009 (meta-analysis) confirm the absence of systematic statistical inflation [s:033][s:034]. However, the specific functional variants and causal genes at each locus remain unidentified—the significant SNPs are markers, not necessarily causal alleles [s:016][s:024]. The study is restricted to European-ancestry subjects, so modifier alleles specific to other populations may exist undetected [s:029]. The chr3/MLH1 locus did not reach genome-wide significance in the human GWA but is supported by prior mouse knockin evidence showing that Mlh1 knockout slows CAG repeat instability and pathogenesis [s:028]. Finally, it remains formally possible that some modifiers act through independent effects on motor control in aging rather than through intersection with HD pathogenesis, though none of the top SNPs has been associated with any phenotype in previous GWAS including Parkinson disease [s:026].
