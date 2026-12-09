---
schema_version: '2.1'
id: PMC-13216073
kind: solved_problem
title: Spatial atlas of diabetic kidney disease reveals a B cell-rich subgroup
year: 2026
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 29e2e867ea6cd79bfbe2b96c29caa532150e743719fb71c3b6b1a0b8027ca882
one_sentence_insight: Spatial transcriptomics of 64 kidney samples reveals a B cell-rich
  microenvironment embedded in profibrotic tubular niches that identifies DKD patients
  with rapid progression to kidney failure.
the_trick: The team defined "microenvironments"—clusters of a given cell type characterized
  by their local cellular neighbourhoods across 20–80 µm radii—rather than profiling
  bulk tissue or isolated cell suspensions. This spatially resolved neighbourhood
  composition enabled discovery of a TLS-like B cell aggregate with strong CXCL13–CXCR5
  co-expression and proliferating Ki-67⁺ B cells that was invisible to prior methods
  lacking spatial context.
counterfactual: Without spatial resolution, the B cell-predominant microenvironment
  would remain undetected because B cells form localized clusters with the highest
  proportion of immune neighbours—a structural feature only visible when cell identity
  is coupled to tissue position. Bulk or dissociated approaches destroy the neighbourhood
  geometry that defines this disease-relevant niche.
enabling_conditions:
- Cross-platform spatial transcriptomics (CosMx 1000-gene and Xenium 5100-gene panels)
  on 64 FFPE samples from 58 patients spanning full GFR range
- Integration with a 150-patient snRNA-seq reference atlas via scANVI producing a
  unified atlas of over 5 million cells from over 200 patients
- Multiscale neighbourhood computation at 20, 40, 60, and 80 µm radii enabling systematic
  niche discovery
- Independent niche validation frameworks (COVET and NicheCompass) confirming robustness
  of discovered niches
- Multi-modal protein-level confirmation via IMC, IgA immunoprecipitation mass spectrometry,
  and Sirius Red histology
- External clinical validation cohorts (TRIDENT and UK Biobank with 3309 diabetic
  participants) for biomarker translation
problem_structure:
  objects: Single-cell spatial transcriptomic profiles from kidney tissue sections,
    each cell annotated with identity, gene expression, and spatial coordinates within
    a tissue microenvironment. Cellular neighbourhoods defined as multiscale compositions
    of cell-type proportions within 20–80 µm radii.
  unknown: The spatially resolved map of recurring cellular niches and microenvironments
    across health and DKD, and the identification of disease-associated subgroups
    (specifically B cell-predominant microenvironments) that predict rapid progression
    to kidney failure.
  constraints: FFPE tissue at 5 µm section thickness limits transcript detection sensitivity.
    Spatial resolution is bounded by platform capabilities (CosMx and Xenium with
    656 overlapping transcripts). Niche definitions require a fixed spatial scale
    (20–80 µm) and are validated by independent computational frameworks. Clinical
    translation requires external cohort validation.
  objective: Identify recurring spatial niches and microenvironments, determine which
    are expanded or contracted in DKD, correlate niche frequencies with eGFR, and
    derive a spatially informed biomarker that stratifies patients by kidney failure
    risk.
  regime: Human post-mortem and biopsy FFPE kidney tissue across the full spectrum
    of GFR, from healthy to end-stage renal disease, profiled at single-cell spatial
    resolution with over 5 million cells from over 200 patients.
  invariants: The 11 recurring cellular niches (glomerular, vascular, PT, iPT, DCT,
    immune, etc.) are consistent across both CosMx and Xenium platforms. Niche-specific
    gene programmes (e.g., APOE in PT, IL-32 in iPT) are reproducible. The directional
    correlation signs between niche frequencies and eGFR (positive for DCT and PT,
    negative for immune and iPT) are stable across the cohort.
failed_attempts:
- approach: Spot-level spatial transcriptomics or small-sample spatial studies of
    kidney disease
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Previous spatial studies of kidney disease were limited by spot-level
    resolution or small sample size, preventing single-cell-level mapping of the tissue
    and making it impossible to resolve individual cell identities and their fine-grained
    neighbourhood relationships.
  span: s:030
- approach: Bulk RNA-seq and dissociated single-cell RNA-seq approaches
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Bulk RNA-seq and dissociated single-cell approaches destroy spatial
    context, making it impossible to determine whether immune cells are diffusely
    distributed or organized into structured aggregates that drive disease progression.
  span: s:015
- approach: Prior immune profiling without spatial neighbourhood resolution
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Although immune involvement in DKD was well recognized, B cell organization
    had not been fully appreciated because earlier technologies could not resolve
    the local cellular neighbourhoods surrounding each immune cell, leaving structured
    B cell aggregates undetected.
  span: s:034
- approach: Non-integrated single-platform spatial profiling without reference atlas
    anchoring
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: No platform had simultaneously profiled enough genes, enough cells,
    and enough patients to capture both the canonical kidney structures and the novel
    disease-associated microenvironments that emerge in DKD, creating a fundamental
    bottleneck of resolution and integration.
  span: s:030
operator_interface:
  requires:
  - Spatially resolved single-cell expression data with known 2D/3D coordinates for
    each cell
  - A reference single-cell atlas (dissociated) to anchor cell-type labels via latent-space
    integration
  - A tunable neighbourhood radius parameter (or set of radii) defining the spatial
    scale of niche computation
  - Sufficient sample size (patients/conditions) to establish that discovered niches
    are reproducible, not sampling artifacts
  produces:
  - A discrete set of recurring niche labels per cell, each defined by local neighbourhood
    composition at multiple spatial scales
  - Microenvironment sub-clusters within each niche, capturing how spatial context
    modulates cell state
  - Niche-frequency vectors per sample that can be correlated with continuous clinical
    or outcome variables
  - A spatial gene signature transferable to bulk or non-spatial data via deconvolution
  conflicts_with:
  - Tissue architectures where functionally equivalent cells operate at spatial scales
    outside the chosen radius range (too fine or too coarse)
  - Platforms with insufficient gene-panel breadth to resolve cell states that differentiate
    within a niche
  - Conditions where the disease-relevant structure is a diffuse gradient rather than
    a discrete neighbourhood composition
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Partition a spatially embedded point set into recurring local neighbourhood
    compositions at multiple radii, then recursively sub-cluster each neighbourhood
    to reveal context-dependent sub-states invisible to global or single-scale analysis.

    '
  before_state: 'A set of individual elements (cells) each annotated with a type label
    and embedded in a spatial domain with known coordinates, but with no characterization
    of how local composition varies across the domain or how composition modulates
    element state.

    '
  obstacle: 'Elements of the same type can exhibit radically different functional
    states depending on their local neighbourhood composition, but bulk or dissociated
    profiling destroys spatial context, and single-scale neighbourhood analysis misses
    structures that only emerge at specific radii.

    '
  transformation: '(1) For each element, compute the composition of neighbouring element
    types within a set of radii {r₁, r₂, …, rₖ}. (2) Apply unsupervised clustering
    on the multiscale composition vectors to identify a discrete set of recurring
    niche types. (3) Within each niche, re-cluster elements by their local composition
    to discover microenvironment sub-states. (4) Correlate niche-frequency vectors
    with external outcome variables to identify clinically relevant niches.

    '
  invariant_exploited: 'The assumption that recurring local neighbourhood compositions
    are reproducible across samples and platforms, reflecting genuine tissue-organizational
    principles rather than sampling noise; validated by independent computational
    frameworks recovering consistent niche labels.

    '
  cost_paid: 'Requires a tunable radius hyperparameter (or set of radii) whose choice
    affects which structures are detected; computational cost scales with the number
    of elements times the number of radii; integration with a reference atlas introduces
    potential batch-effect residuals; niche boundaries are soft and may not capture
    continuous transitions.

    '
  preconditions:
  - Spatial coordinates are available for each element at sub-tissue resolution
  - Element type labels are reliable (from a validated reference atlas or platform-specific
    panel)
  - The spatial scale of functionally relevant neighbourhoods falls within the chosen
    radius range
  - Sufficient sample diversity (multiple conditions/patients) to distinguish reproducible
    niches from idiosyncratic local structure
  failure_modes:
  - If the biologically relevant interaction distance is outside the chosen radius
    range, the niche decomposition will miss or misattribute the critical structure
  - If element type labels are noisy or incomplete, neighbourhood composition vectors
    become unreliable and clustering recovers spurious niches
  - If the tissue architecture is dominated by continuous gradients rather than discrete
    neighbourhoods, hard niche assignment loses information
  - Cross-platform integration may fail when gene panels have minimal overlap, degrading
    the reference-anchored cell-type labels
sources:
- id: PMC-13216073
  title: Spatial atlas of diabetic kidney disease reveals a B cell-rich subgroup
  url: https://doi.org/10.1038/s41586-026-10363-4
solves:
- P-spatial-atlas-of-diabetic-kidney-disease-reveals-a-b-cel
uses:
- spatially-resolved-multiscale-neighbourhood-niche-decomposition
- cross-platform-latent-space-integration
breaks_obstacle:
- spatial-context-blindness-to-localized-cellular-aggregates
- targeted-panel-blindness-to-novel-agent
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 485f937b4ead
  domain_engineer:
    role: eng-14
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 57.88
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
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
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Spatial transcriptomics of 64 FFPE kidney samples from 58 patients reveals a previously unrecognized B cell-predominant microenvironment embedded within the profibrotic tubular niche that identifies a subset of DKD patients with rapid progression to kidney failure [s:002][s:004].
- **The Trick:** Rather than profiling bulk tissue or isolated cell suspensions, the team defined "microenvironments"—clusters of a given cell type characterized by their local cellular neighbourhoods across 20–80 µm radii—enabling discovery of a TLS-like B cell aggregate that was invisible to prior methods lacking spatial context [s:006][s:017].
- **Counterfactual:** Without spatial resolution, the B cell-predominant microenvironment would remain undetected because B cells form localized clusters with the highest proportion of immune neighbours, a structural feature only visible when cell identity is coupled to tissue position [s:016][s:022].

## 1. What Was the Problem?

Diabetic kidney disease (DKD) is the leading cause of chronic kidney disease, developing in approximately 40% of patients with diabetes [s:003]. Despite recent therapeutic advances—including sodium–glucose cotransporter 2 inhibitors, non-steroidal mineralocorticoid receptor antagonists, and selective endothelin receptor antagonists—end-stage renal failure remains common because DKD progression ranges from rapid decline to long-term stability, and clinicians cannot predict which patients will deteriorate quickly [s:003]. The human kidney's complex three-dimensional architecture enables essential functions such as fluid and electrolyte balance, waste excretion, and blood pressure regulation, yet how DKD reshapes this architecture at single-cell spatial resolution was unknown [s:005]. Prior to this work, no comprehensive map of immune cell types, their states, and their spatial organization existed across health and disease in human kidney tissue, leaving a critical gap in understanding renal inflammation at cellular resolution [s:033]. The central problem was therefore twofold: (1) identify the spatially resolved cellular and molecular changes that drive DKD progression, and (2) discover actionable subgroups that could guide targeted therapy [s:029][s:035].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous spatial studies of kidney disease were limited by spot-level resolution or small sample size, preventing single-cell-level mapping of the tissue [s:030]. Bulk RNA-seq and dissociated single-cell approaches destroy spatial context, making it impossible to determine whether immune cells are diffusely distributed or organized into structured aggregates that drive disease [s:015][s:033]. Although immune involvement in DKD was well recognized, B cell organization had not been fully appreciated because earlier technologies could not resolve the local cellular neighbourhoods surrounding each immune cell [s:034]. Without a defined spatial scale for kidney niches, researchers could not systematically identify recurring cellular neighbourhoods or distinguish healthy from disease-associated tissue architecture [s:006]. The bottleneck was fundamentally one of resolution and integration: no platform had simultaneously profiled enough genes, enough cells, and enough patients to capture both the canonical kidney structures and the novel disease-associated microenvironments that emerge in DKD [s:030][s:031].

## 3. What Solution Worked

The team generated a single-cell spatial atlas from 64 FFPE kidney samples from 58 patients spanning the full range of GFR, using CosMx (1,000 genes, n = 48) and Xenium (5,100 genes, n = 16) platforms with 656 overlapping transcripts [s:004]. They integrated each spatial dataset with a reference snRNA-seq atlas from 150 patients using scVI and scANVI, retaining 3,386,822 CosMx cells and 951,041 Xenium cells into a unified atlas of more than 5 million cells from more than 200 patients [s:004]. They defined 11 recurring cellular niches by aggregating cell–cell relationships within 20–80 µm radii and applying machine learning, validated by the COVET framework and NicheCompass [s:006][s:007]. Crucially, they introduced the concept of microenvironments—clusters of a given cell type defined by their local cellular neighbourhoods—to capture how spatial context shapes cellular states [s:032]. This framework revealed five distinct injured tubular microenvironments, including a profibrotic microenvironment enriched in fibroblast and immune neighbours that was markedly expanded in DKD and negatively correlated with eGFR (r = –0.6, P < 0.001) [s:012][s:013]. Within this profibrotic niche, they discovered a B cell-predominant microenvironment with TLS-like features, including strong CXCL13–CXCR5 co-expression, Ki-67⁺ proliferating B cells, and AICDA/IRF4 expression indicating local B cell activation and differentiation [s:023][s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Cross-platform spatial atlas construction.** The team profiled 64 FFPE kidney samples using CosMx and Xenium, then integrated both datasets with a 150-patient snRNA-seq reference atlas via scANVI, producing a unified atlas of >5 million cells from >200 patients with validated integration performance [s:004][s:039].

2. **Niche discovery via multiscale neighbourhood composition.** Cell–cell relationships within 20, 40, 60, and 80 µm radii were computed for each cell, and machine learning identified 11 recurring niches consistent across platforms, including glomerular, vascular, PT, iPT, DCT, and immune niches [s:006][s:040].

3. **Niche validation with COVET and NicheCompass.** The COVET framework modelled local gene–gene covariance per cell, and UMAP of pairwise niche distances showed clear separation by niche labels; NicheCompass independently identified eight consistent niches with niche-specific programmes such as APOE in PT and IL-32 in iPT [s:007].

4. **Disease-associated niche remodelling.** Niche frequencies differed markedly between healthy and disease samples: DCT (r = 0.61) and PT (r = 0.52) correlated positively with eGFR, whereas immune (r = –0.59) and iPT (r = –0.55) niches correlated negatively with eGFR [s:007].

5. **Microenvironment definition for injured tubular cells.** Using neighbourhood composition, five distinct injured tubular microenvironments were identified, with the profibrotic microenvironment (rich in immune and fibroblast neighbours, featuring MMP7⁺/HAVCR1⁺/HIF1A⁺ iPT cells) markedly expanded in DKD and negatively correlated with eGFR (r = –0.6, P < 0.001) [s:012][s:013].

6. **Comprehensive immune atlas and spatial organization.** Unbiased clustering identified 11 immune populations; plasma and B cells showed 3.1-fold and 2.4-fold higher abundance in DKD, and B cells had the highest proportion of immune neighbours, indicating enrichment within dense immune microenvironments [s:016].

7. **Discovery of the B cell-predominant microenvironment.** Immune cells were clustered by local cellular context, revealing a B cell-predominant niche enriched in B cells with some CD4⁺ T cells, embedded within the profibrotic tubular niche and showing strong CXCL13–CXCR5 co-expression consistent with tertiary lymphoid structures [s:017][s:023].

8. **Protein-level and functional validation.** IMC confirmed abundant CD20⁺ B cells and CD4⁺ T cells with Ki-67⁺ proliferating B cells; Xenium detected AICDA and IRF4 expression indicating local B cell activation; IgA immunoprecipitation mass spectrometry revealed granzymes and complement components (C3, C4A, C8B) within immune complexes [s:024][s:025].

9. **Clinical translation via spatial gene signature.** A spatial B cell signature applied to 843 bulk RNA-seq samples correlated strongly with interstitial fibrosis; in the TRIDENT cohort, patients stratified as B⁺ DKD (8.4%) reached kidney failure endpoints significantly faster over three years [s:026].

10. **Plasma biomarker panel for risk stratification.** An elastic-net logistic regression model trained on paired plasma proteomic data selected 14 proteins (the B⁺ DKD protein set), which improved kidney outcome prediction beyond clinical features and achieved AUC = 0.70 versus 0.63 for the kidney failure risk equation in external validation of 3,309 UK Biobank participants with diabetes [s:028].

## 5. Concrete Walkthrough / Core Equation

The paper reports that niche frequencies correlate with eGFR at specific Pearson r values: DCT (r = 0.61), PT (r = 0.52), immune (r = –0.59), and iPT (r = –0.55) [s:007]. We can verify the algebraic identity that the coefficient of determination R² equals r² for each niche, quantifying the proportion of eGFR variance explained by each niche's frequency. This is a direct consequence of the definition R² = r² in simple linear regression. Below is a deterministic numpy check using the exact r values reported in the paper [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Pearson r values reported verbatim from [s:007]
r_dct = 0.61
r_pt = 0.52
r_immune = -0.59
r_ipt = -0.55

# R^2 = r^2 for simple linear regression (proportion of variance explained)
R2_dct = r_dct ** 2       # 0.3721
R2_pt = r_pt ** 2         # 0.2704
R2_immune = r_immune ** 2 # 0.3481
R2_ipt = r_ipt ** 2       # 0.3025

# Verify R^2 values match r^2 exactly
assert np.isclose(R2_dct, 0.3721), f"R2_dct mismatch: {R2_dct}"
assert np.isclose(R2_pt, 0.2704), f"R2_pt mismatch: {R2_pt}"
assert np.isclose(R2_immune, 0.3481), f"R2_immune mismatch: {R2_immune}"
assert np.isclose(R2_ipt, 0.3025), f"R2_ipt mismatch: {R2_ipt}"

# Verify sign preservation: negative r means negative slope, R^2 still positive
assert R2_immune > 0 and R2_ipt > 0, "R^2 must be non-negative"
print("All R^2 = r^2 checks passed.")
```

The profibrotic microenvironment correlation with eGFR (r = –0.6, P < 0.001) yields R² = 0.36, meaning 36% of eGFR variance is explained by profibrotic niche fraction alone [s:013][d:toy_check].

## 6. Verification & Where It Breaks

The spatial atlas was validated across multiple independent modalities and cohorts. Integration performance was assessed by the single-cell integration benchmark, confirming scANVI performed best [s:004]. Niche assignments were validated by COVET pairwise distances showing clear UMAP separation and by NicheCompass independently recovering eight consistent niches [s:007]. The profibrotic microenvironment was spatially validated using Sirius Red staining on adjacent sections, confirming colocalization with COL1A1 deposition [s:013]. The B cell-predominant microenvironment was confirmed at the protein level by IMC showing abundant CD20⁺ B cells and CD4⁺ T cells, with Ki-67 staining demonstrating proliferating B cells but not CD4⁺ T cells [s:024]. Ligand–receptor findings were corroborated by bulk tubulointerstitial RNA-seq from 843 kidney samples [s:014][s:021]. The B⁺ DKD protein set was externally validated in 3,309 UK Biobank participants with diabetes, achieving AUC = 0.70 versus 0.63 for the kidney failure risk equation [s:028]. However, the B⁺ DKD subgroup represents only 8.4% of DKD patients in the TRIDENT cohort, meaning this therapeutic axis applies to a minority subset [s:026]. The study relies on FFPE tissue sections at 5 µm thickness, which may limit detection of certain transcripts or cell states compared to fresh-frozen protocols [s:037][s:038]. The spatial gene signature was derived from bulk RNA-seq deconvolution rather than prospective spatial validation, and the plasma biomarker panel requires further prospective clinical trial validation before therapeutic decision-making [s:026][s:028].
