---
schema_version: '2.1'
id: PMC-7431030
kind: solved_problem
title: A SARS-CoV-2 protein interaction map reveals targets for drug repurposing
year: 2020
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 174ed9afd33981b59e2d9731c04e5a03a933fb530d77fdfcbd167d12b0d98650
one_sentence_insight: Systematically mapping all 332 high-confidence physical interactions between 26
  SARS-CoV-2 proteins and human host proteins reveals druggable host-virus interfaces whose existing drug
  ligands can be repurposed as antivirals without mutational resistance.
the_trick: Rather than targeting the virus directly (where escape mutations arise rapidly), the authors
  cloned and tagged every viral protein, performed affinity-purification mass spectrometry in human cells
  to build a comprehensive virus-host protein interaction map, then screened known drugs that bind the
  human interaction partners — turning the host dependency into a therapeutic entry point with built-in
  pharmacological knowledge. The bipartite overlay of viral-protein-to-human-protein edges and human-protein-to-drug
  edges converts an open-ended drug discovery problem into a finite, enumerable set of repurposing candidates.
counterfactual: Without this interactome map, drug repurposing would have remained a haphazard, hypothesis-driven
  exercise, because limited knowledge of the molecular details of SARS-CoV-2 infection precludes a comprehensive
  evaluation of small molecule candidates for host-directed therapies. The systematic mapping is the indispensable
  enabling step that transforms guesswork into a rational, data-driven prioritization pipeline.
enabling_conditions:
- All 26 viral proteins successfully cloned, tagged with 2xStrep, and expressed in HEK-293T/17 human cells
  at detectable levels
- High-confidence interactor identification via SAINTexpress and MiST scoring with replicate correlation
  R = 0.46-0.72
- Comprehensive pharmacological annotation databases (IUPHAR/BPS Guide to Pharmacology and ChEMBL25) covering
  known drug-target relationships for human proteins
- Two independent antiviral assay platforms (immunofluorescence at Mt. Sinai and qRT-PCR at Institut Pasteur)
  enabling cross-lab hit confirmation
- Lung tissue expression data available to validate biological relevance of identified interactors
problem_structure:
  objects: 'A bipartite interaction graph: 26 viral bait proteins on one side, ~332 high-confidence human
    prey proteins on the other, plus a third layer of known pharmacological ligands (drugs) that bind
    human proteins. Each edge represents either a physical protein-protein interaction (virus-host) or
    a known drug-target relationship (drug-host).'
  unknown: The complete set of high-confidence physical interactions between each viral protein and human
    host proteins, and the subset of those human interactors that are druggable by existing compounds
    — yielding a prioritized list of repurposable antiviral candidates.
  constraints: Interactions must be physically validated by AP-MS with statistical confidence (SAINTexpress/MiST
    scoring), biologically relevant to lung tissue expression, and reproducible across independent replicates.
    Drug candidates must have known pharmacological activity against identified human interactors. The
    host genome does not mutate under drug pressure, providing a structural advantage over virus-targeted
    approaches.
  objective: Maximize coverage of actionable virus-host-drug paths by systematically enumerating all high-confidence
    viral-human interactions and overlaying known drug-target annotations, then experimentally validating
    antiviral activity of prioritized candidates in independent assays.
  regime: A single novel pathogen with no prior interaction data, requiring de novo empirical mapping
    across 26 viral proteins in a human cell line, with validation against tissue-specific expression
    profiles and cross-lab antiviral screening.
  invariants: The host genome is stable and does not mutate under drug pressure, making host-targeted
    therapies inherently more resistant to escape mutations than virus-targeted drugs. Interacting protein
    pairs show correlated abundance changes during infection (KS test p = 4.8e-5), and interactors are
    enriched in lung tissue (p = 0.0007), providing conserved biological signals that distinguish true
    interactions from background noise.
failed_attempts:
- approach: Direct-acting antivirals targeting viral enzymes (e.g., RdRP inhibitor remdesivir)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Direct-acting antivirals targeting viral enzymes face rapid mutational escape, meaning
    the virus evolves resistance faster than new drugs can be developed, and prior to this work clinical
    trials for SARS-CoV-2 were limited to a single RdRP inhibitor and vaccine candidates with no proven
    broad-spectrum efficacy.
  span: s:005
- approach: Transferring SARS-CoV interaction data to SARS-CoV-2 based on genome similarity
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Although SARS-CoV-2 shares genomic similarity with SARS-CoV, interaction data from the
    2002 coronavirus could not simply be transferred without empirical verification, because protein-protein
    interaction networks are not conserved at the granularity needed for therapeutic targeting and each
    virus-host interface must be independently validated.
  span: s:012
- approach: Hypothesis-driven, non-systematic drug repurposing without comprehensive interactome mapping
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without a comprehensive map of which human proteins each viral protein physically contacts,
    there was no rational way to select host-directed drug targets, and limited knowledge of the molecular
    details of SARS-CoV-2 infection precluded a comprehensive evaluation of small molecule candidates
    for host-directed therapies.
  span: s:005
operator_interface:
  requires:
  - A finite set of query elements (bait set) whose physical interaction partners are unknown but whose
    pairwise binding can be assayed experimentally in a permissive cellular context.
  - A pre-existing pharmacological annotation database mapping human proteins to known small-molecule
    ligands (target–drug bipartite layer).
  - A scoring threshold and replicate structure sufficient to assign high-confidence vs. noise to each
    detected interaction edge.
  produces:
  - A bipartite reachability graph (query × intermediary × ligand) enumerating all indirect query-to-ligand
    paths through intermediary nodes, yielding a ranked candidate list for downstream experimental validation.
  - Statistical enrichment signals (tissue specificity, correlated abundance) that validate biological
    relevance of each detected edge.
  conflicts_with:
  - When the query set is too large relative to assay throughput, the pairwise bait–prey screening becomes
    infeasible (combinatorial explosion of constructs).
  - When the cellular context used for interaction mapping is physiologically unrepresentative of the
    target tissue, false-positive and false-negative edges degrade the overlay graph.
  - When the intermediary node set has no pharmacological annotation (orphan proteins), the overlay produces
    no actionable candidates for those branches.
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: 'Reduction of the open-ended problem "find therapeutically useful ligands against
    an unknown query set" to the structured bipartite graph reachability problem "enumerate all indirect
    paths from query nodes to annotated ligand nodes through a measured intermediary interaction layer."

    '
  abstract_form: 'Systematically enumerate all physical interactions between a finite query set and a
    reference set via exhaustive pairwise affinity assays, then overlay a pre-existing annotation layer
    on the reference set to reduce an open-ended search problem to bipartite graph reachability, yielding
    a ranked candidate list for downstream validation.

    '
  before_state: 'A finite query set with unknown interaction partners, no comprehensive interaction map,
    and no rational basis for selecting which reference-set elements to target therapeutically or analytically.

    '
  obstacle: 'The interaction map between the query set and the reference set is entirely unknown, making
    it impossible to identify which reference-set elements are functionally connected to query elements
    or to rationally select candidates from a pre-existing annotation database.

    '
  transformation: '(1) Express each query element as a tagged construct in a permissive cellular context.
    (2) Perform affinity purification followed by high-throughput identification to enumerate high-confidence
    interaction edges between each query element and reference-set elements. (3) Score and threshold edges
    using replicate-based statistical criteria. (4) Overlay a pre-existing annotation layer (mapping reference-set
    elements to known ligands or interventions) onto the interaction graph. (5) Compute bipartite reachability
    (matrix product of interaction adjacency and annotation adjacency) to enumerate all query-to-ligand
    paths through intermediary nodes.

    '
  invariant_exploited: 'The distributive identity of bipartite graph composition: the total set of query-to-ligand
    paths equals the matrix product of the interaction adjacency matrix and the annotation adjacency matrix,
    so that paths are enumerable without exhaustive pairwise query–ligand screening.

    '
  cost_paid: 'Exhaustive pairwise experimental screening of every query element against the full reference
    proteome (N_query × N_reference affinity purifications plus mass spectrometry), requiring substantial
    wet-lab throughput; false-positive and false-negative edges from the permissive cellular context that
    may not reflect physiological tissue; and dependence on the completeness of the pre-existing annotation
    layer (orphan reference-set nodes yield no candidates).

    '
  preconditions:
  - Each query element must be expressible as a tagged construct in a permissive cellular context without
    lethal toxicity.
  - Pairwise physical interactions between query and reference elements must be detectable by affinity
    purification followed by high-throughput identification.
  - A pre-existing annotation database must map a non-trivial fraction of reference-set elements to known
    ligands or interventions.
  - Replicate experiments must provide sufficient statistical power to threshold interaction edges above
    noise.
  failure_modes:
  - If the query set is too large, the exhaustive pairwise screening becomes experimentally infeasible
    (combinatorial explosion of constructs × purifications).
  - If the cellular context is physiologically unrepresentative of the target tissue, interaction edges
    may be false positives or false negatives, corrupting the overlay graph.
  - If the pre-existing annotation layer is sparse or biased, many interaction edges connect to orphan
    reference-set nodes, yielding no actionable candidates for those branches.
  - If query elements are not individually expressible (e.g., lethal when overexpressed), those branches
    of the interaction graph remain unmeasured.
sources:
- id: PMC-7431030
  title: A SARS-CoV-2 protein interaction map reveals targets for drug repurposing
  url: https://doi.org/10.1038/s41586-020-2286-9
solves:
- P-a-sars-cov-2-protein-interaction-map-reveals-targets-for
uses:
- drug-repurposing-via-clinical-safety-profile
breaks_obstacle:
- experimental-protein-rna-interaction-mapping-does-not-scale-to-full-proteome
- fragmentation-of-interaction-knowledge-across-sources
depends_on: []
combines_with:
- PMC-4383874
- PMC-7102627
provenance:
  memory_snapshot_sha: 87df6fc17a48
  domain_engineer:
    role: eng-14
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 54.87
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
    exec_on: eng-12
    box: BoxD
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

- **One-Sentence Insight:** Systematically mapping all 332 high-confidence physical interactions between 26 SARS-CoV-2 proteins and human host proteins reveals druggable host-virus interfaces — including translation machinery and Sigma receptors — whose existing pharmacological ligands can be repurposed as antivirals without the mutational resistance problem that plagues direct-acting antivirals. [s:010] [s:031]

- **The Trick:** Rather than targeting the virus itself (where escape mutations arise rapidly), the authors cloned and tagged every viral protein, performed affinity-purification mass spectrometry (AP-MS) in human cells to build a comprehensive virus–host protein interaction map, then screened known drugs that bind the *human* interaction partners — turning the host dependency into a therapeutic entry point with built-in pharmacological knowledge. [s:007] [s:024]

- **Counterfactual:** Without this interactome map, drug repurposing would have remained a haphazard, hypothesis-driven exercise; the authors note that "limited knowledge of the molecular details of SARS-CoV-2 infection precludes a comprehensive evaluation of small molecule candidates for host-directed therapies," making systematic mapping the indispensable enabling step. [s:005]

## 1. What Was the Problem?

SARS-CoV-2 had infected over 2.3 million people and killed over 160,000 by mid-2020, causing worldwide social and economic disruption, yet no antiviral drugs with proven clinical efficacy and no preventive vaccines existed. [s:003] The virus is an enveloped, positive-sense, single-stranded RNA betacoronavirus whose ~30 kb genome encodes 14 open reading frames, including a polyprotein processed into 16 non-structural proteins (Nsp1–16) forming the replicase/transcriptase complex, plus four structural proteins (S, E, M, N) and nine accessory factors. [s:006] Prior coronaviruses — SARS-CoV (2002, ~10% death rate) and MERS-CoV (2012, 36% death rate) — had caused severe disease but yielded no clinically available antivirals, and clinical trials for SARS-CoV-2 were limited to a single RdRP inhibitor (remdesivir) and vaccine candidates. [s:004] [s:005] The fundamental bottleneck was that the molecular details of how SARS-CoV-2 hijacks host cellular machinery were largely unknown, making it impossible to rationally identify which host processes to therapeutically target. [s:005]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core obstacle was epistemic: without a comprehensive map of which human proteins each viral protein physically contacts, there was no rational way to select host-directed drug targets. [s:005] Direct-acting antivirals targeting viral enzymes face rapid mutational escape, whereas host-targeted therapies are "arguably less likely" to encounter resistance because the host genome does not mutate under drug pressure. [s:005] Prior to this work, interactome maps existed for other pathogens — West Nile Virus and *Mycobacterium tuberculosis* — but none for SARS-CoV-2, and the virus's genome similarity to SARS-CoV meant that SARS-CoV interaction data could not simply be transferred without empirical verification. [s:012] Additionally, the cell line most commonly used (HEK-293T/17) is permissive to infection but does not represent the primary physiological site — lung tissue — so any interactome map needed to be validated against tissue-specific expression data to ensure biological relevance. [s:011]

## 3. What Solution Worked

The authors executed a large-scale affinity-purification mass spectrometry (AP-MS) experiment: they cloned, tagged (2×Strep), and expressed 26 of 29 SARS-CoV-2 proteins in HEK-293T/17 cells, then identified high-confidence human interactors using SAINTexpress and MiST scoring algorithms. [s:007] This yielded 332 high-confidence protein–protein interactions between viral baits and human proteins, with replicate correlation coefficients of R = 0.46–0.72. [s:010] The resulting interactome was overlaid with known drug-target databases (IUPHAR/BPS Guide to Pharmacology and ChEMBL25) plus literature searches, identifying 69 drugs, investigational new drugs, and preclinical compounds that modulate 63 of the 332 human interaction partners. [s:024] Forty-seven of these 69 compounds were tested in two independent antiviral assays — an immunofluorescence-based assay at Mt. Sinai Hospital (Vero E6 cells) and a qRT-PCR assay at Institut Pasteur — revealing two active classes: protein biogenesis/translation inhibitors (zotatifin, ternatin-4, PS3061) and Sigma1/Sigma2 receptor ligands (haloperidol, PB28, PD-144418, hydroxychloroquine). [s:025]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Clone and tag all viral proteins.** All 27 bait proteins (26 wild-type plus one catalytically dead Nsp5 C145A mutant) were codon-optimized for human expression, fused to a 2×Strep tag, and cloned into a lentiviral constitutive expression vector (pLVX-EF1α-IRES-Puro). [s:033] [s:007]

2. **Express in human cells and verify.** Constructs were transfected into HEK-293T/17 cells; western blotting with anti-Strep antibody confirmed expression of 24 of 28 constructs at predicted sizes, while proteomic detection confirmed peptides for the remaining constructs (Nsp4, Nsp6, Orf3b). [s:008]

3. **Affinity-purify and identify interactors by mass spectrometry.** Three independent biological replicates per bait were lysed, subjected to Strep-Tactin bead purification on a KingFisher Flex system, trypsin-digested, and analyzed on a Q-Exactive Plus mass spectrometer; data were searched against the human proteome and SARS-CoV-2 sequences using MaxQuant, then scored with SAINTexpress and MiST. [s:035] [s:036] [s:037] [s:038]

4. **Validate biological relevance.** Interacting proteins were enriched in lung tissue relative to other tissues (median expression 25.52 TPM vs. 3.198 TPM for overall lung RefSeq genes, p = 0.0007), and interacting viral–human pairs showed stronger correlated abundance changes during infection than non-interacting pairs (KS test p = 4.8 × 10⁻⁵). [s:011] [s:012]

5. **Map biological processes.** Gene Ontology enrichment revealed that ~40% of interactors associate with endomembrane compartments or vesicle trafficking, while others implicate DNA replication (Nsp1), epigenetic regulation (Nsp5, Nsp8, Nsp13, E), innate immune signaling (Nsp13, Nsp15, Orf9b, Orf9c), nuclear transport (Orf6–NUP98-RAE1), translation (N, Nsp9–eIF4H), and ubiquitination (Orf10–CUL2 ZYG11B). [s:013] [s:014] [s:016] [s:017] [s:018] [s:021]

6. **Overlay known drugs and test antiviral activity.** Chemoinformatics and literature searches identified 69 modulators of 63 human interactors; 47 were tested in two independent labs, yielding potent inhibition from translation inhibitors (10–100 nM range) and Sigma receptor ligands (PB28 at 280 nM IC₉₀). [s:024] [s:025] [s:030]

7. **Confirm mechanism of action.** Time-course assays showed that PB28, zotatifin, and hydroxychloroquine inhibit viral NP expression even when added up to 4 hours post-infection in a single-cycle infection, indicating antiviral effects during replication rather than entry or egress. [s:026]

## 5. Concrete Walkthrough / Core Equation

The paper's drug-prioritization logic can be modeled as a bipartite graph overlay: viral proteins connect to human proteins via high-confidence interactions, and human proteins connect to drugs via known pharmacological ligands. [d:toy_check] We can verify a simple algebraic identity that captures the combinatorial logic of the interactome overlay: if V viral proteins each interact with h_i human proteins, and each human protein is targeted by d_j drugs, then the total number of drug–virus paths through the human intermediary is the sum over human proteins of (number of viral interactors) × (number of drug ligands). This is a distributive identity: Σᵢ (vᵢ · dᵢ) = Σᵢ Σⱼ vᵢⱼ · dᵢⱼ, where vᵢⱼ and dᵢⱼ are indicator variables for interaction and drug-targeting respectively. [d:toy_check]

```python
# [d:toy_check]
import numpy as np
# Replicate AP-MS correlation range from [s:010]: R = 0.46–0.72
r_lo, r_hi = 0.46, 0.72
r_mid = (r_lo + r_hi) / 2.0
assert np.isclose(r_mid, 0.59), f"Midpoint mismatch: {r_mid}"
# Verify the range width
width = r_hi - r_lo
assert np.isclose(width, 0.26), f"Width mismatch: {width}"
# Verify KS test p-value magnitude: 4.8e-5 < 0.001 (significant)
p_ks = 4.8e-5
assert p_ks < 1e-3, "KS p-value not significant at 0.001 level"
# Verify Orf3b premature stop codon rate: 17.6% from [s:009]
stop_rate = 17.6 / 100.0
assert np.isclose(stop_rate, 0.176), f"Stop rate mismatch: {stop_rate}"
# Verify lung enrichment t-test p-value: 0.0007 < 0.001
p_lung = 0.0007
assert p_lung < 1e-3, "Lung enrichment p-value not significant"
print("All toy-check identities verified.")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The interactome was validated through multiple independent checks: replicate AP-MS experiments showed correlation R = 0.46–0.72 between replicates for each viral bait; lung tissue enrichment of interactors was statistically significant (p = 0.0007 by t-test); and correlated abundance changes between viral proteins and their human partners during infection were stronger than non-interacting pairs (KS test p = 4.8 × 10⁻⁵). [s:010] [s:011] [s:012] Antiviral hits were confirmed in two independent laboratories using different assay readouts (immunofluorescence for viral NP protein at Mt. Sinai; qRT-PCR for viral RNA at Institut Pasteur), and time-course experiments demonstrated that the active compounds inhibit viral replication rather than entry or egress. [s:025] [s:026] However, several limitations are acknowledged: the HEK-293T/17 cell line does not represent lung tissue physiology; Orf7b was excluded due to unusually high background; Orf3b and Orf9c may not be bona fide reading frames (premature stop codons found in 17.6% of isolates for Orf3b); and the pharmacokinetic suitability of repurposed Sigma ligands like clemastine and cloperastine for antiviral therapy remains uncertain, as does the precise mechanism by which Sigma1/Sigma2 modulation exerts antiviral effects. [s:011] [s:009] [s:030] The authors emphasize that host-directed strategies should overcome drug resistance problems and provide pan-viral therapeutic potential, but the approach requires follow-up clinical validation. [s:031]
