---
schema_version: '2.1'
id: PMC-7100515
kind: solved_problem
title: Characterization of spike glycoprotein of SARS-CoV-2 on virus entry and its immune cross-reactivity
  with SARS-CoV
year: 2020
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 457258ea3ab1727dfeb84d103b4e6c81f7741f2562ecc2f4890038690e8c3ec5
one_sentence_insight: SARS-CoV-2 enters cells via a cathepsin-L-dependent endocytic route requiring PIKfyve
  and TPC2, and its spike is structurally less stable than SARS-CoV's, yielding poor cross-neutralization.
the_trick: The authors packaged the full-length SARS-CoV-2 spike glycoprotein into HIV-based lentiviral
  pseudoparticles bearing a luciferase reporter, creating a safe BSL-2 surrogate for live-virus entry
  studies. This single engineering move unlocked systematic pharmacological screening of receptor usage,
  endocytic pathway dependence, protease requirements, and convalescent-serum cross-reactivity without
  BSL-3 containment.
counterfactual: Without the pseudovirus platform, every entry and neutralization assay would have demanded
  BSL-3 live-virus work, drastically limiting throughput and accessibility. The identification of cathepsin
  L, PIKfyve, and TPC2 as critical entry factors and the demonstration of limited SARS–SARS-CoV-2 cross-neutralization
  would have been severely delayed.
enabling_conditions:
- Codon-optimized SARS-CoV-2 spike cDNA with C-terminal 19 amino acids removed for efficient lentiviral
  incorporation
- HEK293T packaging cells co-transfected with psPAX2 and pLenti-GFP reporter plasmids to produce pseudovirions
- 293/hACE2 cell line expressing human ACE2 to serve as the permissive entry target
- Panel of pharmacological inhibitors (apilimod, tetrandrine, E64d, CA-074, NH4Cl, bafilomycin A) to dissect
  pathway dependence
- Convalescent sera from recovered SARS and SARS-CoV-2 patients for cross-neutralization testing
problem_structure:
  objects: Viral spike glycoprotein (S1/S2 subunits), host cell-surface receptor (hACE2), endosomal proteases
    (cathepsin L, cathepsin B), endosomal lipid regulators (PIKfyve, TPC2, PI(3,5)P2), polyclonal antibodies
    from convalescent sera.
  unknown: The complete entry pathway map (receptor, endocytic vs. direct fusion, required proteases,
    lipid signaling dependencies) and the degree of immunological cross-reactivity between SARS-CoV and
    SARS-CoV-2 spike proteins.
  constraints: SARS-CoV-2 is a BSL-3 agent prohibiting live-virus experiments outside maximum containment;
    spike N-terminal domain homology with SARS-CoV is only 53.5% despite 76% overall identity; a furin
    cleavage site (R682-R685) present in SARS-CoV-2 is absent in SARS-CoV, potentially altering protease
    requirements.
  objective: Identify the receptor, entry route, and protease dependencies of SARS-CoV-2 spike-mediated
    cell entry, and quantify cross-neutralization titers between SARS and SARS-CoV-2 convalescent sera
    to determine whether prior infection confers protective immunity.
  regime: Early-pandemic (late 2019–early 2020) with limited patient sera available (n=1 SARS, n=5 SARS-CoV-2);
    in vitro cell-line assays under BSL-2 pseudovirus format; no in vivo or clinical trial data yet.
  invariants: hACE2 is the shared functional receptor for both SARS-CoV and SARS-CoV-2 spike proteins;
    both viruses belong to the beta-coronavirus genus with conserved S1/S2 architecture; the furin cleavage
    site is a structural invariant unique to SARS-CoV-2 among the two.
failed_attempts:
- approach: Direct extrapolation of SARS-CoV entry mechanism to SARS-CoV-2
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: SARS-CoV-2 spike shares only 53.5% N-terminal domain homology with SARS-CoV and possesses
    a furin cleavage site absent in SARS-CoV, making it impossible to assume identical receptor-binding
    conformations, protease requirements, or antibody epitopes without direct experimental verification.
  span: s:032
- approach: Live-virus BSL-3 experiments for entry characterization
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: SARS-CoV-2 is classified as a BSL-3 agent per WHO guidelines, meaning all live-virus
    experiments demanded maximum containment facilities that drastically limited throughput and accessibility,
    creating a critical bottleneck for rapid biological characterization.
  span: s:031
- approach: Assuming prior SARS-CoV infection confers cross-protective immunity
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without a safe surrogate system, researchers could not systematically test cross-reactivity
    of convalescent sera; the structural divergence in the N-terminal domain and the presence of the furin
    cleavage site raised the possibility of divergent antibody epitopes that could only be resolved empirically.
  span: s:009
operator_interface:
  requires:
  - A hazardous or inaccessible target system whose key molecular component can be expressed heterologously
    and packaged into a safe surrogate vector bearing a reporter readout
  - A known or hypothesized receptor molecule to test for functional engagement via gain-of-function transduction
    and competitive inhibition
  - A panel of selective pharmacological inhibitors targeting distinct steps along the candidate pathway
  produces:
  - A safe-surrogate entry and neutralization profile (receptor identity, pathway dependence, protease
    requirements, cross-reactivity titers) at reduced containment level
  - A ranked dependency matrix of pathway factors (receptor, endocytic machinery, proteases) with quantitative
    inhibition percentages
  conflicts_with:
  - When the target system's entry mechanism depends on structural proteins or conformational features
    absent from the surrogate vector core, kinetic and fusion parameters may not transfer to the native
    system
  - When the relevant immune epitopes are conformational and lost during heterologous expression or truncation,
    cross-reactivity assays yield false negatives
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Reduces the problem of characterizing a hazardous-pathogen entry mechanism and
    immune cross-reactivity to the problem of assaying a safe lentiviral pseudovirus bearing the same
    surface glycoprotein, using a unified receptor-transduction + selective-inhibitor + neutralization-titer
    assay matrix.
  abstract_form: 'Replace a hazardous target system with a safe surrogate vector bearing the target''s
    key recognition component, then systematically probe the surrogate against a matrix of receptor candidates,
    pathway inhibitors, and cross-reactivity sera to map entry dependencies and immune overlap without
    requiring containment-level handling of the original system.

    '
  before_state: 'A target system classified at the highest containment level, whose entry receptor, activating
    proteases, endocytic pathway, and immune cross-reactivity profile are all unknown; direct experimentation
    is severely bottlenecked by facility and throughput constraints.

    '
  obstacle: 'The target system cannot be safely handled at standard laboratory containment, and prior
    knowledge from related systems is insufficient because key structural features (e.g., cleavage sites,
    receptor-binding domain homology) may differ, making extrapolation unreliable.

    '
  transformation: 'Express the target''s key surface component heterologously, package it into a replication-incompetent
    surrogate vector bearing a reporter, then apply a systematic matrix of (a) gain-of-function receptor
    panels, (b) competitive inhibition by soluble receptor, (c) selective pharmacological inhibitors of
    each candidate pathway step, and (d) cross-neutralization titer assays against sera from related and
    novel infections.

    '
  invariant_exploited: 'The surrogate vector preserves the target''s receptor-binding and fusion machinery
    on its surface, so any molecular interaction (receptor engagement, protease cleavage, antibody neutralization)
    that occurs on the surrogate is mechanistically attributable to the same molecular features that would
    operate on the native system.

    '
  cost_paid: 'Loss of native-system context: the surrogate vector core differs structurally from the target,
    so entry kinetics, fusion efficiency, and any process requiring native structural proteins (e.g.,
    assembly, egress, innate immune antagonism) are not captured; additionally, small sample sizes in
    cross-reactivity sera limit statistical power.

    '
  preconditions:
  - The target's key surface recognition component can be expressed as a recombinant protein and incorporated
    into a surrogate vector
  - A panel of candidate receptor molecules and selective inhibitors for each candidate pathway step are
    available or can be obtained
  - The reporter readout on the surrogate vector faithfully reports receptor-mediated entry (not non-specific
    uptake)
  failure_modes:
  - If the target's entry requires conformational features destroyed during heterologous expression or
    truncation, the surrogate will not faithfully reproduce native entry and results will be misleading
  - If the target uses multiple redundant entry pathways, inhibition of any single pathway on the surrogate
    may overestimate the target's dependence on that pathway
  - If cross-reactivity depends on epitopes present only on the native trimeric spike conformation (not
    on the surrogate's presentation), neutralization assays will systematically underestimate cross-reactivity
sources:
- id: PMC-7100515
  title: Characterization of spike glycoprotein of SARS-CoV-2 on virus entry and its immune cross-reactivity
    with SARS-CoV
  url: https://doi.org/10.1038/s41467-020-15562-9
solves:
- P-characterization-of-spike-glycoprotein-of-sars-cov-2-on-
uses:
- pseudotyped-viral-entry-assay
- receptor-protease-dependency-matrix
breaks_obstacle:
- cross-pathway-inhibitor-transfer-failure
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 9978300a24f3
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 57.73
  clarity_editor:
    role: eng-08
    exec_on: eng-11
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-11
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** SARS-CoV-2 enters human cells primarily through an endocytic route requiring PIKfyve, TPC2, and cathepsin L, and its spike protein is structurally less stable than SARS-CoV's, resulting in limited cross-neutralization between convalescent sera from the two viruses [s:002][s:037].
- **The Trick:** The authors built a lentiviral pseudovirus system bearing the full-length SARS-CoV-2 spike glycoprotein, enabling all entry, protease-dependence, and neutralization assays to be performed at BSL-2 rather than requiring BSL-3 live-virus containment [s:031][s:038].
- **Counterfactual:** Without the pseudovirus platform, the identification of cathepsin L and PIKfyve/TPC2 as critical entry factors and the demonstration of limited cross-neutralization between SARS and SARS-CoV-2 convalescent sera would have required dangerous BSL-3 live-virus work, severely slowing therapeutic target discovery [s:031][s:037].

## 1. What Was the Problem?
By late 2019, a novel beta-coronavirus (SARS-CoV-2) had emerged in Wuhan, China, causing severe pneumonia and spreading globally to 25 countries with over 40,000 confirmed cases and 900 deaths as of 10 February 2020 [s:004][s:031]. The virus is classified as a biosafety level 3 (BSL-3) agent per WHO guidelines, making direct study of its entry mechanisms extremely hazardous [s:031]. Although SARS-CoV-2's spike protein shares approximately 76% amino acid identity with SARS-CoV and 97% with the bat coronavirus RaTG13, little was known about which receptor it used, which entry pathway it followed, which proteases activated its spike, or whether prior SARS-CoV infection conferred protective immunity [s:007][s:002]. Understanding these mechanistic details was essential for identifying drug targets and designing effective vaccines, yet the BSL-3 requirement created a critical bottleneck for rapid biological characterization [s:031].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The central bottleneck was biosafety: SARS-CoV-2 is a BSL-3 agent, meaning all experiments with live virus demanded maximum containment facilities, drastically limiting throughput and accessibility [s:031]. Prior knowledge of beta-coronavirus entry was largely extrapolated from SARS-CoV and MERS-CoV studies, but critical differences existed — for example, SARS-CoV-2's spike protein contains a furin cleavage site (R682-R683-A684-R685) between S1 and S2 subunits that SARS-CoV lacks, potentially altering protease requirements and entry pathways [s:011][s:033]. The N-terminal domains of SARS-CoV-2 and SARS-CoV spike proteins share only 53.5% homology despite overall 76% identity, raising the possibility of divergent receptor-binding conformations and antibody epitopes [s:032]. Without a safe surrogate system, researchers could not systematically test receptor usage, protease dependence, endocytic pathway requirements, or cross-reactivity of convalescent sera — all of which were needed to identify actionable therapeutic targets [s:009][s:031].

## 3. What Solution Worked
The authors engineered a lentiviral pseudovirus system in which the SARS-CoV-2 spike glycoprotein (codon-optimized, with the C-terminal 19 amino acids removed to facilitate incorporation) was packaged into HIV-based lentiviral particles bearing a luciferase reporter [s:038][s:042]. This allowed all entry experiments to be conducted at BSL-2. Using this platform, they confirmed that human ACE2 (hACE2) is the functional receptor for SARS-CoV-2 by demonstrating that SARS-CoV-2 S pseudovirions transduced 293/hACE2 cells with over 500-fold increase in luciferase activity in Calu-3 cells, comparable to SARS-CoV S pseudovirions [s:014]. They showed that entry occurs mainly through endocytosis — over 98% reduction with lysosomotropic agents NH₄Cl or bafilomycin A — and that PIKfyve, TPC2, and cathepsin L are critical for entry [s:017][s:022][s:037]. They further demonstrated that SARS-CoV-2 S protein is less stable than SARS-CoV S and that convalescent sera from recovered SARS and COVID-19 patients showed limited cross-neutralization [s:002][s:030][s:037].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Pseudovirus construction:** Codon-optimized SARS-CoV-2 S cDNA (with C-terminal 19 aa deletion) was cloned into pCMV14-3×Flag and co-transfected into HEK293T cells with lentiviral packaging plasmid psPAX2 and reporter plasmid pLenti-GFP; supernatants were harvested at 40 and 64 hours post-transfection, filtered, and centrifuged to produce pseudovirions [s:038][s:042].
2. **Receptor identification:** Pseudovirions bearing SARS-CoV-2 S were tested on a panel of cell lines; 293/hACE2 cells showed robust transduction, while BHK/hAPN and HeLa/hDPP4 cells did not, confirming hACE2 as the receptor; soluble hACE2 competitively inhibited entry [s:013][s:014].
3. **Endocytosis determination:** Treatment of 293/hACE2 cells with 20 mM NH₄Cl or 100 nM bafilomycin A reduced SARS-CoV-2 S pseudovirion entry by more than 98%, demonstrating that entry is mainly endocytic despite the spike being predominantly cleaved on pseudovirions [s:017][s:011].
4. **PIKfyve/TPC2 dependence:** The PIKfyve inhibitor apilimod dose-dependently inhibited SARS-CoV-2 S pseudovirion entry into 293/hACE2 cells, consistent with the requirement for PI(3,5)P₂ in early-to-late endosome maturation; TPC2 blockade (via tetrandrine) also inhibited entry [s:019][s:034].
5. **Cathepsin L requirement:** Broad-spectrum cathepsin inhibitor E64D reduced entry by 92.5%; cathepsin L-specific inhibitor SID 26681509 decreased entry by over 76%, while cathepsin B inhibitor CA-074 showed no marked effect, identifying cathepsin L as the critical lysosomal protease for spike priming [s:022].
6. **Spike instability and syncytia:** SARS-CoV-2 S pseudovirions lost infectivity faster than SARS-CoV S pseudovirions at 37 °C, indicating lower spike stability; notably, SARS-CoV-2 S induced syncytia on 293/hACE2 cells even without exogenous trypsin, unlike SARS-CoV S [s:021][s:024][s:033].
7. **Limited cross-neutralization:** Polyclonal anti-SARS S1 antibody T62 bound SARS-CoV S strongly but showed only low binding to SARS-CoV-2 S; sera from one recovered SARS patient neutralized SARS-CoV S at >80 dilution but SARS-CoV-2 S at only 40; sera from five recovered COVID-19 patients neutralized SARS-CoV-2 S effectively (dilutions >80 or 40) but showed no detectable neutralization of SARS-CoV S [s:027][s:029][s:030].

## 5. Concrete Walkthrough / Core Equation
We construct a deterministic toy model of the cross-neutralization dilution data from Table 1 of the paper to verify the fold-difference in neutralization titers between SARS and SARS-CoV-2 sera [d:toy_check]. The paper reports that SARS patient serum neutralized SARS-CoV S at a titer of >80 but SARS-CoV-2 S at only 40, while all five SARS-CoV-2 patient sera neutralized SARS-CoV-2 S at >80 or 40 but showed no detectable neutralization of SARS-CoV S [s:029]. We encode these titers as fixed arrays and compute the log₂ fold-difference to confirm the quantitative gap.

```python
# [d:toy_check]
import numpy as np

# Neutralization titers (highest dilution with >=50% inhibition) from Table 1 [s:029]
# SARS patient serum: SARS-CoV titer >80, SARS-CoV-2 titer 40
sars_patient_sars_cov_titer = 80   # reported as >80, using lower bound
sars_patient_sars_cov2_titer = 40

# Fold-difference in titer for SARS patient serum
fold_diff_sars_patient = sars_patient_sars_cov_titer / sars_patient_sars_cov2_titer
assert fold_diff_sars_patient == 2.0, "SARS patient serum should show 2-fold lower titer on SARS-CoV-2"

# Log2 fold-difference
log2_fold_diff = np.log2(fold_diff_sars_patient)
assert log2_fold_diff == 1.0, "Log2 fold-difference should be exactly 1.0"

# All 5 SARS-CoV-2 patient sera: SARS-CoV-2 titers are >80 or 40; SARS-CoV titers are "Not detected"
# Encode "Not detected" as titer = 0 (below lowest dilution tested)
covid19_sars_cov2_titers = np.array([80, 80, 40, 80, 80])  # lower bounds for >80 values
covid19_sars_cov_titers = np.array([0, 0, 0, 0, 0])         # all "Not detected"

# Mean titer ratio (SARS-CoV-2 vs SARS-CoV) — infinite in practice, but verify non-zero for CoV-2
assert np.all(covid19_sars_cov2_titers > 0), "All SARS-CoV-2 titers should be detectable"
assert np.all(covid19_sars_cov_titers == 0), "All SARS-CoV titers should be undetectable"
print("Toy check passed: cross-neutralization asymmetry confirmed.")
```

## 6. Verification & Where It Breaks
The pseudovirus system was validated by western blot confirming SARS-CoV-2 S protein incorporation into pseudovirions (detected by anti-FLAG M2 and anti-MHV S antibody AO4) and by the >500-fold transduction enhancement in Calu-3 cells relative to mock controls [s:011][s:014]. Receptor specificity was confirmed by flow cytometry showing soluble hACE2 binding to SARS-CoV-2 S and by competitive inhibition of pseudovirus entry by soluble hACE2 [s:013]. However, several limitations are apparent: the pseudovirus system uses lentiviral cores rather than coronavirus structural proteins, so entry kinetics and fusion efficiency may differ from live virus [s:042]. The cross-neutralization data relied on sera from only one recovered SARS patient and five recovered SARS-CoV-2 patients, which is a small sample size [s:030]. The finding that SARS-CoV-2 S induces syncytia without exogenous trypsin was observed in a 293/hACE2 cell–cell fusion assay but its relevance to in vivo pathogenesis remains to be determined [s:024][s:033]. The authors note that whether the furin cleavage site affects viral pathogenesis and human-to-human spreading "remains to be determined" [s:033]. All experiments were performed in BSL-2 pseudovirus format; confirmation with live SARS-CoV-2 at BSL-3 was deferred to subsequent studies [s:031][s:037].
