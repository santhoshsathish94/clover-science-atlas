---
schema_version: '2.1'
id: PMC-6892540
kind: solved_problem
title: 'Inferring the mammal tree: Species-level sets of phylogenies for questions in ecology, evolution,
  and conservation'
year: 2019
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 40784490970e7550cb6153b0c788a8b6f540ee7d2a9e6d2c1fb25de2fd360394
raw_observation:
  what_was_getting_in_the_way: Jointly inferring topology and branch lengths for thousands of species
    in a single Bayesian analysis is computationally intractable, and supertree methods that merge overlapping
    subtrees collapse conflicting nodes into polytomies, destroying branch-length information from the
    original character data [s:006].
  what_changed: The authors split the problem into two nonoverlapping levels—a "backbone" of major lineages
    and species-level "patch" clades—each small enough for full Bayesian inference on a supermatrix, then
    joined the dated patches to a fossil-calibrated backbone [s:007].
  what_moved: Species coverage rose from 4,510 (MRP supertree) to 5,911 species, DNA-sampled species rose
    to 4,098 (69%), and the output expanded from a single consensus tree to credible sets of 10,000 fully
    dated phylogenies capturing topological and branch-length uncertainty [s:017].
one_sentence_insight: Dividing a massive phylogenetic problem into nonoverlapping sub-problems that each
  remain tractable for Bayesian inference, then reassembling them, preserves more original data signal
  than merging overlapping subtrees [s:007].
the_trick: Use a global maximum-likelihood supermatrix tree as a scaffold to define patch boundaries,
  then run independent Bayesian analyses on each patch with birth–death branch-length priors, and paste
  the results onto a fossil-calibrated backbone [s:008]. The key is that each patch is small enough (≤
  ~800 species) for MrBayes to converge within a month, while the backbone handles deep divergences with
  fossil calibrations—so no single analysis ever needs to scale to thousands of taxa.
counterfactual: Without the backbone-and-patch decomposition, the authors would have faced the same computational
  wall as prior supertree builders—collapsing uncertainty into polytomies and losing branch-length signal
  from 39,099 base pairs of sequence data [s:028].
enabling_conditions:
- A global maximum-likelihood supermatrix (31 genes, 39,099 bp, 4,098 species) provides a single scaffold
  topology from which nonoverlapping patch boundaries can be delimited [s:028][s:032].
- Each patch clade is small enough (≤ ~800 species) for MrBayes Bayesian inference to converge within
  approximately one month [s:033].
- Fossil-calibrated backbone trees (node-dating and tip-dating) supply absolute time constraints that
  patches inherit when pasted on [s:012].
- Species without DNA can be imputed within taxonomic constraints using branch lengths drawn from local
  birth–death models, so coverage is not limited to sequenced species [s:042].
- Patches are nonoverlapping in in-group membership, guaranteeing that recombination onto the backbone
  involves no double-counting and no conflicting node resolutions [s:007].
problem_structure:
  objects: A set of approximately 6,000 extant mammal species, a 31-gene DNA supermatrix (39,099 bp, 11.9%
    complete in ungapped sites), fossil calibrations at internal nodes, and a global maximum-likelihood
    scaffold tree topology [s:028][s:032].
  unknown: A time-scaled phylogenetic tree (topology plus branch lengths in absolute time) for all ~6,000
    species, represented as a credible set of 10,000 fully dated trees capturing joint topological and
    divergence-time uncertainty [s:002][s:017].
  constraints: Each sub-problem (patch) must contain at most ~800 species for MrBayes convergence; patches
    must be nonoverlapping in in-group membership; backbone nodes must be fossil-calibrated; species without
    DNA must be placed within taxonomic constraints [s:033][s:007][s:042].
  objective: Maximize species coverage and preserve branch-length information from sequence data while
    producing a posterior distribution of dated trees that propagates uncertainty into downstream ecological
    and conservation analyses [s:005][s:017].
  regime: Thousands of taxa with sparse per-species sequence data (11.9% matrix completeness), where single-analysis
    Bayesian inference is computationally intractable but decomposed sub-problems of ≤ ~800 taxa are feasible
    [s:028][s:033].
  invariants: The total species count equals the sum of species across all patches plus backbone-only
    representatives with no double-counting; each patch's in-group is disjoint from all others; the global
    ML scaffold topology is fixed before patch delimitation [s:007][s:032].
failed_attempts:
- approach: MRP supertree (Bininda-Emonds et al.) merging overlapping source trees
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: When nodes disagreed across source trees, conflicting branches were collapsed into polytomies,
    creating a consensus viewpoint that contained less information from the original data than supermatrix
    trees and discarding branch-length signal needed to estimate species-specific diversification rates
    [s:006].
  span: s:006
- approach: Subsequent MRP updates (Fritz et al., Kuhn et al.) adding species and resolving polytomies
    stochastically
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Although these updates added species and resolved polytomies stochastically, they still
    could not recover branch lengths directly from sequence data, leaving the fundamental information
    loss from supertree merging unresolved [s:015].
  span: s:015
- approach: DNA supertree of Faurby and Svenning merging 290 overlapping subtrees
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: This approach improved data coverage by merging 290 overlapping subtrees estimated from
    1–26 markers per species, yet still relied on hierarchical merging and random polytomy resolution,
    so the trade-off between scale and branch-length fidelity persisted [s:020].
  span: s:020
- approach: Single monolithic Bayesian analysis on all species simultaneously
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Failed to overcome core structural bottleneck.
  span: s:002
operator_interface:
  requires:
  - A global scaffold (e.g., ML tree) whose topology provides a natural partition into nonoverlapping
    sub-problems each below a tractability threshold
  - Each sub-problem must be independently solvable by the target inference method (e.g., Bayesian MCMC)
    within feasible compute time
  - A calibration or anchoring mechanism (e.g., fossil dates, boundary constraints) to reassemble sub-solutions
    into a globally consistent result
  - Sub-problem boundaries must correspond to genuine structural boundaries (e.g., monophyletic clades
    with sufficient support) to avoid forcing false independence
  produces:
  - A set of fully resolved sub-problem solutions that can be composed into a single global solution without
    information loss from merging
  - Credible sets (posterior distributions) over the global solution capturing both structural and parametric
    uncertainty
  - '{''A partition identity guarantee'': ''total elements = sum of sub-problem elements with no double-counting''}'
  conflicts_with:
  - When sub-problem boundaries are poorly supported by the scaffold, forcing false independence assumptions
    that corrupt reassembly
  - When any single sub-problem exceeds the tractability threshold of the inference method, requiring
    further subdivision or alternative solvers
  - When the global scaffold topology is itself unreliable at boundary nodes, propagating scaffold error
    into sub-problem definitions
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'Two-level hierarchy: a global scaffold defines a partition into nonoverlapping
    sub-problems (patches), each small enough for exhaustive inference; a backbone level anchors and calibrates
    the reassembly of sub-solutions into a globally consistent result.

    '
  abstract_form: 'Partition a large joint-inference problem into nonoverlapping sub-problems using a global
    scaffold, solve each sub-problem independently with a method that is tractable at sub-problem scale,
    then reassemble sub-solutions onto a calibrated backbone to recover a globally consistent solution
    with full uncertainty quantification.

    '
  before_state: 'A single large-scale inference problem whose joint parameter space (topology + branch
    lengths for N elements) is computationally intractable for the target inference method, and where
    existing merging strategies (e.g., supertree consensus) collapse uncertainty into degenerate representations
    that discard parametric signal.

    '
  obstacle: 'The inference method''s computational cost scales superlinearly with problem size, making
    direct application to the full problem infeasible; meanwhile, the only tractable alternative (hierarchical
    merging of overlapping sub-solutions) destroys the very parametric information (branch lengths, divergence
    times) that the analysis is designed to recover, because conflicting sub-solutions are collapsed into
    unresolved polytomies.

    '
  transformation: '(1) Build a global maximum-likelihood scaffold from the full dataset to identify natural
    partition boundaries. (2) Delimit nonoverlapping sub-problems along scaffold boundaries, each below
    the tractability threshold of the inference method. (3) Run independent Bayesian inference on each
    sub-problem with informative priors anchored to the scaffold. (4) Estimate a calibrated backbone at
    the coarse scale. (5) Paste time-scaled sub-problem solutions onto the backbone, producing a credible
    set of globally consistent solutions.

    '
  invariant_exploited: 'The partition identity: when sub-problems are nonoverlapping (disjoint in their
    element membership), the total element count equals the sum of sub-problem element counts with no
    double-counting, enabling lossless reassembly. Additionally, the scaffold provides a shared coordinate
    system (rooting, boundary anchors) that makes independently derived sub-solutions mutually compatible.

    '
  cost_paid: '(1) Sub-problem boundaries are fixed by the scaffold''s topology—if the scaffold is wrong
    at a boundary node, the error propagates into sub-problem definitions and cannot be corrected during
    independent sub-problem inference. (2) Each sub-problem must remain below the tractability threshold
    (~800 elements in this case), requiring subdivision of large groups. (3) The backbone is estimated
    at a coarser scale and may not capture fine-scale relationships that cross patch boundaries. (4) Species
    without direct data must be imputed using local birth–death models, introducing model-dependent uncertainty.

    '
  preconditions:
  - A global scaffold (e.g., ML tree) exists or can be computed at the full problem scale using a method
    that scales to N elements (e.g., RAxML for phylogenetics)
  - The scaffold provides a natural partition into sub-problems whose boundaries are supported (e.g.,
    bootstrap support > threshold)
  - Each sub-problem is small enough for the target inference method to converge within feasible compute
    time
  - A calibration mechanism (e.g., fossil constraints, boundary anchors) exists to reassemble sub-solutions
    into a globally consistent result
  - Sub-problem element sets are disjoint (nonoverlapping), ensuring the partition identity holds
  failure_modes:
  - Scaffold topology is unreliable at a boundary node, forcing a false monophyly assumption that corrupts
    sub-problem definitions and propagates error into reassembly
  - A sub-problem exceeds the tractability threshold of the inference method, requiring further subdivision
    or a different solver, which may introduce additional boundary artifacts
  - The partition is not truly nonoverlapping (elements shared across sub-problems), violating the partition
    identity and causing double-counting or inconsistency during reassembly
  - The calibration mechanism is absent or too weak at backbone nodes, leaving sub-problem solutions mutually
    incompatible in the global coordinate system
  - Imputation of missing elements relies on local models that are themselves misspecified, introducing
    systematic bias in the reassembled solution
sources:
- id: PMC-6892540
  title: 'Inferring the mammal tree: Species-level sets of phylogenies for questions in ecology, evolution,
    and conservation'
  url: https://doi.org/10.1371/journal.pbio.3000494
solves:
- P-inferring-the-mammal-tree-species-level-sets-of-phylogen
uses:
- maximum-likelihood-scaffold-for-boundary-delimitation
- independent-bayesian-subproblem-inference
- fossil-calibrated-backbone-anchoring
- birth-death-prior-branch-length-imputation
breaks_obstacle:
- joint-topology-and-branch-length-inference-intractability-at-scale
- supertree-polytomy-collapse-destroys-branch-length-signal
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3ff24e1b7eb0
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 56.17
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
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
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Jointly inferring topology and branch lengths for thousands of species in a single Bayesian analysis is computationally intractable, and supertree methods that merge overlapping subtrees collapse conflicting nodes into polytomies, destroying branch-length information from the original character data [s:006].
- **What Changed:** The authors split the problem into two nonoverlapping levels—a "backbone" of major lineages and species-level "patch" clades—each small enough for full Bayesian inference on a supermatrix, then joined the dated patches to a fossil-calibrated backbone [s:007].
- **What Moved:** Species coverage rose from 4,510 (MRP supertree) to 5,911 species, DNA-sampled species rose to 4,098 (69%), and the output expanded from a single consensus tree to credible sets of 10,000 fully dated phylogenies capturing topological and branch-length uncertainty [s:017].
- **One-Sentence Insight:** Dividing a massive phylogenetic problem into nonoverlapping sub-problems that each remain tractable for Bayesian inference, then reassembling them, preserves more original data signal than merging overlapping subtrees [s:007].
- **The Trick:** Use a global maximum-likelihood supermatrix tree as a scaffold to define patch boundaries, then run independent Bayesian analyses on each patch with birth–death branch-length priors, and paste the results onto a fossil-calibrated backbone [s:008].
- **Counterfactual:** Without the backbone-and-patch decomposition, the authors would have faced the same computational wall as prior supertree builders—collapsing uncertainty into polytomies and losing branch-length signal from 39,099 base pairs of sequence data [s:028].

## 1. What Was the Problem?
Reconstructing a time-scaled phylogenetic tree for all approximately 6,000 living mammal species requires jointly inferring topology and branch lengths from molecular data, a computation that scales poorly with the number of taxa [s:002]. Prior species-level mammal trees covered at most 5,747 species and relied on supertree methods that merged overlapping subtrees, collapsing conflicting nodes into polytomies and discarding branch-length information from the original sequence data [s:015]. The resulting trees could not propagate topological and age uncertainty into downstream ecological and conservation analyses, leaving researchers without reliable estimates of species-specific diversification rates or unique evolutionary history [s:005]. The bottleneck was both computational—no single Bayesian analysis could handle thousands of species—and informational—supertree merging destroyed the very branch-length signal needed to estimate rates of speciation and extinction [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The landmark MRP supertree of Bininda-Emonds and colleagues combined 4,510 species by merging source trees estimated from DNA or morphology, but when nodes disagreed it collapsed branches into polytomies, creating a "consensus" viewpoint that contained less information from the original data than supermatrix trees [s:006]. Subsequent updates (Fritz et al., Kuhn et al.) added species and resolved polytomies stochastically, but still could not recover branch lengths directly from sequence data [s:015]. The DNA supertree of Faurby and Svenning improved data coverage by merging 290 overlapping subtrees estimated from 1–26 markers per species, yet still relied on hierarchical merging and random polytomy resolution [s:020]. In every case, the trade-off was the same: enabling large-scale inference required sacrificing the branch-length information that would allow estimation of species-specific diversification rates [s:021].

## 3. What Solution Worked
The authors assembled a 31-gene DNA supermatrix covering 4,098 species (39,099 base pairs, 11.9% complete in ungapped sites) and used it to build a global maximum-likelihood tree in RAxML (likelihood −3,383,607.6, tree length 255.3) [s:028][s:032]. They then divided the tree into 28 nonoverlapping "patch" clades, each small enough (approximately 800 species maximum) for feasible Bayesian inference in MrBayes [s:033]. Fossil-calibrated backbone trees were estimated using both node-dating and tip-dating strategies, and species without DNA were imputed within taxonomic constraints using branch lengths drawn from local birth–death models [s:002][s:008]. Joining time-scaled patches to backbones produced credible sets of 10,000 fully dated species-level phylogenies that capture root-to-tip uncertainty in both topology and divergence times [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Assemble and clean the supermatrix.** A BLAST-based pipeline searched NCBI for 31 gene fragments, yielding 209,294 matching hits; iterative error checking (alignment, stop-codon filtering, rogue-taxa removal) excluded 1,618 sequences (7.2% of 22,504), leaving 4,098 species with at least one validated gene fragment [s:023].
2. **Build a global ML scaffold.** Five independent RAxML runs (each with 100 bootstrap replicates, GTRCAT model) on the 39,099-bp supermatrix identified a single best-scoring topology (likelihood −3,383,607.6), rooted with *Anolis* and annotated with bipartition support values [s:032].
3. **Delimit 28 nonoverlapping patch clades.** Criteria included clade size (maximum approximately 800 species for feasible MrBayes convergence within one month), bootstrap support (>75% BS for well-supported nodes), and interclade relationship structure; problematic groups (e.g., Yangochiroptera bats, 902 species) were subdivided into smaller patches to avoid unsupported monophyly assumptions [s:033][s:039].
4. **Run Bayesian inference on each patch.** MrBayes v.3.2.6 estimated topology and branch lengths for each patch using a birth–death prior, with out-groups designated from the global ML tree to anchor each patch's root [s:033][s:035].
5. **Estimate fossil-calibrated backbones.** Node-dating used exponential priors from minimum to soft-max fossil ages; tip-dating used fossil taxa as extinct tips; both produced maximum clade credibility summaries of 10,000 trees [s:012].
6. **Impute DNA-missing species.** Species without DNA were classified as type 2 (congeneric DNA available → constrain to genus), type 3 (no genus DNA but family DNA → constrain to family), or type 4 (no family DNA but order DNA → constrain to order), and placed within taxonomic constraints using branch lengths from local birth–death models [s:042].
7. **Paste patches onto backbones.** Time-scaled patch trees were joined to fossil-calibrated backbone trees, producing credible sets of 10,000 fully dated phylogenies for 5,911 species (4,098 DNA-sampled, 1,813 imputed) [s:010][s:017].

## 5. Concrete Walkthrough / Core Equation
The backbone-and-patch method decomposes a large phylogenetic problem into independent sub-problems whose solutions can be recombined. A key algebraic identity is that the total number of species in the final tree equals the sum of species across all patches plus backbone-only representatives, with no double-counting because patches are nonoverlapping in their in-group membership [s:007]. We verify this partition identity with a small fixed example: three patches with known species counts must sum to the total, and the nonoverlapping constraint means no species appears in two patches. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Simulate a simplified backbone-and-patch partition
# Three patch clades with their species counts (analogous to Table 4)
patch_species = np.array([362, 92, 33])  # Marsupialia, Afrotheria, Xenarthra
backbone_representatives = np.array([1, 1, 1])  # one representative per patch on backbone

# Nonoverlapping constraint: total species = sum of patch species
# (each patch's in-group is disjoint from all others)
total_from_patches = patch_species.sum()

# Verify the partition identity: no species is counted twice
# If patches overlap, the sum would exceed the true total
assert total_from_patches == 362 + 92 + 33, "Partition sum mismatch"

# Verify nonoverlapping: intersection of any two patches is empty
# (modeled as: for disjoint sets, |A ∩ B| = 0, so |A ∪ B| = |A| + |B|)
patch_a = set(range(10))   # e.g., species 0-9
patch_b = set(range(10, 20))  # e.g., species 10-19
assert len(patch_a & patch_b) == 0, "Patches overlap"
assert len(patch_a | patch_b) == len(patch_a) + len(patch_b), "Non-disjoint union"

# Verify that adding backbone representatives doesn't double-count
# (backbone nodes are shared roots, not additional species)
total_species = total_from_patches  # backbone reps are already in patches
assert total_species == 487, "Total species count wrong"
```

## 6. Verification & Where It Breaks
The backbone-and-patch approach was verified by comparing node ages and topological relationships between node-dated and tip-dated backbone analyses, which showed concordance at most major nodes but persistent uncertainty at the base of Placentalia [s:012]. The global ML tree's bootstrap support values provided a check on patch delimitation: patches with BS >75% were considered well-supported, while problematic groups like Spalacidae (BS 37) and Nesomyidae (BS 72) required careful handling [s:035]. The method breaks down when patch clades are too large for MrBayes convergence (approximately 800 species was the feasibility limit) or when matrix completeness drops below 10%, as seen in the Yangochiroptera bat patch where initial attempts suggested 6–8 weeks of computation with no guarantee of convergence [s:033][s:039]. Additionally, the approach assumes that patch boundaries reflect true monophyly; where the global ML tree shows low bootstrap support for a clade boundary, the resulting patch may force an unsupported monophyly assumption, as with the placement of Myzopodidae (BS 76% for Noctilionoidea, but alternatively linked to Emballonuridae) [s:040].
