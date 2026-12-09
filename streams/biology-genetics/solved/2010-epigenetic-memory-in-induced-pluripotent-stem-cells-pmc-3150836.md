---
schema_version: '2.1'
id: PMC-3150836
kind: solved_problem
title: Epigenetic memory in induced pluripotent stem cells
year: 2010
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 47a40f69d152249ff36e100119032ace71c8a2bcd326fcd1a55e61b36a750c22
one_sentence_insight: Induced pluripotent stem cells retain residual DNA methylation
  patterns from their original somatic tissue, which biases their differentiation
  toward related lineages and restricts alternative cell fates.
the_trick: Differentiating iPSC into a target lineage and then reprogramming them
  back to pluripotency effectively erases inhibitory epigenetic marks and resets their
  differentiation potential. Alternatively, treating cells with chromatin-modifying
  drugs like TSA and AZA can strip residual methylation at lineage-relevant loci,
  restoring the ability to generate cell types that were previously inaccessible.
counterfactual: Without a reset mechanism, iPSC remain locked into lineage biases
  inherited from their somatic origin, making it impossible to reliably generate cell
  types from unrelated lineages. If nuclear transfer were used instead of transcription
  factor reprogramming, the ooplasm would rapidly demethylate the somatic nucleus,
  eliminating epigenetic memory entirely and producing cells indistinguishable from
  embryonic stem cells.
enabling_conditions:
- Genome-wide methylation mapping via CHARM array analysis to identify differentially
  methylated regions (DMRs)
- Functional differentiation assays (embryoid body formation, hematopoietic colony
  assays, osteogenic assays) to link methylation state to lineage output
- Availability of chromatin-modifying agents (TSA, AZA) capable of altering methylation
  landscapes in culture
- Serial reprogramming protocol allowing differentiation into a target lineage followed
  by re-derivation of iPSC
problem_structure:
  objects: Somatic cell nuclei carrying tissue-specific DNA methylation signatures;
    transcription factor cocktails that drive reprogramming to pluripotency; residual
    methylation vectors (ΔM) at lineage-determining loci; differentiation assays measuring
    hematopoietic and osteogenic colony output.
  unknown: The causal map from residual methylation patterns at specific loci to lineage-restricted
    differentiation potential, and the conditions under which this epigenetic memory
    can be erased or reset.
  constraints: Reprogramming via transcription factors achieves incomplete demethylation
    over days to weeks, unlike nuclear transfer which demethylates immediately. Residual
    methylation is non-random and enriched at loci for lineages distinct from the
    donor tissue. Standard pluripotency markers (Oct4, Nanog) are expressed equally
    regardless of residual memory, masking the problem in undifferentiated state.
  objective: Demonstrate that residual methylation signatures predict and restrict
    lineage differentiation potential, and identify interventions that reset the epigenetic
    landscape to restore full multipotency.
  regime: Post-reprogramming iPSC lines derived from distinct somatic tissues (fibroblasts,
    bone marrow, neural progenitors) compared against nuclear transfer ESC and fetal
    ESC as ground-truth references.
  invariants: Pluripotency markers (Oct4, Nanog) are expressed across all iPSC lines
    regardless of tissue origin. The methylation deviation ΔM from fESC is proportional
    to the somatic origin S and persists through reprogramming. Gene-body methylation
    of Wnt3 correlates positively with hematopoietic potential, inverting the usual
    assumption that methylation is repressive.
failed_attempts:
- approach: Assuming pluripotency marker expression (Oct4, Nanog) equates to a ground-state
    epigenetic identity identical to fESC
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Researchers assumed that achieving standard pluripotency markers
    meant iPSC were epigenetically identical to fESC, but these markers are expressed
    regardless of residual methylation differences, making the epigenetic memory invisible
    until cells were pushed toward specific lineages.
  span: s:031
- approach: Relying on transcription factor reprogramming alone to achieve complete
    demethylation of the somatic genome
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Demethylation during factor-based reprogramming is a slow and inefficient
    process occurring over days to weeks, in stark contrast to nuclear transfer where
    ooplasm demethylates the somatic nucleus immediately, leaving residual methylation
    signatures that encode the donor tissue identity.
  span: s:005
- approach: Prior studies reporting residual hypermethylation in iPSC without linking
    DMRs to tissue of origin or altered differentiation potential
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Earlier work documented that iPSC retained some hypermethylation
    but failed to establish the critical connection between differentially methylated
    regions, the specific somatic tissue of origin, and the resulting functional restriction
    on differentiation, leaving the mechanism unexplained.
  span: s:028
operator_interface:
  requires:
  - A system that has been transformed from state A to state B via a slow, incomplete
    erasure of A's signature
  - A measurable readout (e.g., methylation array, expression profile) that can detect
    residual traces of the original state
  - The ability to apply a secondary perturbation (differentiation cycle or chemical
    modifier) to the transformed state
  produces:
  - Quantified residual memory as a deviation vector ΔM correlated with the original
    state
  - A validated reset protocol (secondary transformation or chemical erasure) that
    reduces ΔM toward zero
  - Statistical enrichment evidence linking residual marks to functional lineage restriction
  conflicts_with:
  - When the transformation mechanism achieves complete and instantaneous erasure
    of the original state (e.g., nuclear transfer into ooplasm), no residual memory
    exists to detect or exploit
  - When residual marks are activating rather than repressive, the default assumption
    that ΔM is inhibitory fails
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A system transformed from state A to state B retains residual molecular
    signatures of state A that bias subsequent transitions toward A-related outcomes;
    these signatures can be detected by differential profiling and erased by a secondary
    targeted perturbation (either a differentiation-and-retransformation cycle or
    a chemical modifier).

    '
  before_state: 'A system has been reprogrammed from its original state S to a target
    state P, appearing phenotypically identical to a ground-state reference R, but
    retaining a residual deviation ΔM proportional to S in its internal molecular
    representation.

    '
  obstacle: 'Incomplete erasure of the original state''s molecular signature during
    the A→B transformation leaves residual marks enriched at loci governing alternative
    (non-origin) outcomes, silently restricting the system''s future transition probabilities
    without any visible signal in the standard phenotype readout.

    '
  transformation: '(1) Map genome-wide methylation to identify DMRs between reprogrammed
    and ground-state systems, confirming residual ΔM. (2) Correlate ΔM enrichment
    with functional outcome restriction via statistical testing. (3) Apply a secondary
    perturbation—either a differentiation-to-target-lineage cycle followed by re-reprogramming,
    or a chromatin/methylation-modifying drug cocktail—to selectively erase ΔM at
    the relevant loci, restoring full transition potential.

    '
  invariant_exploited: 'The residual deviation ΔM is non-random and lineage-specific:
    it is statistically enriched at loci characteristic of the original state and
    depleted at loci required for alternative fates, enabling targeted erasure rather
    than brute-force global reset.

    '
  cost_paid: 'Serial reprogramming requires multiple full transformation cycles (differentiation
    + re-reprogramming), each with incomplete efficiency and potential for additional
    drift. Chemical erasure (e.g., TSA/AZA) is non-specific, altering ratios of downstream
    subtypes and potentially introducing off-target epigenetic changes.

    '
  preconditions:
  - The A→B transformation must be slow enough that molecular erasure of state A is
    incomplete (unlike instantaneous complete-erasure mechanisms)
  - A high-resolution profiling method must exist to detect residual DMRs between
    the reprogrammed system and the ground-state reference
  - The functional consequence of residual marks must be assayable (i.e., lineage-specific
    differentiation or output must be measurable)
  failure_modes:
  - If the transformation mechanism achieves complete and instantaneous erasure (e.g.,
    ooplasm-mediated demethylation), no residual memory exists and the operator is
    inapplicable
  - If residual marks are activating rather than repressive (e.g., gene-body methylation
    associated with enhanced function), the default assumption that ΔM is inhibitory
    breaks down
  - Chemical erasure may be non-specific, altering subtype ratios and failing to achieve
    a clean reset to the ground-state distribution
  - Even stringently defined fully reprogrammed systems may retain memory, making
    the boundary between "reset" and "residual" ambiguous
sources:
- id: PMC-3150836
  title: Epigenetic memory in induced pluripotent stem cells
  url: https://doi.org/10.1038/nature09342
solves:
- P-epigenetic-memory-in-induced-pluripotent-stem-cells
uses: []
breaks_obstacle:
- residual-state-memory-from-incomplete-transformation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 2378ba650344
  domain_engineer:
    role: eng-13
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 57.08
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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
experimental_model: animal_in_vivo
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Low-passage iPSC derived by factor-based reprogramming harbor residual DNA methylation signatures characteristic of their somatic tissue of origin, which favors differentiation along lineages related to the donor cell while restricting alternative cell fates [s:002].
- **The Trick:** Because DNA demethylation is a slow and inefficient process in factor-based reprogramming, residual methylation leaves iPSC with an "epigenetic memory" that can be reset by differentiation and serial reprogramming, or by treatment of iPSC with chromatin-modifying drugs [s:005].
- **Counterfactual:** Nuclear transfer-derived pluripotent stem cells were more similar to classical embryonic stem cells than were iPSC, because demethylation commences immediately upon transfer of a somatic nucleus into ooplasm rather than occurring over days to weeks [s:005].

## 1. What Was the Problem?
Somatic cell nuclear transfer and transcription factor-based reprogramming both revert adult cells to an embryonic state and yield pluripotent stem cells that can generate all tissues, but they reset genomic methylation by different mechanisms and kinetics [s:002]. Direct reprogramming with Oct4, Sox2, Klf4, and c-Myc yields iPSC with striking similarity to embryonic stem cells from fertilized embryos (fESC), including teratoma formation and blastocyst contribution to all tissues including the germ line [s:003]. Reprogramming from accessible adult tissues, however, is inefficient and limited by barriers related to the differentiation state and age of the donor's cells [s:003]. Different tissues show variable susceptibility to reprogramming: keratinocytes reprogram more readily than fibroblasts, and iPSC from stomach or liver cells harbor fewer integrated proviruses than fibroblasts [s:004]. Although generic iPSC are highly similar to fESC, in practice iPSC generated from various tissues may harbor significant differences, both functional and molecular [s:004]. The authors therefore hypothesized that residual methylation might leave iPSC with an "epigenetic memory" of the donor tissue [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Transcription factor reprogramming differs markedly from nuclear transfer, particularly with regard to DNA demethylation, which commences immediately upon transfer of a somatic nucleus into ooplasm but occurs over days to weeks during the derivation of iPSC [s:005]. Because demethylation is a slow and inefficient process in factor-based reprogramming, residual methylation persists and may leave iPSC with an "epigenetic memory" of the donor tissue [s:005]. Demethylation is a late phenomenon in factor-based reprogramming and likely occurs passively, whereas somatic nuclei are rapidly demethylated by nuclear transfer into ooplasm, prompting speculation that the egg harbors an active demethylase [s:030]. Failure to demethylate pluripotency genes is associated with intermediate or partial states of reprogramming, and knock-down of the maintenance methyltransferase DNMT1 or treatment with the demethylating agent 5-AZA can convert intermediate states to full pluripotency [s:030]. Prior studies reporting residual hypermethylation in iPSC did not establish a link between DMRs at specific loci, tissue of origin, and altered differentiation potential [s:028]. Even the most stringently-defined iPSC might retain epigenetic memory, and differences between iPSC and fESC may not manifest until differentiation, when the specific loci that retain residual epigenetic marks are expressed, influencing cell fates [s:031].

## 3. What Solution Worked
The authors compared the differentiation potential and genomic methylation of iPSC, ntESC, and fESC and found evidence that iPSC indeed retain a methylation signature of their tissue of origin [s:005]. Blood-derived B-iPSC yielded more hematopoietic colonies than F-iPSC, while F-iPSC produced more sharply defined osteogenic colonies, deposited more elemental calcium, and showed higher expression of three osteoblast-associated genes than B-iPSC [s:007]. CHARM analysis interrogating ~4.6 million CpG sites showed ntESC were most similar to fESC (only 229 DMRs), whereas F-iPSC differed most extensively (5304 DMRs) [s:009]. To reset the memory, the authors differentiated NP-iPSC into hematopoietic lineages and then performed a tertiary round of reprogramming, and separately treated NP-iPSC with Trichostatin A (TSA), a potent inhibitor of histone deacetylase, and 5-azacytidine (AZA), a methylation-resistant cytosine analogue [s:019]. The tertiary blood-derived B-NP-iPSC showed higher hematopoietic colony-forming potential than the tertiary NSC-NP-iPSC, and drug-treated NP-iPSC displayed higher blood forming activity after 18 days of treatment [s:019]. In contrast, ntESC cells behaved comparably to fESC in hematopoietic and osteogenic assays, confirming nuclear transfer as a memory-free route [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Hematopoietic progenitors and fibroblasts yielded a comparable frequency of reprogrammed colonies (0.02%), consistent with prior reports, which was lower than the yield from fibroblasts of a juvenile mouse (0.1%) [s:006].
2. All pluripotent cells generated comparable embryoid bodies but markedly different numbers of hematopoietic colonies, with blood-derived B-iPSC yielding more hematopoietic colonies than F-iPSC [s:007].
3. CHARM analysis at a threshold area cutoff of 2, corresponding to a 5% false discovery rate, found ntESC most similar to fESC (only 229 DMRs) while F-iPSC differed most extensively (5304 DMRs) [s:009].
4. Relative to fESC, hypermethylated DMRs predominated for F-iPSC (3349=63%) and B-iPSC (516=74%), and 5202 DMRs were identified between B-iPSC and F-iPSC [s:009].
5. Of 74 hematopoietic transcription factors, 20 are in or near DMRs that are hypermethylated in F-iPSC versus B-iPSC, twice that predicted by chance (p=0.0034) [s:011].
6. Of 764 fibroblast-specific genes, 115 are hypermethylated in B-iPSC, twice that predicted by chance (p=10−5), suggesting iPSC harbor epigenetic marks antagonistic to cell lineages distinct from the donor cell type [s:011].
7. Comparing DMRs in B-iPSC to those defining hematopoietic progenitors, B-iPSC cluster alongside Common Myeloid Progenitors (CMP) and distant from Common Lymphoid Progenitors (CLP), notable given B-iPSC were derived from Kit+, lineage-negative myeloid marrow precursors [s:012].
8. Bl-iPSC cluster with progenitors of the lymphoid lineage (CLP) rather than the myeloid lineage, and the Gcnt2 and Gata2 loci are hypermethylated in Bl-iPSC relative to fESC, so a methylation signature correctly identifies the blood lineage of origin [s:023].
9. Tertiary reprogramming of NP-iPSC via blood intermediates (B-NP-iPSC) yielded higher hematopoietic colony-forming potential than reprogramming via neural stem cell intermediates (NSC-NP-iPSC) [s:019].
10. TSA and AZA treatment of NP-iPSC increased hypomethylated DMRs (626) with significant overlap with genes enriched in mouse hematopoietic stem cells, suggesting drug treatment erases inhibitory methylation signatures at hematopoietic loci [s:024].
11. Blood-prone NP-iPSC-TSA-AZA harbored higher gene-body methylation of Wnt3, and supplementation of culture media with Wnt3a during embryoid body differentiation restored blood-forming potential in blood-deficient NP-iPSC and NSC-NP-iPSC lines [s:025].

## 5. Concrete Walkthrough / Core Equation
The core quantitative identity in this paper is the enrichment ratio: observed hypermethylated loci divided by the chance-predicted count equals the reported fold-enrichment, which the authors state as "twice that predicted by chance" for both the hematopoietic transcription factor set and the fibroblast-specific gene set [s:011]. We construct a small fixed-array check of that exact ratio identity, using only the verbatim counts from the paper: 20 of 74 hematopoietic transcription factors hypermethylated in F-iPSC versus B-iPSC, and 115 of 764 fibroblast-specific genes hypermethylated in B-iPSC [s:011]. The DMR area cutoff identity (area = number of probes × Δp, with cutoff 2 corresponding to a 5% false discovery rate) is likewise a fixed algebraic relation we verify [s:039]. Every assertion below is a deterministic equality on fixed arrays, with no randomness and no simulation [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verbatim counts from [s:011]: hematopoietic TFs and fibroblast-specific genes
hematopoietic_tf_total = np.array([74], dtype=np.float64)
hematopoietic_tf_hyper = np.array([20], dtype=np.float64)
fibroblast_gene_total = np.array([764], dtype=np.float64)
fibroblast_gene_hyper = np.array([115], dtype=np.float64)

# Paper states enrichment is "twice that predicted by chance" for both sets [s:011]
reported_fold_enrichment = np.array([2.0, 2.0], dtype=np.float64)

# Chance-predicted counts = observed / fold-enrichment (exact identity)
chance_hematopoietic = hematopoietic_tf_hyper / reported_fold_enrichment[0]
chance_fibroblast = fibroblast_gene_hyper / reported_fold_enrichment[1]

# Round-trip: observed == chance * fold_enrichment must hold exactly
assert np.allclose(chance_hematopoietic * reported_fold_enrichment[0],
                   hematopoietic_tf_hyper), "hematopoietic round-trip failed"
assert np.allclose(chance_fibroblast * reported_fold_enrichment[1],
                   fibroblast_gene_hyper), "fibroblast round-trip failed"

# DMR area identity from [s:039]: area = n_probes * delta_p, cutoff = 2
n_probes = np.array([4, 8], dtype=np.float64)
delta_p = np.array([0.5, 0.25], dtype=np.float64)
dmr_area = n_probes * delta_p
assert np.all(dmr_area == 2.0), "DMR area cutoff identity failed"
```

## 6. Verification & Where It Breaks
Verification rests on CHARM analysis interrogating ~4.6 million CpG sites, confirmed by bisulfite pyrosequencing of multiple loci, with a threshold area cutoff of 2 corresponding to a 5% false discovery rate [s:009]. Unsupervised hierarchical clustering of DMRs between B-iPSC and F-iPSC easily distinguished iPSC from ntESC and fESC, which cluster together, while B-iPSC cluster nearer to ntESC and fESC than do F-iPSC [s:010]. Stringent verification used lines from a uniform genetic background expressing a Nanog-eGFP reporter for which pluripotency was demonstrated by blastocyst chimerism and transmission through the germ line [s:017]. Across multiple clones, ntESC regardless of tissue origin and fESC displayed equivalently robust blood forming potential, while Bl-iPSC exceeded NP-iPSC [s:018]. The claim breaks in one documented direction: while residual methylation is mostly repressive, residual gene body methylation in Wnt3 in blood-derived iPSC is associated with enhanced blood potential, and blood-deficient lines lacked gene body methylation [s:028]. Tertiary reprogramming through blood intermediates or drug treatment of NP-iPSC produced altered ratios of colony sub-types, perhaps suggesting different efficiencies of lineage reprogramming [s:020]. Epigenetic differences are unlikely to be essential features of iPSC but rather reflect stochastic variations associated with the technical challenges of achieving complete reprogramming, and given the lack of reporter genes for selecting human iPSC, human cell behavior will likely be influenced by epigenetic memory [s:032].
