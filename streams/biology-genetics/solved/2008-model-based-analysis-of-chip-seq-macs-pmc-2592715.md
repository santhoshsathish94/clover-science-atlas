---
schema_version: '2.1'
id: PMC-2592715
kind: solved_problem
title: Model-based Analysis of ChIP-Seq (MACS)
year: 2008
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 0c59fe648a964b8868a04fc5896112c05cfefb1a2ba5e4dce3e0f92e37bc9b7e
one_sentence_insight: MACS recovers precise protein–DNA binding locations by empirically
  measuring the fragment shift from strand-separated tag bimodality and replacing
  uniform background with a dynamic local lambda.
the_trick: Because ChIP-DNA fragments are sequenced from both ends, Watson-strand
  tags pile up upstream and Crick-strand tags downstream of the true binding site;
  aligning their peak centers yields the shift d, and shifting every tag by d/2 toward
  the 3' end places the summit at the most likely interaction point. Simultaneously,
  a dynamic λlocal computed as the maximum of λ from 1 kb, 5 kb, and 10 kb control
  windows absorbs regional genomic biases that would otherwise masquerade as real
  peaks.
counterfactual: Without tag shifting and without λlocal—using only a uniform genome-wide
  λBG—the false discovery rate for 7,000 FoxA1 peaks jumps from 3.8% to 41.2% when
  no control sample is available. Prior methods calling peaks at raw tag positions
  lost spatial precision and inflated both false positives and peak widths.
enabling_conditions:
- Paired-end or strand-aware sequencing so Watson and Crick tags can be separated
  and their bimodal offset measured
- Availability of a matched control sample (or sufficient ChIP-only data to estimate
  λlocal from genomic windows)
- Sufficient sequencing depth to sample ~1,000 high-confidence peaks for empirical
  shift estimation
- Poisson model adequacy for local tag-count distributions within 2×d windows
problem_structure:
  objects: Short sequencing tags (25–50 bp) mapped to genomic coordinates, each carrying
    a strand label (Watson or Crick); a candidate ChIP sample and optionally a matched
    control sample; genomic windows of variable size (1 kb, 5 kb, 10 kb, 2×d).
  unknown: The precise genomic position of each protein–DNA binding site (peak summit)
    and the fragment shift size d; additionally, a per-peak significance measure that
    accounts for local rather than global background density.
  constraints: Tags mark only fragment ends, not the binding site itself; the offset
    from tag end to true site is unknown a priori. Regional genomic biases (copy-number
    variation, chromatin structure, mapping artifacts) create non-uniform background
    tag density. When no control exists, background must be estimated from the ChIP
    sample alone.
  objective: Maximize the number of true binding sites recovered while minimizing
    false discovery rate, by computing Poisson p-values for each candidate peak window
    under a locally adaptive background and calling peaks below a significance threshold.
  regime: Tens of millions of short tags per sample; peak widths on the order of fragment
    length (~100–300 bp); genome-wide background rates of ~0.005–0.02 tags/bp; three
    to four early human ChIP-Seq datasets with 2–4 million usable tags each.
  invariants: The fragment shift d is a fixed physical property of the library preparation
    (sonication/fragmentation length) and is constant across the genome. The strand-separated
    bimodal tag pattern is preserved at every true binding site, making d estimable
    from any sufficiently enriched region.
failed_attempts:
- approach: ChIPSeq Peak Finder (uniform genome-wide background, no empirical shift
    modeling)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: It relied on a uniform genome-wide λBG rather than adapting to local
    biases, making it vulnerable to false positives in regions of naturally high or
    low tag density, and it did not empirically model the fragment shift d, so peaks
    were called at raw tag positions with poor spatial resolution.
  span: s:014
- approach: FindPeaks (uniform genome-wide background, no empirical shift modeling)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Like ChIPSeq Peak Finder, FindPeaks used a uniform genome-wide background
    parameter λBG instead of a dynamic local background, and did not empirically estimate
    the fragment shift, leading to inflated false positives and overly wide peak calls.
  span: s:014
- approach: QuEST (required control sample, no empirical shift modeling)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: QuEST could not run on samples without a control at all, and it also
    lacked empirical modeling of the fragment shift d, so it was inapplicable to a
    significant fraction of experiments and produced peaks at raw tag positions without
    spatial refinement.
  span: s:018
operator_interface:
  requires:
  - Bimodal strand-separated observation pairs whose mode-to-mode offset encodes a
    systematic measurement bias
  - A matched or self-derived local background estimate at multiple spatial scales
    (or a fallback to the sample itself)
  - Sufficient observation density (≥ ~1000 candidate enriched regions) to empirically
    calibrate the shift parameter
  produces:
  - Sub-fragment-resolution summit positions corrected for systematic strand-dependent
    offset
  - Per-region Poisson p-values calibrated against a dynamic local background rather
    than a global mean
  - An empirical FDR estimate via sample-swap without requiring ground-truth labels
  conflicts_with:
  - When observation counts between treatment and control are severely unbalanced,
    the sample-swap FDR becomes overly optimistic
  - When the underlying signal spans broad domains rather than focal peaks, the 2×d
    sliding-window model underestimates peak extent
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A two-stage operator that (1) estimates a systematic positional
    offset from the bimodal separation of strand-labeled observations at enriched
    loci and shifts all observations to recover the true event center, then (2) applies
    a Poisson significance test at multiple spatial scales (1 kb, 5 kb, 10 kb) to
    select the most conservative local background rate, replacing a single global
    background with a scale-adaptive null model.

    '
  before_state: 'A set of positional observations, each labeled by strand, accumulated
    from a noisy enrichment assay. Observations cluster in a bimodal pattern offset
    from the true event location by an unknown fragment-scale distance. A uniform
    genome-wide (or domain-wide) background rate is assumed, ignoring regional density
    fluctuations.

    '
  obstacle: '(a) Each observation marks only the end of a physical fragment, not the
    event itself, so raw positions are systematically displaced by half the fragment
    length in opposite directions per strand. (b) Regional biases in observation density
    create local fluctuations that a uniform background model misclassifies as significant
    enrichment, inflating false positives from ~4% to ~41%.

    '
  transformation: 'Step 1 — Sample ~1000 high-confidence enriched regions, separate
    observations by strand label, align by their midpoint, and measure the mode-to-mode
    distance d; shift every observation by d/2 toward the 3'' end. Step 2 — For each
    candidate peak, compute λ_local = max(λ_1kb, λ_5kb, λ_10kb) from a control sample
    (or the same sample if no control exists) and evaluate a Poisson p-value against
    λ_local instead of the global λ_BG. Step 3 — Estimate FDR by swapping treatment
    and control roles and comparing peak counts.

    '
  invariant_exploited: 'The strand-dependent displacement is symmetric and constant
    across all fragments of the same length distribution: the midpoint between the
    two strand-specific modes is invariant to fragment length variation and equals
    the true event position. The Poisson model for tag counts in a fixed-width window
    is valid when the local rate is estimated at the scale that captures the dominant
    bias wavelength.

    '
  cost_paid: 'Requires ~1000 enriched regions to calibrate d (fails if fewer than
    ~100 peaks exist). The multi-scale λ_local computation adds a constant-factor
    overhead (three window sizes per candidate). The sample-swap FDR doubles total
    runtime. The Poisson assumption breaks when over-dispersion is severe (e.g., copy-number
    variation creating heavy-tailed local rates).

    '
  preconditions:
  - Observations carry a binary strand (or polarity) label enabling bimodal separation
  - Fragment length distribution is unimodal and sufficiently narrow for a single
    d to be meaningful
  - At least ~1000 enriched regions exist to empirically estimate the shift parameter
    d
  - A control sample exists, or the sample itself has enough dynamic range to serve
    as its own local background
  failure_modes:
  - When treatment and control observation counts are severely unbalanced, the sample-swap
    FDR is biased optimistic (more peaks called from the higher-count sample even
    after normalization)
  - When the signal is broad-domain rather than focal, the fixed 2×d window underestimates
    peak extent and splits broad domains into multiple spurious sub-peaks
  - When fragment length is highly polydisperse (e.g., over-sonicated or under-sonicated
    libraries), the single-d shift model misaligns a substantial fraction of observations
  - When local background is dominated by extreme copy-number variation, the three-scale
    λ_local may still underestimate the true local rate, leaving residual false positives
sources:
- id: PMC-2592715
  title: Model-based Analysis of ChIP-Seq (MACS)
  url: https://doi.org/10.1186/gb-2008-9-9-r137
solves:
- P-model-based-analysis-of-chip-seq-macs
uses:
- strand-separated-bimodal-alignment
- dynamic-local-background-poisson-test
- sample-swap-fdr-estimation
breaks_obstacle:
- uniform-background-false-positive-inflation
- raw-observation-position-misalignment
depends_on: []
combines_with:
- PMC-4015143
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 60.33
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-09
    box: BoxC
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** MACS improves ChIP-Seq binding-site resolution by empirically modeling the fragment shift size `d` from the bimodal strand-separated tag pattern and by using a dynamic local background `λlocal` to absorb regional genomic biases [s:001][s:014].
- **The Trick:** Because ChIP-DNA fragments are sequenced from both ends, Watson-strand tags pile up upstream and Crick-strand tags downstream of the true binding site; aligning their peak centers yields the shift `d`, and shifting every tag by `d/2` toward the 3' end places the summit at the most likely protein–DNA interaction point [s:005][s:006].
- **Counterfactual:** Without tag shifting and without `λlocal`—using only a uniform genome-wide `λBG`—the false discovery rate for 7,000 FoxA1 peaks jumps from 3.8% to 41.2% when no control sample is available [s:015].

## 1. What Was the Problem?
ChIP-Seq generates tens of millions of short tags (25–50 bases) that mark only the *ends* of immunoprecipitated DNA fragments, not the precise protein–DNA binding site itself [s:003]. The experimenter typically does not know the exact distance from tag end to the true interaction point, so raw tag positions give poor spatial resolution [s:005]. Compounding this, ChIP-Seq data exhibit regional biases along the genome caused by sequencing artifacts, mapping biases, chromatin structure, and copy-number variation [s:003]. These biases create local fluctuations in tag density that can masquerade as real peaks if only a uniform genome-wide background model is used [s:011]. Among the four early ChIP-Seq studies, one had no control sample at all, and only one of the three with controls systematically used them to guide peak calling [s:003]. The core problem, therefore, was twofold: (1) improve the spatial resolution of predicted binding sites beyond raw tag positions, and (2) build a robust statistical model that accounts for local genomic biases—with or without a matched control [s:001][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Existing ChIP-Seq peak finders at the time—ChIPSeq Peak Finder, FindPeaks, and QuEST—did not empirically model the fragment shift size `d`, so they called peaks at raw tag positions, losing spatial precision [s:014][s:016]. They also relied on a uniform genome-wide background parameter `λBG` rather than adapting to local biases, making them vulnerable to false positives in regions of naturally high or low tag density [s:014][s:015]. QuEST in particular could not run on samples without a control at all [s:018]. When ChIP and control samples were swapped to estimate FDR, MACS consistently produced fewer false positives than all three competing methods on both FoxA1 and NRSF datasets [s:016]. The bottleneck was not raw sequencing depth but the statistical model: without correcting for the bimodal strand shift and without a dynamic local background, every method inflated both false positives and peak widths [s:014][s:021].

## 3. What Solution Worked
MACS introduces two key innovations [s:014]. First, it empirically estimates the fragment shift `d` by sampling ~1,000 high-confidence peaks, separating their Watson and Crick tags, aligning them by the midpoint between strand-specific tag centers, and measuring the distance between the two modes—this distance is `d`, and all tags are shifted by `d/2` toward the 3' end [s:006]. For FoxA1 ChIP-Seq, MACS estimated `d = 126 bp` (shift of 63 bp), closely matching the motif-based estimate of 122 bp [s:008]. Second, MACS defines a dynamic `λlocal` as the maximum of λ estimated from 1 kb, 5 kb, and 10 kb windows centered on each candidate peak in the control sample (or in the ChIP sample alone when no control exists), then uses `λlocal` instead of the uniform `λBG` to compute p-values [s:011][s:012]. Candidate peaks whose p-values fall below a user-defined threshold (default 10⁻⁵) are called, and FDR is estimated by a sample-swap procedure: running the same pipeline on control-over-ChIP and dividing the number of control peaks by the number of ChIP peaks [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Duplicate removal:** Tags appearing more often than expected under a binomial model (p < 10⁻⁵) are trimmed to prevent amplification bias from inflating peak calls [s:009].
2. **Model building:** MACS slides 2×bandwidth windows across the genome, finds regions enriched above `mfold` (default 32) relative to the random genome distribution, randomly samples 1,000 such peaks, separates Watson and Crick tags, aligns them by their midpoint, and measures the mode-to-mode distance `d` [s:006].
3. **Tag shifting:** Every tag is shifted by `d/2` toward the 3' end to approximate the true protein–DNA interaction site [s:006][s:010].
4. **Peak calling with `λlocal`:** MACS slides 2×`d` windows across the genome, computes a Poisson p-value for each window using `λlocal` (the maximum of λ from 1 kb, 5 kb, and 10 kb control windows), and calls peaks below the p-value threshold [s:010][s:012].
5. **Summit identification:** Within each called peak, the position of highest fragment pileup is designated the summit—the predicted precise binding location [s:010].
6. **FDR estimation:** The same pipeline is run with ChIP and control samples swapped; FDR = (number of control peaks) / (number of ChIP peaks) at each p-value cutoff [s:013].
7. **Saturation analysis:** MACS produces a table showing what fraction of peaks at various fold-enrichment levels would still be detected if only 90%–20% of tags were used, guiding users on sequencing depth [s:022].

## 5. Concrete Walkthrough / Core Equation
Consider a toy scenario with a single true binding site at genomic position 5000. ChIP-DNA fragments of average length 200 bp are sequenced from both ends, so Watson-strand tags cluster around position 5000 − 100 = 4900 and Crick-strand tags cluster around 5000 + 100 = 5100 [d:toy_check]. The mode-to-mode distance `d` is therefore 200 bp, and shifting each tag by `d/2 = 100` bp toward the 3' end moves Watson tags from 4900 → 5000 and Crick tags from 5100 → 5000, perfectly recovering the summit [d:toy_check]. Now consider the `λlocal` mechanism: suppose a 5 kb window in the control sample has λ = 0.02 tags/bp while the genome-wide λBG = 0.005 tags/bp. A candidate peak with 3 tags in a 2×d = 400 bp window yields a Poisson p-value under λBG of P(X ≥ 3 | λ = 2) ≈ 0.32 (not significant), but under λlocal = 0.02 the expected count is 8, giving P(X ≥ 3 | λ = 8) ≈ 0.047 (also not significant at the default 10⁻⁵ threshold). To illustrate the contrast more sharply, consider a window with 10 observed tags: under λBG the p-value is P(X ≥ 10 | λ = 2) ≈ 0.0025, which is significant at a relaxed threshold, while under λlocal the p-value is P(X ≥ 10 | λ = 8) ≈ 0.28, correctly flagging this as a local-bias artifact [d:toy_check].

```python
# [d:toy_check]
import numpy as np
from math import exp, factorial

# --- Part 1: Tag shift recovers summit ---
true_site = 5000
fragment_half = 100  # half of 200 bp fragment
watson_center = true_site - fragment_half   # 4900
crick_center  = true_site + fragment_half   # 5100
d = crick_center - watson_center            # 200
shift = d // 2                              # 100
watson_shifted = watson_center + shift      # 5000
crick_shifted  = crick_center  - shift      # 5000
assert watson_shifted == true_site, "Watson shift failed"
assert crick_shifted  == true_site, "Crick shift failed"

# --- Part 2: lambda_local suppresses local-bias false positive ---
# Poisson survival function P(X >= k | lambda) = 1 - CDF(k-1)
def poisson_sf(k, lam):
    """P(X >= k) for Poisson(lam), computed as 1 - sum_{i=0}^{k-1} pmf(i)."""
    cdf = sum(exp(-lam) * lam**i / factorial(i) for i in range(k))
    return 1.0 - cdf

# Use parameters where global lambda gives a significant p-value
# but local lambda (higher background) does not.
lam_bg     = 0.005  # genome-wide background (tags/bp)
lam_local  = 0.02   # local control background (tags/bp)
window     = 400    # 2*d window size (bp)
observed   = 10     # tags observed in window

p_global   = poisson_sf(observed, lam_bg    * window)  # P(X>=10 | lam=2)
p_local    = poisson_sf(observed, lam_local * window)  # P(X>=10 | lam=8)

assert p_global < 0.01,  f"Should be significant under global lambda, got {p_global}"
assert p_local  > 0.1,   f"Should NOT be significant under local lambda, got {p_local}"
```

## 6. Verification & Where It Breaks
MACS was validated on three real ChIP-Seq datasets—FoxA1 in MCF7 cells (3.9 million tags), NRSF in Jurkat T cells (2.2 million tags), and CTCF in CD4+ T cells (2.9 million tags) [s:004][s:026]. On FoxA1 and NRSF, MACS consistently produced fewer false positives and higher motif occurrence within 50 bp of the peak summit compared to ChIPSeq Peak Finder, FindPeaks, and QuEST [s:016][s:018]. The empirical `d` estimates closely matched motif-based ground truth: 126 bp vs. 122 bp for FoxA1, 96 bp vs. 70 bp for NRSF, and 76 bp vs. 62 bp for CTCF [s:008]. The dynamic `λlocal` reduced FDR from 41.2% to 3.8% when no control was available [s:015]. However, MACS has known limitations: when ChIP and control tag counts are unbalanced, the sample with more tags tends to yield more peaks even after normalization, making the FDR estimate overly optimistic [s:024]. Additionally, repressive chromatin marks (H3K27me3, H3K9me3) are harder to ChIP-Seq because compact chromatin resists sonication into short fragments, reducing sequencing efficiency [s:023].
