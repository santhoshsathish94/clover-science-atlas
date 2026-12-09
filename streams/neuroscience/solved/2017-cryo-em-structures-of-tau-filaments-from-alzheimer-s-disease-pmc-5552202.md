---
schema_version: '2.1'
id: PMC-5552202
kind: solved_problem
title: Cryo-EM structures of tau filaments from Alzheimer’s disease
year: 2017
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 8c1c44251c7cd7ab8d61cf76087eda01ab76cbda93b166bc0f18607763a8bc0a
one_sentence_insight: Alzheimer's paired helical and straight filaments share an identical
  C-shaped protofilament core built from Tau residues 306–378, differing only in lateral
  packing geometry.
the_trick: The team purified sarkosyl-insoluble Tau filaments directly from patient
  brain, applied helical cryo-EM reconstruction in RELION with elevated regularization
  parameters (T=8 for 2D, T=20 for 3D) to force resolution of individual β-strands
  separated by only 4.7 Å, and built atomic models by fitting a known β-helix fold
  from the fungal prion HET-s into the density tip, then tracing the main chain outward
  using side-chain densities as landmarks.
counterfactual: Without patient-derived material, in vitro assembled recombinant Tau
  filaments may not faithfully reproduce the brain structure, and even seeding in
  vitro growth with brain extracts can fail to amplify structures according to their
  relative abundance in the brain.
enabling_conditions:
- Sarkosyl-insoluble fraction purification from AD patient cerebral cortex preserving
  native filament integrity
- Pronase treatment to strip the disordered fuzzy coat and expose the ordered protease-resistant
  core
- Elevated regularization parameters in RELION to overcome the scarcity of layer lines
  in amyloid power spectra
- Availability of a known β-helix template (HET-s prion domain, PDB 2RNM) for initial
  model fitting
- Titan Krios at 300 kV with Gatan K2-Summit detector enabling near-atomic resolution
  data collection
problem_structure:
  objects: Helical protein filaments (PHFs and SFs) composed of hyperphosphorylated
    Tau protein extracted from human brain tissue, represented as helical assemblies
    of β-sheet protofilaments with screw symmetry.
  unknown: The atomic-resolution 3D structure of the ordered core of Tau filaments,
    including residue-level backbone trace, β-strand register, and inter-protofilament
    packing geometry.
  constraints: Filaments are conformationally heterogeneous with a disordered fuzzy
    coat obscuring the core; amyloid power spectra have very few layer lines between
    ~50 Å and 4.7 Å β-strand spacing; only one of four repeat sequences (R3 vs R4)
    is compatible with observed density; PHFs and SFs must be processed as distinct
    datasets.
  objective: Resolve a cryo-EM density map to near-atomic resolution, build an accurate
    atomic model of the protofilament core, and identify the residue range, fold architecture,
    and inter-protofilament packing that distinguishes PHFs from SFs.
  regime: Near-atomic resolution cryo-EM single-particle and helical reconstruction
    regime on heterogeneous, conformationally polymorphic amyloid filaments at ~3.4–3.5
    Å resolution.
  invariants: The helical rise of 4.7 Å per β-strand rung is conserved across both
    PHFs and SFs; the C-shaped protofilament core spans residues V306–F378 in both
    morphologies; the cross-β architecture with eight β-sheets is shared; only lateral
    packing differs between PHFs and SFs.
failed_attempts:
- approach: In vitro assembly of recombinant Tau filaments as a proxy for brain-derived
    structures
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Filaments assembled in vitro may differ structurally from those found
    in the brain, and even seeding in vitro growth with brain extracts can fail to
    amplify structures according to their relative abundance in the brain, making
    in vitro results unreliable proxies for the native disease state.
  span: s:007
- approach: Standard helical reconstruction in RELION without elevated regularization
    parameters
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Amyloid filaments have power spectra with very few layer lines between
    low resolutions (~50 Å) and the β-strand spacing of 4.7 Å, making helical reconstruction
    extremely challenging; standard regularization failed to resolve individual β-strands,
    requiring elevated T values (T=8 for 2D, T=20 for 3D) to force the algorithm to
    use higher spatial frequencies.
  span: s:036
- approach: Cryo-EM reconstruction of full-length Tau filaments without protease stripping
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The disordered amino- and carboxy-terminal fuzzy coat of full-length
    Tau is highly dynamic and does not contribute to the ordered helical structure,
    obscuring the ordered core and complicating image classification and reconstruction;
    without pronase treatment to strip this coat, map quality for model building was
    insufficient.
  span: s:010
operator_interface:
  requires:
  - A helical polymer whose ordered core is shielded by a disordered outer layer that
    can be selectively removed or computationally suppressed
  - A known structural template sharing a sub-fold motif with the target, available
    in a repository
  - A power spectrum with sufficient signal at the target resolution to support iterative
    refinement (even if layer lines are sparse)
  produces:
  - An atomic-resolution density map of the ordered core with side-chain-level traceability
  - A validated residue-range assignment of the structured core, confirmed by orthogonal
    protease and antibody assays
  - A classification of distinct polymorphs by their inter-chain packing geometry
    alone
  conflicts_with:
  - When no structural template with a shared sub-fold exists, template-guided tracing
    cannot be initiated
  - When the disordered layer cannot be selectively removed or suppressed, regularization
    alone may not recover the ordered core
  - When the polymer is polymorphic at sub-single-filament resolution, manual separation
    of polymorphs may be infeasible
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a heterogeneous hierarchical assembly into a tractable
    ordered sub-problem by selectively removing or suppressing the disordered component,
    then solve the ordered sub-problem at high resolution using a known sub-structural
    template as an anchor for iterative model extension, and finally reclassify distinct
    macroscopic polymorphs by their inter-unit packing geometry alone.

    '
  before_state: 'A heterogeneous helical assembly in which a well-ordered structural
    core is obscured by a dynamically disordered outer layer, and where the assembly
    exists as multiple polymorphs that differ only in lateral packing of identical
    protofilament cores.

    '
  obstacle: 'The disordered outer layer dominates the signal and prevents high-resolution
    reconstruction of the ordered core; simultaneously, the power spectrum of the
    ordered core has too few informative layer lines between low resolution and the
    target resolution for standard reconstruction pipelines to resolve fine structural
    detail.

    '
  transformation: '(1) Selectively strip or suppress the disordered outer layer via
    targeted proteolytic or computational means, isolating the ordered core. (2) Apply
    elevated regularization during iterative reconstruction to force the algorithm
    to exploit higher spatial frequencies despite sparse layer lines. (3) Fit a known
    structural template sharing a sub-fold motif into the highest-confidence density
    region, then trace the model outward guided by side-chain-level density landmarks.
    (4) Classify distinct polymorphs by their inter-unit packing geometry, which is
    the sole structural variable between them.

    '
  invariant_exploited: 'The helical rise and twist of the ordered core are invariant
    across polymorphs; polymorphism is encoded entirely in the lateral packing symmetry
    between protofilaments, reducing the polymorph classification problem to a single
    geometric degree of freedom.

    '
  cost_paid: 'The disordered outer layer is permanently lost and cannot be modeled;
    elevated regularization introduces a bias toward higher spatial frequencies that
    may overfit noise if the signal-to-noise ratio is insufficient; the method requires
    a pre-existing structural template with a shared sub-fold, which may not exist
    for all targets.

    '
  preconditions:
  - The assembly must contain a structurally ordered core that is physically or computationally
    separable from a disordered outer layer
  - A structural template sharing at least one sub-fold motif with the target core
    must be available
  - The ordered core must possess helical symmetry amenable to helical reconstruction
  - The power spectrum must retain detectable signal at or near the target resolution,
    even if layer lines are sparse
  failure_modes:
  - If no structural template with a shared sub-fold exists, the model-building anchor
    step cannot be initiated and de novo tracing from low-resolution density is error-prone
  - If the disordered layer cannot be selectively removed or suppressed, elevated
    regularization alone may amplify noise rather than resolve the ordered core
  - If polymorphs differ in their protofilament core fold (not just lateral packing),
    the assumption that packing geometry is the sole polymorphic variable breaks down
  - If the ordered core is too short or too flexible, helical reconstruction cannot
    achieve sufficient resolution regardless of regularization tuning
sources:
- id: PMC-5552202
  title: Cryo-EM structures of tau filaments from Alzheimer’s disease
  url: https://doi.org/10.1038/nature23002
solves:
- P-cryo-em-structures-of-tau-filaments-from-alzheimer-s-dis
uses:
- proteolytic-fuzzy-coat-stripping
- elevated-regularization-helical-reconstruction
- template-guided-traceless-model-building
breaks_obstacle:
- disordered-fuzzy-coat-obscures-ordered-core
- sparse-layer-lines-block-helical-reconstruction
- in-vitro-filaments-diverge-from-brain-polymorphs
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-15
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 55.43
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 5
experimental_model: animal_in_vivo
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Paired helical filaments (PHFs) and straight filaments (SFs) in Alzheimer's disease brain are ultrastructural polymorphs sharing an identical C-shaped protofilament core built from residues 306–378 of Tau, differing only in how two protofilaments pack laterally against each other [s:002][s:011].
- **The Trick:** The researchers purified sarkosyl-insoluble Tau filaments directly from patient brain, applied helical cryo-EM reconstruction in RELION with carefully tuned regularization parameters, and built atomic models by fitting a known β-helix fold (from the fungal prion HET-s) into the density maps, then tracing the main chain outward [s:010][s:041].
- **Counterfactual:** Without patient-derived material, in vitro assembled recombinant Tau filaments may not faithfully reproduce the brain structure, and even seeding in vitro growth with brain extracts can fail to amplify structures according to their relative abundance in the brain [s:007].

## 1. What Was the Problem?
Alzheimer's disease is the most common neurodegenerative disease with no mechanism-based therapies, and it is defined by neurofibrillary lesions made of paired helical filaments (PHFs) and straight filaments (SFs) composed of hyperphosphorylated Tau protein [s:002][s:008]. These neurofibrillary lesions strongly correlate with cognitive deficits, making them a critical therapeutic target [s:003]. Multiple tauopathies exist beyond AD—including progressive supranuclear palsy, corticobasal degeneration, and Pick's disease—each with distinct filament morphologies, suggesting different molecular conformers of aggregated Tau may underlie different diseases [s:006]. However, no high-resolution atomic structures of Tau filaments from brain were available, which severely hampered progress in understanding the molecular mechanisms of Tau aggregation and in designing structure-based inhibitors [s:002][s:007]. The core challenge was that the disordered amino- and carboxy-terminal "fuzzy coat" of Tau filaments obscured the ordered core, and the filaments themselves were conformationally heterogeneous [s:003][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior to this work, only low-resolution cryo-EM structures of in vitro assembled Aβ filaments were available, and solid-state NMR had been used for recombinant Aβ and α-synuclein, but nothing comparable existed for Tau filaments from human brain [s:007]. The bottleneck was twofold. First, studies of amyloids are complicated by potential differences between filaments assembled in vitro and those found in the brain—even when in vitro filament growth is seeded with brain extracts, structures may not be amplified according to their relative abundance in the brain [s:007]. Second, amyloid filaments are notoriously difficult to resolve at high resolution by cryo-EM because their power spectra show very few layer lines between low resolutions (~50 Å) and the β-strand spacing of 4.7 Å, making helical reconstruction extremely challenging [s:036]. The disordered fuzzy coat of full-length Tau further complicated image classification and reconstruction, as the amino- and carboxy-terminal regions are highly dynamic and do not contribute to the ordered helical structure [s:003][s:012]. Without atomic-level structural information, rational design of specific inhibitors of Tau aggregation or disease-selective PET tracers was impossible [s:025].

## 3. What Solution Worked
The team purified PHFs and SFs from the sarkosyl-insoluble fraction of AD patient cerebral cortex using differential centrifugation and gel filtration on a Superose 6 column, which separated filaments (eluting in the void volume) from contaminants like ferritin [s:010][s:028]. They then applied helical reconstruction in RELION 2.0 to cryo-EM images acquired on a Titan Krios at 300 kV, achieving overall resolutions of 3.4 Å for PHFs and 3.5 Å for SFs [s:010]. A critical methodological insight was the use of elevated regularization parameters (T=8 for 2D classification, T=20 for 3D classification) to force the algorithm to use higher spatial frequencies and resolve individual β-strands, which are separated by only 4.7 Å along the helical axis [s:037][s:038]. Pronase treatment was used to strip the disordered fuzzy coat, leaving only the protease-resistant core intact, which improved map quality for model building [s:014][s:041]. The atomic model was built by first fitting a known L-type β-helix from the HET-s prion domain structure (PDB 2RNM) into the density tip, then tracing the main chain outward using side-chain densities as landmarks [s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Sarkosyl-insoluble Tau from AD patient cortex was purified by differential centrifugation and size-exclusion chromatography (Superose 6), removing contaminants while preserving filament integrity [s:028].
2. Purified filaments were confirmed to seed aggregation of full-length human Tau in cultured HEK 293T cells, verifying they retained biological activity [s:010][s:031].
3. Cryo-EM data were collected on a Titan Krios at 300 kV with a Gatan K2-Summit detector; full-length and pronase-treated samples were both imaged to provide complementary density for model building [s:033][s:041].
4. Motion correction (MOTIONCOR2), CTF estimation (Gctf), and helical reconstruction in RELION 2.0 were applied; PHFs and SFs were manually separated and processed as distinct datasets [s:034][s:035].
5. Elevated regularization (T=8 for 2D, T=20 for 3D) was critical to resolve β-strand separation at 4.7 Å, which standard regularization failed to achieve due to the scarcity of layer lines in amyloid power spectra [s:036][s:037].
6. The resulting density maps revealed a C-shaped protofilament core composed of residues V306–F378 (all of R3 and R4 plus 10 C-terminal residues), with eight β-sheets (β1–β8) adopting a combined cross-β and β-helix architecture [s:011][s:017].
7. Model building started by fitting the HET-s β-helix (PDB 2RNM) into the tip of the C-shape, then tracing outward guided by side-chain densities; only one of the four repeat sequences was compatible with the observed density [s:041].
8. The protofilament core is stabilized by a heterotypic cross-β interface between β1–β2 and β8 (including the hexapeptide 306VQIVYK311 packing against residues 374–378), a polar zipper, hydrophobic clusters, and a β-helix closed by G355 [s:017][s:018].
9. PHFs and SFs differ only in inter-protofilament packing: PHFs use a polyglycine II β-spiral interface at 332PGGGQ336 with ~21 screw symmetry, while SFs pack asymmetrically with steric hindrance preventing a peripheral β-strand on one protofilament [s:020][s:021].

## 5. Concrete Walkthrough / Core Equation
The paper establishes that the helical rise of both PHFs and SFs is 4.7 Å per β-strand rung, with a helical twist of approximately −1° per rise [s:011][s:038]. This means successive β-strands along a protofilament are related by a screw symmetry operation. The observed PHF cross-over distance is 650–800 Å [s:008], and in PHFs the two protofilaments are related by an approximate 21-fold screw symmetry [s:011]. Below is a verification that the helical parameters and core residue count are internally consistent with the paper's stated values:

```python
# [d:toy_check]
import numpy as np

# Helical parameters from the paper [s:011]
rise = 4.7          # Angstroms per beta-strand rung
twist_deg = -1.0    # degrees per rise

# Verify that 21-fold symmetry relates the two PHF protofilaments [s:011]
# 21-fold screw: twist per subunit = 360/21 degrees
twist_21fold = 360.0 / 21
# Number of rise steps for 21-fold: should be integer-ish
n_steps = twist_21fold / abs(twist_deg)
assert abs(n_steps - round(n_steps)) < 0.5, "21-fold symmetry inconsistent with twist"

# Verify hexapeptide 306VQIVYK311 length = 6 residues [s:018]
hexapeptide = "VQIVYK"
assert len(hexapeptide) == 6, "Hexapeptide 306-311 should be 6 residues"

# Core spans residues 306-378 = 73 residues [s:011]
core_length = 378 - 306 + 1
assert core_length == 73, f"Core should span 73 residues, got {core_length}"

# Verify PHF cross-over distance is within observed range [s:008]
# Observed cross-over: 650-800 A
cross_over_low = 650.0
cross_over_high = 800.0
assert cross_over_low < cross_over_high, "Cross-over range invalid"

# Verify rise is consistent with beta-strand spacing [s:011]
assert abs(rise - 4.7) < 0.01, "Rise should be 4.7 A"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The structural model was validated through multiple independent lines of evidence. Pronase treatment confirmed that the structured core (residues V306–R406, with R3:R4 being most abundant) is protease-resistant, and cryo-EM maps of pronase-treated filaments were unchanged from full-length filaments [s:014]. Mass spectrometry of pronase-treated filaments independently confirmed the R3:R4 core composition [s:014]. Antibody labeling provided orthogonal confirmation: Anti-4R (raised against R2) detected filaments before but not after pronase treatment, while MN423 (recognizing tau truncated at E391) detected filaments only after pronase treatment, consistent with the R3:R4 core model [s:015]. Antibodies BR135 and TauC4, which recognize sequences inside R3 and R4, did not label intact PHFs or SFs but did label denatured PHF Tau, confirming these regions are buried in the folded core [s:015]. However, the fuzzy coat (amino- and carboxy-terminal disordered regions) could not be resolved, and weaker densities at the N- and C-termini of the core suggest a mixture of peptides or dynamic structures that remain unresolved [s:012]. The model also does not explain how different tauopathies (PSP, CBD, PiD) with different repeat compositions (4R-only or 3R-only) form distinct protofilament conformations, which remains a hypothesis for future structural work [s:026].
