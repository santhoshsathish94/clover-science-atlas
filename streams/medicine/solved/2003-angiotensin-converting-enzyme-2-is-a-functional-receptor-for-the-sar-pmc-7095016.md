---
schema_version: '2.1'
id: PMC-7095016
kind: solved_problem
title: Angiotensin-converting enzyme 2 is a functional receptor for the SARS coronavirus
year: 2003
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: afcc6a85f9e7e7ebf665019e48527840743ffd5442f388314d2b4e9e89fefc5d
one_sentence_insight: ACE2, a metallopeptidase on lung and kidney cell surfaces, is
  the cellular receptor that SARS coronavirus uses to enter human cells.
the_trick: The team fused the S1 domain of the viral Spike protein to an IgG1 Fc tag
  and used it as bait to immunoprecipitate its binding partner from metabolically
  labelled Vero E6 cell lysates. Mass spectrometry of the pulled-down ~110 kDa band
  yielded eight tryptic fragments matching human ACE2, which was selected over two
  other candidates based on its cell-surface localization and lung/kidney tissue distribution.
  Five independent functional assays—binding, competition, syncytia, replication,
  and antibody blockade—converged to confirm ACE2 as the true receptor.
counterfactual: Without the bait-based immunoprecipitation step, there is no unbiased
  way to fish out the receptor from a complex membrane proteome without prior sequence
  knowledge. Had the team stopped at the mass-spectrometry hit list without filtering
  by tissue distribution and subcellular localization, they would have carried forward
  myosin 1b and major vault protein as false leads, neither of which is expressed
  on the relevant cell surfaces or consistent with SARS pathology.
enabling_conditions:
- Vero E6 cells are permissive to SARS-CoV replication while 293T cells are not, providing
  a natural positive/negative contrast for bait-binding assays.
- The S1 domain of the Spike protein retains the receptor-binding function when expressed
  as a soluble IgG1 fusion, enabling affinity-based capture.
- Metabolic labelling of Vero E6 cells allows sensitive mass-spectrometric identification
  of the immunoprecipitated protein band.
- PNGase F deglycosylation resolves the heterogeneous ~110 kDa band into discrete
  ~80–85 kDa and ~100 kDa bands, improving peptide identification.
- ACE2 is a known human gene with available plasmid constructs, enabling rapid transfection-based
  validation in non-permissive 293T cells.
problem_structure:
  objects: A viral surface protein (S1 domain of SARS-CoV Spike), a complex cell-surface
    proteome (Vero E6 membrane lysate), and a set of candidate receptor proteins identified
    by mass spectrometry.
  unknown: The identity of the specific cell-surface protein that the SARS-CoV Spike
    S1 domain binds to mediate viral entry and membrane fusion.
  constraints: The receptor must be expressed on Vero E6 cells but not on 293T cells;
    must be present in lung, kidney, and GI tract tissue consistent with SARS pathology;
    must be localized to the cell surface to serve as an entry portal; and must physically
    interact with the S1 domain with sufficient affinity for immunoprecipitation.
  objective: Identify the single cellular protein that is necessary and sufficient
    to confer SARS-CoV susceptibility, validated by convergent binding, fusion, and
    replication assays.
  regime: Affinity-based protein identification from a complex membrane proteome using
    bait-prey immunoprecipitation followed by mass spectrometry, operating at the
    scale of a single ~110 kDa glycoprotein target within thousands of background
    proteins.
  invariants: The S1 domain must retain receptor-binding activity across all assay
    formats (soluble fusion, cell-bound bait, competition). The receptor must be N-glycosylated
    (consistent with PNGase F sensitivity). Catalytic activity of the receptor is
    not required for function, as shown by active-site mutation experiments.
failed_attempts:
- approach: Screening known coronavirus receptor families (CEACAMs for group II, CD13/APN
    for group I) as candidate SARS-CoV receptors.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: SARS-CoV's genome and S protein are phylogenetically distinct from
    all three defined coronavirus groups, so its receptor is unlikely to belong to
    any known receptor family; CD13 is a zinc metalloprotease like ACE2 but is widely
    divergent in sequence and structure, and mutations in its catalytic site do not
    block related coronavirus replication, meaning catalytic activity is not the key
    to receptor function.
  span: s:004
- approach: Targeting protease catalytic activity as the mechanism of receptor function
    for coronavirus entry.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Mutations in the catalytic site of CD13 do not interfere with replication
    of transmissible gastroenteritis virus, and mutating two active-site histidines
    of ACE2 to asparagine did not impair S-protein-mediated syncytia formation, proving
    that enzymatic activity is dispensable for receptor function.
  span: s:018
- approach: Attempting to identify the receptor without an unbiased, affinity-based
    method to pull it from the complex cell-surface proteome.
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without prior sequence knowledge of the receptor, there is no rational
    way to screen a candidate list; the bottleneck was the absence of any unbiased
    affinity-based capture method that could isolate the actual receptor from thousands
    of background membrane proteins without knowing what to look for.
  span: s:007
operator_interface:
  requires:
  - A candidate ligand (bait) that specifically binds to the target cell surface but
    not to a non-permissive control cell line
  - A metabolically labelable or otherwise resolvable cell lysate preserving native
    protein–ligand complexes
  - A downstream identification method (e.g., mass spectrometry) capable of resolving
    proteins from a complex mixture
  - At least two independent functional assays to confirm that the identified candidate
    is necessary and sufficient for the biological process
  produces:
  - A validated molecular identity of a previously unknown binding partner, confirmed
    by convergent orthogonal assays
  - A mechanistic understanding of the entry/interaction pathway enabling rational
    therapeutic or diagnostic design
  conflicts_with:
  - When the bait does not bind any cell-surface protein under native conditions (denaturing
    lysis destroys the complex)
  - When multiple equally plausible candidates share the same tissue distribution
    and subcellular localization, making discrimination by the available assays impossible
  - When the target protein is below the detection limit of the identification method
    (e.g., very low abundance or very low molecular weight)
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Identify an unknown interacting partner of a known molecular bait
    by affinity-based isolation from a complex mixture, filter candidates by orthogonal
    biophysical and functional constraints, then confirm necessity and sufficiency
    through gain-of-function and loss-of-function perturbation assays.

    '
  before_state: 'A known molecular entity (bait) is observed to interact with a complex,
    heterogeneous population of cells, but the identity of the specific molecular
    partner mediating the interaction is unknown; known candidate families from analogous
    systems are phylogenetically or structurally inapplicable.

    '
  obstacle: 'The interacting partner cannot be identified by homology to known families,
    and its catalytic or structural class alone does not predict functional relevance;
    unbiased affinity-based isolation yields multiple candidates that must be discriminated
    by independent functional criteria.

    '
  transformation: '(1) Fuse the bait to a detectable tag and confirm cell-type-specific
    binding. (2) Immunoprecipitate the bait–partner complex from native lysate and
    resolve the partner by mass spectrometry. (3) Filter mass-spectrometry hits by
    orthogonal biophysical constraints (tissue distribution, subcellular localization).
    (4) Confirm the top candidate by gain-of-function (transfect candidate into non-permissive
    cells → observe interaction and downstream process) and loss-of-function (block
    candidate with specific antibody or soluble decoy → abolish interaction and downstream
    process).

    '
  invariant_exploited: 'Specific, saturable, high-affinity binding between bait and
    partner is preserved under native (non-denaturing) lysis conditions, allowing
    affinity capture to selectively enrich the true partner from a complex proteome;
    the gain-of-function / loss-of-function pair establishes a necessary-and-sufficient
    causal link independent of correlation.

    '
  cost_paid: 'Requires expression and purification of the tagged bait, metabolically
    labeling or enriching the cell lysate, mass-spectrometry infrastructure, and at
    least five independent functional assays (binding, competition, fusion, replication,
    antibody blockade) — a multi-week experimental pipeline with significant reagent
    and cell-culture overhead.

    '
  preconditions:
  - The bait must bind specifically to permissive cells under native conditions and
    not to non-permissive control cells
  - The target partner must be abundant or enrichable enough to be detected by the
    identification method (e.g., mass spectrometry)
  - Specific antibodies or soluble forms of the candidate partner must be available
    for loss-of-function validation
  - A gain-of-function system (e.g., transfection of candidate into non-permissive
    cells) must be experimentally feasible
  failure_modes:
  - If the bait–partner interaction is transient or low-affinity, native immunoprecipitation
    may fail to enrich the true partner above background
  - If multiple candidates share identical tissue distribution and subcellular localization,
    the filtering step cannot discriminate and all must be functionally tested, multiplying
    cost
  - If the partner's function requires additional co-factors absent in the heterologous
    gain-of-function system, sufficiency cannot be confirmed by transfection alone
  - If the bait undergoes conformational change upon tag fusion, it may lose the ability
    to bind the true partner, yielding a false negative
sources:
- id: PMC-7095016
  title: Angiotensin-converting enzyme 2 is a functional receptor for the SARS coronavirus
  url: https://doi.org/10.1038/nature02145
solves:
- P-angiotensin-converting-enzyme-2-is-a-functional-receptor
uses:
- bait-based-affinity-immunoprecipitation
- mass-spectrometry-protein-identification
- convergent-multi-assay-validation
breaks_obstacle:
- unknown-receptor-identity-blocking-therapeutic-design
- known-receptor-families-phylogenetically-inapplicable
- catalytic-activity-not-determinative-of-receptor-function
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7b3c2cabffb0
  domain_engineer:
    role: eng-14
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 67.66
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: animal_in_vivo
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Angiotensin-converting enzyme 2 (ACE2), a metallopeptidase isolated from Vero E6 cells, is the functional cellular receptor that the SARS coronavirus Spike (S) protein uses to bind and enter human target cells, enabling viral replication and membrane fusion [s:002].
- **The Trick:** The researchers used a bait-based immunoprecipitation strategy—fusing the S1 domain of the S protein to an IgG1 Fc tag (S1–Ig) to fish out its binding partner from metabolically labelled Vero E6 cell lysates—then identified the ~110 kDa immunoprecipitated protein by trypsin digestion and mass spectrometry, narrowing candidates to ACE2 based on tissue distribution and subcellular localization [s:008].
- **Counterfactual:** Had the authors stopped at the mass-spectrometry hit list, they would have found three human proteins (myosin 1b, major vault protein, and ACE2), but only ACE2's cell-surface localization and lung/kidney tissue distribution matched a plausible coronavirus receptor, so discarding the other two was essential [s:008].

## 1. What Was the Problem?
SARS is an acute pulmonary syndrome caused by a novel coronavirus (SARS-CoV) that produces atypical pneumonia, progressive respiratory failure, and death in close to 10% of cases [s:004]. Like all coronaviruses, SARS-CoV uses its Spike (S) surface protein to associate with cellular receptors and mediate infection of target cells [s:002]. Before this work, two types of coronavirus receptor were known: group II coronaviruses (e.g., mouse hepatitis virus) use CEACAMs, and group I coronaviruses (e.g., human coronavirus 229E) use the zinc metalloprotease aminopeptidase N (APN, CD13) [s:004]. However, genomic analysis showed SARS-CoV did not belong to any of the three defined coronavirus groups, and its S protein was similarly distinct [s:004]. Without knowing the receptor, rational therapeutic strategies—blocking viral entry, designing subunit vaccines, or building animal models—were impossible [s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The known coronavirus receptors (CEACAMs and CD13/APN) could not explain SARS-CoV entry because the virus's genome and S protein were phylogenetically distinct from all three defined coronavirus groups [s:004]. CD13, the receptor for several other coronaviruses, is also a zinc metalloprotease like ACE2, but apart from this enzymatic class the two receptors are widely divergent in sequence and structure [s:018]. Moreover, mutations in the catalytic site of CD13 do not interfere with replication of transmissible gastroenteritis virus, suggesting that catalytic activity itself is not the key to receptor function for this class of proteases [s:018]. This meant that simply screening known receptor families or targeting protease catalytic activity would not identify the SARS-CoV entry mechanism. The bottleneck was the absence of any unbiased, affinity-based method to pull the actual receptor out of a complex cell-surface proteome without prior sequence knowledge [s:007].

## 3. What Solution Worked
The team employed a multi-step receptor identification pipeline anchored on the S1 domain of the SARS-CoV S protein as bait [s:007]. First, they confirmed that S1–Ig specifically bound Vero E6 cells (which permit SARS-CoV replication) but not 293T cells (which do not) [s:007]. They then immunoprecipitated a ~110 kDa protein from metabolically labelled Vero E6 lysates using S1–Ig or a C9-tagged S1 domain, and after PNGase F deglycosylation resolved it into bands at ~80–85 and ~100 kDa [s:007]. Trypsin digestion and mass spectrometry of the 110 kDa band yielded eight independent tryptic fragments consistent with human ACE2, which they selected over myosin 1b and major vault protein based on appropriate tissue distribution and cell-surface localization [s:008]. They then validated ACE2 through five independent functional assays: flow-cytometry binding, soluble-ACE2 competition, syncytia formation, viral replication in transfected cells, and anti-ACE2 antibody blockade [s:011][s:013][s:016][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Bait construction and binding assay:** The S1 domain (residues 12–672 of the S protein) was fused to human IgG1 Fc (S1–Ig) and expressed in 293T cells; the purified fusion protein specifically recognized a moiety on Vero E6 cells by flow cytometry but did not bind untransfected 293T cells, confirming cell-type-specific receptor expression [s:007][s:023].
2. **Immunoprecipitation and mass spectrometry:** Metabolically labelled Vero E6 cells were lysed in 0.3% n-decyl-β-D-maltopyranoside, and S1–Ig immunoprecipitated a ~110 kDa protein; PNGase F treatment collapsed this to ~80–85 kDa, consistent with an N-glycosylated protein [s:007][s:021]. Tryptic digestion and mass spectrometry identified eight fragments matching human ACE2 [s:008].
3. **Recombinant ACE2 binding confirmation:** 293T cells transfected with ACE2 plasmid were specifically recognized by S1–Ig in flow cytometry, while mock-transfected cells were not; soluble ACE2 (but not soluble ACE1) blocked S1–Ig binding to Vero E6 cells, demonstrating a specific, high-affinity S1–ACE2 interaction [s:011].
4. **Syncytia (fusion) assay:** 293T cells expressing ACE2 were mixed with 293T cells expressing the SARS-CoV S protein and formed multinucleated syncytia efficiently; this fusion was specifically inhibited by goat polyclonal anti-ACE2 antibody but not by anti-ACE1 antibody, confirming that S-protein-mediated membrane fusion requires ACE2 [s:012][s:013].
5. **Viral replication assay:** ACE2-transfected 293T cells infected with SARS-CoV showed viral genomic RNA increases of more than 100,000-fold in 48 hours, whereas mock-transfected cells showed only a tenfold increase; anti-ACE2 antibody blocked viral replication on Vero E6 cells without toxicity, proving ACE2 is necessary and sufficient for SARS-CoV entry and replication [s:015][s:016][s:017].

## 5. Concrete Walkthrough / Core Equation
We can model the viral genome amplification data reported in the paper as a deterministic fold-change identity. The paper states that viral genome copies in ACE2-transfected 293T cells increased by more than 100,000-fold in 48 hours, while mock-transfected cells increased tenfold in the same period [s:016]. We verify that the ratio of these fold-changes equals 10,000, which is the minimum amplification advantage conferred by ACE2 expression [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fold-change in viral genome copies over 48 h (from [s:016])
fold_change_ace2 = 100000   # "more than 100,000-fold"
fold_change_mock = 10       # "tenfold"

# The amplification advantage ratio
advantage_ratio = fold_change_ace2 / fold_change_mock

# Verify the ratio is exactly 10,000
assert advantage_ratio == 10000, f"Expected 10000, got {advantage_ratio}"

# Verify that ACE2-transfected cells show strictly greater replication
assert fold_change_ace2 > fold_change_mock, "ACE2 cells must outgrow mock"

# Verify log-scale separation (orders of magnitude)
log10_ratio = np.log10(advantage_ratio)
assert log10_ratio == 4.0, f"Expected 4.0 orders of magnitude, got {log10_ratio}"

print("All checks passed: ACE2 confers a 10,000× (4 orders of magnitude) replication advantage.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The identification of ACE2 as the SARS-CoV receptor was verified through five independent, convergent lines of evidence: specific binding by flow cytometry, soluble-ACE2 competition blocking S1–Ig association with Vero E6 cells, syncytia formation between S-protein- and ACE2-expressing cells, efficient viral replication (>100,000-fold genome increase) in ACE2-transfected but not mock-transfected 293T cells, and specific blockade of viral replication by anti-ACE2 antibody on Vero E6 cells [s:011][s:013][s:016][s:017]. The real-time PCR analysis of 72 human tissues showed ACE2 mRNA expression in bronchus, lung parenchyma, heart, kidney, and gastrointestinal tract, consistent with SARS pathology [s:017]. However, the catalytic activity of ACE2 is not required for receptor function: mutating two active-site histidines to asparagine did not impair S-protein-mediated syncytia formation [s:018]. This means therapeutic strategies targeting ACE2's enzymatic activity would fail; instead, blocking the S-protein binding site on ACE2 or using soluble ACE2 as a decoy receptor are the rational approaches [s:019]. The paper also notes that a cell line engineered to express ACE2 could serve as an efficient large-scale producer of SARS-CoV for vaccine development, and a mouse transgenic for human ACE2 could serve as an animal model [s:019].
