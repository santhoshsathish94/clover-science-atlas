---
schema_version: '2.1'
id: PMC-3431494
kind: solved_problem
title: Annotation of functional variation in personal genomes using RegulomeDB
year: 2012
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: 00fd2bb04b5c3ae95d91b2845402a28d2ac8947e48ec09bd912247306da9ea10
one_sentence_insight: Integrating heterogeneous regulatory data into a single heuristic
  scoring database lets researchers systematically prioritize which noncoding genomic
  variants are likely to disrupt regulatory function.
the_trick: Build a unified database of ~425 million regulatory annotations from diverse
  experimental and computational sources (ChIP-seq, DNase-seq, eQTL, motif scans),
  then assign each variant a confidence-tiered score (Categories 1–6) based on the
  convergence of independent evidence types. Higher-confidence categories show increasing
  enrichment for GWAS-linked SNVs, turning undifferentiated overlap lists into an
  actionable prioritization hierarchy.
counterfactual: Without integrated scoring, a researcher examining a GWAS risk locus
  would have no systematic way to identify the most likely functional variant among
  many candidates, and would miss specific mechanistic hypotheses such as a BCL motif
  disruption at the lupus-associated TNFAIP3 locus.
enabling_conditions:
- Large-scale experimental regulatory data from ENCODE and other consortia (962 datasets,
  100+ tissues)
- Genome-wide computational motif scanning with 1158 PWMs yielding 365M+ annotations
- Availability of eQTL datasets to anchor the highest-confidence category
- GWAS summary statistics for independent validation of the scoring hierarchy
- Standardized variant formats (VCF, BED, rsIDs) enabling batch upload of personal
  genomes
problem_structure:
  objects: Genomic variants (SNVs, indels) mapped to a reference genome, each associated
    with a set of binary evidence flags drawn from heterogeneous regulatory annotation
    sources (TF ChIP-seq peaks, DNase hypersensitivity sites, eQTL associations, PWM
    motif matches, DNase footprints).
  unknown: A per-variant functional confidence score (Category 1–6) that ranks each
    noncoding variant by the likelihood it disrupts regulatory function, enabling
    prioritization for experimental follow-up.
  constraints: Evidence sources are heterogeneous in scale, cell-type coverage, and
    noise level; no single source is sufficient alone. The scoring must be deterministic
    and hierarchical, with strict priority ordering (eQTL > TF binding > motif > DNase
    > footprint). Data is frozen at a specific ENCODE release, limiting cell-type
    and condition coverage.
  objective: Maximize the enrichment of GWAS-linked variants in higher-confidence
    categories, producing a monotonic relationship between category rank and disease-association
    enrichment.
  regime: 'Population-scale genomics: ~3.87 million variants per individual genome,
    ~95% noncoding, intersected against ~425 million regulatory annotations across
    100+ tissue types.'
  invariants: Category distributions are stable across individuals (standard deviations
    < 0.004 across 69 genomes), indicating the scoring is robust to individual genetic
    variation and reflects systematic properties of the regulatory annotation landscape
    rather than sample-specific artifacts.
failed_attempts:
- approach: PolyPhen-2 and similar coding-variant predictors applied to all variants
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: PolyPhen-2 and equivalent tools were designed exclusively for coding
    variants and could not assess the ~95% of variants falling outside protein-coding
    regions, leaving the vast noncoding majority with no functional interpretation
    whatsoever.
  span: s:002
- approach: Fragmented manual inspection of scattered regulatory databases (ENCODE
    ChIP-seq, DNase-seq, eQTL in separate resources)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Regulatory data existed across many independent online resources
    with no unified method to intersect them for a given variant, making it impossible
    to systematically combine heterogeneous evidence types into a per-variant functional
    assessment.
  span: s:003
- approach: HaploReg (Ward and Kellis 2012) chromatin-state intersection approach
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: HaploReg provided chromatin state intersections but lacked the multi-layer
    evidence integration (TF binding, motif matching, DNase footprints, eQTL linkage)
    that RegulomeDB offered, and did not support querying personal SNP sets, yielding
    undifferentiated overlap lists with no actionable prioritization.
  span: s:036
operator_interface:
  requires:
  - A set of heterogeneous evidence sources, each mapping elements of a shared domain
    to binary or categorical annotations over a common coordinate system
  - A defined priority ordering over evidence types reflecting their independent reliability
    or informativeness
  - A finite, enumerable set of target elements (e.g., discrete loci) to be scored
  produces:
  - A totally ordered confidence tier assignment for each target element, where higher
    tiers reflect strictly greater convergence of independent evidence types
  - '{''A monotone enrichment guarantee'': ''higher tiers show increasing association
    with an external ground-truth signal, provided evidence sources are approximately
    independent''}'
  conflicts_with:
  - When evidence sources are highly correlated (shared bias or shared technical artifact),
    tier convergence inflates confidence without adding independent information
  - When the target element creates a novel feature absent from all evidence sources
    (e.g., a gain-of-function event), no existing annotation can corroborate it and
    the operator assigns the lowest tier by default
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Map each element of a large discrete domain to a confidence-tiered
    score by intersecting it against multiple heterogeneous binary evidence layers
    and applying a deterministic priority-ordered set-membership rule, thereby reducing
    an otherwise unrankable annotation problem to a unified, queryable scoring interface.

    '
  before_state: 'A large set of discrete elements (e.g., genomic loci) for which multiple
    independent, heterogeneous evidence sources exist but are stored in fragmented,
    non-intersectable formats, yielding no per-element functional ranking.

    '
  obstacle: 'Heterogeneous evidence fragmentation: each evidence source covers a different
    subset of the domain in a different representation, and no existing framework
    intersects them to produce a per-element confidence ranking, leaving thousands
    of candidate elements indistinguishable.

    '
  transformation: '(1) Normalize all evidence sources into a common coordinate system
    of binary per-element annotations. (2) For each element, compute the set of evidence
    flags indicating which sources annotate it. (3) Apply a deterministic, priority-ordered
    set-membership scoring function that maps each distinct evidence-flag combination
    to a discrete confidence tier, with higher tiers requiring convergence of more
    independent evidence types.

    '
  invariant_exploited: 'Monotone evidence-convergence: the assumption that independent
    evidence sources are approximately uncorrelated, so that co-occurrence of annotations
    from multiple sources is exponentially more informative than any single source
    alone, yielding a strictly increasing enrichment signal with tier confidence.

    '
  cost_paid: 'Massive upfront integration cost (hundreds of heterogeneous datasets
    must be harmonized into a common coordinate system); static data freeze (the operator
    cannot incorporate evidence published after the integration snapshot); inherent
    bias toward common elements when the highest-tier evidence source carries sampling
    or ascertainment bias; inability to detect novel features absent from all existing
    evidence sources.

    '
  preconditions:
  - At least two or more approximately independent evidence sources must exist over
    the same domain
  - A common coordinate system or mapping must be definable across all evidence sources
  - The external ground-truth signal used for validation must be approximately independent
    of the evidence sources
  failure_modes:
  - If all evidence sources share a common technical or sampling bias, tier convergence
    is spurious and enrichment does not increase with tier
  - If a target element represents a genuinely novel feature (e.g., a newly created
    binding site), no existing evidence source annotates it, and the operator assigns
    the lowest confidence tier despite true functionality
  - If the evidence sources are too sparse over a subdomain, most elements receive
    identical low tiers and the ranking provides no discriminative power
  - If the priority ordering of evidence types is incorrect (e.g., a less reliable
    source is ranked above a more reliable one), the tier assignment systematically
    misranks elements
sources:
- id: PMC-3431494
  title: Annotation of functional variation in personal genomes using RegulomeDB
  url: https://doi.org/10.1101/gr.137323.112
solves:
- P-annotation-of-functional-variation-in-personal-genomes-u
uses:
- multi-source-evidence-convergence-scoring
breaks_obstacle:
- heterogeneous-evidence-fragmentation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6c11f98eda6e
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 60.17
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-19
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-19
    box: BoxE
    score: 5
experimental_model: cellular_in_vitro
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Roughly 95% of known human genomic variants fall outside coding regions and were nearly impossible to interpret functionally, but by integrating ChIP-seq, DNase-seq, eQTL, and motif data into a single heuristic scoring database (RegulomeDB), one can systematically prioritize which noncoding variants are likely to disrupt regulatory function [s:002][s:004].
- **The Trick:** Build a unified, searchable database of ~425 million regulatory annotations from diverse experimental and computational sources, then assign each variant a confidence-tiered score (Categories 1–6) based on the convergence of independent evidence types—eQTL association, TF ChIP-seq overlap, motif match, and DNase footprint—so that higher-confidence categories show increasing enrichment for GWAS-linked SNVs [s:011][s:012][s:015].
- **Counterfactual:** Without this integrated scoring, a researcher examining the lupus-associated TNFAIP3 locus would have no systematic way to identify rs117480515 as the most likely functional variant among eight candidates in a 16.3-kb risk haplotype, and would miss the specific mechanistic insight that a BCL motif disruption (not direct NFKB disruption) is the probable cause of altered binding [s:030][s:031].

## 1. What Was the Problem?

The explosion of personal genome sequencing and genome-wide association studies (GWAS) created a massive interpretation bottleneck: approximately 95% of known variants within sequenced genomes and 88% of GWAS-associated variants fall outside coding regions, making them extremely difficult to assign functional meaning [s:002]. Prior to RegulomeDB, interpretation of these noncoding variants was essentially limited to whether they disrupted protein-coding sequences, using tools like PolyPhen-2 [s:002]. Meanwhile, large consortia like ENCODE were generating enormous volumes of regulatory data—open chromatin maps, protein binding regions across many cell types—but this information was scattered across a variety of online resources with no unified method to apply it to personal genomes or GWAS hits [s:003]. The result was that thousands of potentially functional regulatory variants in each individual genome went unannotated, and GWAS studies could map disease associations to genomic regions without being able to pinpoint which specific variants were causative or through what molecular mechanism they operated [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was not a lack of regulatory data but rather the absence of an integrated framework to combine heterogeneous evidence types into a per-variant functional score [s:003]. Coding variants could be assessed with PolyPhen-2, but no equivalent tool existed for the vast noncoding majority [s:002]. Regulatory data from ENCODE and individual labs existed in fragmented form—ChIP-seq peaks in one database, DNase-seq in another, eQTL associations in yet another—with no systematic way to intersect them for a given variant [s:003]. A parallel effort, HaploReg (Ward and Kellis 2012), provided chromatin state intersections but lacked the multi-layer evidence integration (TF binding, motif matching, DNase footprints, eQTL linkage) that RegulomeDB offered, and did not support querying personal SNP sets [s:036]. Without a scoring heuristic that ranked variants by converging evidence, researchers were left with undifferentiated lists of overlaps that provided no actionable prioritization for follow-up experiments or clinical interpretation [s:012].

## 3. What Solution Worked

RegulomeDB solved the problem by building a single integrated database of approximately 425 million annotations (v1.0, January 2012 release) from 962 experimental datasets covering over 100 tissues and cell lines, supplemented by computational predictions including DNase footprinting and PWM motif scanning (1158 motifs yielding over 365 million additional annotations) [s:008][s:009][s:011]. The key innovation was a heuristic scoring system (Categories 1–6) that assigned increasing confidence to a variant based on the convergence of evidence: Category 1 required eQTL association (demonstrated expression effect), with subcategories 1a–1f reflecting additional layers of TF binding, motif match, and DNase footprint evidence [s:012]. Categories 2–6 progressively dropped the eQTL requirement, relying on ChIP-seq, DNase, motif, and single-annotation evidence [s:014]. The database was made publicly accessible via a web interface supporting standard variant formats (VCF, BED, GFF3, rsIDs) and batch upload for entire personal genomes [s:033].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Aggregate heterogeneous regulatory data:** RegulomeDB integrated all available ENCODE TF ChIP-seq, histone ChIP-seq, FAIRE, and DNase I hypersensitive site data, plus additional ChIP-seq from NCBI SRA, eQTL datasets, dsQTL, and ChIP-exo data, totaling 962 experimental datasets covering over 100 tissues and nearly 60 million annotations [s:008].
2. **Add computational predictions:** DNase footprinting was used to predict cell-type-specific TF binding events, and genome-wide PWM scanning with 1158 motifs generated over 365 million additional annotations, both intersected with experimental data for cross-validation [s:009].
3. **Supplement with manual curation:** 97 papers focused on six loci were manually curated (188 genomic annotations), plus 1448 validated enhancer regions from the VISTA Enhancer Browser and 855 SNVs shown to directly affect NFKB and RNA Pol 2 binding [s:010].
4. **Assign heuristic confidence scores:** Each variant was scored into Categories 1–6 based on evidence convergence, with Category 1 requiring eQTL association and subcategories reflecting additional TF binding, motif, and footprint evidence [s:012][s:014].
5. **Validate against GWAS:** SNVs in perfect linkage with GWAS lead SNVs showed significant enrichment in higher-confidence categories, with enrichment increasing in tandem with category confidence, confirming the scoring system's predictive power [s:015].
6. **Apply to personal genomes:** Analysis of 69 Complete Genomics individuals (average 3,870,827 variants per person) showed ~56.23% of variants fell within regulatory annotations, with stable category distributions across individuals (standard deviations < 0.004) [s:016][s:020].
7. **Demonstrate compound heterozygosity detection:** In GM12878, combining heterozygous damaging coding variants with heterozygous regulatory variants on the opposite allele identified 667 SNVs in possible compound heterozygotes affecting 93 genes, including a CAPN1 hypomorph relevant to Alzheimer's disease [s:027][s:028].

## 5. Concrete Walkthrough / Core Equation

The core scoring logic of RegulomeDB is a hierarchical evidence-convergence rule: a variant receives its highest possible category based on which combination of evidence types it overlaps. We can model this as a deterministic set-membership scoring function. Consider a variant with a set of evidence flags: eQTL (E), TF ChIP-seq (C), DNase peak (D), motif match (M), and DNase footprint (F). The category assignment follows a strict priority: if E is present, the variant is Category 1 (with subcategory depending on C, M, F); if E is absent but C+D are present, it is Category 2; if C+M without D, or D+M without C, it is Category 3; if C+D without M, it is Category 4; if only C or only D, it is Category 5; otherwise Category 6 [s:012][s:014]. Below is a deterministic check of this scoring logic:

```python
# [d:toy_check]
import numpy as np

def regulomedb_category(E, C, D, M, F):
    """Deterministic RegulomeDB category assignment from evidence flags."""
    if E:
        # Category 1: eQTL present
        if C and M and F:
            return "1a"
        elif C and M:
            return "1b"
        elif C and F:
            return "1c"
        elif M and F:
            return "1d"
        elif C or D:
            return "1e"
        else:
            return "1f"
    elif C and D:
        if M:
            return "2a"  # ChIP-seq + DNase + motif
        elif F:
            return "2b"  # ChIP-seq + DNase + footprint
        else:
            return "2c"
    elif C and M and not D:
        return "3a"
    elif D and M and not C:
        return "3b"
    elif C and D and not M:
        return "4"
    elif C or D:
        return "5"
    else:
        return "6"

# Test: variant with eQTL + TF binding + motif + footprint => 1a
assert regulomedb_category(True, True, True, True, True) == "1a"
# Test: variant with eQTL only => 1f
assert regulomedb_category(True, False, False, False, False) == "1f"
# Test: variant with ChIP-seq + DNase + motif, no eQTL => 2a
assert regulomedb_category(False, True, True, True, False) == "2a"
# Test: variant with only DNase => 5
assert regulomedb_category(False, False, True, False, False) == "5"
# Test: variant with no evidence => 6
assert regulomedb_category(False, False, False, False, False) == "6"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The scoring system was validated by demonstrating that SNVs in perfect linkage with GWAS lead SNVs are significantly enriched for higher-confidence categories, with enrichment increasing in tandem with category confidence [s:015]. Application to 69 Complete Genomics genomes showed remarkably stable category distributions across individuals (standard deviations < 0.004), with ~0.55% of variants in Category 1 and ~30.67% in Category 6 [s:020]. The system successfully reproduced a published GWAS finding for lupus, identifying rs117480515 as the most likely functional variant in the TNFAIP3 risk haplotype and providing a specific mechanistic hypothesis (BCL motif disruption) [s:030][s:031]. However, the system has clear limitations: it is built on a January 2011 ENCODE data freeze, making it incomplete for cell types or conditions not yet profiled [s:041]. It cannot score gain-of-function regulatory events (where a new motif appears) because there would be no existing functional data to corroborate the prediction [s:040]. The scoring is a simple heuristic that will improve as more validated functional SNVs become available, and the current version covers only a limited number of cellular conditions [s:039][s:040]. Additionally, Category 1 variants show a bias toward common alleles due to the array-based selection bias inherent in eQTL studies, meaning rare regulatory variants are underrepresented in the highest-confidence category [s:022].
