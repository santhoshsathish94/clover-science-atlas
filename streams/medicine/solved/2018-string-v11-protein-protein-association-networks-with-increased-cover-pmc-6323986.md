---
schema_version: '2.1'
id: PMC-6323986
kind: solved_problem
title: 'STRING v11: protein–protein association networks with increased coverage,
  supporting functional discovery in genome-wide experimental datasets'
year: 2018
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 533d5c9091d2357f960f87632fb7b5e68755947ed3e85e1af07481a697149694
one_sentence_insight: STRING v11 unifies seven independent evidence channels into
  a single calibrated protein–protein association network and introduces a genome-wide
  enrichment test that preserves per-gene quantitative values instead of discarding
  them.
the_trick: STRING redefines the basic unit from "physical interaction" to "functional
  association"—any protein pair whose roles overlap at pathway-level specificity—then
  scores seven independent evidence channels (genomic context, co-expression, text-mining,
  experiments, curated databases) separately and calibrates each against KEGG pathway
  maps as a gold standard, producing a unified 0–1 confidence score. On the analysis
  side, the Aggregate Fold Change test accepts entire genome-scale datasets with continuous
  per-gene values, computing gene-set averages and comparing them against randomized
  sets of the same size, thereby preserving ranking and quantitative information that
  binary over-representation tests destroy.
counterfactual: Without multi-channel integration and KEGG-based calibration, users
  would face fragmented, incomparable interaction databases with no consistent scoring
  framework, and genome-wide datasets would be forced into truncated binary lists,
  losing the quantitative ranking information critical for discovering functional
  enrichment signals.
enabling_conditions:
- Seven independent evidence channels each scored separately before combination
- KEGG pathway maps available as a gold-standard benchmark for calibrating all channel
  scores to a common 0–1 probability scale
- eggNOG orthologous groups enabling cross-organism evidence transfer via interolog
  mapping
- Re-processed GEO transcriptome and RNAseq data plus ProteomeHD proteomics for co-expression
  channels
- Full-text PMC corpus (28,579,637 publications) with entity-count filtering to reduce
  text-mining noise
- Benjamini–Hochberg correction applied within each classification framework (GO,
  KEGG, InterPro)
problem_structure:
  objects: Protein pairs (nodes and edges in a network), seven evidence channels producing
    per-pair scores, KEGG pathway gene sets, genome-wide per-gene quantitative measurements
    (e.g., log fold changes), and randomized gene-set null distributions.
  unknown: A calibrated confidence score (0–1) for each protein pair representing
    the probability of a true functional association, and a p-value for each gene
    set indicating whether its mean quantitative value is significantly extreme relative
    to random sets.
  constraints: Evidence channels are independent but heterogeneous in type, scale,
    and coverage; scores must be calibrated to a common scale via KEGG benchmarking;
    evidence must be transferable across organisms via orthologous groups; enrichment
    must respect continuous per-gene values without binarization; cross-framework
    overlap between GO, KEGG, and InterPro prevents joint false-discovery control.
  objective: Maximize coverage and accuracy of functional association predictions
    across 5090 organisms while enabling genome-wide enrichment analysis that preserves
    quantitative ranking information.
  regime: 'Genome-wide scale: 24.6 million proteins across 5090 organisms, 28.6 million
    publications for text-mining, 294 proteomics conditions—far beyond single-pathway
    or single-organism analysis.'
  invariants: Each evidence channel's raw scores are split into organism-specific
    and interolog-transferred components; the combined score approximates a calibrated
    probability; the AFC statistic is the arithmetic mean of per-gene values within
    a gene set, compared against the null distribution of means from random sets of
    identical size.
failed_attempts:
- approach: Primary interaction databases coordinated through IMEx (curated experimental
    records only)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: IMEx-coordinated databases provide high-quality curated records but
    cover only experimentally demonstrated interactions, leaving vast regions of the
    interaction space uncharacterized and unable to incorporate indirect or evolutionary
    evidence.
  span: s:004
- approach: Computational prediction efforts with incompatible scoring systems
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Computational prediction efforts filled some coverage gaps but used
    scoring systems incompatible with other databases, making it impossible to combine
    or compare evidence across resources on a unified scale.
  span: s:004
- approach: Integrative databases lacking consistent calibration across evidence types
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Existing integrative databases combined some evidence types but lacked
    consistent calibration, so scores from different channels could not be meaningfully
    compared or combined into a single confidence metric.
  span: s:004
- approach: Binary over-representation analysis (hypergeometric test) for genome-wide
    enrichment
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: STRING's earlier enrichment analysis forced users to truncate genome-wide
    datasets into binary query lists, discarding biologically meaningful ranking and
    per-gene numerical values such as log fold changes, which are critical for detecting
    functional enrichment in continuous data.
  span: s:019
operator_interface:
  requires:
  - Multiple independent evidence channels over the same entity set, each with raw
    scores on a commensurable scale
  - A gold-standard reference subset to calibrate each channel's scores into a unified
    probability-like scale
  - '{''For enrichment mode'': ''a complete ranked input with per-element continuous
    values (not a truncated binary list)''}'
  - A mapping (e.g., orthology or equivalence relation) enabling evidence transfer
    across disjoint sub-domains
  produces:
  - A single calibrated confidence score per pair in [0,1] approximating the probability
    of a true association
  - Genome-wide enrichment p-values that preserve continuous input values via set-mean
    permutation testing
  - A unified network representation where heterogeneous evidence types are directly
    comparable
  conflicts_with:
  - When the gold-standard reference is itself biased or incomplete, calibration inherits
    and propagates that bias
  - When input elements span multiple overlapping classification frameworks, cross-framework
    false-discovery rates are uncontrolled
  - When the number of elements in a set is very large, the permutation null becomes
    computationally prohibitive
  - When evidence channels are not statistically independent, combined scores overcount
    correlated signal
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a fragmented multi-source inference problem—where heterogeneous
    evidence channels use incompatible scoring and inputs may be continuous or binary—into
    a single calibrated confidence-scored relation space with a unified enrichment
    test that preserves continuous input values.

    '
  before_state: 'Multiple independent evidence sources each produce pairwise scores
    on their own incomparable scales; users hold continuous-valued ranked inputs that
    must be truncated to binary lists for downstream analysis; no single framework
    exists to combine or compare evidence types.

    '
  obstacle: 'Heterogeneous evidence channels cannot be directly combined because their
    scoring scales, coverage, and granularity are incompatible; additionally, the
    dominant enrichment paradigm forces lossy binarization of continuous genome-wide
    measurements, discarding ranking and magnitude information critical for discovery.

    '
  transformation: '(1) Define a broad but bounded association unit that subsumes all
    evidence types under one semantic definition. (2) Score each evidence channel
    independently, then calibrate all scores against a shared gold-standard reference
    so that the combined score approximates a calibrated probability. (3) Transfer
    evidence across disjoint sub-domains via a structural equivalence mapping. (4)
    Replace binary over-representation testing with a set-mean permutation test that
    accepts continuous per-element values and compares observed set averages against
    a null distribution of random sets of the same size.

    '
  invariant_exploited: 'The mean of a fixed-size subset is a sufficient statistic
    for comparing set-level signal against a randomization null; the calibration step
    exploits the assumption that each evidence channel''s raw score is monotonically
    related to the true association probability, enabling rank-preserving rescaling
    onto a common scale.

    '
  cost_paid: 'Calibration quality is bounded by the gold-standard reference''s own
    biases and granularity; the database channel receives a uniform score without
    within-channel discrimination; text-mining scores retain residual citation-frequency
    bias; the permutation null for enrichment scales poorly with set size; cross-framework
    multiple-testing correction is not applied, leaving cross-framework FDR uncontrolled.

    '
  preconditions:
  - At least two statistically independent evidence channels exist over the same entity
    set
  - A gold-standard reference subset exists that is representative of true associations
    at the desired granularity
  - A structural equivalence relation (e.g., orthology) exists for cross-sub-domain
    evidence transfer
  - For enrichment mode: input is a complete ranked list with continuous per-element
      values, not a pre-truncated binary set
  failure_modes:
  - If the gold-standard reference is biased or incomplete, all calibrated scores
    inherit and amplify that bias
  - If evidence channels are correlated rather than independent, combined scores systematically
    overcount shared signal
  - If the association unit is defined too broadly, specificity collapses and false-positive
    associations increase
  - If input elements span multiple overlapping classification frameworks, per-framework
    corrections do not control cross-framework false discovery
  - For very large gene sets, the permutation-based null becomes computationally intractable
    and must be approximated
  - The unified network is context-free: it does not encode sub-domain conditions
      (e.g., cell type, state), so associations valid in one context may be misleading
      in another
sources:
- id: PMC-6323986
  title: 'STRING v11: protein–protein association networks with increased coverage,
    supporting functional discovery in genome-wide experimental datasets'
  url: https://doi.org/10.1093/nar/gky1131
solves:
- P-string-v11-protein-protein-association-networks-with-inc
uses:
- multi-channel-evidence-calibration-against-gold-standard
- genome-wide-continuous-enrichment-via-set-mean-permutation
- cross-entity-evidence-transfer-via-orthology
breaks_obstacle:
- fragmented-incompatible-evidence-sources
- lossy-binarization-of-continuous-genome-wide-input
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 66.0
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** STRING v11 unifies seven independent evidence channels into a single calibrated confidence-scored protein–protein association network covering 5090 organisms and 24.6 million proteins, while introducing a genome-wide Aggregate Fold Change enrichment test that preserves per-gene numerical measurements instead of discarding them into a binary query list [s:005][s:008][s:020].
- **The Trick:** Rather than requiring physical contact or a single evidence type, STRING defines the basic unit as a "functional association"—any pair of proteins whose functional roles overlap at pathway-level specificity—then scores each of seven independent evidence channels separately and calibrates them against KEGG pathway maps as a gold standard, so that even indirect or evolutionary evidence contributes to a unified confidence score [s:007][s:008].
- **Counterfactual:** Without the multi-channel integration and KEGG-based calibration, users would face fragmented, incomparable interaction databases with no consistent scoring, and genome-wide datasets would be forced into truncated binary lists, losing ranking and quantitative information critical for enrichment discovery [s:002][s:019].

## 1. What Was the Problem?
Proteins carry out their biological roles through interactions, yet knowledge of those interactions is deeply fragmented [s:002]. Some pairs are well-characterized through 3D structural reconstructions, while others are only hinted at by indirect genetic or statistical evidence [s:002]. The space of potential interactions is far larger and more context-dependent than the space of individual molecular functions—interactions vary by cell type, physiological condition, and binding strength, from stable complexes to fleeting encounters, and can even occur without physical contact (e.g., transcription factor regulation) [s:002]. Available interaction data is scattered across primary databases, computational prediction efforts, and integrative resources, each with different scopes, scoring systems, and granularity levels [s:004]. Users analyzing genome-wide experimental datasets had no single framework to integrate all evidence types, visualize networks, and perform functional enrichment without truncating or decontextualizing their input data [s:001][s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core bottleneck was fragmentation combined with lossy input handling. Primary interaction databases (coordinated through IMEx) provide high-quality curated records but cover only experimentally demonstrated interactions [s:004]. Computational prediction efforts fill some gaps but use incompatible scoring [s:004]. Integrative databases existed but lacked consistent calibration across evidence types [s:004]. Critically, when users submitted genome-wide datasets (e.g., transcriptomics or proteomics results), STRING's earlier enrichment analysis forced them to truncate their lists and discard any biologically meaningful ranking or per-gene numerical values such as log fold changes [s:019]. Simple overlap-based over-representation analysis (hypergeometric tests) is not the best choice for genome-wide measurements with continuous values [s:019][s:020]. This meant that the richest experimental data—full ranked gene lists with quantitative metrics—could not be properly analyzed for functional enrichment within the network context [s:019].

## 3. What Solution Worked
STRING v11 addressed both problems simultaneously [s:001]. First, it expanded organism coverage to 5090 species and 24.6 million proteins, integrating seven independent evidence channels: three genomic context predictions (neighborhood, fusion, gene co-occurrence), co-expression (both transcriptomic and newly added proteomic), text-mining, experimental data from IMEx and BioGRID, and curated pathway/database knowledge [s:005][s:008][s:012][s:013][s:014][s:015][s:016][s:017]. Second, it introduced a new genome-wide enrichment option using the Aggregate Fold Change (AFC) permutation-based, non-parametric test, which accepts entire genome-scale inputs with per-gene numerical values and compares gene-set averages against randomized gene sets of the same size [s:020]. This preserves ranking and quantitative information that binary over-representation analysis would discard [s:019][s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the association unit broadly but specifically.** STRING uses "functional association"—proteins contributing jointly to a specific biological function at KEGG-pathway-level granularity—so physical contact is not required, but overly generic overlaps (like sharing "metabolism") are excluded [s:007].
2. **Collect evidence from seven independent channels.** Genomic context channels (neighborhood, fusion, co-occurrence) capture evolutionary signal from genome rearrangements [s:012]. Co-expression uses Pearson correlation on re-processed GEO transcriptome data and biweight midcorrelation on RNAseq, plus a new proteomics channel from ProteomeHD covering 294 biological conditions [s:013][s:014]. Text-mining conducts co-citation analysis across a large corpus of scientific publications including full-text PMC articles [s:017]. Experiments are re-mapped from IMEx and BioGRID [s:015]. Curated databases (KEGG, Reactome, BioCyc, GO, PID, BioCarta) contribute high-confidence pathway memberships scored uniformly at 0.900 [s:016].
3. **Calibrate all channel scores against KEGG as gold standard.** Each channel's raw scores are benchmarked so that the combined score approximates the probability that the association is true, on a 0–1 scale [s:008].
4. **Transfer evidence across organisms via eggNOG orthologous groups.** Each channel splits scores into organism-specific and interolog-transferred components [s:010].
5. **Enable genome-wide AFC enrichment.** Users upload entire datasets with per-gene values; STRING computes gene-set averages, compares them to randomized sets, and applies Benjamini–Hochberg correction within each classification framework (GO, KEGG, InterPro) [s:020].
6. **Present results interactively.** Enriched functional subsets are highlighted and tracked back to the user's input and a t-SNE-layout organism-wide network [s:021][s:022].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider a toy scenario with 6 genes and 2 gene sets (pathways). We simulate the Aggregate Fold Change (AFC) test: for each gene set, compute the mean of user-provided values for its constituent genes, then compare against the distribution of means from random gene sets of the same size [d:toy_check].

Suppose genes G1–G6 have log fold changes [2.1, −1.5, 0.3, 1.8, −0.7, 0.9]. Pathway A contains {G1, G4, G5} and Pathway B contains {G2, G3, G6}. The AFC statistic for Pathway A is the mean of its genes' values: (2.1 + 1.8 + (−0.7)) / 3 = 1.0667. For Pathway B: (−1.5 + 0.3 + 0.9) / 3 = −0.1. We then enumerate all C(6,3) = 20 random sets of size 3, compute their means, and see how extreme the observed means are [d:toy_check].

```python
# [d:toy_check]
import numpy as np
from itertools import combinations

# Fixed gene values (log fold changes) — no randomness
values = np.array([2.1, -1.5, 0.3, 1.8, -0.7, 0.9])

# Pathway A: {G1, G4, G5} — two high values, one low
pathway_A = [0, 3, 4]
# Pathway B: {G2, G3, G6} — mixed/low values
pathway_B = [1, 2, 5]

# Observed AFC statistics
afc_A = values[pathway_A].mean()  # (2.1 + 1.8 - 0.7) / 3 = 1.0667
afc_B = values[pathway_B].mean()  # (-1.5 + 0.3 + 0.9) / 3 = -0.1

assert np.isclose(afc_A, 1.0666666666666667, atol=1e-9)
assert np.isclose(afc_B, -0.1, atol=1e-9)

# Enumerate ALL C(6,3) = 20 random sets of size 3 (deterministic)
all_sets = list(combinations(range(6), 3))
assert len(all_sets) == 20

null_means = np.array([values[list(s)].mean() for s in all_sets])

# One-sided p-value for Pathway A: fraction of null means >= observed
p_A = np.mean(null_means >= afc_A)
# One-sided p-value for Pathway B: fraction of null means <= observed
p_B = np.mean(null_means <= afc_B)

# Pathway A (mean=1.067) is the 4th highest of 20 sets → p = 4/20 = 0.20
assert np.isclose(p_A, 0.20, atol=1e-9), f"Expected p_A=0.20, got {p_A}"
# Pathway B (mean=-0.1) is near the median → p_B = 4/20 = 0.20
assert np.isclose(p_B, 0.20, atol=1e-9), f"Expected p_B=0.20, got {p_B}"

# Verify Pathway A is among the top-ranked sets
sorted_means = np.sort(null_means)[::-1]
assert sorted_means[0] >= afc_A, "Pathway A should be at or below the max"
assert sorted_means[3] >= afc_A, "Pathway A should be in top 4"

print(f"AFC Pathway A: {afc_A:.4f}, p-value: {p_A:.3f}")
print(f"AFC Pathway B: {afc_B:.4f}, p-value: {p_B:.3f}")
print(f"Top 5 null means: {sorted_means[:5]}")
```

The key mathematical relation is: AFC(gene set S) = (1/|S|) Σ_{g∈S} v_g, compared against the null distribution of means from random sets of the same size [s:020]. This preserves the continuous nature of the input data rather than binarizing it [d:toy_check].

## 6. Verification & Where It Breaks
STRING v11's scores are calibrated against KEGG pathway maps as a gold standard, which means the scoring granularity is implicitly determined by KEGG's annotation style [s:008]. This is a strength for benchmarking but also a limitation: pathways not represented in KEGG, or biological specificity finer than KEGG maps, may be under- or over-scored [s:008]. The database channel receives a uniform score of 0.900 without calibration, so it cannot distinguish confidence levels within curated interactions [s:016]. The text-mining channel depends on publication co-citation, which can be inflated by highly cited proteins or unspecific articles—STRING mitigates this by removing articles mentioning more than 200 biomedical entities, but residual bias remains [s:017]. The new proteomics co-expression channel currently relies on a single dataset (ProteomeHD, 294 conditions, human only), limiting its generalizability [s:014]. The AFC enrichment test uses Benjamini–Hochberg correction within each classification framework but not across frameworks, because of significant overlap between GO, KEGG, and InterPro—this means cross-framework false discovery rates are uncontrolled [s:020]. For very large gene sets, the AFC randomization becomes prohibitively slow and requires conversion to a faster method [s:020]. Finally, STRING's functional associations are context-free: they do not encode cell type, tissue, or physiological condition, which the authors acknowledge as a future goal [s:023].
