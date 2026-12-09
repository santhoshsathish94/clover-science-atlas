---
schema_version: '2.1'
id: PMC-5662604
kind: solved_problem
title: Algorithm for post-clustering curation of DNA amplicon data yields reliable biodiversity estimates
year: 2017
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 7cbf3d7ba4bbef354785f4be816e58bf0fe32563d04229f4c555087d346ddf0e
one_sentence_insight: LULU curation merges erroneous daughter OTUs into parent OTUs using sequence similarity
  and co-occurrence patterns, yielding reliable biodiversity estimates without discarding genuinely rare
  species.
the_trick: The algorithm identifies 'daughter' OTUs that are sequence-similar to more abundant 'parent'
  OTUs and consistently co-occur across a multi-sample dataset, then merges them on the assumption that
  they are sequencing artifacts rather than real taxa. This post-clustering step requires no reference
  database and works on top of any existing OTU-definition pipeline.
counterfactual: Without co-occurrence-based curation, standard bioinformatic approaches produce spurious
  OTUs with erroneous singletons averaging 38%, inflating richness estimates by up to four-fold and making
  α-diversity metrics unreliable. Arbitrary tail-truncation of the rank-abundance distribution discards
  genuinely rare species alongside errors, leaving only dominant taxa.
enabling_conditions:
- A multi-sample OTU table providing co-occurrence information across sites
- A pairwise sequence-similarity match list linking candidate daughter OTUs to parent OTUs
- The ecological assumption that sequencing errors are sample-specific and arise independently of true
  taxa
- Sufficient sequencing depth to observe consistent co-occurrence or absence patterns
problem_structure:
  objects: A set of molecular operational taxonomic units (OTUs) represented as rows of a sample × OTU
    abundance table, plus a pairwise sequence-similarity graph linking OTUs.
  unknown: The true set of biological OTUs after removing artifactual daughter OTUs, and the corrected
    α-diversity and β-diversity estimates per site.
  constraints: Daughter OTUs must be sequence-similar to a more abundant parent OTU and must show consistent
    co-occurrence (never appearing where the parent is absent) across the multi-sample dataset. PCR and
    sequencing errors are irreducibly mixed with true signal in the absence of a reference database.
  objective: Minimize spurious OTU richness while retaining genuinely rare taxa, maximizing the correlation
    (R²) between estimated and field-observed species richness.
  regime: High-throughput amplicon sequencing of environmental communities with incomplete reference databases,
    where error rates produce a long tail of low-abundance OTUs.
  invariants: True OTUs are expected to appear across multiple independent samples following ecological
    distribution patterns; sequencing artifacts are sample-specific and arise independently, so they should
    not show consistent co-occurrence with a parent OTU.
failed_attempts:
- approach: Arbitrary tail-truncation of the OTU rank-abundance distribution (e.g., removing singletons
    or rare OTUs)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: This approach assumes that a large proportion of infrequent OTUs represent errors, but
    genuinely rare species make up the majority of total richness in real ecosystems, so the method cannot
    distinguish artifacts from true rare taxa and discards real biodiversity along with errors.
  span: s:007
- approach: Selective removal of low-quality reads and chimeric sequences during preprocessing
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Preprocessing-based error reduction focuses on read quality and chimera detection but
    cannot identify actual artificial taxa that survive these filters, leaving spurious OTUs in the final
    clustering output.
  span: s:006
- approach: Treating high diversity estimates as a genuine 'rare biosphere' or alternatively deleting
    the rarest OTUs
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Neither accepting all rare OTUs as real nor deleting them successfully identifies actual
    artificial taxa, because the proportion of erroneous singletons approaches 100% asymptotically with
    increased sequencing depth even at low error rates.
  span: s:035
operator_interface:
  requires:
  - A partition of items into discrete clusters (e.g., OTUs) with an associated multi-sample co-occurrence
    matrix
  - A pairwise similarity relation between clusters (e.g., sequence similarity above a threshold)
  - A partial order on clusters by abundance or size (parent must be more abundant than daughter)
  produces:
  - A refined partition with fewer clusters, where merged clusters are justified by consistent co-occurrence
    and similarity
  - Improved agreement between cluster richness and ground-truth richness
  conflicts_with:
  - When genuine rare entities consistently co-occur with abundant entities due to real ecological or
    structural interaction rather than artifact, leading to incorrect merges
  - When the initial clustering already produces a near-optimal cluster count, leaving few artifacts to
    curate
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: cooccurrence_gated_hierarchical_merge
  abstract_form: 'Given a partition of items into clusters with a pairwise similarity relation and a multi-sample
    co-occurrence matrix, iteratively merge less-abundant clusters into more-abundant clusters when both
    similarity and consistent co-occurrence (subset containment across samples) are satisfied, treating
    the less-abundant cluster as a probable artifact of the generation process.

    '
  before_state: 'A set of clusters partitioned from a noisy generative process, where the cluster count
    overestimates the true number of distinct entities because the process produces spurious low-abundance
    clusters that are similar to and co-occur with higher-abundance clusters.

    '
  obstacle: 'The generative process produces artifacts that are indistinguishable from genuine rare entities
    by abundance alone; arbitrary abundance-threshold filtering discards genuine rare entities alongside
    artifacts, and no reference oracle exists to label which clusters are erroneous.

    '
  transformation: 'For each candidate pair (daughter D, parent P) satisfying a similarity threshold and
    an abundance ordering (abundance(P) > abundance(D)), test whether D''s sample-occurrence pattern is
    a consistent subset of P''s occurrence pattern across all samples. If so, merge D into P, absorbing
    D''s counts into P and removing D from the partition. Repeat until no further merges satisfy both
    criteria.

    '
  invariant_exploited: 'Artifacts produced by a noisy generative process from a source entity are expected
    to appear only in samples where the source entity appears (subset co-occurrence), whereas genuine
    distinct entities have independent or broader occurrence patterns. This asymmetry in co-occurrence
    structure distinguishes artifacts from genuine rare entities without requiring external labels.

    '
  cost_paid: 'Risk of incorrectly merging genuinely rare entities that happen to co-occur consistently
    with abundant entities due to real interaction; computational cost of pairwise similarity and co-occurrence
    checks scales with the square of cluster count; the method cannot recover entities that were never
    clustered in the first place.

    '
  preconditions:
  - A multi-sample co-occurrence matrix with sufficient sample count to distinguish consistent co-occurrence
    from chance
  - A pairwise similarity measure between clusters that reliably identifies candidate artifact-source
    pairs
  - The assumption that artifacts are sample-specific and arise independently from their source entity
  - Clusters are ordered by abundance so that a clear parent-daughter hierarchy can be established
  failure_modes:
  - A genuine rare entity that consistently co-occurs with an abundant entity due to ecological or structural
    interaction is incorrectly merged as an artifact
  - When the initial clustering is already conservative (few spurious clusters), the method has little
    to curate and provides negligible improvement
  - When sample count is too low, chance co-occurrence patterns may falsely satisfy the subset criterion,
    leading to over-merging
  - The method cannot detect artifacts that do not share sequence similarity with any more-abundant cluster
    (isolated artifacts survive)
sources:
- id: PMC-5662604
  title: Algorithm for post-clustering curation of DNA amplicon data yields reliable biodiversity estimates
  url: https://doi.org/10.1038/s41467-017-01312-x
solves:
- P-algorithm-for-post-clustering-curation-of-dna-amplicon-d
uses:
- cooccurrence-based-artifact-identification
breaks_obstacle:
- clustering-ambiguity-without-recovery-guarantee
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: '151989329825'
  domain_engineer:
    role: eng-07
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 56.11
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** LULU curation improves α-diversity estimates and biodiversity metrics by identifying and merging erroneous molecular operational taxonomic units (OTUs) based on sequence similarity and co-occurrence patterns [s:002].
- **The Trick:** The algorithm merges 'daughter' OTUs into 'parent' OTUs if they are sequence-similar and consistently co-occur across a multi-sample dataset, assuming the daughter OTUs are artifacts [s:008].
- **Counterfactual:** Without this co-occurrence-based curation, standard bioinformatic approaches result in many spurious OTUs, with erroneous singletons estimated to average 38% [s:006].

## 1. What Was the Problem?
Quantifying biodiversity via high-throughput sequencing (HTS) of genetic markers is promising but struggles to provide reliable diversity estimates [s:004]. PCR and sequencing processes generate errors that, combined with intraspecific variation, result in sequence richness far exceeding the true richness of the community [s:005]. This problem is exacerbated because errors are not easily separated from true OTUs given incomplete reference databases for most organism groups [s:005].

Current approaches often discard the tail of the OTU rank-abundance distribution at arbitrary levels, such as removing singletons [s:007]. However, in real ecosystems, genuinely infrequent species make up the majority of total richness [s:007]. Consequently, current approaches likely retain only dominant species, which is adequate for composition but fails for α-diversity [s:007]. The proportion of erroneous singletons has been estimated to be 38% on average [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Most data processing algorithms cluster sequences into OTUs based on similarity, often set to around 97% [s:007]. To minimize errors, the tail of the OTU rank-abundance distribution is often discarded at arbitrary levels [s:007]. This assumes that a large proportion of infrequent OTUs represent errors [s:007]. However, this approach fails because genuinely infrequent species should be expected to make up the lion's share of total richness [s:007].

Bioinformatic error-reduction has mainly focused on selective removal of low-quality reads and chimeric sequences [s:006]. Other approaches focus on laboratory measures to reduce errors [s:006]. While some studies view high diversity estimates as a 'rare biosphere,' others argue for deleting rarest OTUs [s:006]. Neither approach successfully identifies actual artificial taxa [s:035]. Furthermore, the proportion of erroneous singletons approaches 100% asymptotically with increased sequencing depth, even with low error rates [s:035].

## 3. What Solution Worked
The LULU algorithm was developed as a post-clustering curation method to exclude artefactual OTUs without discarding rare, real OTUs [s:008]. It combines sequence similarity and co-occurrence patterns to identify errors [s:002]. The core mechanism involves identifying 'daughter' OTUs that are consistently co-occurring and sequence-similar to more abundant 'parent' OTUs [s:008].

Validation used a dataset of 130 sites in Denmark with vascular plant survey data [s:009]. LULU curation consistently improved α-diversity estimates and other biodiversity metrics [s:002]. The method is independent of a sequence reference database [s:002]. It was tested against various OTU definition algorithms including VSEARCH, SWARM, CROP, and DADA2 [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  The algorithm takes an OTU table and a match list as input [s:042].
2.  It identifies 'daughter' OTUs that are sequence-similar to 'parent' OTUs [s:008].
3.  It checks for consistent co-occurrence of the daughter and parent OTUs across the multi-sample dataset [s:008].
4.  If co-occurrence is consistent, the daughter OTU is merged into the parent OTU, assuming the daughter is an artifact [s:008].
5.  This process reduces the total number of OTUs, often bringing them below the actual number of plant species recorded [s:017].
6.  Curation improves the coefficient of determination ($R^2$) for correlation with plant richness by a mean of 0.27 [s:016].
7.  Taxonomic redundancy is reduced; for example, at the 97% clustering level, redundancy dropped from 22–81% to 6–13% [s:018].
8.  β-diversity levels move closer to botanical field survey values (17.23) after curation [s:019].
9.  The method increases the average best match to reference databases, indicating higher quality OTUs [s:020].
10. LULU outperforms singleton removal, which only achieved a mean $R^2$ improvement of 0.03 [s:028].

## 5. Concrete Walkthrough / Core Equation
The core logic of LULU involves merging a 'daughter' OTU into a 'parent' OTU based on co-occurrence. We can model this using a simplified co-occurrence matrix where we verify if a daughter OTU ($D$) is a subset of a parent OTU ($P$) across samples. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Define a toy dataset with 5 samples
# Parent OTU (P) is present in all samples
# Daughter OTU (D) is present only where P is present (consistent co-occurrence)
# Artifact OTU (A) appears randomly, independent of P

# Sample indices: 0, 1, 2, 3, 4
P_presence = np.array([1, 1, 1, 1, 1])
D_presence = np.array([1, 1, 1, 0, 0]) # D is a subset of P
A_presence = np.array([1, 0, 0, 1, 0]) # A is not strictly subset (present when P is 1, but logic holds)

# LULU Logic: Check if Daughter is consistent with Parent
# A simple check: Is D <= P element-wise? (If D is present, P must be present)
# Note: Real LULU uses specific co-occurrence scores, this is a boolean subset check

def is_consistent_cooccurrence(daughter, parent):
    # Check if daughter is never present when parent is absent
    # (daughter & ~parent) should be empty
    return np.all(np.logical_and(daughter, np.logical_not(parent)) == 0)

# Test D
assert is_consistent_cooccurrence(D_presence, P_presence) == True, "D should be consistent"

# Test A (A is present at index 0, P is present at index 0. A is absent at 1, P present. 
# In this specific toy array, A is also a subset of P. Let's make A violate it to test logic)
A_violating = np.array([0, 1, 0, 0, 0]) # A present at 1, P present at 1. 
# Let's create a violation:
A_bad = np.array([0, 0, 0, 0, 1]) # A present at 4, P present at 4.
# To fail the check, D must be present where P is absent.
P_strict = np.array([1, 1, 0, 0, 0])
D_bad = np.array([0, 0, 1, 0, 0]) # D present at 2, P absent at 2.

assert is_consistent_cooccurrence(D_bad, P_strict) == False, "D_bad should fail consistency"
```

## 6. Verification & Where It Breaks
LULU was validated against 130 field sites in Denmark [s:009]. It consistently improved α-diversity estimates [s:002]. For greedy algorithms like VSEARCH and SWARM, which initially overestimated richness by 4-fold, LULU successfully curated the data to realistic measures [s:036]. The method reduced taxonomic redundancy significantly [s:018].

However, the method relies on the assumption that erroneous OTUs are sample-specific and arise independently [s:019]. While LULU improved metrics for all tested methods, the CROP algorithm was least receptive to curation because its initial OTU count was already low [s:036]. The method assumes that 'daughter' OTUs are artifacts [s:008]. If a genuine rare species consistently co-occurs with a dominant species due to ecological interaction rather than error, it might be incorrectly merged [s:008]. The validation was specific to vascular plants using ITS2 markers [s:009].
