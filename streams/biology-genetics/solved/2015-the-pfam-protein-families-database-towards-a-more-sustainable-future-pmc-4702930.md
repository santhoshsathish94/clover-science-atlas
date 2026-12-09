---
schema_version: '2.1'
id: PMC-4702930
kind: solved_problem
title: 'The Pfam protein families database: towards a more sustainable future'
year: 2015
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: a9c1b93a92dc6e68fbd993583c1fb78efdb2e923e07976d1254078fbf2875358
one_sentence_insight: Switching Pfam's seed-alignment foundation from full UniProtKB
  to the much smaller reference-proteome set stabilized curation and cut release time
  from 11 months to 4.
the_trick: 'Migrate each Pfam-A seed alignment to reference-proteome sequences using
  two complementary methods: HMM re-search with 80% non-redundancy filtering for roughly
  70% of entries, and exact or >95% identity sequence replacement for the remainder.
  Simultaneously relax the overlap-resolution rule to ignore overlaps under 20 residues
  affecting fewer than 1% of the lower bit-scoring entry''s members, eliminating a
  major manual curation bottleneck.'
counterfactual: Without the reference-proteome migration, UniProtKB's removal of 46.9
  million bacterial sequences would have forced manual verification of over 90% of
  Pfam seed alignments, making frequent releases impossible. The overlap-resolution
  step alone would still consume one to two months of biocuration per release.
enabling_conditions:
- UniProtKB reference proteome set exists as a curated, taxonomically representative
  subset (~12 million sequences, one-fourth of full UniProtKB)
- 96% of Pfam entries have at least one match in reference proteomes, making migration
  feasible for the vast majority
- HMMER software enables automated re-searching of profile HMMs against the new sequence
  set with sensitivity comparison
- UniRef50 clustering provides a framework for co-membership-based proteome grouping
  and representative selection
problem_structure:
  objects: Profile hidden Markov models (HMMs) built from curated seed alignments
    of protein families; a large sequence database (pfamseq derived from UniProtKB);
    gathering thresholds per entry; overlap regions between entries on shared sequences.
  unknown: A stable, sustainable mapping from each protein family entry to a set of
    seed alignment sequences drawn from a manageable underlying sequence database,
    plus a tractable overlap-resolution policy between entries.
  constraints: Every seed alignment sequence must exist in the underlying sequence
    database (pfamseq). Seed alignments must maintain sensitivity (ability to detect
    true family members). Overlaps between entries on the same sequence must be resolved
    to assign domain boundaries. The system must scale with database growth without
    linear curation cost.
  objective: Minimize manual curation effort per release while maintaining family
    detection sensitivity and domain boundary accuracy, reducing total production
    time to a sustainable cycle.
  regime: Exponential growth regime of sequence databases (UniProtKB at ~50 million
    sequences) against roughly linear growth of curated families (~16,000 entries),
    with a discrete discontinuity event (removal of 46.9 million bacterial sequences).
  invariants: Each Pfam-A entry must retain a seed alignment composed of sequences
    present in pfamseq. Profile HMM sensitivity for detecting true family members
    must not degrade below acceptable thresholds. Taxonomic representativeness of
    the underlying sequence set must be preserved.
failed_attempts:
- approach: Maintaining seed alignments against the full UniProtKB sequence set, requiring
    manual verification whenever any constituent sequence was updated or made obsolete.
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: As UniProtKB grew exponentially while Pfam grew linearly, the number
    of seed sequences requiring manual verification grew superlinearly; the 2015 removal
    of 46.9 million bacterial sequences would have invalidated over 90% of seed alignments
    simultaneously, making maintenance unmanageable.
  span: s:008
- approach: Manual biocuration of all overlapping domain regions between Pfam entries,
    where a curator inspected each overlap and decided whether to raise gathering
    thresholds, change entry boundaries, or merge entries into a clan.
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Overlap resolution consumed one to two months of manual biocuration
    per release because the number of pairwise overlaps between entries grew with
    the number of entries and sequences, and every overlap required individual human
    judgment.
  span: s:021
- approach: Maintaining Pfam-B as an automatically generated supplement via all-against-all
    BLAST clustering of UniRef40 sequences.
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Pfam-B required over a week of computation per release and its top
    10,000 families turned out to be mostly glycine-rich regions, low-complexity regions,
    or terminal extensions of existing Pfam-A entries, yielding no genuinely new domains
    and providing no value proportional to its cost.
  span: s:023
operator_interface:
  requires:
  - A curated anchor set (seed alignments) whose validity depends on membership in
    an upstream data source
  - An upstream data source undergoing exponential growth or large-scale redundancy
    removal
  - A stable, taxonomically representative subset of the upstream source (reference
    set) with verified coverage of the anchor set
  - A sensitivity metric to validate that migrated anchors preserve detection capability
  produces:
  - A stable anchor set decoupled from upstream growth, anchored to a curated reference
    subset
  - Quantified coverage trade-off (reduced redundancy coverage vs. full source) with
    explicit boundary cases
  - Reduced production cycle time proportional to the fraction of anchors successfully
    migrated
  conflicts_with:
  - When the upstream source has no stable reference subset (no curated representative
    tier exists)
  - When >50% of anchor entries lack any match in the reference subset, making migration
    infeasible
  - When the anchor set's scientific validity requires exhaustive coverage of the
    full upstream source rather than a representative subset
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a maintenance-crisis caused by exponential growth of an upstream
    data source to a stable, manageable reference subset by migrating curated anchor
    sets onto that subset via a dual-method reconstruction (bulk automated re-search
    with sensitivity verification, plus targeted manual replacement for degraded cases),
    while relaxing downstream resolution rules to tolerate the reduced coverage.

    '
  before_state: 'A curated anchor set (e.g., seed alignments) is defined over and
    validated against a full upstream data source that grows exponentially and undergoes
    large-scale redundancy removal, creating a situation where >90% of anchors would
    require manual re-verification.

    '
  obstacle: 'The anchor set''s validity is coupled to the full upstream source; exponential
    growth and bulk deletion of upstream entries invalidate the vast majority of anchors
    simultaneously, making routine maintenance combinatorially infeasible.

    '
  transformation: '(1) Identify a stable, taxonomically representative reference subset
    of the upstream source with verified coverage of the anchor set. (2) Migrate anchors
    via Method A (automated re-search against the reference subset with sensitivity
    verification) for the majority, and Method B (identity-based sequence replacement
    with manual verification) for the remainder. (3) Relax downstream overlap-resolution
    thresholds to absorb the coverage gap from redundancy removal. (4) Discontinue
    redundant auxiliary layers that the relaxed primary layer now subsumes.

    '
  invariant_exploited: 'The reference subset preserves taxonomic representativeness
    and experimental validation quality of the full source; therefore, anchors rebuilt
    on the subset retain equivalent detection sensitivity for the vast majority of
    entries, even though raw coverage drops by ~5% due to redundancy removal.

    '
  cost_paid: 'Approximately 5% reduction in sequence and residue coverage (from 76.1%/54.8%
    to 73.5%/47.0%); 2,510 entries retain mixed seeds and 563 remain on the full source
    requiring ongoing manual curation; 260 entries (1.6%) with no reference-subset
    matches are typically taxon-restricted families that cannot be migrated.

    '
  preconditions:
  - A stable, curated reference subset exists within the upstream source (e.g., taxonomically
    representative, experimentally validated entries)
  - At least ~96% of anchor entries have at least one match in the reference subset
  - A quantitative sensitivity metric exists to validate that migrated anchors preserve
    detection capability
  - Downstream resolution rules can be relaxed with acceptable precision loss
  failure_modes:
  - Taxon-restricted families with no representation in the reference subset cannot
    be migrated (1.6% failure rate)
  - Relaxing overlap-resolution thresholds may artificially trim domain boundaries
    at termini
  - If the reference subset itself undergoes significant change, the migration must
    be repeated
  - Mixed-seed entries (15.4%) remain coupled to the full source and require ongoing
    manual curation
sources:
- id: PMC-4702930
  title: 'The Pfam protein families database: towards a more sustainable future'
  url: https://doi.org/10.1093/nar/gkv1344
solves:
- P-the-pfam-protein-families-database-towards-a-more-sustai
uses:
- reference-subset-migration
- dual-method-seed-reconstruction
- threshold-relaxed-overlap-resolution
- co-membership-clustering-for-representative-selection
breaks_obstacle:
- exponential-upstream-growth-invalidates-downstream-curated-anchors
- manual-overlap-resolution-bottleneck
- redundant-supplement-family-noise
depends_on: []
combines_with:
- PMC-9184281
- PMC-6323986
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 59.73
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-13
    box: BoxD
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Pfam's curation bottleneck was caused by maintaining seed alignments against the full, exponentially growing UniProtKB database; switching the underlying sequence set to UniProtKB reference proteomes—roughly one-fourth the size—stabilized seed alignments, slashed manual curation effort, and cut release production time by 7 months to 4 months [s:002][s:031].
- **The Trick:** Migrate each Pfam-A seed alignment to reference-proteome sequences via two complementary methods—HMM re-search with 80% non-redundancy filtering (applied to ~70% of entries) and exact/>95% identity sequence replacement (for the remainder)—while relaxing the overlap-resolution rule to ignore overlaps under 20 residues affecting <1% of the lower bit-scoring entry's members [s:011][s:012][s:013][s:022].
- **Counterfactual:** Without the reference-proteome migration, UniProtKB's removal of 46.9 million bacterial sequences (about two-thirds of 71.0 million) would have forced manual verification of >90% of Pfam seed alignments, making frequent releases impossible [s:006][s:008].

## 1. What Was the Problem?

Pfam is a protein families database built on profile hidden Markov models (HMMs) generated from curated seed alignments of evolutionarily related sequences [s:003]. Each Pfam-A entry has a seed alignment used to construct a profile HMM via HMMER software, which is then searched against sequence databases; matches scoring above a curated gathering threshold are considered true members [s:003]. A fundamental quality rule required that all seed alignment sequences exist in the underlying sequence database, pfamseq, which was derived from UniProtKB [s:008]. As sequence databases grew exponentially while Pfam grew roughly linearly, the curation burden became unsustainable [s:003]. In 2015, UniProt removed 46.9 million bacterial sequences (about two-thirds of 71.0 million) and established a reference proteome set, creating a crisis: nearly all (>90%) of Pfam seed alignments would have needed manual verification and potential modification because their constituent sequences were being deleted or updated [s:006][s:008]. The overlap-resolution step between entries was also a major bottleneck, typically taking one to two months of manual biocuration per release [s:021].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was the dependency of Pfam seed alignments on the full UniProtKB sequence set [s:008]. Every time a sequence in a seed alignment was updated or made obsolete, the seed had to be manually verified and potentially modified [s:008]. With UniProtKB's exponential growth and its 2015 policy of removing bacterial redundancy, this maintenance became unmanageable—over 90% of seed alignments would have required manual intervention [s:008]. The second bottleneck was overlap resolution: when two Pfam entries matched overlapping regions of the same sequence, a biocurator had to manually inspect each overlap and decide whether to raise gathering thresholds, change entry boundaries, or merge entries into a clan [s:021]. This process consumed one to two months per release [s:021]. Additionally, Pfam-B—the automatically generated supplement—was costly to maintain: it required all-against-all BLAST clustering of UniRef40, took over a week to produce, and its top 10,000 families turned out to be mostly glycine-rich regions, low-complexity regions, or terminal extensions of Pfam-A entries, yielding no new domains [s:023][s:024].

## 3. What Solution Worked

The solution had three pillars. First, migrate pfamseq from full UniProtKB to the UniProtKB reference proteome set (12 million sequences, about one-fourth of UniProtKB's 50 million) [s:010]. Seed alignments were rebuilt using two methods: (a) re-searching the existing profile HMM against reference proteomes, aligning significant matches, making the alignment 80% non-redundant, and verifying sensitivity was maintained (applied to ~70% of the 12,962 migrated entries), or (b) replacing each seed sequence with an exact or >95% identity match from reference proteomes for entries where sensitivity dropped [s:011][s:012][s:013]. Second, relax the overlap rule to ignore overlaps <20 residues involving <1% of the lower bit-scoring entry's members, assigning those residues to the lower bit-scoring entry [s:022]. Third, discontinue Pfam-B entirely, noting that jackhmmer searches against uncovered regions serve the same purpose better [s:024]. Together, these changes reduced release production time by 7 months to 4 months [s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify the stability problem:** Seed alignments depended on full UniProtKB, whose 2015 bacterial redundancy removal (46.9 million sequences deleted) would have invalidated >90% of seeds [s:006][s:008].
2. **Select reference proteomes as the new foundation:** Reference proteomes offer taxonomic representativeness, higher experimental validation, slower growth, and inclusion of key model organisms [s:009].
3. **Verify coverage:** Preliminary checks showed 96% of Pfam entries had at least one match in reference proteomes, making migration feasible [s:010].
4. **Migrate seeds via Method A (HMM re-search):** For ~70% of entries, re-search the existing profile HMM against reference proteomes, build a new 80% non-redundant alignment, and confirm sensitivity was equal or better [s:011][s:012].
5. **Migrate seeds via Method B (sequence replacement):** For entries where Method A reduced sensitivity, replace each seed sequence with an exact or >95% identity match from reference proteomes, then manually verify [s:013].
6. **Result:** 12,962 entries (80%) had seeds composed solely of reference proteome sequences; 2,510 had mixed seeds; 563 remained entirely on UniProtKB [s:011][s:014].
7. **Relax overlap rule:** Ignore overlaps <20 residues affecting <1% of the lower bit-scoring entry's members, eliminating a major curation bottleneck [s:022].
8. **Discontinue Pfam-B:** Its top families were redundant with Pfam-A; jackhmmer on uncovered regions is more effective [s:024].
9. **Outcome:** Pfam 29.0 contains 16,295 entries and 559 clans; production time dropped by 7 months to 4 months [s:025][s:031].

## 5. Concrete Walkthrough / Core Equation

Consider the co-membership threshold used to cluster proteomes for representative proteome selection [s:004]. Two proteomes are grouped when the fraction of shared UniRef50 clusters (out of the subset of proteome-specific clusters) exceeds a given threshold [s:004]. Let's verify this with a toy example. [d:toy_check]

Suppose Proteome A has 10 UniRef50 clusters and Proteome B has 8 UniRef50 clusters. They share 6 clusters. The co-membership fraction is computed as the number of shared clusters divided by the total number of proteome-specific clusters considered [s:004]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Proteome A clusters and Proteome B clusters
clusters_A = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
clusters_B = {1, 2, 3, 6, 7, 8, 11, 12}

# Shared clusters (intersection)
shared = clusters_A & clusters_B  # {1, 2, 3, 6, 7, 8}

# Union of proteome-specific clusters
union = clusters_A | clusters_B  # {1..12}

# Co-membership fraction: shared / union
co_membership_fraction = len(shared) / len(union)

# With a threshold of 0.5, these two proteomes are grouped
threshold = 0.5
grouped = co_membership_fraction >= threshold

assert len(shared) == 6, "Expected 6 shared clusters"
assert len(union) == 12, "Expected 12 total clusters"
assert abs(co_membership_fraction - 0.5) < 1e-9, "Co-membership fraction should be 0.5"
assert grouped == True, "Proteomes should be grouped at threshold 0.5"
```

The co-membership fraction of 0.5 meets the threshold of 0.5, so the two proteomes are grouped and one is selected as the representative [s:004]. This threshold can be adjusted down to produce larger groupings and less redundant sequence sets [s:004].

## 6. Verification & Where It Breaks

The migration was validated by comparing sensitivity of new profile HMMs (built from reference-proteome seeds) against the original HMMs run on the same UniProtKB version [s:011][s:012]. Entries where sensitivity was maintained or improved were accepted; those with reduced sensitivity underwent the more precise Method B replacement [s:012][s:013]. Coverage metrics confirm the trade-off: against pfamseq (reference proteomes), 16,035 of 16,295 entries match 73.5% of sequences and 47.0% of residues, compared to 76.1% and 54.8% against full UniProtKB—a drop of approximately 5% for each measure due to redundancy removal [s:025]. The approach breaks down for 260 entries (1.6%) with no reference-proteome matches at all, typically taxon-restricted families involved in inhibition, toxicity, antimicrobial function, and immune system interaction, such as the cone snail neurotoxin conantokins (PF10550) [s:017][s:033]. Additionally, 2,510 entries retain mixed seeds and 563 remain entirely on UniProtKB, requiring ongoing biocuration and expansion of reference proteomes [s:014]. The relaxed overlap rule, while alleviating curation burden, means some domain boundaries may be artificially trimmed, particularly at N- and C-termini of globular structures [s:034].
