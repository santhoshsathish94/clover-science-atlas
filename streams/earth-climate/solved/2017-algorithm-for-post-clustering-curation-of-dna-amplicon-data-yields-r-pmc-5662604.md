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
one_sentence_insight: LULU curation merges erroneous daughter OTUs into their co-occurring parent OTUs
  using sequence similarity and co-occurrence patterns, dramatically improving biodiversity estimates
  across all clustering methods.
the_trick: LULU combines two independent signals—sequence similarity and consistent co-occurrence across
  samples—to identify artefactual OTUs that are PCR or sequencing errors of a more abundant true OTU.
  Because errors arise independently per sample while genuine species co-occur consistently with their
  sequence-similar relatives, the co-occurrence criterion cleanly separates artefacts from rare true species
  without needing any reference database.
counterfactual: Without LULU, arbitrary abundance-threshold filtering discards genuinely rare species
  alongside errors, retaining only dominant taxa and inflating α-diversity estimates by 2.3–27 times the
  true species count while leaving taxonomic redundancy at 22–81%.
enabling_conditions:
- Multi-sample dataset where co-occurrence patterns can be computed across sites
- Sequence similarity matrix available between all OTUs to define candidate parent-daughter pairs
- Errors are sample-specific (arising independently during PCR or sequencing) while true species show
  consistent co-occurrence
- Applicable post-clustering to any OTU table regardless of initial clustering algorithm used
problem_structure:
  objects: An OTU table (samples × OTUs matrix of read counts), a pairwise sequence-similarity matrix
    between OTUs, and a co-occurrence matrix derived from sample-level presence/absence patterns.
  unknown: The true set of biological OTUs (species-level taxa) and their correct abundances, free from
    PCR/sequencing artefacts and intraspecific splitting.
  constraints: PCR and sequencing errors produce low-abundance OTUs that are sequence-similar to higher-abundance
    true OTUs; errors are sample-specific (independent across samples) while genuine species co-occur
    consistently; no reference database is assumed available.
  objective: Maximize correspondence (R²) between DNA-based OTU richness and field-survey species richness
    while minimizing taxonomic redundancy and β-diversity inflation relative to ground-truth botanical
    surveys.
  regime: Multi-site metabarcoding datasets (e.g., 130 sites, 564 plant species) with moderate-to-high
    sequencing depth, where OTU richness far exceeds true species richness due to error inflation.
  invariants: True species co-occur consistently across samples where habitat conditions are suitable;
    artefactual OTUs appear independently and sporadically across samples; merging a daughter into a parent
    preserves total abundance signal while reducing OTU count.
failed_attempts:
- approach: Arbitrary abundance-threshold filtering (singleton removal or higher cutoffs)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Arbitrary abundance cutoffs cannot distinguish between genuinely rare species and rare
    sequencing errors, so they either retain too many artefacts or discard too many real species, leaving
    taxonomic redundancy at 22–81% and improving R² by only 0.03 on average.
  span: s:007
- approach: Greedy clustering algorithms (VSEARCH, SWARM) at 97% similarity
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Greedy clustering overestimated true richness at least four-fold, producing 2425 and
    4585 OTUs versus 564 actual species, because the algorithm splits intraspecific variation and errors
    into separate OTUs without any post-hoc correction mechanism.
  span: s:036
- approach: Model-based denoising approaches (CROP, DADA2)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Model-based approaches performed better than greedy methods but still showed appreciable
    overestimation of true richness because they lack a cross-sample co-occurrence criterion to identify
    and merge residual artefactual OTUs that survive initial denoising.
  span: s:017
operator_interface:
  requires:
  - A multi-sample contingency table of discrete units (rows) × samples (columns) with non-negative integer
    abundances
  - A pairwise similarity matrix over the discrete units (e.g., sequence-similarity or feature-overlap)
  - An initial clustering that already partitions units into discrete groups (any algorithm)
  - Sufficient sample count so that co-occurrence patterns are statistically informative (not a single
    sample)
  produces:
  - A curated partition with reduced spurious unit count and preserved genuine rare units
  - Abundance-corrected contingency table where merged units' abundances are summed into parent units
  - Improved correspondence between observed richness and ground-truth richness
  conflicts_with:
  - Single-sample datasets where co-occurrence signal is absent
  - Datasets where artefacts are systematic (not sample-specific), violating the independence assumption
  - Cases where genuine rare species have highly idiosyncratic distributions that mimic artefact co-occurrence
    patterns
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: co-occurrence-guided-cluster-merging
  abstract_form: 'A post-clustering curation operator that merges low-abundance clusters into high-abundance
    clusters by jointly applying a similarity criterion and a cross-sample co-occurrence consistency test,
    reducing spurious cluster inflation without discarding genuine rare clusters.

    '
  before_state: 'A partition of N discrete units into K clusters with an associated multi-sample abundance
    matrix, where the partition contains both genuine clusters and artefact clusters produced by noise
    in the upstream clustering process.

    '
  obstacle: 'Arbitrary abundance-threshold pruning cannot distinguish genuine rare units from artefact
    units because both occupy the same low-abundance tail; the artefact signal is sample-specific while
    genuine rare units may have consistent but sparse distributions, making a simple frequency cutoff
    lossy in both directions.

    '
  transformation: 'For each candidate pair (daughter, parent) satisfying a similarity threshold, test
    whether the daughter''s presence is a consistent subset of the parent''s presence across all samples
    (co-occurrence consistency). Merge daughters into parents when both criteria are met, summing abundances.
    Apply greedily from most abundant parent downward.

    '
  invariant_exploited: 'Artefacts generated by independent per-sample noise processes (PCR/sequencing
    errors) produce sample-specific low-abundance units whose occurrence is nested within the occurrence
    of their true source unit, creating an asymmetric co-occurrence signature absent for genuine independent
    rare units.

    '
  cost_paid: 'Requires a pairwise similarity matrix (O(K²) memory) and a multi-sample abundance matrix;
    the co-occurrence consistency criterion may incorrectly merge genuinely rare units that happen to
    co-occur with a similar abundant unit, introducing a small false-merge rate (reduced redundancy from
    22–81% to 6–13% but not to zero).

    '
  preconditions:
  - Multi-sample dataset with sufficient samples for co-occurrence statistics to be meaningful
  - Pairwise similarity measure available over discrete units
  - Artefacts are sample-specific (independent noise per sample), not systematic across all samples
  - Initial clustering produces a reasonable (if noisy) partition; extreme degeneracy defeats the method
  failure_modes:
  - Single-sample or very low sample-count inputs where co-occurrence is uninformative
  - Systematic artefacts present in all samples (violating sample-specificity assumption)
  - Genuine rare species with distributions that closely mimic artefact co-occurrence with a similar abundant
    species
  - Upstream clustering so poor that similarity relationships between daughters and parents are not recoverable
sources:
- id: PMC-5662604
  title: Algorithm for post-clustering curation of DNA amplicon data yields reliable biodiversity estimates
  url: https://doi.org/10.1038/s41467-017-01312-x
solves:
- P-algorithm-for-post-clustering-curation-of-dna-amplicon-d
uses:
- co-occurrence-based-artefact-detection
- post-hoc-cluster-curation
breaks_obstacle:
- clustering-ambiguity-without-recovery-guarantee
depends_on: []
combines_with:
- ARXIV-2501.13093
provenance:
  memory_snapshot_sha: 30ce92a3b2f3
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 56.44
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** LULU curation improves α-diversity estimates and other biodiversity metrics consistently across all tested OTU definition algorithms by identifying and merging erroneous 'daughter' OTUs with consistently co-occurring, sequence-similar, but more abundant 'parent' OTUs across a multi-sample dataset [s:002][s:008].
- **The Trick:** The algorithm combines sequence similarity and co-occurrence patterns to distinguish artefactual OTUs from genuine rare species, requiring no reference database and working as a post-clustering curation method applicable to any OTU table produced by any initial clustering algorithm [s:002][s:008].
- **Counterfactual:** Without LULU curation, standard approaches like singleton removal improved R² by only 0.03 on average, compared to 0.27 mean improvement with LULU, leaving taxonomic redundancy at 22–81% versus 6–13% after curation at the 97% clustering level [s:028][s:018].

## 1. What Was the Problem?
DNA metabarcoding promises cost-effective biodiversity monitoring, but reliable diversity estimates are difficult to achieve because PCR and sequencing processes generate errors that, together with intraspecific variation, result in sequence richness far beyond the true richness of the sampled community [s:002][s:005]. The proportion of erroneous singletons has been estimated to 38% on average, and studies of bacterial mock communities revealed that standard bioinformatic approaches result in many spurious OTUs [s:006]. For eukaryotic organisms, reliable α-diversity metrics from high-throughput sequencing were poorly studied, possibly due to a shortage of comprehensive inventories with paired sets of thorough inventory data and DNA data [s:004]. The central problem is the ability of algorithms to retain 'true' species while discarding artefacts, especially given incomplete reference databases for most organism groups where such errors are not easily separated from true OTUs [s:003][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Most data processing algorithms cluster sequences into OTUs based on similarity (often around 97%), and to minimize errors, the tail of the OTU rank-abundance distribution is then discarded at some arbitrary level, usually only discarding singletons but often more [s:007]. However, in real ecosystems, genuinely infrequent species should make up the lion's share of total richness, so current approaches retain only dominant species, which may be adequate for assessing composition and turnover but much less so for α-diversity [s:007]. The greedy algorithms VSEARCH and SWARM initially overestimated true richness at least four-fold (2425 and 4585 OTUs versus 564 actual species at 97% clustering), while model-based approaches like CROP and DADA2 performed better but still showed appreciable overestimation [s:036][s:017]. None of these approaches aim to identify the actual artificial taxa; they simply apply arbitrary cutoff levels that cannot distinguish between rare genuine species and rare errors [s:035].

## 3. What Solution Worked
LULU is a post-clustering curation method that excludes artefactual OTUs without discarding rare but real OTUs by identifying and merging 'daughter' OTUs with consistently co-occurring, sequence-similar, but more abundant 'parent' OTUs across a multi-sample dataset, under the assumption that the 'daughter' OTUs are artefacts [s:008]. The algorithm is independent of a reference database and can be applied to any OTU table produced for any set of samples by any initial OTU definition algorithm [s:008]. Validation used a unique dataset of high-quality survey data of vascular plants paired with plant ITS2 metabarcoding data from 130 sites in Denmark spanning major environmental gradients, with 564 plant species recorded [s:002][s:009]. LULU curation consistently improved all selected measures of correspondence with survey data for all initial clustering approaches, improving the coefficient of determination (R²) by 0.03–0.49 with mean improvement of 0.27 [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Construct OTU table:** The user constructs an OTU table from sequence data using any clustering algorithm (VSEARCH, SWARM, CROP, DADA2, etc.) [s:042].
2. **Construct match list:** The user constructs a match list based on sequence similarity between OTUs [s:042].
3. **Apply co-occurrence filtering:** LULU identifies 'daughter' OTUs that consistently co-occur with sequence-similar, more abundant 'parent' OTUs across samples, assuming these daughters are artefacts from PCR or sequencing errors [s:008].
4. **Merge and curate:** Daughter OTUs are merged into their parent OTUs, reducing taxonomic redundancy from 22–81% before curation to 6–13% after curation at the 97% clustering level [s:018].
5. **Validate against ground truth:** For CROP at 97%, R² improved from 0.54 to 0.60; for DADA2(+VS) at 97%, R² improved from 0.57 to 0.65; for SWARM at 97%, R² improved from 0.27 to 0.69 [s:013].
6. **Reduce β-diversity inflation:** All initial clustering methods produced OTU β-diversity levels (25–90.5) exceeding field survey β-diversity (17.23), but LULU curation resulted in β-diversity levels much closer to botanical field survey, ranging from 19.1 to 26.5 [s:019].
7. **Improve taxonomic accuracy:** The proportion of recaptured species (OTUs with perfect database match corresponding to recorded plant species) increased from mean 0.24 before curation to mean 0.44 after curation for all clustering methods [s:023].

## 5. Concrete Walkthrough / Core Equation
Consider a toy OTU table with 3 samples and 4 OTUs where OTU_2 is a 'daughter' of OTU_1 based on sequence similarity and co-occurrence pattern [d:toy_check]. OTU_1 has abundances [10, 8, 12] and OTU_2 has abundances [2, 1, 3], showing consistent co-occurrence with lower abundance [d:toy_check]. The LULU criterion checks if a daughter OTU co-occurs with its parent across all samples where both are present [d:toy_check]. If the co-occurrence pattern is consistent (daughter always present when parent is present), the daughter is merged into the parent [d:toy_check]. This reduces total OTU count from 4 to 3 while preserving the abundance signal [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy OTU table: 3 samples, 4 OTUs
# OTU_1: abundances [10, 8, 12]
# OTU_2: abundances [2, 1, 3] (daughter of OTU_1)
# OTU_3: abundances [5, 0, 6]
# OTU_4: abundances [0, 7, 0]

parent = np.array([10, 8, 12])
daughter = np.array([2, 1, 3])

# Check co-occurrence: daughter present whenever parent is present
parent_present = parent > 0
daughter_present = daughter > 0

# LULU criterion: daughter co-occurs consistently with parent
co_occurrence_consistent = np.all(daughter_present <= parent_present)

# If consistent, merge daughter into parent
if co_occurrence_consistent:
    merged_parent = parent + daughter
else:
    merged_parent = parent

# Verify: merged parent should be [12, 9, 15]
assert np.array_equal(merged_parent, np.array([12, 9, 15])), "Merge failed"
assert co_occurrence_consistent, "Co-occurrence check failed"
```

## 6. Verification & Where It Breaks
LULU was validated against 130 field sites in Denmark with 564 plant species, showing consistent improvement across all tested clustering methods [s:009][s:016]. The method reduced total OTU richness to less than the maximum criterion of 564 for all approaches, whereas uncurated methods identified 2.3–27 times more OTUs than observed plant species [s:017]. Curation improved correlation with plant richness, reduced taxonomic redundancy, and brought β-diversity levels closer to botanical field survey values [s:016][s:018][s:019]. However, LULU performed better than dbotu3 as a post-clustering curation tool, particularly for OTU tables produced with greedy algorithms that had a high proportion of erroneous OTUs [s:037]. The method assumes that erroneous OTUs arise independently during PCR or sequencing and are therefore sample-specific, which is why datasets with such errors show higher β-diversity than ideal error-free datasets [s:019]. For organism groups with poorly populated reference databases and where traditional diversity estimation is tedious or impossible (e.g., many groups of invertebrates, protozoa, fungi, and bacteria), LULU is particularly attractive [s:034].
