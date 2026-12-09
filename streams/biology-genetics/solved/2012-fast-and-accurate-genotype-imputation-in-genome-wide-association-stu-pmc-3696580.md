---
schema_version: '2.1'
id: PMC-3696580
kind: solved_problem
title: Fast and accurate genotype imputation in genome-wide association studies through pre-phasing
year: 2012
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 52716957f1e9e5beefe99f9b90bb5a55bb4afae83822f5f2a538a554f01ff7f2
raw_observation:
  what_was_getting_in_the_way: Existing imputation methods spent most of their compute time accounting
    for the unknown phase of GWAS genotypes—either by analytically integrating over all possible phase
    configurations (cost growing as O(N × M_REF × H²)) or by sampling multiple haplotype configurations
    and re-imputing for each iteration [s:006][s:031][s:032].
  what_changed: The authors proposed statistically phasing each GWAS individual's genotypes exactly once
    ("pre-phasing"), then imputing into those fixed haplotypes as if they were correct, reducing the per-reference-panel
    cost from O(N × M_REF × I × H) repeated I times down to a single O(N × M_REF × H) pass [s:007][s:033].
  what_moved: Imputation runtime from the largest 1000 Genomes panel (381 EUR individuals, 37.4M SNPs)
    dropped from 512 CPU minutes per genome (IMPUTE2 sampling) to 24 CPU minutes per genome after a one-time
    25-minute pre-phasing investment, while mean R² accuracy remained within ~0.01–0.02 of sampling-based
    methods across diverse populations [s:008][s:035][s:037].
one_sentence_insight: Phase uncertainty in GWAS genotypes can be resolved once and for all before imputation,
  turning a repeated expensive computation into a cheap one-time investment.
the_trick: Separate phasing from imputation entirely—phase the GWAS sample a single time, then treat each
  phased haplotype as a known template for fast HMM-based imputation against any reference panel, without
  re-phasing when the panel updates [s:007][s:033]. The key insight is that matching a phased GWAS haplotype
  to one reference haplotype is far cheaper than matching unphased genotypes to a pair of reference haplotypes,
  and the phasing step is identical in cost to what sampling-based methods already do internally [s:002][s:033].
counterfactual: Without pre-phasing, each new reference panel release would require re-running the full
  sampling-based imputation pipeline, costing hundreds of CPU minutes per individual and making routine
  re-imputation from updated panels computationally prohibitive [s:005][s:008].
enabling_conditions:
- A dense reference panel (e.g., 1000 Genomes) exists with enough haplotype diversity to template-match
  against
- Statistical phasing algorithms (MaCH, minimac, IMPUTE2) can produce "best-guess" haplotypes with acceptable
  switch-error rates from unphased GWAS genotypes
- The accuracy loss from committing to a single most-likely haplotype pair is small relative to the computational
  savings (R² within ~0.01–0.02 of sampling-based methods)
- Reference panels are updated periodically, making the one-time phasing investment amortizable across
  multiple imputation runs
problem_structure:
  objects: Unphased GWAS genotypes (N individuals × M_GWAS typed markers), a densely typed reference panel
    (H haplotypes × M_REF markers), and a hidden Markov model governing haplotype matching between study
    and reference individuals.
  unknown: Allelic dosages (probabilities of each allele at untyped markers) for each GWAS individual
    at all M_REF reference-panel markers, conditional on observed genotypes and the reference haplotype
    pool.
  constraints: GWAS genotypes are unphased (each individual's two haplotypes are unordered), reference
    haplotypes are known and fixed, and the HMM assumes conditional independence of a study haplotype
    given the reference panel. Phase uncertainty must be accounted for, but the cost of doing so scales
    with the number of reference haplotypes H and sampling iterations I.
  objective: Minimize total computational cost (phasing + imputation) while maintaining imputation accuracy
    (mean R²) within acceptable bounds of the most accurate sampling-based methods, especially for low-frequency
    variants (MAF 1–5%).
  regime: Large-N GWAS (thousands of individuals), large reference panels (hundreds of individuals, tens
    of millions of markers), and moderate-to-rare variant frequencies (MAF < 5%) where haplotype sharing
    is informative but phase uncertainty is most consequential.
  invariants: The phasing cost O(N × M_GWAS × I × K²) is invariant to reference panel size and number
    of panels used; the per-panel imputation cost O(N × M_REF × H) is invariant to the number of sampling
    iterations I; total genotype frequencies are preserved under Hardy-Weinberg equilibrium when converting
    allelic to genotypic probabilities.
failed_attempts:
- approach: Analytical integration over all phase configurations (IMPUTE1, MaCH)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Analytical integration required computing O(N × M_REF × H²) operations because it summed
    over all possible pairs of reference haplotypes for each individual, causing computational cost to
    grow quadratically with the number of reference haplotypes H [s:031]. This made it infeasible for
    large panels—IMPUTE1 projected 7,800 minutes per genome with the 381-individual 1000 Genomes panel
    [s:008][s:035].
  span: s:031
- approach: Monte Carlo haplotype sampling with repeated imputation (IMPUTE2)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: IMPUTE2's sampling strategy scaled more favorably with reference panel size but still
    required repeating the full imputation step I times (once per sampled phase configuration), costing
    O(N × M_REF × I × H) and 512 CPU minutes per genome with the largest 1000 Genomes panel [s:008][s:032].
    The repeated imputation for each sampling iteration was the dominant cost, and this cost was paid
    anew for every reference panel update [s:005][s:032].
  span: s:032
operator_interface:
  requires:
  - A latent variable (phase, assignment, or configuration) that is expensive to resolve jointly with
    the primary inference task
  - Conditional independence of the primary task given a fixed estimate of the latent variable (approximate
    sufficiency)
  - Ability to commit to a single point estimate of the latent variable before the primary computation
  produces:
  - A fixed latent configuration that decouples the primary task from repeated latent re-resolution, reducing
    per-instance cost from O(I × T) to O(T) after a one-time O(I × T_phase) investment
  - Amortized cost advantage that grows with the number of primary-task invocations or reference datasets
  conflicts_with:
  - When the latent variable estimate has high error and the primary task is highly sensitive to latent
    uncertainty (e.g., low-LD or high-diversity regimes)
  - When only a single primary-task invocation is needed, making the one-time phasing overhead unamortized
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: amortized_one_shot_latent_commitment
  abstract_form: 'Resolve a costly latent variable once via a dedicated estimation pass, commit to a single
    point estimate, then execute the primary inference task on the fixed estimate—converting repeated
    joint latent-task computation into a one-time latent cost plus cheap per-task passes.

    '
  before_state: 'A joint inference problem where a latent variable (e.g., phase, assignment, or hidden
    configuration) must be resolved simultaneously with the primary task, forcing the primary computation
    to be repeated I times (once per sampled or integrated latent configuration) at cost O(N × M × I ×
    H).

    '
  obstacle: 'The latent variable cannot be cheaply marginalized or fixed a priori; integrating over all
    configurations costs O(H²) per instance, and sampling I configurations requires repeating the full
    primary computation I times, making total cost scale linearly with both the number of latent samples
    and the reference/state-space size.

    '
  transformation: 'Decouple the joint problem into two sequential stages: (1) a one-time dedicated latent
    estimation pass that produces a single committed configuration at cost O(N × M_latent × I × K²), and
    (2) a primary inference pass that treats the committed configuration as ground truth at cost O(N ×
    M_task × H), eliminating the I-fold repetition factor from the primary computation.

    '
  invariant_exploited: 'Approximate conditional independence of the primary task given the latent variable:
    the primary task''s output distribution conditioned on a single latent estimate is close to the distribution
    conditioned on the full latent posterior, so committing to one estimate incurs only a small accuracy
    penalty (ΔR² ≈ 0.01–0.02) while removing the I-fold cost multiplier.

    '
  cost_paid: 'A one-time latent estimation overhead (O(N × M_latent × I × K²)) that must be amortized
    over multiple primary-task invocations; additionally, a small accuracy loss from committing to a point
    estimate rather than integrating over latent uncertainty, which is largest in regimes where the latent
    variable is hardest to estimate (e.g., high-diversity or low-LD populations).

    '
  preconditions:
  - The latent variable admits a reasonably accurate point estimate from a dedicated estimation pass (i.e.,
    the estimation pass is not itself the bottleneck)
  - The primary task is approximately conditionally independent given the latent variable, so that a single
    committed estimate suffices
  - The primary task will be invoked multiple times (e.g., against updated reference datasets) so the
    one-time estimation cost is amortized
  failure_modes:
  - When the latent variable is poorly estimable (high diversity, low signal), committing to a single
    estimate degrades primary-task accuracy more than integrating over uncertainty would
  - When only one primary-task invocation is needed, the one-time estimation overhead is never amortized
    and total cost may exceed the joint approach
  - When the primary task is highly sensitive to latent uncertainty (non-linear or discontinuous dependence),
    the conditional independence approximation breaks down and accuracy loss becomes substantial
sources:
- id: PMC-3696580
  title: Fast and accurate genotype imputation in genome-wide association studies through pre-phasing
  url: https://doi.org/10.1038/ng.2354
solves:
- P-fast-and-accurate-genotype-imputation-in-genome-wide-ass
uses:
- monotone-path-imputation
- amortized-one-shot-latent-resolution
breaks_obstacle:
- linear-scaling-of-sequential-state-space-with-reference-size
- repeated-latent-uncertainty-resolution-across-instances
depends_on: []
combines_with:
- PMC-5157836
provenance:
  memory_snapshot_sha: f308044f7870
  domain_engineer:
    role: eng-13
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 63.68
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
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
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Existing imputation methods spent much of their time accounting for the unknown phase of GWAS genotypes, either by analytically integrating over all possible phase configurations or by sampling multiple haplotype configurations and re-imputing for each iteration [s:006].
- **What Changed:** The authors proposed statistically phasing each GWAS individual's genotypes exactly once ("pre-phasing"), then imputing into those fixed haplotypes as if they were correct, which cuts computational cost because the GWAS samples must be phased only once and it is much faster to match a phased GWAS haplotype to one reference haplotype than to match unphased GWAS genotypes to a pair of reference haplotypes [s:002][s:007].
- **What Moved:** Imputation runtime from the largest 1000 Genomes panel (381 individuals, 37.4M SNPs) dropped from 512 CPU minutes per genome (IMPUTE2 sampling) to 24 CPU minutes per genome after a one-time pre-phasing investment of 25 minutes per genome, while mean R² accuracy remained comparable across diverse populations [s:008][s:035].
- **One-Sentence Insight:** Phase uncertainty in GWAS genotypes can be resolved once and for all before imputation, turning a repeated expensive computation into a cheap one-time investment [s:007].
- **The Trick:** Separate phasing from imputation entirely—phase the GWAS sample a single time, then treat each phased haplotype as a known template for fast HMM-based imputation against any reference panel, without re-phasing when the panel updates [s:007][s:033].
- **Counterfactual:** Without pre-phasing, each new reference panel release would require re-running the full sampling-based imputation pipeline, costing hundreds of CPU minutes per individual and making routine re-imputation from updated panels computationally prohibitive [s:005][s:008].

## 1. What Was the Problem?

Genome-wide association studies (GWAS) genotype individuals on commercial arrays covering 300,000–2,500,000 SNPs, but most trait-associated variants are not directly typed on these arrays [s:003]. Genotype imputation fills in missing genotypes by finding shared haplotype segments between study individuals and a densely typed reference panel (e.g., HapMap, 1000 Genomes Project), enabling discovery of new risk alleles, increased statistical power, and meta-analysis across studies using different marker sets [s:003]. Reference panels were growing rapidly—from HapMap Phase II's 210 individuals at ~4M SNPs to 1000 Genomes Phase I's 1,092 individuals at >38M polymorphic sites—with more individuals and variants expected in future releases [s:004]. Larger panels improve imputation accuracy, especially for low-frequency variants, but existing imputation methods required substantial computing power when run against these large reference datasets [s:005]. This problem was compounded by the fact that reference collections are regularly updated, meaning investigators might need to re-impute their samples multiple times over the course of a study, each time paying the full computational cost [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was that imputation methods spent much of their time accounting for the unknown phase of GWAS genotypes [s:006]. Methods like MaCH and IMPUTE1 used analytical integration to integrate over all possible phase configurations for each study individual, with computational cost proportional to O(N × M_REF × H²), where N is the number of GWAS individuals, M_REF is the number of genotyped markers in the reference panel, and H is the number of reference haplotypes [s:031]. This quadratic dependence on H meant that computational burden grew quickly as haplotypes were added to the reference set—for example, IMPUTE1 required 41 minutes per genome with a 60-individual panel but 7,800 minutes (projected) with the 381-individual 1000 Genomes panel [s:008][s:035]. IMPUTE2 used a Monte Carlo haplotype sampling strategy that scaled more favorably with reference panel size, but still required 512 minutes per genome with the largest 1000 Genomes panel because it needed to repeat the imputation step I times (once for each sampled phase configuration) [s:008][s:032]. Analytical phase integration was only possible when study individuals were treated independently, which sacrificed linkage disequilibrium (LD) information in the GWAS data, while sampling-based methods captured LD but still incurred non-trivial costs from sampling and imputing multiple haplotype configurations per individual [s:006].

## 3. What Solution Worked

The authors introduced "pre-phasing": a two-step strategy where GWAS genotypes are first statistically phased (estimated haplotypes are inferred for each individual), and then imputation proceeds into these fixed haplotypes as if they were correct [s:007]. The pre-phasing step costs O(N × M_GWAS × I × K²), the same as the phasing component of IMPUTE2's Monte Carlo algorithm, but is performed just once per GWAS dataset [s:033]. Given pre-phased haplotypes, each haplotype can be imputed separately by assuming conditional independence given the reference panel, with marginal probabilities for untyped alleles estimated via standard hidden Markov model (HMM) forward-backward calculations at a cost of O(N × M_REF × H) [s:030][s:033]. This reduces computational cost because (i) GWAS samples are phased only once, whereas standard methods would implicitly re-phase with each reference panel update, and (ii) it is much faster to match a phased GWAS haplotype to one reference haplotype than to match unphased GWAS genotypes to a pair of reference haplotypes [s:002]. In the WTCCC2 dataset of 2,490 individuals, pre-phasing required a one-time investment of 25 minutes per genome, then just 24 minutes to impute from the largest reference panel (381 EUR individuals, 37.4M SNPs), compared to 512 minutes for IMPUTE2's sampling approach [s:008][s:035].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Statistical phasing of GWAS genotypes:** Each GWAS individual's unphased genotypes are phased using algorithms like MaCH or IMPUTE2, which iteratively sample haplotype pairs as mosaics of template haplotypes from other individuals, then construct "best-guess" haplotypes by minimizing expected switch error rate [s:029]. This step is performed once and the resulting haplotypes are saved [s:007].
2. **Imputation into fixed haplotypes:** Given pre-phased GWAS haplotypes, each haplotype is imputed independently by assuming conditional independence given the reference panel [s:030]. The reference panel provides template haplotypes, and marginal probabilities for untyped alleles are estimated via standard HMM forward-backward calculations [s:030].
3. **Conversion to genotype probabilities:** Allelic probabilities are converted to genotypic probabilities for each individual by assuming Hardy-Weinberg equilibrium, allowing direct comparison with probabilities produced by other imputation approaches [s:030].
4. **Accuracy maintained across diverse populations:** In the GAIN psoriasis dataset (European-American, N=2,759), pre-phasing (minimac) produced mean R² values of 0.69, 0.77, 0.91 with 60 CEU individuals, comparable to MaCH's 0.67, 0.76, 0.91 [s:011][s:037]. In the WTCCC2 dataset (UK, N=2,490), pre-phasing was slightly less accurate than haplotype sampling (e.g., mean R² of 0.82, 0.86, 0.91 vs. 0.84, 0.88, 0.92 for MAF bins 1–3%, 3–5%, >5% with 381 EUR panel), because sampling accounts for some phasing uncertainty [s:012][s:037]. In the WHI dataset (African-American, N=8,421), pre-phasing was less accurate than MaCH by the largest but still small margin, consistent with phasing being harder in populations with reduced LD and higher genetic diversity [s:013][s:037].
5. **Repeated imputation from updated panels is cheap:** Adding haplotypes to the 1000 Genomes resource increased accuracy for all SNPs, especially MAF 1–3%: from mean R² of 0.65 to 0.75 to 0.82 in WTCCC2; from 0.69 to 0.73 to 0.83 in GAIN; from 0.49 to 0.55 to 0.61 in WHI—each re-imputation costing only ~24 minutes per genome after the initial pre-phasing [s:014][s:035].
6. **Competitive accuracy at rare variants:** At sequence SNPs with MAF < 1%, pre-phasing achieved mean R² of 0.42 vs. 0.44 for haplotype sampling, showing that pre-phasing remains competitive even for variants requiring longer flanking haplotypes [s:018].

## 5. Concrete Walkthrough / Core Equation

The key computational identity is that pre-phasing separates the total cost into a one-time phasing cost plus a per-panel imputation cost, whereas sampling-based methods repeat both costs for each reference panel iteration [d:toy_check]. Let's verify this with a concrete toy example using the computational cost formulas from the paper [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy parameters from the paper's cost formulas [s:031][s:032][s:033]
N = 100          # GWAS individuals
M_GWAS = 500000  # GWAS markers
M_REF = 1000000  # Reference panel markers
H = 200          # Reference haplotypes
I = 20           # Iterations for sampling methods
K = 100          # Templates per phasing update

# Analytical integration cost (IMPUTE1): O(N * M_REF * H^2) [s:031]
cost_analytical = N * M_REF * H**2

# IMPUTE2 sampling cost: phasing O(N * M_GWAS * I * K^2) + imputation O(N * M_REF * I * H) [s:032]
cost_sampling_phasing = N * M_GWAS * I * K**2
cost_sampling_imputation = N * M_REF * I * H
cost_sampling_total = cost_sampling_phasing + cost_sampling_imputation

# Pre-phasing cost: one-time phasing O(N * M_GWAS * I * K^2) + per-panel imputation O(N * M_REF * H) [s:033]
cost_prephasing_phasing = N * M_GWAS * I * K**2  # one-time
cost_prephasing_imputation = N * M_REF * H        # per panel
cost_prephasing_total_first_panel = cost_prephasing_phasing + cost_prephasing_imputation

# Verify: pre-phasing phasing cost equals sampling phasing cost (same formula) [s:033]
assert cost_prephasing_phasing == cost_sampling_phasing, "Phasing costs should match"

# Verify: pre-phasing imputation is I times cheaper per panel than sampling
assert cost_sampling_imputation == I * cost_prephasing_imputation, "Sampling imputation should be I times pre-phasing imputation"

# Verify: for multiple panels, pre-phasing amortizes the phasing cost
num_panels = 3
cost_prephasing_three_panels = cost_prephasing_phasing + num_panels * cost_prephasing_imputation
cost_sampling_three_panels = num_panels * cost_sampling_total
assert cost_prephasing_three_panels < cost_sampling_three_panels, "Pre-phasing should be cheaper for multiple panels"

print(f"Analytical cost: {cost_analytical:,}")
print(f"Sampling cost (per panel): {cost_sampling_total:,}")
print(f"Pre-phasing cost (first panel): {cost_prephasing_total_first_panel:,}")
print(f"Pre-phasing cost (3 panels): {cost_prephasing_three_panels:,}")
print(f"Sampling cost (3 panels): {cost_sampling_three_panels:,}")
```

This demonstrates that pre-phasing's one-time investment pays off when imputing from multiple reference panels, and that the per-panel imputation cost is I times lower than sampling-based methods [d:toy_check].

## 6. Verification & Where It Breaks

The authors validated pre-phasing across three GWAS datasets representing diverse populations: WTCCC2 (2,490 UK individuals), GAIN (2,759 European-American individuals), and WHI (8,421 African-American individuals) [s:010][s:027][s:028]. They also performed a cross-validation in the 1000 Genomes EUR panel (381 individuals) using sequence data to test imputation of unascertained SNPs not on GWAS arrays [s:016]. Accuracy was measured as mean R² between masked array genotypes and imputed allele dosages, stratified by minor allele frequency (MAF) bins [s:010][s:037]. Pre-phasing remained competitive even at rare variants (MAF < 1%), achieving mean R² of 0.42 vs. 0.44 for haplotype sampling at sequence SNPs [s:018]. However, accuracy can decrease when using the most likely haplotype pair rather than integrating over phase uncertainty, particularly in populations where phasing is harder (e.g., African-American samples with reduced LD) [s:013][s:019]. The authors noted that imputing into 4–10 sampled haplotype configurations per individual provides a small accuracy increase while increasing computational costs by 4–10×, and that using up to 500 sampled haplotypes (500× increase in computing time) provides only modest additional accuracy gains, confirming that a single pre-phased configuration is often sufficient [s:019]. The strategy is highly generalizable and can be adapted to most imputation engines, with software implementing the approach available using either the IMPUTE2 or MaCH/minimac framework [s:024].
