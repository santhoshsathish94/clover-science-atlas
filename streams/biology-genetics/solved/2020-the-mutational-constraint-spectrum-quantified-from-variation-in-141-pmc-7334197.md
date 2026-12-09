---
schema_version: '2.1'
id: PMC-7334197
kind: solved_problem
title: The mutational constraint spectrum quantified from variation in 141,456 humans
year: 2020
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: bdfa3b8035efc2b48c609123a632b1df90ee5e482387e1d659f1264783b49f85
one_sentence_insight: Comparing observed versus mutationally expected loss-of-function
  variants across 141,456 human genomes reveals a continuous spectrum of gene intolerance
  to inactivation.
the_trick: Aggregate exome and genome sequences from over 141,000 individuals, apply
  a rigorous variant-level filter (LOFTEE) to remove annotation artefacts, and build
  a refined mutational model incorporating methylation context and base-level coverage
  to predict expected neutral pLoF counts per gene. The ratio of observed to expected
  counts, summarized as the 90% upper bound (LOEUF), places every gene on a continuous
  constraint spectrum rather than a binary classification.
counterfactual: Without a mutational model that accounts for methylation, coverage,
  and rigorous variant filtering, the expected counts would be systematically wrong,
  causing the observed/expected ratio to conflate sequencing and annotation artefacts
  with genuine biological selection. The resulting metric would be unreliable and
  could not distinguish true constraint from technical noise.
enabling_conditions:
- Sample size of 141,456 individuals (gnomAD) more than doubling prior ExAC scale,
  providing statistical power for small genes
- LOFTEE variant-level filtering removing annotation artefacts (terminal truncations,
  rescued splice variants) disproportionately from common variants
- Refined mutational model incorporating methylation context, base-level coverage
  correction, and LOFTEE, validated against synonymous variant counts (r = 0.979)
- Uniform processing pipeline (BWA-Picard-GATK) with stringent sample QC removing
  related individuals and low-quality samples
- Poisson-based confidence interval framework enabling continuous LOEUF metric as
  the 90% upper bound of the observed/expected ratio
problem_structure:
  objects: Protein-coding genes, predicted loss-of-function (pLoF) variants (stop-gained,
    essential splice, frameshift), per-gene mutational expectations under neutrality,
    and per-sample variant call sets from exome and genome sequencing.
  unknown: A continuous per-gene metric (LOEUF) quantifying the degree of purifying
    selection against heterozygous loss-of-function variation, replacing a previously
    binary classification.
  constraints: pLoF variants are enriched for false positives (mapping errors, genotyping
    errors, annotation errors) relative to synonymous variants; deleterious variants
    are maintained at very low population frequencies requiring large sample sizes;
    selection is blind to post-reproductive phenotypes; approximately 30% of coding
    genes remain underpowered even at gnomAD scale.
  objective: Produce a calibrated, continuous spectrum of gene-level LoF intolerance
    validated against orthogonal measures (mouse lethality, CRISPR essentiality, structural
    variant deletion, protein interaction count, tissue expression breadth) and applicable
    to disease gene discovery.
  regime: Large-population cohort regime (10^5 individuals) where rare deleterious
    variants are observed at low frequency; mutational models are validated in the
    regime where synonymous variant counts are accurately predicted (r = 0.979).
  invariants: The mutational model accurately predicts synonymous variant counts across
    genes, establishing a null baseline; the median observed/expected ratio of 48%
    across all genes reflects a stable population-level signature of purifying selection;
    LOEUF correlates consistently with independent biological measures of gene essentiality.
failed_attempts:
- approach: ExAC pLI metric — binary classification of genes as LoF-haploinsufficient
    vs. tolerant
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The smaller ExAC sample size forced a transformation of observed
    and expected values into a dichotomous metric (pLI) rather than a continuous measure,
    because for small genes the expected number of mutations remained very low even
    at 60,000 individuals, making it impossible to comprehensively characterize the
    degree of selection against pLoF variants.
  span: s:007
- approach: ExAC mutational model without methylation correction, coverage correction,
    or LOFTEE filtering
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The previous mutational model lacked methylation context, base-level
    coverage correction, and rigorous variant-level filtering (LOFTEE), so the expected
    counts were systematically biased and the observed/expected ratio conflated sequencing
    and annotation artefacts with genuine biological constraint.
  span: s:019
operator_interface:
  requires:
  - A large population sample (N >> prior state of the art) with uniform quality-controlled
    variant calls
  - A mutational model that accounts for local sequence context (e.g., methylation),
    base-level coverage, and variant-type-specific rates to compute expected counts
    under neutrality
  - A rigorous variant-level filtering step (e.g., LOFTEE) that removes annotation
    artefacts enriched among deleterious variants, validated against orthogonal disease
    annotations
  - Per-unit (gene-level) annotation of variant consequence classes with sufficient
    mutational target size to yield non-trivial expected counts
  produces:
  - A continuous per-unit constraint metric (observed/expected upper-bound ratio)
    placing each unit on a spectrum from fully tolerant to fully intolerant, replacing
    binary classification
  - A validated continuous ranking that correlates with orthogonal measures of functional
    importance (e.g., lethality, essentiality, interaction count, expression breadth)
  - A calibrated null expectation per unit under neutrality, enabling downstream enrichment
    tests in disease or trait contexts
  conflicts_with:
  - Units with very small mutational target size where expected counts remain near
    zero even at large sample sizes, yielding uninformative confidence intervals
  - Selection pressures acting only on homozygous variants (recessive constraint),
    which are invisible to heterozygous depletion metrics
  - Phenotypes manifesting exclusively after reproductive age, where purifying selection
    is too weak to deplete variants
  - Populations with strong demographic confounders (bottlenecks, admixture) that
    inflate or deflate observed counts independent of selection
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a continuous per-unit constraint spectrum to a single scalar
    by computing the ratio of observed to mutational-model-expected counts under a
    null of neutrality, then taking a confidence-bound quantile of that ratio to produce
    a robust, continuous ranking.

    '
  before_state: 'A large population-scale catalogue of deleterious variants annotated
    per unit (gene), with no principled way to distinguish genuine biological depletion
    from sequencing or annotation artefacts, and a prior constraint metric that is
    dichotomous (binary) due to insufficient sample size and an unrefined mutational
    model.

    '
  obstacle: '(1) Small sample sizes force a binary classification rather than a continuous
    spectrum because expected counts are too low for stable estimation. (2) Deleterious
    variant classes are enriched for annotation artefacts (mapping errors, splice-rescue,
    terminal truncations), inflating observed counts and conflating technical noise
    with biological signal. (3) A naive mutational model ignoring methylation context
    and base-level coverage produces systematically biased expected counts, corrupting
    the observed/expected ratio.

    '
  transformation: 'Three-step reduction: (a) Apply a first-principles variant-level
    filter (random forest + LOFTEE) to remove artefacts disproportionately among deleterious
    variants, yielding a high-confidence observed count per unit. (b) Construct a
    refined mutational model incorporating local sequence context (methylation), base-level
    coverage correction, and the same variant-level filter to compute a calibrated
    expected count per unit under neutrality. (c) Compute the observed/expected ratio
    per unit and take the 90% upper bound of its confidence interval (LOEUF), producing
    a continuous constraint metric that replaces the prior binary classification.

    '
  invariant_exploited: 'Under mutational neutrality, the expected number of deleterious
    variants per unit is a deterministic function of the unit''s mutational target
    size, local sequence context, and coverage—these are invariant to selection. Deviation
    of observed from expected counts therefore isolates the signature of purifying
    selection. The mutational model is validated by its ability to accurately predict
    a neutral class of variants (synonymous variants, r = 0.979), confirming that
    the model captures the relevant mutational processes without confounding selection.

    '
  cost_paid: 'Requires population-scale sequencing of >100,000 individuals with uniform
    processing; approximately 30% of coding units remain underpowered even at this
    scale; the metric is sensitive to unit length (shorter units have wider confidence
    intervals); comprehensive characterization of the most mutable sites would require
    millions to hundreds of millions of individuals; the metric captures only heterozygous
    constraint and is blind to recessive or late-onset selection.

    '
  preconditions:
  - A sufficiently large, quality-controlled population sample to yield non-trivial
    expected counts for most units of interest
  - A mutational model validated against a neutral variant class (e.g., synonymous
    variants) to confirm calibration
  - A variant-level filtering step that demonstrably removes artefacts enriched among
    deleterious variants while retaining a high proportion of true disease-causing
    variants
  - Uniform variant calling and annotation across all samples to avoid batch effects
    in observed counts
  failure_modes:
  - Units with very small mutational target size where expected counts remain near
    zero, making the confidence interval on the observed/expected ratio uninformative
  - Strong demographic confounders (population bottlenecks, recent admixture) that
    distort observed allele frequencies independently of selection
  - Genes under purely recessive constraint where heterozygous variants are neutral
    and the observed/expected ratio remains near 1
  - Genes with late-onset phenotypes where purifying selection is too weak to deplete
    variants within the reproductive window
  - Annotation pipeline changes or transcript model updates that alter variant consequence
    assignments, breaking comparability across studies
sources:
- id: PMC-7334197
  title: The mutational constraint spectrum quantified from variation in 141,456 humans
  url: https://doi.org/10.1038/s41586-020-2308-7
solves:
- P-the-mutational-constraint-spectrum-quantified-from-varia
uses:
- large-scale-population-variant-aggregation
- rigorous-variant-effect-filtering
- mutational-model-expectation-under-neutrality
breaks_obstacle:
- small-sample-dichotomous-constraint-classification
- annotation-artifact-contamination-of-deleterious-variant-catalogues
- absence-of-methylation-and-coverage-corrected-mutational-model
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 56.04
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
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
    exec_on: eng-00
    box: BoxA
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By aggregating exome and genome sequences from 141,456 humans, we can measure how strongly natural selection has depleted predicted loss-of-function variants in each gene, producing a continuous spectrum of gene intolerance to inactivation [s:002][s:008].
- **The Trick:** Compare the observed number of high-confidence predicted loss-of-function (pLoF) variants per gene against a mutational-model expectation under neutrality; the ratio of observed to expected reveals the strength of purifying selection acting on that gene [s:019][s:020].
- **Counterfactual:** Without a mutational model that accounts for methylation, base-level coverage, and rigorous variant filtering (LOFTEE), the expected counts would be wrong, and the observed/expected ratio would conflate sequencing artefacts with genuine biological constraint [s:019][s:017].

## 1. What Was the Problem?
Most human genes have unknown physiological function, and traditional approaches—introducing disruptive mutations in model organisms or cell lines—remain imperfect proxies for human physiology [s:004]. Ethical and technical constraints prevent large-scale engineering of loss-of-function mutations in humans, but natural populations carry a surprisingly high burden of pLoF variants (stop-gained, essential splice, and frameshift variants) that serve as natural models for gene inactivation [s:005]. The challenge is that these variants are typically deleterious and maintained at very low frequencies, requiring whole-exome or whole-genome sequencing of very large numbers of samples for systematic discovery [s:006]. Furthermore, pLoF variants are enriched for false positives compared with synonymous or benign variants, including mapping errors, genotyping errors, and particularly annotation errors, demanding careful filtering [s:006]. The goal was to build a high-quality catalogue of pLoF variants at scale and classify human protein-coding genes along a spectrum representing tolerance to inactivation [s:002][s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous efforts, such as the Exome Aggregation Consortium (ExAC), applied a model of constraint to define a set of 3,230 genes with a high probability of intolerance to heterozygous pLoF variation (pLI) and estimated the selection coefficient for variants in these genes [s:007]. However, the smaller sample size in ExAC forced a transformation of observed and expected values into a dichotomous metric—the probability that a gene falls into the class of LoF-haploinsufficient genes—rather than a continuous measure [s:020]. For small genes, the expected number of mutations remained very low even for samples of up to 60,000 individuals, making it particularly difficult to comprehensively characterize the degree of selection against pLoF variants [s:007]. The previous approach also lacked a refined mutational model incorporating methylation and base-level coverage correction, and did not apply rigorous variant-level filtering (LOFTEE) to remove annotation artefacts enriched among deleterious variants [s:019][s:017]. These combined limitations meant that prior work could only produce a binary classification rather than a continuous spectrum of constraint [s:020].

## 3. What Solution Worked
The solution involved three integrated advances. First, the Genome Aggregation Database (gnomAD) aggregated whole-exome sequencing data from 125,748 individuals and whole-genome sequencing data from 15,708 individuals, more than doubling the sample size of ExAC [s:012][s:019]. Second, the LOFTEE (loss-of-function transcript effect estimator) package was developed to apply stringent filtering criteria from first principles—removing terminal truncation variants and rescued splice variants predicted to escape nonsense-mediated decay—to pLoF variants annotated by the variant effect predictor [s:017]. Third, a refined mutational model incorporating methylation, base-level coverage correction, and LOFTEE was used to predict expected levels of variation under neutrality, accurately capturing the variation in the number of synonymous variants observed (r = 0.979) [s:019]. With these improvements, the team computed a continuous metric—the loss-of-function observed/expected upper bound fraction (LOEUF)—that places each gene on a spectrum of LoF intolerance, using the 90% upper bound of the confidence interval around the observed/expected ratio [s:020][s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Aggregate and quality-control 141,456 samples.** Exome and genome datasets were uniformly processed using a standardized BWA-Picard-GATK pipeline, with stringent sample quality control removing related individuals, low-quality samples, and individuals with severe childhood-onset disease [s:012].
2. **Filter variants with a random forest model.** From 17.2 million exome and 261.9 million genome variants, a custom random forest process filtered to 14.9 million and 229.9 million high-quality variants, achieving over 99% precision for SNVs and over 98.5% for indels [s:013].
3. **Apply LOFTEE to identify high-confidence pLoF variants.** LOFTEE removes annotation artefacts such as terminal truncations and rescued splice variants, disproportionately removing common variants while retaining a very low proportion of reported disease-causing variation [s:017][s:016].
4. **Build a refined mutational model.** The model incorporates methylation context, base-level coverage correction, and LOFTEE filtering to predict expected pLoF variant counts per gene under neutrality, validated by accurately capturing synonymous variant counts (r = 0.979) [s:019].
5. **Compute LOEUF as the 90% upper bound of the observed/expected ratio.** The median observed/expected ratio across genes is 48%, indicating most genes exhibit at least moderate selection against pLoF variation, and the distribution is continuous rather than dichotomous [s:020].
6. **Validate LOEUF against orthogonal measures.** Known haploinsufficient genes are strongly depleted of pLoF variation, olfactory receptors are relatively unconstrained, and LOEUF correlates with mouse embryonic lethality (mean LOEUF = 0.488 for lethal genes vs. 0.962 for others; t-test P = 10⁻⁷⁸) and CRISPR essentiality in human cells (mean LOEUF = 0.63 for essential genes vs. 0.964 for background; t-test P = 9 × 10⁻⁷¹) [s:023][s:024].
7. **Apply LOEUF to disease contexts.** pLoF variants in the most constrained decile are approximately 11-fold more likely to be found in cases of intellectual disability/developmental delay compared to controls, and common variant heritability is linearly enriched across LOEUF deciles for numerous traits [s:032][s:033][s:034].

## 5. Concrete Walkthrough / Core Equation
The core computation is the observed/expected (O/E) ratio for pLoF variants per gene. For a given gene, we count the number of high-confidence pLoF variants actually observed in the population (O) and compare it to the number expected under mutational neutrality (E), which is predicted by a model accounting for methylation, coverage, and variant type [s:019]. The LOEUF metric takes the 90% upper bound of the confidence interval around this ratio [s:020]. Below is a toy instantiation using fixed numbers inspired by the paper's framework: a gene with a low O/E ratio is highly constrained, while a gene with an O/E ratio near or above 1 is tolerant to inactivation. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy example: two genes with different constraint levels
# Gene A: highly constrained (few observed pLoFs vs. many expected)
# Gene B: unconstrained (observed ≈ expected)
gene_A_observed = 3       # observed pLoF variants
gene_A_expected = 20.0    # expected under neutrality
gene_B_observed = 18      # observed pLoF variants
gene_B_expected = 19.0    # expected under neutrality

# Compute O/E ratios
oe_A = gene_A_observed / gene_A_expected
oe_B = gene_B_observed / gene_B_expected

# Verify: constrained gene has much lower O/E than unconstrained gene
assert oe_A < oe_B, "Constrained gene should have lower O/E ratio"

# Verify: Gene A O/E is 0.15 (3/20), Gene B O/E is ~0.947 (18/19)
assert abs(oe_A - 0.15) < 1e-9, f"Gene A O/E should be 0.15, got {oe_A}"
assert abs(oe_B - 18.0/19.0) < 1e-9, f"Gene B O/E should be ~0.947, got {oe_B}"

# Verify: the median O/E in the paper is 48% (0.48), meaning most genes
# show at least moderate selection. Our toy Gene A (0.15) is well below
# median (constrained), Gene B (0.947) is above median (tolerant).
median_oe_paper = 0.48
assert oe_A < median_oe_paper < oe_B, "Toy genes should straddle the median"
```

## 6. Verification & Where It Breaks
The LOEUF metric was validated against multiple orthogonal indicators: correlation with rare autosomal deletion structural variants (r = 0.13; P = 9.8 × 10⁻⁶⁸), mouse embryonic lethality after heterozygous deletion, and CRISPR-based cellular essentiality screens [s:023][s:024]. It also correlates with protein–protein interaction count (r = −0.14; P = 1.7 × 10⁻⁵¹) and tissue expression breadth (r = −0.31; P < 1 × 10⁻¹⁰⁰), confirming biological coherence [s:027]. However, the metric has important limitations. At the current sample size, even at the most mutable sites (methylated CpG dinucleotides), only half of all possible stop-gained variants are observed, meaning millions to hundreds of millions of individuals will be needed for comprehensive characterization [s:037]. The LOEUF metric primarily identifies genes under selection against heterozygous variation, not strong constraint against homozygous variation [s:038]. Approximately 30% of coding genes remain insufficiently powered for detection of constraint even at gnomAD scale, and gene length affects the precision of the observed/expected ratio [s:038][s:021]. Additionally, selection is largely blind to phenotypes emerging after reproductive age, so genes with late-onset severe phenotypes may exhibit much weaker intolerance to inactivation [s:038].
