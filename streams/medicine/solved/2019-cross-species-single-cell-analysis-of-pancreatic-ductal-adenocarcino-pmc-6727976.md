---
schema_version: '2.1'
id: PMC-6727976
kind: solved_problem
title: Cross-Species Single-Cell Analysis of Pancreatic Ductal Adenocarcinoma Reveals
  Antigen-Presenting Cancer-Associated Fibroblasts
year: 2019
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: a7164b994f80474e0fd8dcc7d7733a51a840ff296cef0194356043d4ddad3d75
one_sentence_insight: Single-cell profiling of human and mouse PDAC reveals a third
  cancer-associated fibroblast subtype—apCAFs—that present antigen via MHCII without
  co-stimulation, likely inducing T cell anergy rather than productive immunity.
the_trick: Negative-depletion FACS (removing CD45+, CD31+, EpCAM+ cells) concentrated
  rare fibroblasts from the dense desmoplastic stroma, enabling deep single-cell transcriptomic
  profiling that resolved three interconvertible CAF states instead of averaging them.
  Cross-species parallel analysis of human and KPC mouse tumors, combined with VIPER
  regulon activity inference and functional OTII TCR transgenic T cell co-culture
  assays, confirmed apCAFs as genuine mesenchymal cells with antigen-presenting capacity
  but lacking co-stimulatory molecules.
counterfactual: Without single-cell resolution, apCAFs would remain buried inside
  bulk CAF transcriptomes where their MHCII signal is diluted by dominant myCAF and
  iCAF populations, and the immunological implication—that a stromal cell can decoy
  CD4+ T cells—would never surface. Indiscriminate stroma-targeted therapies would
  continue to fail because functionally distinct CAF subtypes with opposing roles
  remain unresolved.
enabling_conditions:
- Negative-depletion FACS enrichment overcoming the 1.75% fibroblast yield in unsorted
  viable tumor fractions
- Cross-species parallel single-cell RNA sequencing (human and KPC mouse) enabling
  corroboration of known subtypes and discovery of novel ones
- VIPER regulon activity inference linking each CAF subtype to distinct transcription-factor
  signaling programs (IL1R1/STAT3, TGFB1/SMAD2, Irf5/Stat1/Nfe2l3)
- PCR genotyping for mutant Kras and Trp53 alleles ruling out EMT-derived cancer cell
  contamination of apCAFs
- Functional antigen-presentation assay using MHCII-EGFP knock-in mice and OTII TCR
  transgenic T cells confirming TCR ligation capacity
problem_structure:
  objects: Heterogeneous population of cancer-associated fibroblasts within the PDAC
    tumor microenvironment, each cell characterized by a high-dimensional transcriptomic
    profile across thousands of genes, plus surface protein markers (PDPN, Ly6C, MHCII)
    and transcription-factor regulon activity states.
  unknown: The complete partition of the CAF population into functionally distinct
    subtypes, the gene-regulatory program defining each subtype, and the immunological
    function (if any) of each subtype within the tumor.
  constraints: Fibroblasts comprise only 1.75% of viable dissociated tumor cells due
    to dense desmoplastic stroma; bulk averaging dilutes rare subpopulations; CAF
    subtypes are interconvertible (plastic) rather than terminally fixed; apCAFs express
    some ductal markers (Msln, Clu, Krt19) requiring genotyping to exclude EMT contamination.
  objective: Identify all CAF subtypes at single-cell resolution, assign each a distinct
    transcription-factor regulon and gene signature, validate subtype identity through
    orthogonal methods (RNA ISH, flow cytometry, PCR genotyping), and determine functional
    immunological consequences of each subtype.
  regime: Single-cell resolution regime with approximately 21,200 human and 11,260
    mouse viable cells profiled; fibroblast-enriched fractions of 962 human and 8,443
    mouse cells; validation across twenty independent KPC mouse tumors.
  invariants: The three CAF subtype proportions (iCAF ~44.4%, myCAF ~45.3%, apCAF
    ~10.3%) sum to 1.0 within the PDPN+ gated population; none of the three subtypes
    harbor mutant Kras or Trp53 alleles; apCAFs consistently lack co-stimulatory molecules
    CD80, CD86, and CD40 across all validated samples.
failed_attempts:
- approach: Bulk transcriptomics of PDAC tumors averaging signals across all stromal
    cells
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Bulk averaging across all stromal cells made it impossible to resolve
    rare CAF subpopulations or assign distinct gene signatures to individual subtypes,
    because the MHCII signal from apCAFs was diluted by the dominant myCAF and iCAF
    populations.
  span: s:005
- approach: Previous single-cell studies of human PDAC focused primarily on epithelial
    and endocrine lineages
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior single-cell studies analyzed too few stromal cells to allow
    comprehensive delineation of immune and fibroblast populations, leaving the full
    complement of CAF subtypes unobserved.
  span: s:037
- approach: Indiscriminate therapeutic ablation of αSMA+ CAFs or Hedgehog pathway
    inhibition
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Therapeutic strategies targeting CAFs indiscriminately actually shortened
    survival by eliminating tumor-restraining CAF populations alongside tumor-promoting
    ones, because functionally distinct subtypes with opposing roles were conflated
    into a single target.
  span: s:004
operator_interface:
  requires:
  - A heterogeneous population where a rare subpopulation is diluted below detection
    threshold in bulk measurements
  - Ability to physically enrich the target subpopulation via negative-depletion sorting
    (removal of dominant lineages)
  - Cross-species or multi-condition transcriptomic data with sufficient depth to
    resolve rare clusters
  - Orthogonal validation channels (spatial, genotypic, functional) to confirm discovered
    subpopulation is genuine and not artifact
  produces:
  - A catalog of functionally distinct subpopulation states with subtype-specific
    regulatory programs
  - Evidence that each subpopulation is a genuine cell state (not doublet or EMT artifact)
    via genotypic and spatial validation
  - Functional characterization of discovered subpopulations (e.g., antigen-presentation
    capacity, signaling pathway activity)
  - Quantitative subtype proportions across a population of samples via flow cytometry
    gating
  conflicts_with:
  - When the rare subpopulation lacks species-conserved marker genes, cross-species
    corroboration fails
  - When subpopulation markers overlap with contaminating lineages, negative-depletion
    enrichment cannot cleanly isolate them
  - When the discovered subpopulation is a transient culture-adapted state rather
    than an in-vivo state, plasticity confounds functional interpretation
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a heterogeneous population into functionally distinct
    sub-states by combining selective depletion of dominant components, cross-context
    parallel profiling, and orthogonal validation to resolve rare sub-states invisible
    to aggregate averaging.

    '
  before_state: 'A heterogeneous mixture of components where a rare sub-state is diluted
    below detection threshold in aggregate measurements, and known sub-states may
    be incomplete.

    '
  obstacle: 'Bulk averaging over a heterogeneous population obscures rare sub-states
    whose signal is swamped by dominant components; prior sub-state catalogs may be
    incomplete because profiling depth or resolution was insufficient to resolve minority
    populations.

    '
  transformation: '(1) Selectively deplete dominant components to enrich the target
    fraction; (2) profile at single-unit resolution in parallel across multiple contexts/species
    to identify co-varying gene/regulatory programs; (3) infer master regulators per
    cluster via regulon activity; (4) validate each discovered sub-state through orthogonal
    channels (spatial co-expression, genotypic exclusion of contamination, functional
    assay) to confirm it is a genuine state rather than artifact.

    '
  invariant_exploited: 'Sub-states within a heterogeneous population are defined by
    distinct regulatory programs (transcription-factor regulons) that are invariant
    across species and samples, enabling cross-context cluster corroboration; the
    additive partition identity (subtype proportions sum to unity) constrains the
    decomposition.

    '
  cost_paid: 'Negative-depletion sorting sacrifices unknown or co-expressed lineages;
    cross-species analysis requires conserved marker orthology; regulon inference
    depends on accuracy of upstream network reconstruction (ARACNe); functional assays
    require specialized animal models (e.g., TCR-transgenic, fluorescent knock-in);
    discovered sub-states may be plastic and culture-sensitive, limiting in-vivo extrapolation.

    '
  preconditions:
  - The rare sub-state must be physically separable from dominant lineages by surface-marker
    depletion
  - Sufficient cells must be profiled to achieve statistical power for rare-cluster
    detection (typically >10^4 cells)
  - Orthogonal validation channels (spatial, genotypic, functional) must be available
    to rule out doublets and contamination
  - At least two independent contexts (species, conditions) must share enough marker
    conservation for cross-validation
  failure_modes:
  - Rare sub-state markers are not conserved across contexts, preventing cross-species
    corroboration
  - Sub-state is a transient in-vitro artifact that does not persist in the native
    microenvironment
  - Depletion antibodies cross-react with the target sub-state, removing it during
    enrichment
  - Regulon inference is confounded by batch effects or ambient RNA contamination,
    producing spurious clusters
  - Functional assay lacks the necessary reporter system (e.g., no TCR-transgenic
    model available), leaving the sub-state's function unvalidated
sources:
- id: PMC-6727976
  title: Cross-Species Single-Cell Analysis of Pancreatic Ductal Adenocarcinoma Reveals
    Antigen-Presenting Cancer-Associated Fibroblasts
  url: https://doi.org/10.1158/2159-8290.cd-19-0094
solves:
- P-cross-species-single-cell-analysis-of-pancreatic-ductal-
uses:
- negative-depletion-facs-enrichment
- cross-species-single-cell-transcriptomics
- regulon-activity-inference
- tcr-transgenic-functional-assay
breaks_obstacle:
- bulk-averaging-hides-rare-subpopulation
- targeted-panel-blindness-to-novel-agent
depends_on: []
combines_with:
- PMC-5241818
- PMC-4123637
provenance:
  memory_snapshot_sha: d6a5ea164a7c
  domain_engineer:
    role: eng-14
    exec_on: eng-11
    box: BoxC
    port: '19011'
    tok_s: 52.86
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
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
    exec_on: eng-19
    box: BoxE
    score: 5
experimental_model: animal_in_vivo
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Single-cell RNA sequencing of human and mouse PDAC reveals a previously unrecognized third cancer-associated fibroblast subtype—antigen-presenting CAFs (apCAFs)—that express MHC class II and CD74, activate CD4+ T cells in an antigen-specific fashion, but lack co-stimulatory molecules, likely inducing T cell anergy or Treg conversion rather than productive immunity [s:002][s:040].
- **The Trick:** Cross-species single-cell transcriptomics combined with negative-depletion FACS enrichment for fibroblasts, followed by VIPER regulon activity inference and functional antigen-presentation assays using OTII TCR transgenic T cells, allowed the authors to resolve three interconvertible CAF states (myCAF, iCAF, apCAF) and demonstrate that apCAFs are genuine mesenchymal cells, not EMT-derived cancer cells [s:006][s:028][s:033].
- **Counterfactual:** Without single-cell resolution, apCAFs would remain hidden inside bulk CAF transcriptomes; their MHCII signal would be diluted by the dominant myCAF/iCAF populations, and the immunological implication—that a stromal cell can decoy CD4+ T cells—would never surface [s:002][s:040].

## 1. What Was the Problem?

Pancreatic ductal adenocarcinoma (PDAC) is characterized by an abundance of non-malignant stromal cells, particularly cancer-associated fibroblasts (CAFs), that support tumor proliferation, survival, invasion, and drug resistance [s:003]. CAFs produce extracellular matrix components, mediate collagen crosslinking, secrete cytokines and chemokines, and alter the immune cell milieu by inhibiting effector cells and recruiting immune-suppressive cells [s:003]. The full complement of CAF populations within PDAC had remained unclear, and the extent of CAF heterogeneity was undefined [s:002][s:005]. Prior work had identified two subtypes—myofibroblastic CAFs (myCAFs) expressing high αSMA and inflammatory CAFs (iCAFs) expressing high cytokines—but whether additional subtypes existed was unknown [s:005][s:006]. The challenge was to comprehensively catalog all CAF subtypes at single-cell resolution across species and to determine whether any subtype had direct immunological function within the tumor microenvironment [s:006][s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Bulk transcriptomics of PDAC tumors averaged signals across all stromal cells, making it impossible to resolve rare CAF subpopulations or assign distinct gene signatures to individual subtypes [s:005][s:008]. Even when CAF heterogeneity was suspected, the low abundance of fibroblasts in dissociated tumor suspensions compounded the problem: fibroblasts comprised only 1.75% of cells in the viable fraction, reflecting the challenge of releasing this population from the dense desmoplastic stroma [s:009]. Previous single-cell studies of human PDAC focused primarily on epithelial and endocrine lineages, and the small number of stromal cells analyzed did not allow comprehensive delineation of immune and fibroblast populations [s:037]. Additionally, therapeutic strategies targeting CAFs indiscriminately—such as αSMA+ cell ablation or Hedgehog pathway inhibition—actually shortened survival by eliminating tumor-restraining CAF populations, underscoring the need to resolve functionally distinct subtypes before any stroma-directed therapy could succeed [s:004].

## 3. What Solution Worked

The authors applied droplet-based single-cell RNA sequencing to six human PDAC tumors, two adjacent-normal pancreas samples, and four KPC mouse tumors, combining data from 21,200 human viable cells and 11,260 mouse viable cells [s:008][s:020]. A negative-depletion FACS strategy (antibodies against CD45, CD31, EpCAM) enriched for fibroblasts, enabling deep profiling of 962 human fibroblasts and 8,443 mouse fibroblast-enriched cells [s:016][s:022]. This approach confirmed myCAF and iCAF subtypes in both species and uncovered a novel third subtype—apCAFs—expressing MHC class II genes (H2-Ab1, Cd74 in mouse; HLA-DRA, HLA-DPA1, HLA-DQA1 in human) and CD74 [s:006][s:023][s:030]. VIPER regulon analysis identified Irf5, Stat1, and Nfe2l3 as master regulators active in apCAFs, linking them to IFNγ signaling and antioxidant responses [s:023]. Functional validation via OTII TCR transgenic T cell co-culture confirmed that sorted apCAFs could present OVA peptide to CD4+ T cells, while flow cytometry across twenty KPC tumors quantified the three subtypes at approximately 44.4% iCAFs, 45.3% myCAFs, and 10.3% apCAFs within the PDPN+ population [s:027][s:033].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Negative-depletion FACS enrichment** removed immune (CD45+), endothelial (CD31+), and epithelial (EpCAM+) cells, concentrating rare fibroblasts for deep transcriptomic profiling and overcoming the 1.75% fibroblast yield in unsorted viable fractions [s:009][s:016].
2. **Cross-species parallel analysis** of human and KPC mouse PDAC at single-cell resolution allowed corroboration of myCAF/iCAF signatures (IL6, IL8, CXCL1 in iCAFs; ACTA2/αSMA in myCAFs) and discovery of a third cluster expressing MHCII genes exclusively in mouse data [s:017][s:022][s:023].
3. **VIPER regulon activity inference** using ARACNe-inferred regulons identified differentially active transcription factors: IL1R1 and STAT3 in iCAFs, TGFB1 and SMAD2 in myCAFs, and Irf5, Stat1, and Nfe2l3 in apCAFs, linking each subtype to distinct signaling pathways [s:018][s:023].
4. **RNA in situ hybridization** for H2-Ab1 and Col1a1 confirmed co-expression in the same stromal cells, ruling out doublets and validating apCAFs as a genuine cell state in tissue [s:026].
5. **PCR genotyping** of sorted CAF subtypes showed that none of the three CAF populations harbored mutant Kras or Trp53 alleles, confirming mesenchymal (not epithelial/EMT) origin despite apCAFs expressing some ductal markers like Msln, Clu, and Krt19 [s:028].
6. **Flow cytometry sorting** using PDPN (pan-CAF), Ly6C (iCAF), and MHCII (apCAF) antibodies isolated all three subtypes; qPCR confirmed subtype-specific marker enrichment, and twenty tumors yielded average proportions of 44.4% iCAFs, 45.3% myCAFs, and 10.3% apCAFs [s:027].
7. **Functional antigen-presentation assay** using MHCII-EGFP knock-in mice and OTII TCR transgenic T cells demonstrated that sorted apCAFs could present OVA323-339 peptide and induce TCR ligation in an antigen-specific manner, while lacking co-stimulatory molecules CD80, CD86, and CD40 [s:033][s:034].
8. **Plasticity testing** showed that sorted apCAFs cultured in 2D monolayer lost MHCII expression and upregulated myCAF markers, confirming that apCAFs are a dynamic, interconvertible state rather than a terminally differentiated lineage [s:031][s:041].

## 5. Concrete Walkthrough / Core Equation

We model the CAF subtype proportions reported by flow cytometry across twenty KPC tumors: 44.4% iCAFs, 45.3% myCAFs, and 10.3% apCAFs within the PDPN+ population [s:027]. A key identity is that these three proportions must sum to 1.0 (100% of the gated PDPN+ CAF population). We verify this using fixed numpy arrays. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# CAF subtype proportions from flow cytometry of 20 KPC tumors [s:027]
iCAF_frac = 0.444
myCAF_frac = 0.453
apCAF_frac = 0.103

# Identity: proportions must sum to 1.0
total = iCAF_frac + myCAF_frac + apCAF_frac
assert np.isclose(total, 1.0, atol=1e-3), f"Proportions sum to {total}, expected 1.0"

# Verify apCAF is the minority subtype
assert apCAF_frac < iCAF_frac, "apCAF should be minority"
assert apCAF_frac < myCAF_frac, "apCAF should be minority"

# Verify myCAF and iCAF are approximately balanced (difference < 2%)
assert abs(myCAF_frac - iCAF_frac) < 0.02, "myCAF and iCAF should be near-equal"

# Compute expected apCAF count in a hypothetical 1000-cell PDPN+ gate
n_total = 1000
expected_apCAF = round(n_total * apCAF_frac)
assert expected_apCAF == 103, f"Expected 103 apCAFs, got {expected_apCAF}"
```

## 6. Verification & Where It Breaks

The apCAF subtype was validated through multiple orthogonal methods: RNA in situ hybridization confirmed H2-Ab1/Col1a1 co-expression in tissue [s:026], sequential IHC of CD74 and PDPN confirmed double-positive stromal cells [s:026], and flow cytometry with MHCII and Ly6C antibodies sorted three distinct populations from twenty KPC tumors [s:027]. PCR genotyping ruled out EMT-derived cancer cell contamination by showing absence of mutant Kras and Trp53 alleles in all CAF subtypes [s:028]. In human PDAC, 20.9% of CAFs co-expressed HLA-DRA and CD74, though these cells were predominantly admixed with the iCAF population and did not form a separate cluster, suggesting the apCAF state may be more prominent or more distinct in mouse models [s:030]. The functional antigen-presentation assay confirmed TCR ligation capacity but also revealed the critical limitation: apCAFs lack co-stimulatory molecules CD80, CD86, and CD40, meaning they cannot drive productive T cell proliferation [s:034]. The authors hypothesize that apCAFs act as decoy antigen-presenting cells inducing T cell anergy or Treg differentiation, thereby curtailing anti-tumor immunity [s:040]. However, this hypothesis remains unproven in vivo, and the intratumoral signals that induce apCAF formation and activation are not yet determined [s:041]. The plasticity of apCAFs—converting to myCAFs in 2D culture—further complicates therapeutic targeting, as any intervention shifting CAF state balance could inadvertently alter immune-modulatory capacity [s:031][s:041].
