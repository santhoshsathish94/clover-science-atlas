---
schema_version: '2.1'
id: PMC-2787406
kind: solved_problem
title: Inflammatory Bowel Disease and Mutations Affecting the Interleukin-10 Receptor
year: 2009
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 50b06e1ce2e7fbb0ea2d6b059e062487863c7dc925f216869bbbe5f85682058d
raw_observation:
  what_was_getting_in_the_way: The molecular cause of inflammatory bowel disease was largely unknown,
    and the genetic complexity of the disease—implicating innate immunity, adaptive immunity, autophagy,
    epithelial barrier function, and ER stress—meant that the functional relevance of most susceptibility
    genes remained unclear. [s:001][s:004]
  what_changed: The authors studied consanguineous families where early-onset colitis behaved as a monogenic
    trait, used genetic linkage to narrow candidate intervals, sequenced the candidate genes, and then
    performed functional assays on patients' peripheral-blood mononuclear cells to confirm the signaling
    defect. [s:001][s:004][s:012]
  what_moved: Three distinct homozygous mutations in IL10RA and IL10RB were identified in four of nine
    patients with early-onset colitis, each abrogating interleukin-10–induced STAT3 phosphorylation and
    causing unrestrained proinflammatory cytokine secretion; allogeneic stem-cell transplantation achieved
    disease remission in one patient. [s:002][s:003]
one_sentence_insight: Severe infantile colitis can be caused by loss-of-function mutations in the interleukin-10
  receptor, which abolishes the negative-feedback brake on intestinal immune responses. [s:002][s:027]
the_trick: Positional cloning in consanguineous families to find homozygous recessive mutations, followed
  by retroviral reconstitution of the mutant receptor to prove causality. [s:012][s:019] By restricting
  the genetic search to families where the disease segregated as a single-gene recessive trait, the authors
  collapsed a polygenic haystack into a tractable candidate interval, then confirmed causality by showing
  that reintroducing the wild-type receptor subunit restored STAT3 phosphorylation and downstream cytokine
  suppression.
counterfactual: Without the monogenic approach in consanguineous pedigrees, the heterogeneity of IBD and
  the unclear functional relevance of common susceptibility loci would have continued to obscure this
  specific, curable cause of infantile colitis. [s:004][s:031] The signal from rare, high-penetrance recessive
  mutations would have remained buried in the polygenic background noise of population-level association
  studies.
enabling_conditions:
- Consanguineous family structure enabling homozygosity-by-descent and perfect segregation of candidate
  intervals with disease phenotype
- Availability of peripheral-blood mononuclear cells for functional signaling assays (STAT3 phosphorylation,
  cytokine suppression)
- Retroviral/lentiviral reconstitution vectors to introduce wild-type receptor subunits and prove causality
- FACS and Western blot techniques to confirm absence of receptor protein expression and loss of downstream
  phosphorylation
- Allogeneic hematopoietic stem-cell transplantation as a therapeutic proof-of-concept for restoring functional
  receptor expression
problem_structure:
  objects: Two receptor subunits (IL10R1, IL10R2) forming a heterotetrameric signaling complex; the transcription
    factor STAT3 and its phosphorylation state at tyrosine 705; downstream anti-inflammatory mediators
    (SOCS3) and proinflammatory cytokines (TNF-α, IL-1α, IL-1β, IL-6, etc.); patient-derived peripheral-blood
    mononuclear cells and EBV-transformed B cells as assay substrates.
  unknown: Which specific gene(s) harbor loss-of-function mutations causing unrestrained intestinal inflammation
    in early-onset colitis, and whether those mutations are sufficient to explain the signaling defect
    and the disease phenotype.
  constraints: STAT3 phosphorylation requires a functional heterotetramer of both IL10R1 and IL10R2 (Boolean
    AND logic); homozygous recessive inheritance restricts candidate mutations to regions of homozygosity
    by descent; mutations must be absent in unaffected controls and in later-onset IBD patients to establish
    specificity.
  objective: Identify the causal gene, confirm the molecular mechanism (loss of IL-10–induced STAT3 phosphorylation),
    and demonstrate that restoring the missing receptor subunit rescues the signaling defect and achieves
    clinical remission.
  regime: Monogenic recessive regime within consanguineous pedigrees; early-onset (first year of life)
    severe infantile colitis; rare high-penetrance mutations rather than common polygenic susceptibility
    loci.
  invariants: The Boolean AND logic of receptor assembly (both subunits required for STAT3 activation)
    is invariant across all three identified mutations; the absence of STAT3 phosphorylation and failure
    of cytokine suppression are invariant downstream consequences regardless of which subunit is mutated;
    the mutations are confined to the most severe infantile form and absent in later-onset IBD.
failed_attempts:
- approach: Genome-wide linkage and association studies across general IBD populations
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The polygenic complexity of IBD meant that numerous susceptibility loci were identified
    but no single gene's functional role was clear, and the standard approach of studying common populations
    diluted the signal from rare, high-penetrance recessive mutations. [s:004]
  span: s:004
- approach: Transgenic mouse models of IBD susceptibility genes
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Transgenic mouse models implicated many genes touching innate immunity, adaptive immunity,
    autophagy, epithelial barrier function, and ER stress, yet the functional relevance of most of these
    susceptibility genes remained unclear because the polygenic background obscured individual gene contributions.
    [s:004]
  span: s:004
operator_interface:
  requires:
  - A population where a rare recessive variant is enriched by pedigree structure (consanguinity), making
    homozygosity-by-descent visible
  - A measurable downstream signaling or functional readout that can be assayed ex vivo to confirm or
    refute causality of a candidate variant
  - Ability to perform reconstitution (introduce wild-type allele) to test sufficiency of the identified
    variant for the observed defect
  produces:
  - A confirmed causal gene–phenotype link with molecular mechanism (loss of a specific signaling node)
    validated by segregation, absence in controls, and functional reconstitution
  - A therapeutic target identified by demonstrating that restoring the missing function (e.g., via cell
    replacement) resolves the phenotype
  conflicts_with:
  - Polygenic or highly heterogeneous diseases where no single locus achieves genome-wide significance
    and pedigree structure does not enrich for homozygosity
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Isolate a monogenic cause from polygenic background by exploiting pedigree-enriched
    homozygosity, then confirm causality by targeted reconstitution of the missing molecular function
    and verify downstream pathway collapse.

    '
  before_state: 'A severe phenotype segregating in families with a complex, polygenic genetic architecture
    where many susceptibility loci are known but none has confirmed causal function; the specific molecular
    pathway responsible for the phenotype is unknown.

    '
  obstacle: 'Polygenic complexity dilutes the signal of rare, high-penetrance recessive mutations; standard
    population-level association studies cannot distinguish a single causal gene from dozens of correlated
    susceptibility loci, and even a candidate gene cannot be confirmed as causal without a functional
    reconstitution test.

    '
  transformation: '(1) Exploit consanguineous pedigree structure to enrich homozygosity-by-descent, making
    recessive mutations visible through perfect segregation with phenotype. (2) Use linkage analysis to
    narrow candidate genomic intervals to a tractable gene list. (3) Sequence candidate genes to identify
    homozygous loss-of-function variants. (4) Confirm causality by reconstituting the wild-type allele
    in a null background and demonstrating restoration of the missing molecular function (e.g., downstream
    signaling reactivation). (5) Validate that the functional defect manifests as a measurable pathway-level
    failure in patient cells.

    '
  invariant_exploited: 'Identity-by-descent homozygosity in consanguineous pedigrees collapses the effective
    genetic search space from the entire genome to a small number of shared haplotype intervals, converting
    a polygenic detection problem into a tractable monogenic segregation problem. The Boolean AND-gate
    logic of receptor heterodimer assembly (both subunits required for signal transduction) means that
    loss-of-function in either subunit produces a binary signaling collapse, making the causal chain unambiguous.

    '
  cost_paid: 'Requires access to consanguineous families (limits generalizability to outbred populations);
    linkage analysis demands dense marker genotyping across multiple families; functional reconstitution
    experiments require cell biological infrastructure; the approach is only applicable when the disease
    has a monogenic subset within a broader heterogeneous syndrome.

    '
  preconditions:
  - Disease phenotype must have a monogenic (Mendelian) subset within consanguineous or founder pedigrees
  - A measurable molecular readout (e.g., phosphorylation state, protein expression, cytokine secretion)
    must exist for the suspected pathway
  - Candidate genomic intervals must be narrowable to a manageable number of genes via linkage or homozygosity
    mapping
  - Ability to express wild-type and mutant alleles in a controlled system for reconstitution assays
  failure_modes:
  - If the disease is purely polygenic with no monogenic subset, consanguinity-based homozygosity mapping
    yields no significant linkage signal
  - If the causal variant is not homozygous by descent (e.g., de novo dominant, compound heterozygous
    with non-identical alleles), the segregation pattern breaks down
  - If no functional assay exists for the suspected pathway, causality cannot be confirmed even after
    identifying a candidate mutation
  - If the phenotype is phenocopy-mimicked by environmental factors, perfect segregation will not be observed
    and the linkage signal will be diluted
sources:
- id: PMC-2787406
  title: Inflammatory Bowel Disease and Mutations Affecting the Interleukin-10 Receptor
  url: https://doi.org/10.1056/nejmoa0907206
solves:
- P-inflammatory-bowel-disease-and-mutations-affecting-the-i
uses:
- targeted-molecular-genetic-perturbation
breaks_obstacle:
- heterogeneous-disease-driver-obscurity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 0b3caeebe07e
  domain_engineer:
    role: eng-14
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 61.72
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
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
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The molecular cause of inflammatory bowel disease was largely unknown, and the genetic complexity of the disease—implicating innate immunity, adaptive immunity, autophagy, epithelial barrier function, and ER stress—meant that the functional relevance of most susceptibility genes remained unclear. [s:001][s:004]
- **What Changed:** The authors studied consanguineous families where early-onset colitis behaved as a monogenic trait, used genetic linkage to narrow candidate intervals, sequenced the candidate genes, and then performed functional assays on patients' peripheral-blood mononuclear cells to confirm the signaling defect. [s:001][s:004][s:012]
- **What Moved:** Three distinct homozygous mutations in IL10RA and IL10RB were identified in four of nine patients with early-onset colitis, each abrogating interleukin-10–induced STAT3 phosphorylation and causing unrestrained proinflammatory cytokine secretion; allogeneic stem-cell transplantation achieved disease remission in one patient. [s:002][s:003]
- **One-Sentence Insight:** Severe infantile colitis can be caused by loss-of-function mutations in the interleukin-10 receptor, which abolishes the negative-feedback brake on intestinal immune responses. [s:002][s:027]
- **The Trick:** Positional cloning in consanguineous families to find homozygous recessive mutations, followed by retroviral reconstitution of the mutant receptor to prove causality. [s:012][s:019]
- **Counterfactual:** Without the monogenic approach in consanguineous pedigrees, the heterogeneity of IBD and the unclear functional relevance of common susceptibility loci would have continued to obscure this specific, curable cause of infantile colitis. [s:004][s:031]

## 1. What Was the Problem?

Inflammatory bowel disease—encompassing Crohn's disease, ulcerative colitis, and indeterminate colitis—is a heterogeneous group of disorders usually manifesting in adolescence or adulthood, but which can present in infancy and be inherited as an autosomal recessive trait. [s:003] The genetic causes were only partly understood: transgenic mouse models and genome-wide linkage/association studies had implicated many genes touching innate immunity, adaptive immunity, autophagy, epithelial barrier function, and ER stress, yet the functional relevance of most of these susceptibility genes remained unclear. [s:004] The authors focused on a specific, severe subset: children with early-onset colitis beginning in the first year of life, from consanguineous families where the disease appeared to behave as a single-gene (monogenic) recessive trait. [s:001][s:004] The clinical phenotype was devastating—proctitis, peri-anal abscesses, enterocutaneous fistulas, folliculitis, and recurrent infections, requiring multiple surgical interventions including bowel resections and ileostomies, all resistant to corticosteroids, azathioprine, and colectomy. [s:007][s:008][s:009]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Genome-wide linkage and association studies had identified numerous susceptibility loci for IBD, but the polygenic complexity meant that no single gene's functional role was clear. [s:004] The standard approach of studying common populations diluted the signal from rare, high-penetrance recessive mutations. The authors needed a strategy that could isolate a monogenic cause from the background noise of polygenic susceptibility. [s:004] They chose consanguineous families—where homozygosity by descent makes recessive mutations visible through perfect segregation with disease phenotype—combined with positional cloning to narrow candidate intervals to a handful of genes. [s:011][s:013] In Family A, five markers across chromosomes 2, 7, 14, 19, and 21 showed perfect segregation (LOD ≈ 2.0), and fine mapping narrowed the chromosome 21 interval to approximately 350 kb. [s:013][s:014] In Family B, eight homozygous regions larger than 1 Mb were identified with a peak LOD score of 2.5, one of which contained IL10RA on chromosome 11q. [s:016] The bottleneck was not just finding the locus but proving that the identified mutation actually caused the signaling defect and the disease. [s:012]

## 3. What Solution Worked

The authors identified three distinct homozygous loss-of-function mutations in two genes encoding the interleukin-10 receptor subunits: a nonsense mutation in IL10RB (c.G477A, p.Trp159X) in Family A, and two missense mutations in IL10RA (c.G421A, p.Gly141Arg in Family B; c.C325T, p.Thr84Ile in an unrelated German patient). [s:015][s:016][s:017] Each mutation abrogated interleukin-10–induced STAT3 phosphorylation at tyrosine 705, confirmed by Western blot on patient PBMCs and by retroviral reconstitution experiments showing that introducing wild-type IL10R2 or IL10R1 restored STAT3 phosphorylation. [s:019][s:021] Functionally, patient monocytes and macrophages failed to suppress TNF-α secretion upon LPS stimulation when co-treated with interleukin-10, and protein array analysis showed that multiple proinflammatory cytokines (TNF-α, TGF-β1, IL-1α, -1β, -2, -6, RANTES, MCP1, MIP-1α, MIP-1β) were elevated and not down-regulated by interleukin-10. [s:023][s:024] For the patient with the IL10RB nonsense mutation, allogeneic hematopoietic stem-cell transplantation from an HLA-matched sibling achieved sustained disease remission. [s:026][s:031]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Genetic linkage in consanguineous families** identified homozygous intervals perfectly segregating with disease on chromosome 21 (Family A, LOD ≈ 2.0) and chromosome 11q (Family B, LOD = 2.5), narrowing candidate genes to a tractable list. [s:013][s:014][s:016]
2. **Sequencing candidate genes** revealed a homozygous nonsense mutation (W159X) in IL10RB in Family A, a homozygous missense mutation (G141R) in IL10RA in Family B, and a homozygous missense mutation (T84I) in IL10RA in an unrelated patient—all absent in hundreds of unaffected controls and in 32 children with later-onset IBD. [s:015][s:016][s:017]
3. **FACS analysis** showed no IL10R2 protein expression on EBV-transformed B cells from the W159X patient, confirming the nonsense mutation produced no functional receptor. [s:018]
4. **Western blot** demonstrated that interleukin-10 stimulation failed to induce STAT3 phosphorylation at tyrosine 705 in patient cells, while lentiviral reconstitution with wild-type IL10R2 restored phosphorylation, proving causality. [s:019]
5. **Coexpression experiments** in IL10R-negative HeLa cells showed that mutant IL10R1 G141R combined with wild-type IL10R2 did not produce STAT3 phosphorylation upon interleukin-10 exposure, whereas wild-type IL10R1 + wild-type IL10R2 did. [s:021]
6. **Functional cytokine assays** showed that patient monocytes and PBMCs failed to down-regulate TNF-α and other proinflammatory cytokines (IL-1α, -1β, -2, -6, RANTES, MCP1, MIP-1α, MIP-1β) in response to interleukin-10, confirming loss of negative-feedback regulation. [s:023][s:024]
7. **SOCS3 mRNA assay** confirmed that interleukin-10 failed to up-regulate SOCS3 (a downstream STAT3 target) in patient PBMCs, whereas control cells showed a four-fold increase. [s:025]
8. **Allogeneic stem-cell transplantation** in Patient II-3 (IL10RB W159X) achieved sustained remission, demonstrating that restoring interleukin-10 signaling in hematopoietic cells was sufficient to cure the disease. [s:026][s:031]

## 5. Concrete Walkthrough / Core Equation

The core signaling logic is a simple two-state switch: when interleukin-10 binds a functional receptor (both IL10R1 and IL10R2 present), STAT3 is phosphorylated and downstream anti-inflammatory genes (e.g., SOCS3) are induced, suppressing TNF-α. When either receptor subunit is non-functional, STAT3 phosphorylation is zero and TNF-α suppression fails. [s:005][s:019][s:023][d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Boolean AND truth table: STAT3 phosphorylation requires BOTH IL10R1 and IL10R2
# functional subunits (heterotetramer = 2×IL10R1 + 2×IL10R2) [s:005]
def stat3_phosphorylation(il10r1_functional, il10r2_functional):
    """STAT3 pTyr705 activated only if both subunits are functional."""
    return 1.0 if (il10r1_functional and il10r2_functional) else 0.0

def tnf_alpha_suppression(stat3_signal):
    """TNF-alpha suppression proportional to STAT3 signal."""
    return 1.0 - stat3_signal

# Wild-type: both subunits functional → full STAT3 signal → full suppression
assert stat3_phosphorylation(True, True) == 1.0
assert tnf_alpha_suppression(stat3_phosphorylation(True, True)) == 0.0

# IL10RB W159X nonsense: no IL10R2 protein → zero STAT3 signal → zero suppression [s:018][s:019]
assert stat3_phosphorylation(True, False) == 0.0
assert tnf_alpha_suppression(stat3_phosphorylation(True, False)) == 1.0

# IL10RA G141R missense: IL10R1 non-functional → zero STAT3 signal → zero suppression [s:020][s:021]
assert stat3_phosphorylation(False, True) == 0.0
assert tnf_alpha_suppression(stat3_phosphorylation(False, True)) == 1.0

# Both subunits mutant (hypothetical double hit)
assert stat3_phosphorylation(False, False) == 0.0

# Vectorised numpy check over all four input combinations
r1 = np.array([True,  True, False, False])
r2 = np.array([True, False, True,  False])
stat3 = np.logical_and(r1, r2).astype(float)
assert np.array_equal(stat3, np.array([1.0, 0.0, 0.0, 0.0]))
tnf_supp = 1.0 - stat3
assert np.array_equal(tnf_supp, np.array([0.0, 1.0, 1.0, 1.0]))
```

## 6. Verification & Where It Breaks

The causal chain was verified at multiple levels: genetic segregation in consanguineous families, absence of mutations in controls and in later-onset IBD patients, protein expression assays (FACS), signaling assays (STAT3 phosphorylation by Western blot), retroviral reconstitution restoring function, and downstream cytokine suppression assays. [s:015][s:016][s:017][s:018][s:019][s:021][s:023][s:024][s:025] The therapeutic proof-of-concept came from allogeneic stem-cell transplantation in Patient II-3, which achieved sustained remission more than a year post-transplant, confirming that restoring interleukin-10 signaling in hematopoietic cells was sufficient for clinical benefit. [s:026][s:031] However, the study's scope was limited: only four of nine early-onset colitis patients carried IL10RA or IL10RB mutations, meaning other genetic causes exist. [s:002] No mutations were found in 32 children with onset after 12 months of age, suggesting these receptor mutations are confined to the most severe infantile form. [s:017] Because IL10R2 is shared by receptors for interleukin-22, -26, -28A, -28B, and -29, deficiency may have additive or synergistic effects beyond loss of interleukin-10 signaling alone. [s:027] The authors noted that which cell types (innate vs. adaptive immune cells vs. non-hematopoietic cells) are primarily responsible for the altered intestinal immunity remains to be determined. [s:027]
