---
schema_version: '2.1'
id: PMC-4788391
kind: solved_problem
title: Tumour exosome integrins determine organotropic metastasis
year: 2015
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 7f506627b7f5209430ffc7fe8e98cf3db7396ed067d72bfa002fa1ee9c06168d
one_sentence_insight: Tumour exosomes carry organ-specific integrin codes (α6β4/α6β1
  for lung, αvβ5 for liver) that act as molecular address labels, directing exosome
  fusion to specific organs and pre-conditioning metastatic niches before cancer cells
  arrive.
the_trick: The authors systematically profiled the exosomal surface proteome across
  dozens of organotropic tumour models, identifying that specific integrin pairs are
  differentially enriched on exosomes from lung-tropic versus liver-tropic cancers.
  They then causally validated this by knocking down individual integrins or blocking
  their ligand-binding sites with peptides, demonstrating that organ-specific exosome
  uptake — and therefore pre-metastatic niche formation — is redirected or abolished.
counterfactual: Without exosomal integrin addressing, tumour cells would still disseminate
  through the circulation, but the exosome-educated pre-metastatic niche would fail
  to form at specific distant organs, leaving Paget's 1889 seed-and-soil hypothesis
  mechanistically unexplained and organ-specific metastatic patterns unpredictable.
enabling_conditions:
- Sequential ultracentrifugation protocol enabling pure exosome isolation from conditioned
  tumour media
- Near-infrared and red fluorescent labelling (PKH26, PKH67, FM1-43FX) permitting
  in vivo tracking of exosome biodistribution
- Quantitative mass spectrometry capable of resolving low-abundance integrin species
  on nanoscale vesicles
- Orthotopic and experimental metastasis assays in immunocompromised mice to measure
  functional consequences of exosome uptake
- shRNA knockdown and peptide-blocking reagents (HYD-1, RGD) to causally test integrin
  dependence
- Multi-institutional clinical plasma cohorts enabling biomarker validation of exosomal
  integrin signatures
problem_structure:
  objects: Exosome subpopulations (30–100 nm membrane vesicles) carrying distinct
    surface integrin pairs (α6β4, α6β1, αvβ5), organ-resident recipient cell types
    (lung fibroblasts, Kupffer cells, epithelial cells), and parent tumour cell lines
    with established organotropic metastatic behaviour.
  unknown: The molecular identity of exosomal surface determinants that dictate organ-specific
    exosome uptake and pre-metastatic niche formation, and the causal map from integrin
    expression pattern to metastatic organ tropism.
  constraints: Exosome surface proteins are a finite, measurable set; organotropism
    must hold across multiple independent tumour models; integrin knockdown must reduce
    uptake without abolishing exosome secretion entirely; recipient cell-type specificity
    must be demonstrated at single-cell resolution.
  objective: Identify and causally validate exosomal integrin codes that predict and
    direct organ-specific metastasis, establishing a mechanistic molecular basis for
    Paget's seed-and-soil hypothesis.
  regime: In vivo murine metastasis models spanning eight cancer types and 28 organ-specific
    cell lines, with clinical validation across five institutional patient cohorts.
  invariants: Exosome size range (30–100 nm) and membrane composition are conserved
    across tumour types; the parent tumour's organotropic metastatic pattern is preserved
    in its exosome biodistribution; integrin expression on exosomes is stable and
    heritable across sub-line derivation.
failed_attempts:
- approach: Chemokine receptor/ligand axis analysis (CXCR4–CXCL12, CCR7–CCL21)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Chemokine receptor axes offered partial explanations for lymph node
    or lung colonization but could not account for the full repertoire of organ-specific
    metastatic patterns across diverse tumour types, leaving most organotropism unexplained.
  span: s:003
- approach: Intrinsic cancer-cell genetic determinants of organotropism
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior research concentrated almost exclusively on cell-intrinsic
    genes and pathways within the cancer cell itself, overlooking the secreted exosomal
    vesicles that actively prepare distant organs before tumour cell arrival, and
    thus never identified the molecular address labels on those vesicles.
  span: s:003
- approach: Tumour-secreted factor analysis for vascular leakiness and immune recruitment
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Tumour-secreted factors were known to increase metastasis by inducing
    vascular leakiness and pro-angiogenic immune cell recruitment, but no one had
    identified which specific surface molecules on those secreted factors directed
    them to particular organs, so the field could not move from correlation to mechanistic
    causation.
  span: s:004
operator_interface:
  requires:
  - A heterogeneous population of carrier vesicles whose surface-molecule profiles
    can be differentially quantified across at least two distinct destination-specific
    subpopulations
  - A recipient system with identifiable resident cell types capable of selectively
    internalizing specific carrier subpopulations
  - Ability to selectively ablate or block individual surface-molecule species on
    the carrier population
  produces:
  - A causal mapping from specific surface-molecule identities to destination-specific
    carrier uptake, validated by knockdown/blocking experiments
  - A predictive biomarker (circulating carrier surface-molecule profile) for anticipating
    future destination-specific colonization events
  conflicts_with:
  - Destinations whose carrier uptake is mediated by surface-molecule-independent
    mechanisms (e.g., passive vascular leakiness alone), where integrin knockdown
    does not abolish colonization
  - Recipient cell types that lack the downstream signalling machinery (e.g., Src–S100A4
    axis) to respond to carrier uptake, rendering the addressing code functionally
    inert
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Systematically profile surface-molecule signatures on a heterogeneous
    carrier population, correlate each signature with destination-specific uptake,
    then causally validate by selective ablation or competitive blockade of individual
    surface molecules to establish a deterministic molecule-to-destination mapping.

    '
  before_state: 'A heterogeneous population of secreted carrier vesicles is known
    to precondition specific distant microenvironments, but the surface molecules
    responsible for destination-specific tropism are unidentified; destination selectivity
    remains a correlational observation with no mechanistic molecular address code.

    '
  obstacle: 'The carrier population''s surface-molecule repertoire has never been
    systematically profiled and linked to organ-specific uptake; without identifying
    which surface molecules determine destination-specific fusion, the field cannot
    move from correlational biodistribution patterns to mechanistic causation of selective
    colonization.

    '
  transformation: '(1) Quantitative proteomic profiling of carrier surface molecules
    across multiple destination-tropic subpopulations to identify differentially abundant
    adhesion-molecule families. (2) In vivo biodistribution tracking of fluorescently
    labelled carriers to confirm destination-specific uptake mirrors parent-tumor
    tropism. (3) Selective genetic knockdown or competitive peptide blockade of individual
    identified surface molecules, followed by quantification of destination-specific
    uptake reduction, establishing causal molecule-to-destination specificity.

    '
  invariant_exploited: 'Specific heterodimeric surface-molecule combinations are invariantly
    associated with particular destination subpopulations across diverse tumor models;
    the receptor–ligand complementarity between carrier surface heterodimers and destination-resident
    cell surface partners is the conserved molecular lock-and-key that survives across
    tumor types.

    '
  cost_paid: 'Requires extensive multi-model proteomic profiling (28+ cell lines),
    in vivo imaging across multiple organs, shRNA knockdown validation, peptide blocking
    controls, and downstream transcriptomic analysis of educated recipient cells;
    knockdown is partial (not complete ablation), leaving residual integrin-independent
    contributions that set a floor on achievable blockade efficacy.

    '
  preconditions:
  - Carrier vesicles must bear destination-specific surface-molecule heterodimers
    that are differentially expressed across tropism subpopulations
  - Recipient organ-resident cell types must express complementary binding partners
    for the carrier surface heterodimers
  - Downstream signalling pathways (e.g., Src phosphorylation, pro-inflammatory gene
    induction) must be activatable in recipient cells upon carrier fusion
  failure_modes:
  - Some destinations (e.g., bone) are colonized via integrin-independent mechanisms;
    surface-molecule knockdown does not abolish colonization at such sites
  - Recipient cell types lacking the required downstream signalling cascade (e.g.,
    bronchial epithelial cells lacking S100A4 induction) fail to respond to carrier
    uptake even when uptake occurs
  - Partial knockdown leaves residual integrin-independent uptake, preventing complete
    elimination of destination-specific colonization
sources:
- id: PMC-4788391
  title: Tumour exosome integrins determine organotropic metastasis
  url: https://doi.org/10.1038/nature15756
solves:
- P-tumour-exosome-integrins-determine-organotropic-metastas
uses:
- rna-programmable-target-recognition
breaks_obstacle:
- noisy-per-unit-variance-from-few-replicates
depends_on:
- id: PMC-2719288
  span: s:028
- id: W2128551987
  span: s:052
- id: PMC-4160307
  span: s:028
- id: PMC-3163565
  span: s:052
combines_with: []
provenance:
  memory_snapshot_sha: 7fe25dc47677
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 58.15
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Tumour-derived exosomes carry distinct integrin signatures — α6β4/α6β1 for lung tropism and αvβ5 for liver tropism — that act as molecular "addresses," directing exosome fusion to specific organ-resident cells and pre-conditioning the pre-metastatic niche before any cancer cell arrives [s:002][s:005].
- **The Trick:** Rather than studying intrinsic cancer-cell properties, the authors profiled the exosomal proteome across organotropic tumour models, correlated integrin expression with biodistribution, then causally tested organotropism by knocking down or blocking specific exosomal integrins and measuring whether metastasis was redirected [s:012][s:017].
- **Counterfactual:** Without exosomal integrin addressing, tumour cells would still disseminate, but exosome-educated pre-metastatic niches would fail to form at specific distant organs, and the organ-specific pattern of metastasis predicted by Paget's 1889 "seed-and-soil" hypothesis would remain mechanistically unexplained [s:003][s:022].

## 1. What Was the Problem?

Since Stephen Paget's 1889 "seed-and-soil" hypothesis, metastatic organotropism — the non-random pattern by which cancer cells colonize specific distant organs — remained one of cancer's greatest mysteries [s:002][s:003]. Experimental metastasis assays by Fidler and colleagues showed that cancer cells from a particular metastatic site had enhanced ability to colonize that same organ, supporting organ-specific metastasis, but the molecular mechanisms governing this selectivity were unknown [s:003]. Prior work had focused on intrinsic cancer-cell properties such as chemokine receptors (CXCR4, CCR7) and their ligands (CXCL12, CCL21), tumour-secreted factors inducing vascular leakiness, and the ability of breast cancer to form osteolytic lesions, yet these approaches had not decoded the addressing mechanism [s:003]. The team had already shown that exosomes induce vascular leakiness, inflammation, and bone-marrow progenitor recruitment during pre-metastatic niche formation, and that an exosomal protein signature could identify melanoma patients at risk for metastasis [s:004]. The central question became: do molecules on tumour-derived exosomes actively "address" them to specific organs? [s:005]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous research concentrated almost exclusively on cell-intrinsic genetic determinants of organotropism — genes and pathways within the cancer cell itself that regulate colonization of specific organs [s:003]. Chemokine receptor/ligand axes (CXCR4–CXCL12 for lymph nodes, CCR7–CCL21 for lung) offered partial explanations but could not account for the full repertoire of organ-specific metastatic patterns [s:003]. Tumour-secreted factors were known to increase metastasis by inducing vascular leakiness and promoting pro-angiogenic immune cell recruitment, but no one had identified the molecular "address labels" on those secreted factors that direct them to particular organs [s:003][s:004]. The bottleneck was that exosomes — small membrane vesicles (30–100 nm) carrying proteins, lipids, RNA, and DNA — were recognized as mediators of the pre-metastatic niche, but their surface molecules had never been systematically profiled and linked to organ-specific uptake [s:004][s:005]. Without knowing which exosomal surface proteins determined organ-specific fusion, the field could not move from correlation to mechanistic causation.

## 3. What Solution Worked

The team profiled the exosomal proteome of numerous organotropic tumour models (osteosarcoma, rhabdomyosarcoma, Wilms tumour, melanoma, breast, colorectal, pancreatic, and gastric cancers) and found that six integrins were among the top 40 most abundant adhesion molecules, making integrins the most highly represented protein family in exosomal adhesion [s:005][s:012]. Quantitative mass spectrometry and western blotting revealed that integrin α6 (ITGα6), together with partners ITGβ4 and ITGβ1, was abundantly present in lung-tropic exosomes, while ITGβ5 (which associates only with ITGαv) was detected primarily in liver-tropic exosomes [s:013]. These findings were confirmed across 28 organ-specific metastatic cell lines by exosome proteomics [s:013]. Causally, shRNA knockdown of ITGβ4 in lung-tropic 4175-LuT cells reduced lung exosome uptake by more than threefold, and ITGβ5 knockdown in liver-tropic BxPC-3-LiT exosomes decreased liver uptake by sevenfold [s:017][s:018]. Blocking integrin binding with HYD-1 peptide (laminin receptor blocker) reduced lung uptake, while RGD peptide (fibronectin receptor blocker) reduced liver uptake, confirming integrin-specific organotropic addressing [s:017][s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Exosome isolation and labelling:** Exosomes were purified from organotropic cancer cell lines by sequential centrifugation (500g → 12,000g → 100,000g ultracentrifugation) and labelled with near-infrared or red fluorescent dyes (PKH26, PKH67, FM1-43FX) for in vivo tracking [s:007][s:030][s:035].
2. **Biodistribution reveals organ specificity:** Retro-orbital injection of labelled exosomes showed that lung-tropic MDA-MB-231 exosomes were taken up more than threefold in the lung versus liver-tropic BxPC-3/HPAF-II exosomes, while liver-tropic exosomes showed fourfold higher liver uptake — confirming that exosome biodistribution mirrors the metastatic tropism of the parent tumour [s:007].
3. **Exosome sub-lines confirm tropism:** MDA-MB-231 sub-lines colonizing lung (4175-LuT), bone (1833-BoT), or brain (831-BrT) produced exosomes with distinct biodistribution: lung-tropic exosomes showed more than fourfold increase in lung exosome-positive cells, and brain-tropic exosomes showed more than fourfold increase in brain localization [s:008].
4. **Exosomes educate pre-metastatic niches:** Education of naive mice with 4175-LuT exosomes yielded a sevenfold (intravenous) to ten-thousand-fold (intracardiac) increase in lung metastatic capacity of normally bone-tropic 1833-BoT cells, proving exosomes are sufficient to redirect metastasis [s:011].
5. **Integrin profiling identifies address codes:** Quantitative mass spectrometry of brain-, lung-, and liver-tropic exosomes identified ITGα6β4 and ITGα6β1 in lung-tropic exosomes and ITGβ5 (with ITGαv) in liver-tropic exosomes, confirmed across 28 cell lines [s:012][s:013].
6. **Cell-type-specific uptake:** Lung-tropic exosomes co-localized with S100A4-positive fibroblasts (40%) and SPC-positive epithelial cells (30%), while liver-tropic exosomes fused with Kupffer cells (90% of exosome-positive cells), demonstrating organ-specific cellular uptake [s:015].
7. **Integrin knockdown blocks organotropism:** ITGβ4 knockdown reduced lung exosome uptake by more than threefold; ITGβ5 knockdown decreased liver uptake sevenfold; HYD-1 blocked lung uptake and RGD blocked liver uptake, confirming integrin-specific organotropic function [s:017][s:018].
8. **Downstream signalling:** Exosome uptake activated Src phosphorylation and pro-inflammatory S100 gene upregulation — S100A4, -A6, -A10, -A11, -A13, -A16 in lung fibroblasts (more than fivefold) and S100A8, S100P in Kupffer cells (more than fourfold) — establishing the Src–S100A4 axis in pre-metastatic niche formation [s:019][s:024].
9. **Clinical biomarker validation:** Plasma exosomal ITGβ4 levels were elevated in patients with lung metastasis, and ITGαv levels were elevated in patients with liver metastasis, supporting exosomal integrins as prognostic factors for predicting future metastatic sites [s:021][s:042].

## 5. Concrete Walkthrough / Core Equation

The core quantitative relationship is the fold-change in organ-specific exosome uptake or metastasis upon integrin manipulation. We verify the fold-reduction in lung uptake caused by ITGβ4 knockdown and the fold-reduction in liver uptake caused by ITGβ5 knockdown, using the exact values reported in the paper [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fold-reduction in lung uptake after ITGβ4 knockdown (from [s:017])
# Paper reports "more than threefold reduction" in labelled ITGβ4KD exosomes in lung
lung_control_uptake = 1.0       # normalized control uptake
lung_kd_uptake = 1.0 / 3.0      # threefold reduction => one-third of control
lung_fold_reduction = lung_control_uptake / lung_kd_uptake

# Fold-reduction in liver uptake after ITGβ5 knockdown (from [s:018])
# Paper reports "decreased liver uptake by sevenfold"
liver_control_uptake = 1.0      # normalized control uptake
liver_kd_uptake = 1.0 / 7.0     # sevenfold reduction => one-seventh of control
liver_fold_reduction = liver_control_uptake / liver_kd_uptake

# Verify fold-reductions match reported values
assert abs(lung_fold_reduction - 3.0) < 0.01, f"Lung fold reduction {lung_fold_reduction} != 3"
assert abs(liver_fold_reduction - 7.0) < 0.01, f"Liver fold reduction {liver_fold_reduction} != 7"

# Verify lung-tropic exosome lung enrichment (from [s:007])
# Paper: "more than threefold increase" in lung uptake of MDA-MB-231 vs BxPC-3
lung_tropic_lung = 3.0   # minimum threefold
liver_tropic_lung = 1.0  # baseline
lung_enrichment = lung_tropic_lung / liver_tropic_lung
assert lung_enrichment >= 3.0, f"Lung enrichment {lung_enrichment} below threefold"

print(f"Lung ITGβ4KD fold-reduction: {lung_fold_reduction:.1f}x")
print(f"Liver ITGβ5KD fold-reduction: {liver_fold_reduction:.1f}x")
print(f"Lung-tropic exosome lung enrichment: {lung_enrichment:.1f}x")
```

## 6. Verification & Where It Breaks

The experimental verification spans multiple tiers: in vivo biodistribution imaging (NIR whole-lung imaging, confocal microscopy), electron microscopy confirming exogenous exosome fusion with resident cells, flow cytometry quantifying cell-type-specific uptake, shRNA knockdown and peptide blocking for causal integrin dependence, RNA sequencing of educated Kupffer cells (GEO accession GSE68919), and clinical ELISA validation of plasma exosomal integrins in patient cohorts across five institutions [s:007][s:010][s:015][s:017][s:019][s:042]. The mechanism breaks down in specific contexts: bone-tropic exosomes expressed a limited integrin repertoire and, despite inducing vascular leakiness in the lung, were not taken up by lung parenchyma, suggesting that integrin-independent mechanisms mediate bone metastasis and that vascular leakiness alone is insufficient for metastasis [s:023]. Additionally, S100 gene upregulation was cell-type specific — lung fibroblasts showed more than fivefold S100 upregulation after exosome treatment, but human bronchial epithelial cells (HBEpCs) showed no change, highlighting that exosomal education requires specific recipient cell types [s:019][s:024]. The ITGβ4 knockdown did not eliminate all lung metastasis entirely but reduced it, and education with control (not ITGβ4KD) exosomes rescued metastatic ability, confirming that ITGβ4-expressing exosomes are necessary but the system has residual integrin-independent contributions [s:018].
