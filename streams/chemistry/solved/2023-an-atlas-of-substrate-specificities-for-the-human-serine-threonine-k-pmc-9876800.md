---
schema_version: '2.1'
id: PMC-9876800
kind: solved_problem
title: An atlas of substrate specificities for the human serine/threonine kinome
year: 2023
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 6673da71033e222d779501c1f993bfb964ef042cca25414cae02659209232c5c
one_sentence_insight: Human Ser/Thr kinase substrate specificity is driven more by
  strong avoidance of specific residues than by positive preferences alone.
the_trick: Positional scanning peptide arrays systematically substitute 22 amino acids
  at nine positions around a central phospho-acceptor site, enabling simultaneous
  high-throughput profiling of 303 kinases to build position-specific scoring matrices.
  The resulting kinome-wide PSSM dataset captures both positive preferences and negative
  selectivity, allowing computational ranking of tens of thousands of phosphosites
  against every kinase motif.
counterfactual: Without comprehensive negative selectivity data across the full kinome,
  accurate kinase-substrate assignment fails because fidelity in signalling requires
  knowing which residues non-cognate kinases disfavoured when competing for the same
  substrate pool. Computational annotation of unassigned phosphosites would remain
  blind to competitive substrate binding dynamics.
enabling_conditions:
- Purified recombinant kinase preparations enabling in vitro phosphorylation assays
- Combinatorial peptide library covering 22 amino acids at 9 positions around a Ser/Thr
  acceptor
- Position-specific scoring matrices quantifying both positive and negative residue
  selectivity
- Hierarchical clustering framework to compare motif similarity across kinases
- Large phosphoproteomic datasets (89,752+ sites) available for computational annotation
problem_structure:
  objects: 303 human Ser/Thr kinases, each characterized by a position-specific scoring
    matrix (PSSM) over 9 flanking positions around a phospho-acceptor site, with 22
    amino acid identities scored per position.
  unknown: The substrate specificity map—i.e., which of the 303 kinases phosphorylates
    each of 89,752+ known Ser/Thr phosphosites—and the full PSSM for every kinome
    member.
  constraints: Each kinase recognizes residues at multiple positions surrounding the
    phospho-acceptor; negative selectivity (active avoidance of certain residues)
    is as informative as positive preference; first-order positional independence
    is assumed (no interpositional contacts captured).
  objective: Construct complete kinome-wide PSSMs and use them to computationally
    rank all known phosphosites against every kinase, maximizing coverage of sites
    with at least one favourable kinase match.
  regime: Whole-kinome scale (~300 kinases × ~90,000 phosphosites × 9 positions ×
    22 amino acids), operating in the regime where combinatorial coverage of kinase-substrate
    pairs exceeds what individual biochemical studies can address.
  invariants: The central phospho-acceptor position contains equivalent Ser and Thr;
    the same 22-amino-acid alphabet is substituted uniformly at all nine positions;
    PSSM scores are additive across positions (first-order approximation).
failed_attempts:
- approach: Combinatorial peptide library screening applied to individual kinases
    one at a time
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Previous combinatorial peptide library methods had only been applied
    to a subset of the kinome, leaving the majority of ~300 human Ser/Thr kinases
    without substrate specificity data, which made kinome-wide computational annotation
    impossible.
  span: s:005
- approach: Reliance on published kinase-substrate relationships from targeted biochemical
    studies
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The majority of published kinase-substrate relationships involved
    a relatively small number of well-studied kinases, while few substrates had been
    identified for most kinases, leaving over 96% of known phosphosites unannotated.
  span: s:004
- approach: Computational annotation of phosphosites without negative selectivity
    data from competing kinases
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Accurate identification of kinase-substrate relationships requires
    comprehensive knowledge of phosphorylation motifs not only for the kinase of interest
    but also for all other kinases competing for the same substrate pool; without
    this competitive context, assignments are confounded.
  span: s:027
operator_interface:
  requires:
  - A finite enumerable set of interacting entities (size N) each capable of responding
    to a combinatorial perturbation library
  - A central variable position around which N-1 flanking positions can be systematically
    varied
  - Quantitative readout per entity per perturbation enabling scoring-matrix construction
  produces:
  - Position-specific scoring matrices for all N entities covering the full entity
    space
  - A ranking function that maps any observed substrate/site to its most likely cognate
    entity
  - Hierarchical clustering of entities by functional similarity derived from interaction
    profiles
  conflicts_with:
  - When interpositional cooperative contacts (non-additive effects) dominate specificity,
    first-order additive scoring fails
  - When entity identity is determined by spatial co-localization or scaffolding rather
    than sequence/structural complementarity
  - When the substrate pool is so degenerate that ~1/3 of sites lack unique discriminating
    features
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Systematically vary each of K positions around a central reactive
    site across all M possible residue types for N entities, construct per-entity
    scoring matrices from the resulting quantitative readouts, then reduce the assignment
    problem (which entity acts on which substrate) to a ranking problem solvable by
    scoring each substrate against all N matrices and exploiting negative selectivity
    to disambiguate.

    '
  before_state: 'A large set of N interacting entities and a large set of M potential
    substrates/sites, where fewer than 5% of entity–substrate pairs are known. Each
    entity has a partially characterized specificity profile covering only a small
    fraction of positions and residue types. No comprehensive negative selectivity
    data exists for the majority of entities.

    '
  obstacle: 'The combinatorial explosion of entity × substrate pairs (N × M) makes
    exhaustive pairwise testing infeasible, and existing partial specificity data
    for a minority of entities cannot disambiguate competitive binding because accurate
    assignment requires knowing which residues are actively disfavoured by all competing
    entities, not merely which residues are preferred by a single entity.

    '
  transformation: '(1) Design a combinatorial perturbation library that independently
    substitutes M residue types at K flanking positions around a central reactive
    site. (2) Profile all N entities against this library in parallel to obtain quantitative
    interaction scores. (3) Convert scores into position-specific scoring matrices
    (PSSMs) per entity. (4) Cluster entities by PSSM similarity. (5) Reduce the assignment
    problem to: for each substrate, score against all N PSSMs and rank; negative selectivity
    scores (strong avoidance of specific residues) dominate the ranking, enabling
    disambiguation even when positive preferences are shared.

    '
  invariant_exploited: 'Additive decomposition of positional contributions: the total
    interaction score between an entity and a substrate is approximated as the sum
    of independent per-position scores, allowing a K × M scoring matrix per entity
    to predict specificity for arbitrary substrates without measuring every pairwise
    interaction.

    '
  cost_paid: 'N parallel profiling experiments (one per entity) against a shared library
    of M^K composite probes; first-order additivity assumption ignores interpositional
    cooperative contacts; cannot distinguish positional selection of the central reactive
    residue from direct modification of neighbouring residues; approximately one-third
    of substrates remain ambiguously assigned due to degeneracy in sequence-discriminating
    features.

    '
  preconditions:
  - The N entities must be individually isolable/purifiable and catalytically active
    in vitro
  - The interaction readout must be quantitative and high-throughput compatible across
    all N entities
  - Specificity must be approximately decomposable into independent positional contributions
    (first-order additivity)
  - The central reactive site must be chemically uniform (e.g., equivalent Ser/Thr
    mixture) to avoid confounding positional vs. residue-type selection
  failure_modes:
  - When specificity is dominated by non-additive interpositional contacts (e.g.,
    cooperative docking interactions), first-order PSSMs misrank substrates
  - When entity assignment depends on spatial co-localization, scaffolding, or compartmentalization
    rather than sequence complementarity, ~1/3 of substrates lack unique discriminating
    features and remain unassigned
  - When the substrate pool is highly degenerate (many sites match optimal motifs
    for many entities), negative selectivity alone cannot resolve unique assignments
    without additional biological context
sources:
- id: PMC-9876800
  title: An atlas of substrate specificities for the human serine/threonine kinome
  url: https://doi.org/10.1038/s41586-022-05575-3
solves:
- P-an-atlas-of-substrate-specificities-for-the-human-serine
uses:
- systematic-combinatorial-substitution-profiling
- position-specific-scoring-matrix-construction
- hierarchical-motif-clustering
- kinome-wide-computational-ranking
breaks_obstacle:
- incomplete-motif-coverage-across-entity-space
- negative-selectivity-blindness-in-annotation
depends_on: []
combines_with:
- W3001897055
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 48.85
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The substrate specificity of the human Ser/Thr kinome is substantially more diverse than expected and is driven extensively by negative selectivity—strong avoidance of specific residues rather than only positive preference [s:003].
- **The Trick:** Positional scanning peptide arrays (PSPA) systematically substitute 22 amino acids at nine positions surrounding a central phospho-acceptor site, enabling high-throughput profiling of 303 kinases simultaneously to build position-specific scoring matrices (PSSMs) [s:007].
- **Counterfactual:** Without comprehensive negative selectivity data for all kinases, accurate identification of kinase–substrate relationships would fail because fidelity in kinase signalling requires knowing which residues are disfavoured by non-cognate kinases competing for the same substrate pool [s:027].

## 1. What Was the Problem?
Protein phosphorylation controls nearly every aspect of eukaryotic cellular function, yet for the vast majority of the 90,000+ identified Ser/Thr phosphorylation sites, it is unknown which of the 300+ human Ser/Thr kinases are responsible [s:002]. Mass-spectrometry-based phosphoproteomics has collectively reported over 200,000 Ser and Thr phosphorylation sites on human proteins, but specific kinases have been reported for less than 4% of these sites [s:004]. This lack of knowledge limits interpretation of large phosphoproteomic datasets and understanding of cellular phosphorylation networks [s:004]. Well-studied kinases are known to recognize specific amino acid residues at multiple positions surrounding the phosphorylation site, but phosphorylation-site sequence motifs are known for only a subset of the human kinome [s:005]. The problem was comprehensively mapping substrate specificity across the entire human Ser/Thr kinome to enable computational annotation of unassigned phosphosites.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous combinatorial peptide library screening methods enabled rapid determination of specificity for individual kinases, but these had only been applied to a subset of the kinome [s:005]. The majority of kinase–substrate relationships published involved a relatively small number of well-studied protein kinases, while few substrates had been identified for most of the approximately 300 human Ser/Thr kinases [s:004]. Without comprehensive motif data, computational annotation of phosphoproteomes could not account for competitive substrate binding across the full kinome. Critically, accurate identification of kinase–substrate relationships requires comprehensive knowledge of phosphorylation motifs not only for an individual kinase of interest, but also for all other kinases that might compete for the same substrate pool [s:027]. The bottleneck was both experimental (profiling 303 kinases) and analytical (integrating negative selectivity data across the entire kinome).

## 3. What Solution Worked
The researchers performed positional scanning peptide array (PSPA) analysis using a combinatorial peptide library that systematically substitutes each of 22 amino acids (20 natural amino acids plus phosphorylated Thr and phosphorylated Tyr) at nine positions surrounding a central phospho-acceptor position containing equivalent amounts of Ser and Thr [s:007]. Using purified recombinant kinase preparations, they successfully obtained phosphorylation-site motifs for 303 Ser/Thr kinases, covering every branch of the human Ser/Thr kinase family tree [s:007]. Position-specific scoring matrices (PSSMs) derived from quantified PSPA data were analysed by hierarchical clustering to compare kinase substrate motifs across the kinome [s:009]. This kinome-wide dataset was then used to computationally rank 89,752 phosphorylation sites against each Ser/Thr kinase motif, with approximately 99% of sites ranking favourably for at least one profiled kinase [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Systematic peptide library design:** A combinatorial peptide library systematically substitutes each of 22 amino acids at nine positions surrounding a central phospho-acceptor position containing equivalent amounts of Ser and Thr [s:007].
2. **High-throughput kinase profiling:** Using purified recombinant kinase preparations, phosphorylation-site motifs were obtained for 303 Ser/Thr kinases, covering more than 84% of those predicted to be active in humans [s:002][s:007].
3. **PSSM construction and clustering:** Position-specific scoring matrices derived from quantified PSPA data were analysed by hierarchical clustering, revealing that kinases sharing substantial sequence identity displayed high similarity in optimal substrate motifs, but many cases showed convergence of distantly related kinases to similar motifs [s:009].
4. **Negative selectivity dominance:** Strong negative selection against either positively or negatively charged residues at distinct positions within motifs dominated clustering, suggesting electrostatic filtering strongly influences kinase substrate selection throughout the kinome [s:011].
5. **Phosphoproteome annotation:** The kinome-wide dataset computationally ranked 89,752 phosphorylation sites against each kinase motif, with approximately 99% ranking favourably for at least one kinase [s:016].
6. **Validation on known relationships:** Motif predictions successfully identified numerous prominently studied kinase–substrate relationships, such as PHKG1 and PHKG2 emerging as top hits for phosphorylating Ser15 of glycogen phosphorylase [s:017].
7. **Perturbation analysis:** Kinase motifs significantly enriched or depleted in phosphoproteomic datasets revealed both primary and secondary signalling events, such as FAM20C motifs being most downregulated in HepG2 cells lacking FAM20C [s:023].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified PSSM scoring scenario where we evaluate a phosphorylation site sequence against two kinases with different selectivity profiles. [d:toy_check] Suppose Kinase A has strong positive preference for arginine at position -3 (score +2.0) and strong negative selection against aspartate at position +1 (score -3.0). Kinase B has moderate preference for proline at +1 (score +1.5) but no strong negative selectivity. For a substrate sequence with arginine at -3 and aspartate at +1, Kinase A scores 2.0 + (-3.0) = -1.0, while Kinase B scores 0 + 0 = 0.0 (neutral at both positions). Despite Kinase A's positive preference at -3, the negative selectivity at +1 dominates, making Kinase B the better match. This demonstrates how negative selectivity can override positive preferences in determining kinase-substrate specificity.

```python
# [d:toy_check]
import numpy as np

# Simplified PSSM scores for two kinases at positions -3 and +1
# Kinase A: strong preference for Arg at -3, strong negative selection against Asp at +1
kinase_A_scores = np.array([
    [2.0, -3.0],  # [position -3, position +1]
])

# Kinase B: neutral at -3, moderate preference for Pro at +1
kinase_B_scores = np.array([
    [0.0, 1.5],
])

# Substrate sequence: Arg at -3, Asp at +1
# Kinase A score: +2.0 (Arg preference) + (-3.0) (Asp negative selection) = -1.0
# Kinase B score: 0.0 (neutral) + 0.0 (Asp not preferred) = 0.0
substrate_position_scores_A = np.array([2.0, -3.0])  # Arg at -3, Asp at +1
substrate_position_scores_B = np.array([0.0, 0.0])   # Arg neutral, Asp neutral

kinase_A_total = np.sum(substrate_position_scores_A)
kinase_B_total = np.sum(substrate_position_scores_B)

# Verify negative selectivity dominates: Kinase B scores higher despite Kinase A's positive preference
assert kinase_A_total < kinase_B_total, "Negative selectivity should override positive preference"
assert kinase_A_total == -1.0, "Kinase A total should be -1.0"
assert kinase_B_total == 0.0, "Kinase B total should be 0.0"
```

## 6. Verification & Where It Breaks
The approach was validated by successfully identifying numerous prominently studied kinase–substrate relationships, including PHKG1 and PHKG2 as top hits for glycogen phosphorylase Ser15 phosphorylation, and ATM among top-ranking kinases for p53 Ser15 phosphorylation [s:017]. The method correctly identified kinases for phosphorylation events driven by substrate co-localization or non-catalytic docking interactions, such as mitochondrial-localized phosphorylation of pyruvate dehydrogenase and docking-driven phosphorylation of ERK by MEK [s:018]. However, approximately one-third of all sites lacked unique negative sequence-discriminating features and matched well to optimal phosphorylation motifs for a greater number of kinases, suggesting the importance of other kinase-determining factors such as scaffolds, localization, and subcellular compartmentalization [s:019]. A limitation of using first-order peptide arrays is that they do not directly measure contributions of interpositional contacts within substrate peptides, which can affect substrate selection for some tyrosine kinases [s:028]. Additionally, the approach cannot differentiate between positional selection of Ser or Thr residues and direct phosphorylation of neighbouring residues [s:028].
