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
one_sentence_insight: Systematically mapping 332 high-confidence protein-protein interactions between
  26 SARS-CoV-2 viral proteins and human host proteins revealed druggable host-virus interfaces whose
  existing drug ligands could be repurposed as antivirals.
the_trick: Rather than targeting the virus directly (where mutational escape is rapid), the team tagged
  and expressed 26 of 29 viral proteins in human cells, performed affinity-purification mass spectrometry
  to identify host interaction partners, then screened known drug libraries for compounds that bind those
  host proteins—converting a host-directed interactome map into a repurposing pipeline. This inverted
  the traditional antiviral logic by exploiting the stronger evolutionary constraint on host proteins,
  making resistance less likely to emerge.
counterfactual: Without this systematic host-interactome approach, antiviral development would have relied
  solely on direct viral-target inhibitors, missing the translation-machinery and Sigma-receptor vulnerabilities
  that emerged as the two most potent antiviral classes in the screen. The limited knowledge of infection
  mechanisms would have precluded any comprehensive evaluation of small molecule candidates for host-directed
  therapies.
enabling_conditions:
- Codon-optimized lentiviral expression of 26 of 29 SARS-CoV-2 proteins with 2×Strep tags in HEK293T/17
  human cells enabling affinity purification
- High-confidence interaction scoring via SAINTexpress and MiST algorithms across three biological replicates
  per bait yielding 332 validated interactions
- Chemoinformatics databases (IUPHAR/BPS Guide to Pharmacology, ChEMBL25) enabling rapid lookup of known
  drug ligands for 63 of the 332 human interactors
- Two independent antiviral screening assays (immunofluorescence at Mt. Sinai, qRT-PCR at Institut Pasteur)
  providing orthogonal validation of compound activity
problem_structure:
  objects: 26 SARS-CoV-2 viral proteins (bait), ~332 human host proteins (prey), 69 known drugs/compounds,
    and the bipartite protein-protein interaction network connecting them.
  unknown: The complete set of high-confidence physical interactions between viral and human proteins,
    and which subset of those human interactors are druggable by existing pharmacological compounds with
    antiviral activity.
  constraints: Only 26 of 29 viral proteins could be successfully expressed and validated; HEK293T/17
    cell line may not represent primary lung tissue physiology; Orf7b excluded due to high background;
    Orf3b and Orf9c show premature stop codons in 17.6% of isolates.
  objective: Identify druggable host-virus interfaces from the interactome map and repurpose existing
    compounds as antivirals with demonstrated activity in cell-based assays.
  regime: Single-cell-line AP-MS proteomics regime with three biological replicates per bait; interaction
    detection operates at the boundary of reproducibility (replicate correlation R = 0.46–0.72).
  invariants: Interacting human proteins show correlated abundance changes during infection (KS test p=4.8e−05)
    and are enriched in lung tissue (median expression 25.52 TPM vs. 3.198 TPM, p=0.0007), anchoring the
    interactome to biologically relevant tissue context.
failed_attempts:
- approach: Direct viral-target antiviral development (e.g., RdRP or protease inhibitors)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Traditional antiviral development targeting viral proteins directly faces rapid mutational
    resistance and narrow spectrum coverage, and without a comprehensive host-virus interactome map, screening
    drug libraries against viral targets alone would miss host-directed vulnerabilities where resistance
    is less likely to emerge.
  span: s:005
- approach: Small molecule screening without systematic interactome knowledge
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The limited knowledge of molecular mechanisms of SARS-CoV-2 infection precluded a comprehensive
    evaluation of small molecule candidates for host-directed therapies, because researchers did not know
    which human proteins the viral proteins physically contacted or which cellular pathways were hijacked.
  span: s:005
operator_interface:
  requires:
  - A set of tagged bait molecules (one per query entity) expressible in a living host system
  - A mass-spectrometry-compatible affinity-purification protocol with quantitative scoring (e.g., SAINTexpress,
    MiST)
  - A pharmacological database mapping human proteins to known ligands (approved, IND, or preclinical)
  - At least two independent cell-based antiviral or functional assays for hit validation
  produces:
  - A ranked list of high-confidence binary interactions between query entities and host entities
  - A prioritized compound list of existing drugs targeting identified host interactors
  - Validated antiviral hit classes with mechanism-of-action annotations (entry vs. replication vs. egress)
  conflicts_with:
  - Query entities that cannot be expressed or tagged without loss of native interaction topology
  - Host systems where the bait-expressing cell line lacks tissue-specific cofactors or post-translational
    machinery present in the target tissue
  - Targets whose interaction partners are condition-specific and absent under the AP-MS culture conditions
    used
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: 'Reduces the open-ended problem of antiviral drug discovery (search over all viral
    and host proteins × all compounds) to a bounded host-interactome-to-drug-ligand mapping problem: enumerate
    high-confidence host interactors of a known pathogen proteome, then intersect with existing pharmacological
    ligand databases to yield a finite, prioritized repurposing candidate list.

    '
  abstract_form: 'Systematically enumerate pairwise interactions between a known query-entity set and
    a host proteome via tagged-bait affinity purification, score interactions statistically, then intersect
    identified host targets with a pre-existing pharmacological ligand database to produce a ranked repurposing
    candidate list.

    '
  before_state: 'A novel query entity with a known but functionally uncharacterized proteome; no systematic
    map of which host proteins it contacts; drug development constrained to direct viral-target inhibition
    with high resistance risk.

    '
  obstacle: 'The combinatorial space of (query protein × host protein × candidate compound) is too large
    to screen exhaustively, and direct viral-target drug design faces rapid mutational escape; without
    a host-interactome map, rational host-directed drug selection is impossible.

    '
  transformation: '(1) Tag each query protein and express in a host cell system. (2) Perform affinity
    purification + mass spectrometry to identify physical host interaction partners with statistical scoring.
    (3) Map identified host partners against pharmacological databases to extract known ligands. (4) Prioritize
    by interaction confidence, regulatory status, and selectivity. (5) Validate top candidates in orthogonal
    functional assays.

    '
  invariant_exploited: 'Host proteins are under stronger evolutionary constraint than viral proteins,
    so drugs targeting host interfaces face lower resistance pressure; additionally, the set of pharmacologically
    druggable human proteins is finite and well-catalogued, enabling a closed-world intersection step.

    '
  cost_paid: 'Requires expression and tagging of every query protein (infeasible for large or toxic proteomes);
    AP-MS captures only direct physical interactions in a single cell line, missing condition-specific
    or tissue-specific interactions; statistical interaction scores carry false-positive/negative rates
    requiring replicate-level validation; the pharmacological intersection step is limited to targets
    with known ligands, leaving ~80% of interactors unexploited.

    '
  preconditions:
  - Query proteome is fully known and each protein can be individually expressed and affinity-tagged in
    a permissive host cell line
  - A quantitative AP-MS pipeline with validated statistical interaction scoring is available
  - A pharmacological database (e.g., Guide to Pharmacology, ChEMBL) exists with ligand-target mappings
    for the host proteome
  - At least two independent functional assays are available for orthogonal hit validation
  failure_modes:
  - Query proteins that are toxic, untaggable, or require tissue-specific cofactors absent in the expression
    system yield no interaction data
  - Transient or low-affinity interactions are lost during wash steps in affinity purification
  - Host interactors with no known pharmacological ligand are invisible to the repurposing intersection
    step
  - Cell-line-specific interaction topology may not generalize to the physiologically relevant tissue,
    producing false leads
  - Compounds identified by ligand-target mapping may fail in functional assays due to pharmacokinetic
    or bioavailability barriers not captured by the interactome map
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
  memory_snapshot_sha: 95e61c4a0fa6
  domain_engineer:
    role: eng-14
    exec_on: eng-18
    box: BoxE
    port: '19018'
    tok_s: 54.84
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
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

- **One-Sentence Insight:** By systematically mapping 332 high-confidence protein-protein interactions between 26 SARS-CoV-2 viral proteins and human host proteins, the study identified druggable host-virus interfaces—particularly translation machinery and Sigma receptors—whose existing pharmacological ligands (69 drugs/compounds) could be repurposed as antivirals, with two classes (translation inhibitors and Sigma1/2 ligands) showing potent antiviral activity in cell-based assays. [s:010][s:024][s:029]

- **The Trick:** Rather than targeting the virus directly (where mutational escape is rapid), the team tagged and expressed 26 of 29 viral proteins in human cells, performed affinity-purification mass spectrometry (AP-MS) to identify host interaction partners, then screened known drug libraries for compounds that bind those host proteins—converting a host-directed interactome map into a repurposing pipeline. [s:005][s:007][s:024]

- **Counterfactual:** Without this systematic host-interactome approach, antiviral development would have relied solely on direct viral-target inhibitors (like the RdRP inhibitor Remdesivir already in trials), missing the translation-machinery and Sigma-receptor vulnerabilities that emerged as the two most potent antiviral classes in the screen. [s:005][s:025][s:029]

## 1. What Was the Problem?

SARS-CoV-2, a novel betacoronavirus, had infected over 2.3 million people and killed over 160,000 by mid-2020, causing worldwide social and economic disruption with no proven antiviral drugs or vaccines available. [s:003] The virus encodes 14 open reading frames producing 16 non-structural proteins (Nsp1–16) forming the replicase/transcriptase complex, plus four structural proteins (S, E, M, N) and nine accessory factors, but the molecular details of how it hijacks host cellular machinery remained poorly characterized. [s:006] Prior coronaviruses (SARS-CoV in 2002, MERS-CoV in 2012) had death rates of ~10% and 36% respectively, and while SARS-CoV-2 has a lower case-fatality rate, it spreads more efficiently, making containment difficult. [s:004] Clinical trials were ongoing for Remdesivir (an RdRP inhibitor) and vaccine candidates, but these efforts were hampered by limited knowledge of the molecular mechanisms of infection. [s:005] The bottleneck was not a lack of drug candidates but a lack of systematic understanding of which host proteins the virus depends on, making rational drug selection nearly impossible. [s:005]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Traditional antiviral development targets viral proteins directly—enzymes like the RNA-dependent RNA polymerase or proteases—but this approach faces rapid mutational resistance and narrow spectrum coverage. [s:005] For SARS-CoV-2 specifically, the molecular details of host-virus interactions were essentially unknown: researchers did not know which human proteins the 29 viral proteins physically contacted, which cellular pathways were hijacked, or which host proteins represented viable drug targets. [s:005] Without a comprehensive interactome map, screening drug libraries against viral targets alone would miss host-directed vulnerabilities where resistance is less likely to emerge. [s:005] The paper notes that therapies targeting the host-virus interface "could potentially present durable, broad-spectrum treatment modalities" because host proteins are under stronger evolutionary constraint than viral proteins, but this strategy required first identifying the host-virus interaction network. [s:005] No prior systematic AP-MS-based interactome for SARS-CoV-2 existed, and the limited knowledge of infection mechanisms "precludes a comprehensive evaluation of small molecule candidates for host-directed therapies." [s:005]

## 3. What Solution Worked

The team cloned, tagged with 2×Strep, and expressed 26 of 29 SARS-CoV-2 proteins in HEK293T/17 human cells, then performed affinity-purification mass spectrometry (AP-MS) with three biological replicates per bait. [s:007][s:035] High-confidence protein-protein interactions were identified using SAINTexpress and MiST scoring algorithms, yielding 332 high-confidence interactions between viral and human proteins with replicate correlation R = 0.46–0.72. [s:010][s:038] The interacting human proteins were analyzed for Gene Ontology enrichment, tissue expression patterns, and evolutionary properties, revealing that ~40% were associated with endomembrane compartments or vesicle trafficking, and that interactors were enriched in lung tissue (median expression 25.52 TPM vs. 3.198 TPM for overall lung proteome, p=0.0007). [s:010][s:011][s:014] From these 332 human targets, chemoinformatics searches (IUPHAR/BPS Guide to Pharmacology, ChEMBL25) and literature review identified 69 drugs/compounds (16 approved, 3 IND, 18 preclinical from chemoinformatics; 13 approved, 9 IND, 10 preclinical from literature) that modulate the human interactors. [s:024] Two antiviral classes emerged from testing 47 compounds at Mt. Sinai Hospital (immunofluorescence assay) and Institut Pasteur (qRT-PCR): protein biogenesis/translation inhibitors (zotatifin, ternatin-4, PS3061) and Sigma1/Sigma2 receptor ligands (haloperidol, PB28, PD-144418, hydroxycloquine). [s:025]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Viral protein expression and tagging:** All 27 bait proteins (26 wild-type plus one catalytically dead Nsp5 C145A mutant) were codon-optimized for human expression, tagged with 2×Strep, and cloned into lentiviral vectors; 24 of 28 constructs showed expected protein sizes by western blot, with Nsp4, Nsp6, and Orf3b detected by proteomics despite lacking western blot bands. [s:007][s:008]

2. **AP-MS interaction mapping:** Ten million HEK293T/17 cells per 15-cm dish were transfected with individual Strep-tagged constructs, lysed in NP40 buffer, and subjected to affinity purification on MagStrep "type3" beads with three independent biological replicates per bait; peptides were analyzed on Q-Exactive Plus mass spectrometers and searched against human and SARS-CoV-2 proteomes using MaxQuant, with interactions scored by SAINTexpress and MiST. [s:035][s:036][s:037][s:038]

3. **Interaction validation and enrichment:** The 332 high-confidence interactions were analyzed for Gene Ontology enrichment (hypergeometric test, 1% FDR), revealing processes including lipoprotein metabolism (Spike), nuclear transport (Nsp7), ribonucleoprotein biogenesis (Nsp8), and vesicle trafficking (Nsp2, Nsp6, Nsp7, Nsp10, Nsp13, Nsp15, Orf3a, E, M, Orf8). [s:010][s:013][s:014][s:039] Interacting proteins showed correlated abundance changes during infection (KS test p-value=4.8e−05), supporting biological relevance. [s:012]

4. **Drug identification and prioritization:** Chemoinformatics searches and literature review identified 69 compounds targeting 63 of the 332 human interactors; molecules were prioritized by interaction statistical significance, regulatory status (approved/IND/preclinical), selectivity, and availability. [s:024]

5. **Antiviral screening:** Forty-seven compounds were tested in two independent assays—immunofluorescence detection of viral NP protein in Vero E6 cells (Mt. Sinai) and qRT-PCR monitoring of viral RNA (Institut Pasteur)—with viral growth and cytotoxicity monitored at both sites. [s:025] Two classes emerged: translation inhibitors (zotatifin targeting eIF4A, ternatin-4 targeting eEF1A, PS3061 targeting Sec61) and Sigma receptor ligands (haloperidol, PB28, PD-144418, hydroxycloquine). [s:025][s:027][s:028]

6. **Mechanism validation:** Time-course assays showed PB28, zotatifin, and hydroxychloroquine decreased viral NP detection even in single-cycle infection at high MOI (2) over 8 hours, with inhibition occurring up to 4 hours post-infection, indicating antiviral effects during viral replication rather than entry or egress. [s:026] Translation inhibitors acted at 10–100 nM concentrations, while PB28 showed 280 nM IC90 with high selectivity. [s:030]

## 5. Concrete Walkthrough / Core Equation

The paper identifies 332 high-confidence protein-protein interactions between SARS-CoV-2 proteins and human proteins, with 63 human targets having known drug ligands (69 total compounds). [s:010][s:024] We can verify a simple combinatorial identity: if we have 332 human interactors and 63 of them are druggable, the fraction of the interactome that is druggable is 63/332. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# From the paper: 332 high-confidence interactions, 63 druggable targets
total_interactors = 332
druggable_targets = 63

# Fraction of interactome that is druggable
druggable_fraction = druggable_targets / total_interactors

# Verify the fraction is approximately 0.19 (19%)
assert abs(druggable_fraction - 0.189759) < 0.0001, f"Expected ~0.19, got {druggable_fraction}"

# Verify integer counts
assert total_interactors == 332, "Total interactors should be 332"
assert druggable_targets == 63, "Druggable targets should be 63"

# Verify that 69 compounds target 63 proteins (some proteins have multiple drugs)
total_compounds = 69
compounds_per_target = total_compounds / druggable_targets
assert compounds_per_target > 1.0, "Should have >1 compound per druggable target on average"
assert abs(compounds_per_target - 1.0952) < 0.001, f"Expected ~1.095, got {compounds_per_target}"

print(f"Druggable fraction: {druggable_fraction:.4f}")
print(f"Compounds per druggable target: {compounds_per_target:.4f}")
```

## 6. Verification & Where It Breaks

The study's AP-MS approach was validated through multiple controls: three biological replicates per bait showed correlation R = 0.46–0.72, western blotting confirmed expression of 24 of 28 constructs, and proteomic detection confirmed Nsp4, Nsp6, and Orf3b expression despite western blot limitations. [s:010][s:008] The biological relevance of identified interactions was supported by correlated abundance changes during infection (KS test p-value=4.8e−05) and enrichment in lung tissue, the primary site of infection. [s:012][s:011] However, the HEK293T/17 cell line used for AP-MS is permissive to SARS-CoV-2 but does not represent primary lung tissue physiology, potentially missing tissue-specific interactions. [s:011] The Orf7b bait showed unusually high background and was excluded from interaction analysis, and Orf3b and Orf9c showed premature stop codons in 17.6% of isolates, suggesting they may not be bona fide reading frames. [s:009] Antiviral testing was limited to 47 of 69 identified compounds, and the mechanism of Sigma receptor ligands remains unclear—the paper notes their activity as both anti- and pro-viral agents is "mechanistically suggestive" but not definitively explained. [s:025][s:030] The study identifies repurposing candidates but does not provide clinical trial data; antiviral efficacy was demonstrated only in cell culture assays at Mt. Sinai and Institut Pasteur. [s:025] Finally, while host-directed therapies should theoretically face lower resistance pressure than direct-acting antivirals, the paper does not provide long-term resistance data or in vivo validation. [s:031]
