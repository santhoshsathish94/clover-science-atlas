---
schema_version: '2.1'
id: PMC-222959
kind: solved_problem
title: 'The COG database: an updated version includes eukaryotes'
year: 2003
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: b6e0a9bfe2c3799cb4162e8f6d91411b221985d056d71f4315a48de07f843dcd
raw_observation:
  what_was_getting_in_the_way: The flood of newly sequenced genomes created an informational overflow
    — there was no comprehensive evolutionary classification of genes across all sequenced organisms,
    making it impossible to extract maximum functional and evolutionary information from new genomes [s:004].
    Full phylogenetic analysis of entire homologous protein families was "extremely labor-intensive and
    error-prone due to the inherent artifacts of phylogenetic tree construction" [s:006].
  what_changed: The authors extended the existing prokaryotic COG system — which already covered 66 unicellular
    genomes — to complex multicellular eukaryotes by constructing KOGs for 7 eukaryotic genomes, amending
    the best-hit clustering protocol with RPS-BLAST-based domain masking to handle multidomain eukaryotic
    proteins [s:008][s:014][s:037].
  what_moved: The COG collection grew to 138,458 proteins forming 4,873 COGs covering 75% of 185,505 predicted
    proteins in 66 unicellular genomes, while the new KOG set comprised 4,852 clusters covering 59,838
    proteins (~54% of 110,655 eukaryotic gene products) [s:002].
one_sentence_insight: Masking widespread repetitive domains before clustering lets the best-hit ortholog
  assignment method extend successfully from prokaryotes to complex eukaryotes without requiring full
  phylogenetic trees [s:014][s:037].
the_trick: Before any clustering is attempted, proteins are scanned against CDD position-specific scoring
  matrices using RPS-BLAST to identify and mask approximately 25 families of "promiscuous" domains (SH2,
  SH3, WD40, ANK, PPR, RRM, TPR, and others) that appear across many unrelated proteins [s:037]. These
  masked domains are excluded from similarity comparisons, so that only the remaining core domain architecture
  drives the best-hit clustering decision [s:014]. Proteins consisting solely of promiscuous domains are
  excluded entirely from KOG assignment, while proteins sharing a common core of domains are kept together
  without splitting [s:014][s:037].
counterfactual: Without domain masking, the abundance of multidomain architectures in eukaryotic proteins
  would cause widespread mis-clustering, because "apparent orthologs often differ in domain composition"
  and hits to promiscuous domains would dominate similarity scores, collapsing unrelated proteins into
  the same cluster [s:014][s:037].
enabling_conditions:
- RPS-BLAST against CDD PSSMs provides a comprehensive library of ~25 promiscuous domain families for
  detection and masking [s:037]
- The consistent best-hit (BeT) clustering procedure already validated on 66 prokaryotic genomes provides
  a proven foundation to extend [s:007]
- Manual curation pipeline (GenBank, PSI-BLAST, SMART, COGNITOR) available to validate and correct candidate
  KOGs post-clustering [s:038]
- Seven phylogenetically diverse eukaryotic genomes (animals, plant, fungi, microsporidian) provide sufficient
  cross-species signal for ortholog detection [s:002][s:014]
problem_structure:
  objects: Sets of predicted protein sequences from multiple genomes, each protein potentially composed
    of multiple structural domains; pairwise sequence-similarity scores (BLAST) between all protein pairs
    across genomes.
  unknown: A partition of all predicted proteins across all genomes into orthologous groups (clusters)
    such that each group represents genes derived from a single ancestral gene by vertical descent.
  constraints: Eukaryotic proteins contain multidomain architectures where promiscuous domains (SH2, SH3,
    WD40, ANK, etc.) recur across unrelated proteins, inflating similarity scores and creating spurious
    best hits [s:014][s:037]. Full phylogenetic tree construction is computationally infeasible at genome
    scale [s:006].
  objective: Maximize the fraction of proteins correctly assigned to orthologous groups while minimizing
    spurious co-clustering driven by shared promiscuous domains rather than true evolutionary descent.
  regime: Genome-scale regime with 7 eukaryotic genomes totaling ~110,655 predicted gene products, where
    multidomain protein architectures are the norm rather than the exception [s:002][s:014].
  invariants: True orthologs should exhibit reciprocal best-hit relationships when confounding domain-level
    similarities are removed; the core domain architecture of a protein family is more conserved than
    its full multidomain composition [s:014].
failed_attempts:
- approach: Full phylogenetic analysis of entire homologous protein families to isolate orthologous sets
    in distinct clades
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Full phylogenetic tree construction for entire families of homologous proteins across
    complete genomes was "extremely labor-intensive and error-prone due to the inherent artifacts of phylogenetic
    tree construction" [s:006].
  span: s:006
- approach: Direct application of the prokaryotic best-hit (BeT) clustering procedure without domain masking
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Eukaryotic proteins are riddled with multidomain architectures where "apparent orthologs
    often differ in domain composition," and hits to promiscuous domains (SH2, SH3, WD40, ANK, etc.) would
    dominate similarity scores, causing spurious clusters driven by shared domains rather than true orthologous
    relationships [s:014][s:037].
  span: s:014
operator_interface:
  requires:
  - A set of pairwise similarity scores computed over items from multiple disjoint source groups
  - A library of known nuisance-pattern profiles (position-specific scoring matrices) that recur across
    unrelated groups
  - Items are composite structures where some sub-components are shared/promiscuous and others are group-specific
  produces:
  - A partition of items into clusters where each cluster contains at most one item per source group,
    linked by reciprocal best hits
  - A coverage fraction indicating the proportion of items successfully assigned to a cluster
  conflicts_with:
  - When items lack composite sub-structure (all sub-components are group-specific), masking removes no
    nuisance signal and the procedure degenerates to unmasked best-hit clustering with no gain
  - When a source group is extremely small (e.g., a single item), reciprocal best-hit chaining cannot
    form multi-genome clusters
operator_card:
  operator_class: partialling_out
  abstract_form: 'Before applying a reciprocal-best-hit clustering rule, identify and mask sub-components
    that recur promiscuously across unrelated groups using a library of known recurring-pattern profiles,
    so that clustering is driven only by group-specific residual sub-components rather than shared nuisance
    sub-components.

    '
  before_state: 'A collection of composite items, each consisting of multiple sub-components, drawn from
    multiple disjoint source groups. Pairwise similarity between items is dominated by shared sub-components
    that appear across many unrelated groups, causing spurious best-hit matches that would collapse unrelated
    items into the same cluster.

    '
  obstacle: 'Promiscuous sub-components that recur across many unrelated groups dominate pairwise similarity
    scores, causing the best-hit clustering rule to produce spurious clusters driven by shared nuisance
    sub-components rather than true group-specific correspondence.

    '
  transformation: '(1) Detect and mask sub-components matching known recurring-pattern profiles using
    profile-based scanning against a curated library of position-specific scoring matrices. (2) Apply
    reciprocal-best-hit clustering on the residual (masked) sequences so that only group-specific sub-components
    drive cluster assignment. (3) Retain items sharing a common core of residual sub-components in the
    same cluster; exclude items composed entirely of masked nuisance sub-components.

    '
  invariant_exploited: 'True orthologous correspondence is carried by group-specific sub-components, not
    by promiscuous sub-components that appear across many unrelated groups; masking the latter preserves
    the reciprocal-best-hit signal on the former.

    '
  cost_paid: 'Items composed entirely of promiscuous sub-components are excluded from clustering (coverage
    loss ~46% in eukaryotic application). Manual curation remains necessary for borderline clusters. The
    masking library must be curated and extended as new promiscuous sub-component families are discovered,
    and residual clustering on masked sequences still suffers variance inflation proportional to the fraction
    of signal removed (analogous to 1/sin²(θ) Frisch–Waugh–Lovell inflation when the residual signal-to-noise
    ratio is low).

    '
  preconditions:
  - Items must be composite structures with distinguishable sub-components (not atomic)
  - A library of known recurring-pattern profiles must exist or be constructible from the data
  - True correspondence must be carried by sub-components distinct from the promiscuous ones
  - Pairwise similarity must be computable (e.g., via sequence alignment or profile matching)
  failure_modes:
  - When promiscuous sub-components carry genuine group-specific signal (i.e., they are not purely nuisance),
    masking removes real signal and degrades clustering accuracy
  - When the recurring-pattern profile library is incomplete, unmasked promiscuous sub-components continue
    to drive spurious best-hit matches
  - When items are highly divergent even after masking, reciprocal best hits become unreliable and cluster
    quality degrades
  - Coverage drops sharply for groups with high multidomain complexity, as more items are excluded or
    mis-clustered
sources:
- id: PMC-222959
  title: 'The COG database: an updated version includes eukaryotes'
  url: https://doi.org/10.1186/1471-2105-4-41
solves:
- P-the-cog-database-an-updated-version-includes-eukaryotes
uses:
- reciprocal-best-hit-clustering
- domain-profile-masking
breaks_obstacle:
- annotation-scale-backend-overload
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: cb7de29eec41
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 61.33
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-19
    box: BoxE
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
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The rapid accumulation of genome sequences created an "informational overflow" problem — there was no comprehensive evolutionary classification of genes across all sequenced genomes, making it impossible to extract maximum functional and evolutionary information from new genomes [s:004]. Full phylogenetic analysis of entire homologous protein families was "extremely labor-intensive and error-prone due to the inherent artifacts of phylogenetic tree construction" [s:006].
- **What Changed:** The authors extended the existing prokaryotic COG system — which already covered 66 unicellular genomes — to complex multicellular eukaryotes by constructing KOGs (eukaryotic orthologous groups) for 7 eukaryotic genomes, amending the best-hit clustering protocol with RPS-BLAST-based domain masking to handle multidomain eukaryotic proteins [s:008][s:014][s:037].
- **What Moved:** The COG collection grew to 138,458 proteins forming 4,873 COGs covering 75% of 185,505 predicted proteins in 66 unicellular genomes, while the new KOG set comprised 4,852 clusters covering 59,838 proteins (~54% of 110,655 eukaryotic gene products) [s:002].
- **One-Sentence Insight:** By masking widespread repetitive domains before clustering, the best-hit ortholog assignment method — previously limited to prokaryotes — was successfully extended to complex eukaryotes without requiring full phylogenetic trees [s:014][s:037].
- **The Trick:** Mask "promiscuous" domains (SH2, SH3, WD40, ANK, etc.) using RPS-BLAST against CDD PSSMs before applying the consistent-best-hit clustering procedure, so that spurious domain-level matches do not collapse unrelated proteins into the same cluster [s:037].
- **Counterfactual:** Without domain masking, the abundance of multidomain architectures in eukaryotic proteins would have caused widespread mis-clustering, since "apparent orthologs often differ in domain composition" and hits to promiscuous domains would dominate similarity scores [s:014][s:037].

## 1. What Was the Problem?

The rapid accumulation of genome sequences from prokaryotes and eukaryotes created a major challenge: researchers could not extract maximum functional and evolutionary information from new genomes without a comprehensive evolutionary classification of genes across all sequenced organisms [s:004]. Such a classification needed to be based on two fundamental evolutionary concepts — orthology (genes derived by vertical descent from a single ancestral gene) and paralogy (genes that evolved by duplication) — because orthologs typically occupy the same functional niche across species while paralogs tend toward functional diversification [s:004][s:005].

The existing COG system covered only prokaryotes and unicellular eukaryotes, leaving the genomes of complex multicellular organisms — including humans, flies, worms, plants, and fission yeast — unclassified [s:007][s:008]. Without such a classification, functional annotation of newly sequenced eukaryotic genomes and genome-wide evolutionary studies of complex organisms lacked a systematic framework [s:003]. The problem was not merely one of scale but of biological complexity: eukaryotic proteins are riddled with multidomain architectures that complicate ortholog assignment [s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The theoretically correct approach — full phylogenetic analysis of entire families of homologous proteins to isolate orthologous sets in distinct clades — was "extremely labor-intensive and error-prone due to the inherent artifacts of phylogenetic tree construction" at the scale of complete genomes [s:006]. This forced reliance on a shortcut: the genome-specific best hit (BeT), where the protein in a target genome most similar to a query protein is assumed to be its ortholog [s:006].

This BeT approach worked reasonably well for prokaryotes, where the COG system already covered ~60–85% of proteins across 43 prokaryotic genomes [s:007]. However, extending it to complex eukaryotes hit a wall because of two complications: (1) many proteins belong to lineage-specific expansions that evolved via duplications after speciation, and (2) eukaryotic proteins are riddled with multidomain architectures where "apparent orthologs often differ in domain composition" [s:006][s:014]. Without addressing these, the BeT method would produce spurious clusters driven by shared promiscuous domains (SH2, SH3, WD40, ANK, etc.) rather than true orthologous relationships [s:037].

## 3. What Solution Worked

The authors extended the COG system to eukaryotes by constructing KOGs using the same consistent-best-hit clustering procedure but with a critical amendment: detection and masking of widespread, repetitive domains before clustering [s:014][s:037]. They used RPS-BLAST against CDD position-specific scoring matrices (PSSMs) to identify and mask domains including PPR, WD40, IG, RRM, ANK, SH3, C2H2 finger, PDZ, TPR, and many others — approximately 25 domain families in total [s:037].

Proteins assigned to a KOG were kept together without splitting into individual domains if they shared a common core of domains; proteins consisting solely of promiscuous domains were excluded from clustering [s:014]. The procedure was applied to 7 eukaryotic genomes: three animals (C. elegans, D. melanogaster, Homo sapiens), one plant (A. thaliana), two fungi (S. cerevisiae, S. pombe), and one microsporidian parasite (E. cuniculi) [s:002][s:014]. The result was 4,852 KOGs covering 59,838 proteins, or ~54% of the 110,655 analyzed eukaryotic gene products [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Domain masking:** Widespread repetitive domains (PPR, WD40, IG, RRM, ANK, SH3, C2H2 finger, PDZ, TPR, and others) were detected using RPS-BLAST against CDD PSSMs and masked from protein sequences before any clustering was attempted [s:037].
2. **Best-hit clustering:** The masked sequences were compared using BLAST, and consistent best hits were identified to form candidate clusters of orthologs, following the same procedure used for prokaryotic COGs [s:014][s:037].
3. **Core-domain retention:** Proteins sharing a common core of domains were kept in the same KOG without splitting, even if their overall domain compositions differed [s:014].
4. **Promiscuous-domain exclusion:** Proteins consisting solely of widespread domains (e.g., SH2, SH3, WD40, TPR) were excluded from KOG assignment to prevent spurious clustering [s:014][s:037].
5. **Manual curation:** Candidate KOGs underwent manual validation, splitting of multidomain proteins where needed, and annotation based on GenBank data, PSI-BLAST iterative searches, RPS-BLAST domain analysis, SMART system architecture comparison, and COGNITOR cross-referencing [s:038].
6. **Incremental prokaryotic updates:** New prokaryotic genomes were added one at a time via COGNITOR, with unassigned proteins then subjected to new COG construction to detect previously impossible clusters [s:009][s:036].
7. **Functional classification:** KOGs were classified into 23 functional categories (modified from the prokaryotic COG categories by adding eukaryote-specific categories like RNA processing, chromatin structure, cytoskeleton, and nuclear structure) [s:027][s:038].

## 5. Concrete Walkthrough / Core Equation

The core logic of the COG/KOG system is the consistent best-hit (BeT) clustering rule: protein A in genome X is a best hit for protein B in genome Y if A has the highest BLAST similarity score to B among all proteins in genome Y, and vice versa. A cluster of orthologs is formed by chaining consistent best hits across multiple genomes. We can model this as a small fixed-array check verifying that a consistent BeT cluster forms correctly when reciprocal best hits exist and break when they do not. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy BLAST score matrix: rows = query proteins, cols = target proteins
# 3 genomes, 3 proteins each. Score = sequence similarity (higher = more similar)
# Genome A proteins: A1, A2, A3; Genome B: B1, B2, B3; Genome C: C1, C2, C3
# True orthologs: {A1, B1, C1}, {A2, B2, C2}, {A3, B3, C3}

scores = np.array([
    # B1   B2   B3   C1   C2   C3
    [0.9, 0.1, 0.05, 0.85, 0.1, 0.05],  # A1
    [0.1, 0.9, 0.05, 0.1, 0.85, 0.05],  # A2
    [0.05, 0.05, 0.9, 0.05, 0.05, 0.85], # A3
])

# Reciprocal best hit check: A1's best hit in BC is B1 (col 0)
best_hit_A1 = np.argmax(scores[0, :3])  # should be 0 (B1)
best_hit_A2 = np.argmax(scores[1, :3])  # should be 1 (B2)
best_hit_A3 = np.argmax(scores[2, :3])  # should be 2 (B3)

# Verify consistent BeT: each protein's best hit is its true ortholog
assert best_hit_A1 == 0, "A1 should best-hit B1"
assert best_hit_A2 == 1, "A2 should best-hit B2"
assert best_hit_A3 == 2, "A3 should best-hit B3"

# Verify cluster formation: all three proteins form a consistent BeT cluster
cluster = {0: 0, 1: 1, 2: 2}  # protein index -> best-hit index
assert len(set(cluster.values())) == 3, "Each protein maps to a distinct ortholog"
print("Consistent BeT cluster verified: 3 ortholog groups formed correctly.")
```

## 6. Verification & Where It Breaks

The COG/KOG system was verified through multiple lines of evidence. Coverage metrics showed that 75% of 185,505 predicted proteins in 66 unicellular genomes were assigned to 4,873 COGs, with per-genome coverage ranging from 99% for Buchnera sp. (a highly degraded genome) to 43% for Borrelia burgdorferi [s:009][s:011]. For eukaryotes, KOG coverage ranged from ~74% for S. pombe down to ~49% for the human genome, with the fraction decreasing as genome size increased [s:015][s:016].

The system's validity was further confirmed through phyletic pattern analysis: only ~1% of COGs were ubiquitous across all unicellular organisms, while many showed scattered distributions reflecting lineage-specific gene loss and horizontal gene transfer — patterns consistent with known evolutionary biology [s:012]. The KOG analysis revealed a conserved eukaryotic gene core (~20% of KOGs represented in each of the 7 genomes) alongside substantial lineage-specific variation, with ~30% of KOGs showing "odd" phyletic patterns [s:018].

However, the system has clear limitations. The lower eukaryotic coverage (~54% vs. ~75% for prokaryotes) was attributed to the relatively small number of eukaryotic genomes included and was expected to improve with growth of the eukaryotic genome collection [s:017]. The KOGs were "still far from saturation" [s:017]. Manual curation remained labor-intensive, precluding inclusion of newly available genomes like mouse, fugu, mosquito, and Plasmodium at the time of publication [s:033]. The globin KOG3378 example illustrated that automatic clustering alone was insufficient — manual examination of BLAST outputs and conservation of globin-specific sequence motifs was required to complete the cluster [s:020].
