---
schema_version: '2.1'
id: PMC-5001611
kind: solved_problem
title: NCBI prokaryotic genome annotation pipeline
year: 2016
streams:
- biology-genetics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: public-domain
source_sha256: 94891486956d31074605a443a904e7020b6c9de713606fe25f0a9c10b4e3744b
one_sentence_insight: PGAP annotates prokaryotic genomes by running alignment-based
  evidence first and feeding those alignment footprints as constraints into a self-training
  ab initio gene finder, so comparative data guides rather than conflicts with statistical
  prediction.
the_trick: A two-pass architecture where the first pass aligns core-clade proteins
  via tBLASTn and ProSplign (a frameshift-aware aligner) and repairs frameshifts,
  generating interval footprints that constrain GeneMarkS+ predictions. The second
  pass uses predicted gene "seeds" to search a broader RefSeq protein database, iteratively
  refining gene models and resolving start-site selection through a voting mechanism
  weighted by cluster representation.
counterfactual: 'Without the alignment-first design, pipelines that run ab initio
  prediction before alignment face a fundamental reconciliation problem: ab initio
  predictions and alignment-based predictions frequently conflict, and computational
  resources are wasted on predictions that must later be overridden.'
enabling_conditions:
- Availability of clade-specific core protein clusters (genes present in at least
  80% of clade members) as alignment targets
- Frameshift-aware aligner (ProSplign) capable of detecting and repairing frameshifted
  genes during the first pass
- GeneMarkS+ hidden semi-Markov model that accepts external evidence hints (alignment
  footprints, RNA footprints, CRISPR labels) to restrict possible genome parses via
  Viterbi
- Clade assignment via 23 universal ribosomal protein markers to select the correct
  core protein set for each input genome
- Curated reference databases (RefSeq Targeted Loci, Rfam covariance models, SwissProt,
  prokaryotic protein clusters) for RNA detection and protein naming
problem_structure:
  objects: Prokaryotic genomic DNA sequences, protein-coding gene models (start site,
    end site, reading frame), RNA gene loci (rRNA, tRNA, ncRNA), CRISPR regions, clade-specific
    core protein clusters, and alignment footprints (interval labels on the genome).
  unknown: The complete set of protein-coding gene models (positions, frames, start
    sites) and functional RNA gene annotations across an entire prokaryotic genome,
    plus protein function assignments.
  constraints: Gene models must be consistent with alignment evidence from core-clade
    proteins, must respect reading frames (with possible frameshift corrections),
    must not overlap CRISPR or RNA gene regions, and start-site selection must be
    justified by weighted alignment evidence. The hidden semi-Markov model enforces
    structural validity of gene parses.
  objective: Maximize agreement with curated reference annotations (e.g., 3' end matching
    above 98%) while producing a complete, QC-validated annotation suitable for GenBank/RefSeq
    submission.
  regime: Large-scale batch annotation of thousands of prokaryotic genome assemblies
    spanning diverse species, where genomes of different strains of the same species
    can vary considerably in size, gene content, and nucleotide composition.
  invariants: Core protein clusters (genes present in ≥80% of clade members) are conserved
    across strains of the same species; the 23 universal ribosomal protein markers
    are invariant enough to assign clade membership; reading frame integrity (after
    frameshift repair) is preserved through both passes.
failed_attempts:
- approach: Ab initio-first pipelines (including the previous NCBI PGAAP version)
    that run GeneMarkS and Glimmer before alignment-based searching to reduce computational
    load
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: 'Running ab initio algorithms first created a fundamental reconciliation
    problem: ab initio predictions and alignment-based predictions frequently conflicted,
    and the pipeline had to resolve these conflicts after the fact, wasting computational
    resources on predictions that must later be overridden.'
  span: s:006
- approach: Single-pass approaches for detecting frameshifted genes and pseudogenes
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Frameshifted genes and pseudogenes were difficult to detect with
    single-pass approaches because the evidence needed to identify and repair frameshifts
    was not available until alignment-based evidence was integrated, which single-pass
    methods lacked.
  span: s:004
- approach: Start-site selection using only ab initio methods without alignment-weighted
    voting
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Start-site selection among alternative start codons lacked sufficient
    evidence when only ab initio methods were used, making it impossible to reliably
    distinguish the correct start site from alternatives without comparative alignment
    data.
  span: s:024
operator_interface:
  requires:
  - A reference database of conserved core elements shared by ≥80% of a defined clade
  - A probabilistic sequential model (HSMM) capable of integrating heterogeneous external
    constraint footprints
  - A clade-assignment mechanism (e.g., universal marker set) to select the correct
    core-element subset
  produces:
  - A set of gene models (start/stop coordinates, frame, coding sequence) constrained
    by alignment footprints and resolved by weighted voting
  - Repaired genomic sequence with frameshift corrections applied in-place
  - Confidence-weighted start-site assignments derived from cluster-representative
    voting
  conflicts_with:
  - When the clade is too sparse (core set collapses to minimal universal markers),
    the pipeline degrades to pure ab initio mode and loses alignment-driven constraint
    power
  - When gene fusion/fission events are frequent, frameshift repair may misclassify
    intact genes as pseudogenes
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A two-pass iterative architecture where a first pass maps known
    conserved elements onto a target sequence to produce constraint footprints, which
    are then fed as hard/soft evidence into a self-training probabilistic sequential
    predictor in a second pass that expands coverage via seed-based database searching,
    unifying alignment-based and ab initio prediction into a single coherent pipeline
    with no post-hoc reconciliation step.

    '
  before_state: 'A target sequence of unknown annotated elements, a reference database
    of conserved elements from a defined clade, and a probabilistic sequential model
    (HSMM) with no external evidence—yielding unconstrained, potentially conflicting
    predictions if alignment and ab initio methods are run independently.

    '
  obstacle: 'Running ab initio prediction before alignment creates a reconciliation
    problem: two independent prediction sources produce conflicting gene models that
    must be resolved post-hoc, wasting computation and introducing systematic errors
    in boundary placement and start-site selection.

    '
  transformation: '(1) Align conserved reference elements to the target sequence via
    a frameshift-aware aligner, producing interval footprints. (2) Repair frameshifts
    in-place where detected. (3) Feed footprints as constraint labels into the HSMM,
    restricting the Viterbi parse to alignment-supported regions. (4) In a second
    pass, use uncovered predicted regions as seeds to search a broader database, realign,
    and re-run the constrained HSMM with all combined footprints. (5) Resolve start-site
    ambiguity by weighted voting proportional to cluster representation.

    '
  invariant_exploited: 'The Viterbi dynamic program over the HSMM admits external
    evidence as additive log-likelihood constraints on state transitions, allowing
    heterogeneous footprint types (alignment, structural RNA, repeat-mask) to be composed
    without modifying the underlying model topology or retraining.

    '
  cost_paid: 'Two full passes over the genome (alignment + HSMM inference × 2), plus
    a broader database search in the second pass; clade assignment requires a universal
    marker set; the 80% core-clade threshold may exclude relevant non-core elements
    in the first pass.

    '
  preconditions:
  - A defined clade with ≥80% core-element conservation to supply alignment targets
  - A frameshift-aware aligner (capable of indel-tolerant protein-to-DNA alignment)
  - An HSMM or equivalent sequential model that accepts external constraint footprints
    as evidence
  - A broader protein database for second-pass seed expansion beyond the core set
  failure_modes:
  - In sparse clades where the core set reduces to minimal universal markers, the
    first pass provides negligible constraint and the pipeline degrades to pure ab
    initio prediction
  - Frequent gene fusion/fission events cause frameshift repair to misclassify intact
    genes as pseudogenes, reducing 3'-end match accuracy
  - Start-site voting can be dominated by large clusters, overriding correct ab initio
    predictions for genes in small or singleton clusters
sources:
- id: PMC-5001611
  title: NCBI prokaryotic genome annotation pipeline
  url: https://doi.org/10.1093/nar/gkw569
solves:
- P-ncbi-prokaryotic-genome-annotation-pipeline
uses:
- hsmm-viterbi-constrained-parsing
- weighted-cluster-voting
- frameshift-aware-alignment-repair
- iterative-seed-expansion
breaks_obstacle:
- ab-initio-alignment-reconciliation-conflict
- frameshift-pseudogene-detection-blindness
- start-site-ambiguity-under-insufficient-evidence
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 5c316bdf0755
  domain_engineer:
    role: eng-13
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 59.62
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** PGAP annotates prokaryotic genomes by running alignment-based evidence first—mapping clade-specific core proteins to the genome—and then feeding those alignment footprints as constraints into a self-training ab initio gene finder, GeneMarkS+, so that comparative data guides rather than conflicts with statistical prediction [s:006].
- **The Trick:** A two-pass architecture where the first pass aligns core-clade proteins and repairs frameshifts, and the second pass uses predicted gene "seeds" to search a broader protein database, iteratively refining gene models and start-site selection through a voting mechanism weighted by cluster representation [s:022][s:023][s:029].
- **Counterfactual:** Without the alignment-first design, pipelines that run ab initio prediction before alignment face the problem of reconciling conflicting predictions, wasting computational resources on predictions that must later be overridden [s:006].

## 1. What Was the Problem?
Prokaryotic genome sequencing had grown exponentially, with NCBI's assembly resource containing 57,890 genome assemblies representing 8,047 species as of January 2016 [s:010]. Thousands of genomes of prokaryotic species were now available, including multiple isolates of the same species, typically human pathogens [s:009]. The challenge was to automatically and accurately annotate protein-coding genes, RNA genes, and other functional elements across this vast and growing genetic information [s:002]. Genomes of different strains of the same species could vary considerably in size, gene content, and nucleotide composition [s:010]. A comprehensive approach to automatic genome annotation was critically needed to meet the challenge of timely interpretation of structure, function, and meaning of this genetic information [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The first version of the NCBI pipeline (PGAAP, developed 2001–2002) combined HMM-based gene prediction (GeneMarkS and Glimmer) with protein similarity searches against COGs and NCBI Prokaryotic Clusters [s:003]. However, other published pipelines—including the previous NCBI version—attempted to run ab initio algorithms first to reduce computational load on alignment-based searching [s:006]. This created a fundamental reconciliation problem: ab initio predictions and alignment-based predictions frequently conflicted, and pipelines had to resolve these conflicts after the fact [s:006]. Additionally, frameshifted genes and pseudogenes were difficult to detect with single-pass approaches, and start-site selection among alternative codons lacked sufficient evidence when only ab initio methods were used [s:004][s:024].

## 3. What Solution Worked
PGAP introduced a pan-genome approach to protein annotation, using clade-specific core protein clusters (genes present in at least 80% of clade members) as alignment targets [s:011]. The pipeline runs a two-pass design: first pass aligns core proteins via tBLASTn and ProSplign (a frameshift-aware aligner), generating footprints that constrain GeneMarkS+ predictions; second pass uses predicted gene seeds to search a broader RefSeq protein database, refining gene models and resolving frameshifts [s:022][s:023]. GeneMarkS+ integrates all evidence types—protein alignments, RNA gene footprints, CRISPR regions—into a hidden semi-Markov model via the Viterbi algorithm, with external hints restricting possible parses of the genome [s:020]. RNA genes (rRNA, tRNA, ncRNA) are predicted by BLASTn, cmsearch/Rfam, and tRNAscan-SE, while CRISPRs are detected by CRT and PILER-CR [s:014][s:015][s:017].

## 4. How & Why It Worked (Step-by-Pass, Zero Noise)
1. **Clade assignment:** Input genome is matched to a clade via 23 universal ribosomal protein markers, determining the set of core proteins used as alignment targets [s:008].
2. **RNA gene prediction:** Structural rRNAs (5S, 16S, 23S) are identified by BLASTn against curated RefSeq Targeted Loci; 5S and small ncRNAs by cmsearch with Rfam covariance models; tRNAs by tRNAscan-SE [s:014][s:015].
3. **CRISPR and phage detection:** CRT and PILER-CR identify CRISPR regions; curated phage/plasmid proteins are mapped via tBLASTn and ProSplign [s:017][s:018].
4. **First pass — core protein alignment:** Representative core-clade proteins are aligned to the genome via tBLASTn, refined by ProSplign (frameshift-aware), and transformed into interval footprints with label 'C' for GeneMarkS+ [s:022].
5. **Frameshift repair:** Where ProSplign detects frameshifts, a corrected genomic sequence is generated by adding or subtracting bases to repair the translation frame [s:022].
6. **GeneMarkS+ first run:** Integrates core protein footprints, RNA footprints, and CRISPR labels into HSMM-based ab initio prediction via Viterbi, producing initial gene models [s:020].
7. **Second pass — seed expansion:** Predicted genes not covered by core footprints become "seeds" searched via BLASTp against broader RefSeq; hits are realigned with ProSplign [s:023].
8. **Second pass — GeneMarkS+ final run:** All combined footprints (core + non-core + RNA + CRISPR) constrain the final Viterbi parse, resolving start sites by alignment-weighted voting [s:027][s:029].
9. **Protein naming:** BLASTp against all prokaryotic protein clusters, SwissProt, and curated phage proteins, filtered at 25% identity and 70% coverage thresholds [s:032].
10. **QC validation:** Built-in quality checks assess annotation completeness (minimum rRNA/tRNA sets, naming standards) before GenBank/RefSeq submission [s:038][s:039].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example of the start-site voting mechanism described in PGAP [s:029]. Suppose three core protein representatives map to a genomic region, each carrying a weight proportional to the number of proteins it represents in its cluster. Two alternative start sites are proposed by GeneMarkS+. The voting algorithm favors the start site with the highest total weight from aligned proteins. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Three core protein representatives with cluster weights
# Representative A: weight 5 (represents 5 proteins in its cluster)
# Representative B: weight 3 (represents 3 proteins in its cluster)
# Representative C: weight 7 (represents 7 proteins in its cluster)
weights = np.array([5, 3, 7])

# Two candidate start sites; each representative votes for one site
# Rep A votes for site 1, Rep B votes for site 1, Rep C votes for site 2
votes_site1 = weights[0] + weights[1]  # 5 + 3 = 8
votes_site2 = weights[2]               # 7

# Voting algorithm selects start site with higher total weight
selected_site = 1 if votes_site1 > votes_site2 else 2

# Verify: site 1 wins (8 > 7)
assert selected_site == 1, "Voting should select site 1"
assert votes_site1 == 8, "Site 1 total weight should be 8"
assert votes_site2 == 7, "Site 2 total weight should be 7"
```

## 6. Verification & Where It Breaks
PGAP was validated on 10 high-quality finished genome assemblies spanning diverse species including *E. coli* K-12, *S. typhimurium* LT2, *M. tuberculosis* H37Rv, and *N. meningitidis* MC58 [s:041]. Comparison with GenBank annotations showed that PGAP automatically matches 3' ends of genes in more than 98% of cases on average (98.2%) [s:042]. Differences beyond 2% may indicate issues with the GenBank record, such as absence of continuous curation—for example, the last updates of GenBank annotation for *N. meningitidis* MC58 and *B. subtilis* were made in 2005 and 2009, respectively [s:042]. The pipeline's robustness depends on clade density: for well-studied species with large core gene sets, ab initio prediction plays a limited role, but for less-studied species where core proteins are reduced to ribosomal protein clusters, GeneMarkS+ runs in pure ab initio mode [s:030]. Gene fusion/fission events may lead to predicting some genes as pseudogenes, potentially decreasing the number of genes matched at the 3' end [s:042].
