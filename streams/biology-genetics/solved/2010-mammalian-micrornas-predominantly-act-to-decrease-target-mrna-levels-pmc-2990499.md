---
schema_version: '2.1'
id: PMC-2990499
kind: solved_problem
title: Mammalian microRNAs predominantly act to decrease target mRNA levels
year: 2010
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 1f8d53879f1824f2921947bab27203f8462f70faf5282cf295b7b75de4abb91a
one_sentence_insight: MicroRNA repression of target genes is driven predominantly
  (≥84%) by mRNA destabilization rather than translational repression, overturning
  the prevailing model.
the_trick: Ribosome profiling captures the exact positions of translating ribosomes
  on mRNAs at subcodon resolution, yielding ribosome-footprint counts that are directly
  comparable to mRNA-Seq counts at the same time point. By subtracting the log2-fold
  change in mRNA-Seq tags from the log2-fold change in RPFs, the residual isolates
  the translational-efficiency component, cleanly partitioning total repression into
  mRNA-destabilization versus translational-repression fractions.
counterfactual: Without ribosome profiling, proteomics preferentially examines highly
  expressed proteins whose repression dynamics may differ from modestly expressed
  genes, and proteomic measurements integrate changes over an extended period of protein
  synthesis, distorting the correspondence between mRNA destabilization and protein
  decreases. This temporal smearing makes it impossible to cleanly separate mRNA-level
  from translation-level contributions at a single steady-state snapshot.
enabling_conditions:
- Cycloheximide arrest of translating ribosomes to freeze ribosome positions before
  RNase digestion
- Subcodon-resolution RPF sequencing via Illumina high-throughput sequencing of ~30-nt
  footprint fragments
- Paired mRNA-Seq and RPF quantification from the same samples enabling log2-fold-change
  subtraction
- Three independent experimental systems (ectopic miR-155, ectopic miR-1, endogenous
  mir-223 knockout) for cross-validation
- pSILAC proteomics to identify a high-confidence subset of true targets for focused
  analysis
problem_structure:
  objects: Endogenous ~22-nucleotide microRNAs, their mRNA targets identified by 3'UTR
    seed-match sites, ribosome-footprint counts (RPFs) per gene, poly(A)-selected
    mRNA-Seq tag counts per gene, and proteomics-measured protein abundance changes.
  unknown: The relative fraction of miRNA-mediated repression attributable to mRNA
    destabilization versus translational repression, for both ectopic and endogenous
    regulatory interactions.
  constraints: Each miRNA targets hundreds of genes; mRNA decreases are associated
    with poly(A)-tail shortening; deadenylated transcripts in somatic cells are not
    translated but rapidly decapped and degraded; measurements must account for temporal
    integration effects in proteomic data versus snapshot mRNA data.
  objective: Quantitatively partition total miRNA-dependent repression into mRNA-level
    and translation-level components using directly comparable, same-time-point measurements.
  regime: Mammalian somatic cells at steady-state post-transfection or post-knockout
    time points (12–32 hours), covering thousands of genes expressed at low-to-moderate
    levels, with ≥100 RPFs and ≥100 mRNA-Seq tags per gene for reliable quantification.
  invariants: The 3-nucleotide periodicity of RPFs along the ORF (reflecting ribosome
    stepping) is conserved; RPF density peaks at start and stop codons; the identity
    ΔTE = ΔRPF − ΔmRNA holds as a definitional decomposition of translational efficiency
    change.
failed_attempts:
- approach: Proteomics-based measurement of miRNA repression (pSILAC and related high-throughput
    quantitative proteomics)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Proteomic data measures differences integrated over an extended period
    of protein synthesis, so if mRNA levels or miRNA activities change during that
    window, the correspondence between mRNA destabilization and protein decreases
    becomes distorted, making it impossible to cleanly attribute repression to either
    mechanism.
  span: s:005
- approach: mRNA microarray analysis of miRNA targets
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: mRNA-array experiments revealed that miRNAs decrease target mRNA
    levels, but the magnitude of destabilization was usually quite modest, which bolstered
    the lingering notion that most repression occurs through translational repression
    and that monitoring mRNA destabilization might miss many targets downregulated
    without detectable mRNA changes.
  span: s:004
- approach: Attribution of mRNA-protein discrepancies to measurement noise or pre-steady-state
    complications
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Differences between protein and mRNA changes were dismissed as measurement
    noise or complications from comparing single-time-point mRNA-array data against
    proteomic data integrated over extended protein synthesis periods, leaving the
    dominant repression mechanism unresolved.
  span: s:005
operator_interface:
  requires:
  - Two co-registered measurements of the same entity via distinct molecular readouts,
    each quantifiable at single-entity resolution across a large population
  - Ability to introduce or ablate a specific regulatory factor in a controlled system
    to isolate its causal effect
  - A measurable molecular intermediate whose change can be arithmetically subtracted
    from the total observed effect to yield a residual component
  produces:
  - A quantitative decomposition of total regulatory effect into two additive components
    (one attributable to the measured intermediate, one residual), with the dominant
    component identified
  - Per-entity effect fractions valid across a wide dynamic range of expression levels,
    not restricted to highly expressed entities
  conflicts_with:
  - When the measured intermediate is itself confounded by compartmentalization or
    sequestration away from the regulatory machinery, the residual component may be
    inflated without reflecting a true alternative mechanism
  - When the regulatory factor acts on entities below the detection threshold of either
    readout, the decomposition is undefined for those entities
operator_card:
  operator_class: residual_or_identity_reparameterization
  abstract_form: 'Decompose a total observed effect into a component explained by
    a measured intermediate variable and a residual component, by subtracting the
    intermediate''s log-scale change from the total log-scale change, thereby reparameterizing
    the effect into two additive, independently measurable parts.

    '
  before_state: 'A regulatory factor is introduced or removed; a downstream aggregate
    output (e.g., product abundance) is observed to decrease, but the relative contributions
    of two candidate mechanisms—reduced production rate versus reduced molecular intermediate
    level—are unknown and conflated in the aggregate measurement.

    '
  obstacle: 'The aggregate output measurement integrates effects over an extended
    time window and preferentially detects highly abundant entities, making it impossible
    to disentangle whether the output decrease is driven by the measured intermediate
    or by an unmeasured parallel mechanism; prior single-readout comparisons are distorted
    by temporal integration and expression-level bias.

    '
  transformation: 'Simultaneously measure two co-registered readouts of the same entity
    at a single time point (one capturing the molecular intermediate, one capturing
    the aggregate output proxy), compute the log-scale change in each, and define
    the residual as the difference between the two log-scale changes; the fraction
    of total effect attributable to the intermediate is the ratio of the intermediate''s
    log-change to the total log-change.

    '
  invariant_exploited: 'Additive decomposition identity in log-space: if total output
    change equals intermediate change plus residual change (Δoutput = Δintermediate
    + Δresidual), then the residual isolates the component not explained by the intermediate,
    and the ratio Δintermediate / Δoutput gives the fractional attribution—valid because
    both readouts are measured at the same steady-state time point, eliminating temporal
    integration distortion.

    '
  cost_paid: 'Requires two independent high-throughput measurements per entity (increasing
    experimental cost and requiring ≥100 reads per gene for quantification); the residual
    component is sensitive to measurement noise in either readout, and entities below
    the detection threshold of either measurement are excluded from the decomposition.

    '
  preconditions:
  - Both readouts must be quantifiable at single-entity resolution across a large
    population (thousands of entities) with sufficient counts for reliable log-scale
    fold-change estimation
  - The regulatory perturbation must be cleanly introduced or ablated so that control
    and treatment differ only in the presence of the regulatory factor
  - The system must be at or near steady state so that the two readouts reflect the
    same temporal snapshot, avoiding integration-window distortion
  failure_modes:
  - If the molecular intermediate is partially sequestered in a compartment inaccessible
    to the regulatory machinery, the measured intermediate change underestimates the
    true regulatory effect, inflating the residual and falsely suggesting an alternative
    mechanism
  - If the aggregate output readout preferentially detects only highly abundant entities
    (as proteomics does), the decomposition is biased toward those entities and may
    not generalize to the full population
  - If the regulatory factor acts through a mechanism that changes the intermediate's
    molecular form (e.g., poly(A)-tail shortening) without changing its total abundance,
    the intermediate readout may miss the change entirely, collapsing the decomposition
sources:
- id: PMC-2990499
  title: Mammalian microRNAs predominantly act to decrease target mRNA levels
  url: https://doi.org/10.1038/nature09267
solves:
- P-mammalian-micrornas-predominantly-act-to-decrease-target
uses:
- rna-programmable-target-recognition
breaks_obstacle:
- noisy-per-unit-variance-from-few-replicates
depends_on:
- id: PMC-2719288
  span: s:034
- id: W2168909179
  span: s:034
combines_with: []
provenance:
  memory_snapshot_sha: e6e6a188e132
  domain_engineer:
    role: eng-13
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 61.03
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-15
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
- **One-Sentence Insight:** For both ectopic and endogenous miRNA regulatory interactions, lowered mRNA levels account for most (≥84%) of the decreased protein production, establishing that destabilization of target mRNAs is the predominant reason for reduced protein output [s:002].
- **The Trick:** Ribosome profiling measures the positions of ribosomes on cellular mRNAs with subcodon resolution, providing quantitative data on thousands of genes not detected by general proteomics methods, and reports on the status of the cell at a particular time point, generating results more directly comparable to mRNA-profiling results than proteomics [s:006].
- **Counterfactual:** Without ribosome profiling, proteomics preferentially examines more highly expressed proteins whose repression might differ from more modestly expressed proteins, and proteomic data measures differences integrated over an extended period of protein synthesis, which could distort correspondence between mRNA destabilization and protein decreases [s:005].

## 1. What Was the Problem?
MicroRNAs are endogenous ∼22-nucleotide RNAs that play important gene-regulatory roles by pairing to the mRNAs of protein-coding genes to direct their repression [s:002]. Each highly conserved mammalian miRNA typically targets mRNAs of hundreds of distinct genes, such that as a class these small regulatory RNAs dampen the expression of most protein-coding genes to optimize their expression patterns [s:003]. Repression of these regulatory targets leads to decreased translational efficiency and/or decreased mRNA levels, but the relative contributions of these two outcomes had been largely unknown, particularly for endogenous targets expressed at low-to-moderate levels [s:002]. The molecular consequences of the repression mode that dominates in animals were unclear: initially miRNAs were thought to repress protein output with little or no influence on mRNA levels, but mRNA-array experiments later revealed that miRNAs decrease the levels of many targeted mRNAs [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The mRNA decreases observed on arrays are associated with poly(A)-tail shortening, leading to a model in which miRNAs cause mRNA deadenylation, which promotes de-capping and more rapid degradation through standard mRNA-turnover processes [s:004]. However, the magnitude of this destabilization is usually quite modest, which bolstered the lingering notion that most repression occurs through translational repression, and that monitoring mRNA destabilization might miss many targets downregulated without detectable mRNA changes [s:004]. Differences between protein and mRNA changes in the destabilization scenario were attributed to measurement noise or complications arising from pre-steady-state comparisons of mRNA-array data, which measure differences at one moment in time, versus proteomic data, which measures differences integrated over an extended period of protein synthesis [s:005]. If either mRNA levels or miRNA activities change over the period of protein synthesis, correspondence between mRNA destabilization and protein decreases could become distorted [s:005].

## 3. What Solution Worked
The team extended ribosome profiling to human and mouse cells, enabling a fresh look at the molecular consequences of miRNA repression [s:006]. Ribosome profiling generates short sequence tags that each mark the mRNA coordinates of one bound ribosome; cells were treated with cycloheximide to arrest translating ribosomes, extracts were treated with RNase I to degrade regions of mRNAs not protected by ribosomes, resulting 80S monosomes containing ∼30-nucleotide RPFs were purified on sucrose gradients, and the RPFs were processed for Illumina high-throughput sequencing [s:007]. The experiments examined the impact of introducing miR-1 or miR-155 (not normally expressed in HeLa cells) and knocking out mir-223 (highly and preferentially expressed in neutrophils) [s:011]. For each quantified gene, the change in RPFs was divided by the change in mRNA-Seq tags (subtracting log2-fold changes), removing the component of RPF change attributable to miRNA-dependent changes in poly(A) mRNA and leaving the residual change as translational efficiency [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Ribosome profiling captured fundamental features of translation: RPF density was highest at start and stop codons, and the most striking feature was the 3-nucleotide periodicity of RPFs, with RPF 5′ termini mostly mapping to the first nucleotide of the codon, attributable to RPFs capturing the movement of ribosomes along mRNAs three nucleotides at a time [s:010].
2. In the miR-155 experiment, mRNAs from 5103 distinct genes passed the read threshold for single-gene quantification (≥100 RPFs and ≥100 mRNA-Seq tags in the mock-transfection control), and genes with at least one 3′UTR site tended to be repressed following addition of miR-155, yielding fewer mRNA-Seq tags and fewer RPFs (P < 10⁻⁴⁸ and 10⁻³⁷, respectively, one-tailed K–S test) [s:013].
3. The mRNA and RPF changes for the pSILAC-detected subset were no less pronounced than those of the larger set of analyzed genes (P = 0.70 and 0.62 for mRNA and RPF data, respectively, K–S test), implying that the response of mRNAs of proteins detected by high-throughput quantitative proteomics accurately represented the response of all mRNAs [s:013].
4. Proteomics-supported targets responded more robustly to the introduction or ablation of cognate miRNAs (P < 10⁻⁵ for each comparison to proteomics-detected genes with sites), and these sets excluded most messages with nonfunctional sites, making them the most informative for subsequent analyses [s:014].
5. A statistically significant but very modest decrease in translational efficiency was observed: even proteomics-supported targets underwent only a 7% decrease in translational efficiency (−0.11 log2-fold change), compared to a 33% decrease in polyadenylated mRNA [s:017].
6. Only a small fraction of repression observed by ribosome profiling (11–16%) was attributable to reduced translational efficiency; at least 84% of the repression was attributable instead to decreased mRNA levels, a percentage somewhat greater than the ∼75% reported from array analyses of ectopic interactions [s:017].
7. Correlation between mRNA and ribosome-profiling changes was strong for messages with miR-155 sites, particularly for proteomics-supported targets (R² = 0.49 and 0.63, respectively), and any scatter resembling translational repression without mRNA destabilization strongly resembled the scatter observed in parallel analysis of genes without sites [s:019].
8. For highly expressed genes targeted in their 3′UTRs, downregulation at the mRNA and ribosome levels was observed along the length of the ORF, ruling out ribosome drop-off after translating a substantial fraction of the ORF as a major mechanism [s:021].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example where a gene has a measured mRNA-Seq log2-fold change of −0.50 (representing a 29% decrease in polyadenylated mRNA) and a measured RPF log2-fold change of −0.61 (representing a 34% decrease in ribosome footprints) [d:toy_check]. The translational efficiency change is computed as the residual: ΔTE = ΔRPF − ΔmRNA = −0.61 − (−0.50) = −0.11 log2-fold change, which corresponds to a 7% decrease in translational efficiency [d:toy_check]. The fraction of total repression attributable to mRNA destabilization is then ΔmRNA / ΔRPF = −0.50 / −0.61 ≈ 0.82, meaning approximately 82% of the repression comes from decreased mRNA levels [d:toy_check]. This mirrors the paper's finding that even proteomics-supported targets underwent only a 7% decrease in translational efficiency (−0.11 log2-fold change) compared to a 33% decrease in polyadenylated mRNA [s:017].

```python
# [d:toy_check]
import numpy as np

# Toy gene: miR-155 target with measured fold changes
delta_mRNA_log2 = -0.50   # log2-fold change in mRNA-Seq tags
delta_RPF_log2  = -0.61   # log2-fold change in RPFs

# Core identity from the paper: translational efficiency change
# ΔTE = ΔRPF − ΔmRNA (subtracting log2-fold changes)
delta_TE_log2 = delta_RPF_log2 - delta_mRNA_log2

# Verify translational efficiency change equals −0.11 log2-fold
assert np.isclose(delta_TE_log2, -0.11, atol=0.005), \
    f"ΔTE should be −0.11, got {delta_TE_log2}"

# Fraction of repression from mRNA destabilization
frac_mRNA = delta_mRNA_log2 / delta_RPF_log2

# Verify ~82% of repression is from mRNA destabilization
assert 0.80 < frac_mRNA < 0.85, \
    f"Fraction should be ~0.82, got {frac_mRNA}"

# Convert log2-fold changes to linear fold changes
linear_mRNA = 2**delta_mRNA_log2   # ≈ 0.707 (29% decrease)
linear_RPF  = 2**delta_RPF_log2    # ≈ 0.655 (34% decrease)
linear_TE   = 2**delta_TE_log2     # ≈ 0.926 (7% decrease)

# Verify linear TE decrease is ~7%
assert abs((1 - linear_TE) - 0.074) < 0.01, \
    f"Linear TE decrease should be ~7%, got {(1 - linear_TE)*100:.1f}%"
```

## 6. Verification & Where It Breaks
The conclusion that at least 84% of repression is attributable to decreased mRNA levels was verified across three independent experiments: ectopic miR-155 in HeLa cells, ectopic miR-1 in HeLa cells, and endogenous mir-223 knockout in mouse neutrophils [s:017]. The fraction attributable to decreased translational efficiency remained small when repeating the analysis using samples from 12 hours (rather than 32 hours) after introducing miR-155 or miR-1, ruling out the possibility that earlier time points would reveal translational repression as the primary mechanism [s:024]. The authors cannot rule out a few interactions for which there is substantial translational repression with little or no mRNA destabilization, but if these exist, they would be rare outliers [s:028]. One caveat is that transcripts that have lost their poly(A) tails might still be present but underrepresented in mRNA-Seq of poly(A)-selected mRNA; however, in the typical somatic cell, deadenylated transcripts are not translated and are instead rapidly decapped and/or degraded, making this consideration appropriate [s:025]. Another consideration is that if some fraction of polyadenylated mRNA was in a cellular compartment sequestered away from the compartment containing both miRNAs and ribosomes, preferential destabilization in the miRNA/ribosome compartment would lead to an observed decrease in translational efficiency without a need to invoke translational repression [s:027].
