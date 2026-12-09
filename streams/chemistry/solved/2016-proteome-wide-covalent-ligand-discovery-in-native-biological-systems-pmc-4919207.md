---
schema_version: '2.1'
id: PMC-4919207
kind: solved_problem
title: Proteome-wide covalent ligand discovery in native biological systems
year: 2016
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 3bb3ad5b89767a0ec1dbb9201beca8d9682f5dcbd0aafd14785ce01dd9d7c5e7
one_sentence_insight: Covalent fragment electrophiles can discover ligands for over
  700 cysteines across thousands of native human proteins, including transcription
  factors and uncharacterized proteins that lack small-molecule probes.
the_trick: Competitive isoTOP-ABPP measures cysteine reactivity blockade in native
  proteomes by comparing heavy/light isotope ratios of IA-alkyne labeling with and
  without fragment electrophile pre-treatment. A fragment-competed cysteine showing
  an R value ≥ 4 (≥75% reduction in probe labeling) across multiple datasets is called
  liganded, enabling proteome-wide covalent fragment-based ligand discovery without
  purified protein.
counterfactual: Without native-system screening, fragment-based ligand discovery would
  remain restricted to proteins producible in large quantities ex vivo, leaving entire
  protein classes such as transcription factors and scaffolding proteins "undruggable"
  and unexplored. The quantitative competition readout in native lysates is the sole
  enabler of proteome-scale covalent FBLD.
enabling_conditions:
- Cysteine residues serve as accessible nucleophilic handles on a large fraction of
  human proteins, present at shallow surface pockets reachable by small electrophiles.
- IsoTOP-ABPP provides a quantitative heavy/light isotope ratio readout that distinguishes
  fragment-competed cysteines from background reactivity in complex native proteomes.
- A fragment library of chloroacetamide and acrylamide electrophiles appended to diverse
  recognition elements (average MW 284 Da) provides sufficient chemical diversity
  for broad proteome coverage.
- LC-MS/MS sensitivity and streptavidin enrichment allow detection of biotinylated
  cysteine peptides from complex tryptic digests of whole-cell lysates.
problem_structure:
  objects: Cysteine residues on native human proteins within whole-cell lysates, small-molecule
    covalent fragment electrophiles (chloroacetamide/acrylamide warheads), and a broad-spectrum
    cysteine-reactive probe (IA-alkyne) used as a competitive labeling reagent.
  unknown: The map from fragment electrophiles to liganded cysteines across the proteome
    — i.e., which of ~6,150 quantified cysteines on ~2,900 proteins are selectively
    competed by each fragment, and whether those interactions correspond to functional
    sites.
  constraints: Screening is restricted to cysteine nucleophiles; fragment library
    is limited to sub-300 Da electrophiles at 500 µM; competition must be detected
    in native proteomes without protein purification; false-positive rate must be
    controlled via reproducibility across ≥2 datasets and ≥3 total quantifications.
  objective: Maximize the number of native human proteins accessible to small-molecule
    covalent probes while maintaining selectivity (R ≥ 4 threshold) and functional
    relevance (confirmed enzymatic or cellular inhibition).
  regime: 'Proteome-scale screening regime: thousands of cysteines across thousands
    of proteins assayed simultaneously in native lysate, with fragment concentrations
    at 500 µM (weak affinity regime where covalent bond formation, not reversible
    binding, drives detection).'
  invariants: The R-value competition ratio is invariant to labeling efficiency and
    enrichment yield because heavy and light isotopes are combined before enrichment
    and digestion; covalent bond formation (not reversible affinity) is the dominant
    interaction mode, confirmed by non-electrophilic acetamide controls showing negligible
    activity.
failed_attempts:
- approach: Traditional fragment-based ligand discovery (FBLD) requiring purified
    protein assays ex vivo
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: FBLD methods required purified proteins assayed outside their native
    context, restricting the scope to abundant, readily expressible proteins and leaving
    entire classes of difficult targets — transcription factors, adaptor proteins,
    scaffolding proteins — unobservable and undruggable.
  span: s:003
- approach: Reversible small-molecule binding strategies targeting deep hydrophobic
    pockets
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Many protein surfaces lack the deep hydrophobic pockets needed for
    high-affinity reversible binding, making them inaccessible to conventional ligand
    discovery approaches that depend on binding affinity alone rather than covalent
    bond formation.
  span: s:002
- approach: Glutathione adduction potential as a surrogate assay for cysteine ligandability
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Fragment proteomic reactivity was only marginally correlated with
    glutathione adduction potential, a commonly used surrogate assay, indicating that
    glutathione reactivity is a poor predictor of actual protein cysteine ligandability
    and cannot serve as a reliable proxy.
  span: s:007
operator_interface:
  requires:
  - A target system containing a reactive nucleophilic site accessible in native (unpurified)
    state
  - A competitive displacement assay design with isotopically distinguishable heavy/light
    reporter arms
  - A library of electrophilic probes with tunable reactivity and structural diversity
  - Quantitative readout platform capable of resolving site-level occupancy ratios
    (e.g., mass spectrometry)
  produces:
  - Site-resolved ligandability map (which reactive sites are targetable by which
    probes) across the full native system without purification
  - Binary competition ratio per site enabling threshold-based classification of liganded
    vs. unliganded sites
  - Functional validation pathway from site occupancy to phenotypic effect
  conflicts_with:
  - Systems lacking accessible reactive nucleophilic sites (no capture handle)
  - Conditions where non-specific background reactivity dominates signal (low signal-to-noise)
  - Targets requiring reversible (non-covalent) binding selectivity for downstream
    optimization
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A competitive displacement assay using isotopically labeled reporter
    pairs measures site-specific reactivity blockade in a complex native mixture,
    converting an intractable whole-system screening problem into a quantitative per-site
    competition ratio against a broad-spectrum probe.

    '
  before_state: 'A complex heterogeneous mixture containing many reactive sites of
    unknown ligandability, with no prior knowledge of which sites can be selectively
    targeted by small-molecule probes.

    '
  obstacle: 'Direct screening of each site individually requires isolation/purification
    of each component, which is infeasible at scale when the number of components
    is large and many resist purification or lack known binding pockets for reversible
    ligands.

    '
  transformation: 'Pre-treat the native mixture with a candidate electrophilic probe,
    then apply a broad-spectrum isotopically labeled reporter. Sites blocked by the
    candidate show reduced reporter labeling in the light channel relative to the
    heavy (control) channel. The ratio of heavy-to-light reporter abundance per site
    yields a competition metric that identifies which sites are selectively targetable,
    all without isolating any individual component.

    '
  invariant_exploited: 'Isotopic mass difference is chemically invariant — heavy and
    light reporter tags are chemically identical and co-elute, co-enrich, and co-fragment,
    so their abundance ratio at each site purely reflects differential reactivity
    blockade, canceling all systematic losses in enrichment, digestion, and ionization.

    '
  cost_paid: 'Requires mass-spectrometric quantification at peptide/site resolution
    (high instrument time); restricted to systems with a single dominant reactive
    nucleophile type; competition ratio threshold (R ≥ 4) sacrifices sensitivity for
    specificity, potentially missing weakly liganded sites; aggregate screening at
    fixed concentration may miss kinetically slow reactants.

    '
  preconditions:
  - The target system must contain a class of reactive nucleophilic sites accessible
    in native (folded or lysed) state
  - A broad-spectrum reporter probe must exist that labels all accessible sites under
    identical conditions
  - Isotopically distinguishable reporter variants must be chemically identical in
    all respects except mass
  - A quantitative site-resolved readout (e.g., tandem mass spectrometry) must be
    available
  failure_modes:
  - If the candidate probe is non-selective and labels many sites promiscuously, the
    competition ratio cannot distinguish specific from non-specific reactivity
  - If a site is buried or kinetically inaccessible in the native conformation, it
    will appear unliganded even if thermodynamically targetable
  - Sites whose reactivity is dominated by non-covalent proximity effects rather than
    covalent capture will produce misleading competition ratios
  - Extension beyond the single dominant nucleophile class (e.g., to other amino acid
    side chains) requires a new reporter probe and is not covered by the same operator
sources:
- id: PMC-4919207
  title: Proteome-wide covalent ligand discovery in native biological systems
  url: https://doi.org/10.1038/nature18002
solves:
- P-proteome-wide-covalent-ligand-discovery-in-native-biolog
uses:
- competitive-isotopic-abundance-ratio
- covalent-electrophile-nucleophile-capture
breaks_obstacle:
- purified-protein-requisite-for-ligand-discovery
- undruggable-surface-lacking-deep-pockets
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 31b917abdf10
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 54.05
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Covalent fragment electrophiles can discover ligands for >700 cysteines across thousands of native human proteins, including transcription factors, adaptor/scaffolding proteins, and uncharacterized proteins that lack small-molecule probes [s:002].
- **The Trick:** Competitive isoTOP-ABPP measures cysteine reactivity blockade in native proteomes by comparing heavy/light isotope ratios of IA-alkyne labeling with and without fragment electrophile pre-treatment, enabling proteome-wide covalent FBLD without purified protein [s:004].
- **Counterfactual:** Without native-system screening, FBLD would remain restricted to proteins producible in large quantities ex vivo, leaving entire protein classes "undruggable" and unexplored [s:003].

## 1. What Was the Problem?
Most human proteins lack small-molecule ligands, and entire protein classes are considered "undruggable" [s:002]. Fragment-based ligand discovery (FBLD) can identify small-molecule probes for difficult targets, but its major constraint is reliance on assaying purified proteins ex vivo, restricting it to proteins producible in large quantities [s:003]. It was unclear how many human proteins could be targeted by small-molecule fragments or whether these interactions could be optimized to furnish chemical probes for studying protein function in complex biological systems [s:003]. Covalent fragments provide an alternative route to small-molecule probes, including those that can access regions of proteins difficult to reach through binding affinity alone [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was that FBLD methods required purified proteins assayed ex vivo, limiting scope to abundant, expressible proteins [s:003]. Reversibly binding ligands are commonly pursued, but many protein surfaces lack the deep hydrophobic pockets needed for high-affinity reversible binding [s:002]. Cysteine-reactive electrophiles offer a solution because they can access regions of proteins difficult to target through binding affinity alone [s:002]. However, screening covalent fragments against native proteomes at scale required a quantitative method to detect which cysteines were competed by fragment electrophiles versus a broad-spectrum probe — a measurement problem solved by adapting isoTOP-ABPP [s:004].

## 3. What Solution Worked
The team adapted isoTOP-ABPP for covalent FBLD in native biological systems [s:004]. A fragment library of chloroacetamide and acrylamide electrophiles appended to diverse recognition elements (average MW 284 Da) was screened at 500 µM against human cancer cell proteomes (MDA-MB-231 and Ramos) [s:005]. After fragment pre-treatment, residual cysteine reactivity was labeled with IA-alkyne, then conjugated to heavy/light azide-biotin tags via copper-mediated azide-alkyne cycloaddition, enriched by streptavidin, digested, and analyzed by LC-MS [s:004]. Fragment-competed cysteines showing R values ≥ 4 in two or more datasets were considered liganded [s:006]. This approach identified 758 liganded cysteines on 637 distinct proteins, corresponding to ~12% of quantified cysteines and ~22% of quantified proteins [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Fragment library construction:** Chloroacetamide or acrylamide electrophiles appended to structurally diverse recognition elements, average MW 284 Da, screened at 500 µM [s:005].
2. **Competitive labeling workflow:** Lysate pre-treated with fragment, then exposed to IA-alkyne probe; residual-labeled cysteines conjugated to isotopically differentiated azide-biotin tags via CuAAC, combined, enriched, digested, and analyzed by LC-MS [s:004].
3. **Quantification threshold:** Cysteines with R values ≥ 4 (≥75% reduction in IA-alkyne labeling) in ≥2 datasets, quantified in ≥3 datasets total, called liganded [s:006].
4. **Selectivity validation:** Non-electrophilic acetamide control (fragment 17) showed negligible activity, confirming covalent reactions dominate over non-covalent binding [s:008].
5. **Heat-denaturation control:** >60% of liganded cysteines showed blocked electrophile reactivity after heat denaturation, versus ~20% of unliganded cysteines, confirming specificity depends on structured protein sites [s:011].
6. **Functional validation:** Fragment electrophiles targeting PRMT1, MLTK, IMPDH2, TIGAR, IDH1, and CASP8 were confirmed to inhibit specific enzymatic functions or block specific cellular processes [s:013][s:014][s:016].
7. **CASP8 zymogen selectivity discovery:** Fragments selectively labeled inactive pro-CASP8 (not active CASP8) at catalytic C360, enabling development of selective pro-CASP8/10 inhibitors blocking FasL-induced apoptosis [s:016][s:017][s:018].

## 5. Concrete Walkthrough / Core Equation
The core quantitative metric is the R value (competition ratio), defined as the ratio of IA-alkyne labeling in DMSO-treated versus fragment-treated samples [s:004]. A cysteine is called "liganded" when R ≥ 4, meaning ≥75% reduction in probe labeling [s:006]. The median liganded cysteine rate across the library was 3.8% [s:007]. Below is a deterministic numpy check verifying the R-value threshold logic and the percentage-reduction relationship:

```python
# [d:toy_check]
import numpy as np

# R value = heavy/light ratio (DMSO/fragment)
# R >= 4 means >= 75% reduction in fragment-treated labeling
# Verify: R = 4 corresponds to exactly 75% reduction
# If DMSO signal = 1.0, fragment signal = 1/R
# Reduction fraction = 1 - 1/R

R_threshold = 4
reduction_at_threshold = 1 - 1 / R_threshold
assert np.isclose(reduction_at_threshold, 0.75), "R=4 must equal 75% reduction"

# Verify median liganded cysteine rate: 3.8% of quantified cysteines
# With ~6150 cysteines quantified, expected liganded count ~ 6150 * 0.038
total_cysteines = 6150
median_rate = 0.038
expected_liganded = total_cysteines * median_rate
# Actual reported: 758 liganded cysteines (higher than median rate suggests,
# because median is per-fragment, not aggregate)
assert expected_liganded < 758, "Aggregate exceeds per-fragment median rate"

# Verify: 758 / 6150 ~ 12% of quantified cysteines
pct_cys = 758 / total_cysteines
assert np.isclose(pct_cys, 0.12, atol=0.01), "~12% of cysteines liganded"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The isoTOP-ABPP platform was validated through multiple controls: non-electrophilic acetamide controls showed negligible activity [s:008], heat denaturation blocked >60% of liganded cysteine interactions confirming structural specificity [s:011], and reactive docking predictions matched experimental data for the majority of proteins investigated [s:012]. In situ cellular reactivity generally matched in vitro results, though 64% of lysate-identified liganded cysteines were also sensitive in cells, with some exceptions reflecting transport and metabolic effects [s:015]. The approach has limitations: optimization of covalent ligands for cysteines in shallow pockets may prove challenging [s:020], some ligands target non-functional sites requiring conversion to degradation-based probes [s:020], and the method is restricted to cysteine nucleophiles — extension to other amino acids remains a future goal [s:020]. Fragment proteomic reactivity was only marginally correlated with glutathione adduction potential, a commonly used surrogate assay, indicating that glutathione reactivity is a poor predictor of protein cysteine ligandability [s:007].
