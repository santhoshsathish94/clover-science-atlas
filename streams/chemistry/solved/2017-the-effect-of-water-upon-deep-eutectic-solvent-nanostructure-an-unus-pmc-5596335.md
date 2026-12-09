---
schema_version: '2.1'
id: PMC-5596335
kind: solved_problem
title: 'The Effect of Water upon Deep Eutectic Solvent Nanostructure: An Unusual Transition from Ionic
  Mixture to Aqueous Solution'
year: 2017
streams:
- chemistry
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: b57e2f29d739392188c134768c925b1db9d2e8a8be67931292e95710fe3d552d
one_sentence_insight: Deep eutectic solvents resist dilution up to 42 wt % water because solvophobic sequestration
  shields their nanostructure, then collapse sharply into ordinary aqueous solution at a critical 51 wt
  % threshold.
the_trick: Neutron total scattering with five H/D isotope contrasts per composition, refined via empirical
  potential structure refinement (EPSR), yields site-specific intermolecular coordination numbers across
  the full hydration range from pure DES to dilute aqueous mixtures. This reveals two distinct discontinuities
  — one at 1w where choline–urea hydrogen bonding paradoxically strengthens, and a critical regime change
  at 15w where choline–choline coordination jumps 1.76× while choline–water coordination drops to two-thirds
  — separating three structurally distinct phases rather than a smooth degradation.
counterfactual: Without intermolecular coordination numbers resolved across the full hydration spectrum,
  one would assume DES properties degrade linearly with water content (Raoult-like ideal mixing), missing
  both the non-linear resistance to hydration and the sharp phase-like transition at 15w. Bulk property
  trends alone cannot distinguish gradual weakening from a regime change.
enabling_conditions:
- Five H/D isotope contrasts per composition enabling site-specific partial radial distribution functions
  via neutron total scattering
- EPSR refinement producing quantitative coordination numbers for every molecular pair across 1w to 30w
  hydration range
- Absence of small-angle scattering (Q = 0.01–0.5 Å⁻¹) confirming homogeneous nanostructure rather than
  macroscopic phase separation
- Compositional purity verified to ≤0.4 mol % absorbed atmospheric water via differential scattering cross-section
  consistency
problem_structure:
  objects: Intermolecular coordination environments in a ternary choline chloride/urea/water system, characterized
    by partial radial distribution functions and coordination numbers for every molecular pair (choline–choline,
    choline–urea, choline–water, urea–water, water–water, etc.).
  unknown: The critical hydration threshold at which the system transitions from an intact DES nanostructure
    (water-in-DES regime) to a simple aqueous solution of DES components (DES-in-water regime), and the
    mechanism by which nanostructure is retained or lost at intermediate hydration levels.
  constraints: The system is a single DES composition (reline) at fixed stoichiometry; only water content
    varies. No macroscopic phase separation occurs (confirmed by absence of small-angle scattering). Compositional
    purity must be controlled to ≤0.4 mol % absorbed water. The transition must be identified at the intermolecular
    coordination level, not merely from bulk properties.
  objective: Identify the hydration threshold and structural mechanism governing the regime change from
    nanostructured DES to aqueous solution, by mapping coordination numbers as a function of water fraction
    and detecting discontinuities.
  regime: Condensed-phase liquid mixtures spanning from pure DES (0w) through intermediate hydration (1w–14w)
    to highly diluted aqueous solutions (16w–30w), at ambient temperature and pressure.
  invariants: Total molecular identities are conserved (choline, chloride, urea, water molecules are neither
    created nor destroyed). The choline cation's strong hydration preference (driven by ammonium-salt
    solvation chemistry) persists across all compositions, acting as the anchor around which nanostructure
    reorganizes.
failed_attempts:
- approach: NMR spectroscopy for compositional characterization
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: NMR probes only a limited compositional range and cannot resolve intermolecular-level
    nanostructure — specifically which molecules neighbor which — across the full spectrum from pure DES
    to dilute aqueous mixtures, making it impossible to detect the sharp regime change at 15w.
  span: s:004
- approach: Bulk physicochemical property trends (melting point, viscosity)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Macroscopic measurements suggested an upper hydration limit existed but could not pinpoint
    the nanostructural transition point, because bulk properties confound gradual weakening of DES structure
    with a sharp regime change from water-in-DES to DES-in-water.
  span: s:004
- approach: Assuming linear (Raoult-like) degradation of DES properties with water content
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Ideal entropic dissolution predicts smooth, monotonic property changes with composition,
    but the actual system exhibits non-linear resistance to hydration followed by a sharp discontinuity
    at 15w — a regime breakdown that linear models cannot capture.
  span: s:010
operator_interface:
  requires:
  - A multi-component system whose constituents can be isotopically labelled to produce independent contrast
    variations
  - A structural-refinement engine capable of fitting atomistic models to ensemble-averaged scattering
    data
  - A composition axis spanning the hypothesized transition regime with sufficient sampling density
  produces:
  - Site-specific coordination numbers as a function of composition, revealing discrete regime boundaries
    (discontinuities) rather than continuous degradation
  - Partial radial distribution functions that distinguish intact-network, solvent-separated, and fully-dissolved
    structural phases
  conflicts_with:
  - Systems lacking isotopic contrast (all constituents identical scattering length) cannot be resolved
    by this multi-contrast approach
  - Systems where the transition is continuous (second-order) rather than discontinuous will not yield
    a sharp regime boundary from coordination-number jumps
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a multi-component interacting system into pairwise coordination channels,
    probe each channel independently via N distinct contrast variations, and track coordination numbers
    across a composition sweep to detect discrete structural-regime transitions that are invisible to
    any single bulk observable.

    '
  before_state: 'A multi-component system whose nanostructural organization (which species neighbors which)
    is unknown and whose bulk properties vary smoothly with composition, making it impossible to distinguish
    gradual weakening from a sharp regime change.

    '
  obstacle: 'Bulk physicochemical measurements (viscosity, melting point, conductivity) vary continuously
    with composition and cannot resolve whether the underlying intermolecular network undergoes a discontinuous
    structural transition or merely degrades gradually; single-probe spectroscopic methods cover too narrow
    a compositional range to detect regime boundaries.

    '
  transformation: '(1) Construct N independent contrast variants of the same composition series by isotopic
    substitution, each variant weighting a different subset of pairwise interactions. (2) Measure ensemble-averaged
    scattering for each variant. (3) Fit atomistic models via empirical potential structure refinement
    to extract pairwise coordination numbers for every species pair. (4) Plot each coordination number
    versus composition and identify discontinuities (abrupt jumps or drops) that mark structural-regime
    boundaries.

    '
  invariant_exploited: 'The pairwise-decomposition invariance of scattering: each isotope contrast isolates
    a linear combination of pairwise correlation functions, so varying the contrast across N samples yields
    an overdetermined system that can be inverted to recover individual pairwise channels — a tomographic
    separation of intermolecular interactions.

    '
  cost_paid: 'N distinct sample preparations per composition (isotopic variants multiply experimental
    cost by N); reliance on empirical potentials in the refinement step introduces model-dependence; the
    method resolves only ensemble-averaged structure and cannot detect transient or metastable intermediate
    states.

    '
  preconditions:
  - Constituents must be distinguishable by at least two isotopic contrasts (H/D or equivalent) to enable
    pairwise decomposition
  - The composition sweep must densely sample the hypothesized transition region to resolve discontinuities
  - An empirical or ab-initio potential model must exist that can generate atomistic configurations consistent
    with scattering data
  failure_modes:
  - If all constituents have identical scattering lengths (no isotopic contrast), the pairwise decomposition
    is underdetermined and coordination numbers cannot be uniquely extracted
  - If the structural transition is continuous (second-order), coordination numbers change smoothly and
    no sharp regime boundary is detectable, requiring complementary order-parameter analysis
  - If the empirical potential used in refinement is inadequate for the chemistry (e.g., missing charge-transfer
    or many-body effects), the refined model may reproduce scattering data while yielding incorrect coordination
    numbers
sources:
- id: PMC-5596335
  title: 'The Effect of Water upon Deep Eutectic Solvent Nanostructure: An Unusual Transition from Ionic
    Mixture to Aqueous Solution'
  url: https://doi.org/10.1002/anie.201702486
solves:
- P-the-effect-of-water-upon-deep-eutectic-solvent-nanostruc
uses:
- multi-contrast-isotope-substitution
- empirical-potential-structure-refinement
- coordination-number-tracking-across-composition
breaks_obstacle:
- nanostructural-transition-invisible-to-bulk-properties
- limited-compositional-range-of-probe-technique
depends_on: []
combines_with:
- ARXIV-2506.12448
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 67.47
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
    exec_on: eng-13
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
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Deep eutectic solvents retain their nanostructure up to remarkably high water content (ca. 42 wt % H₂O) because solvophobic sequestration of water into nanostructured domains around cholinium cations protects the DES network, until a sharp discontinuity at 51 wt %/83 mol % H₂O flips the system into a simple aqueous solution of DES components [s:002].
- **The Trick:** Use neutron total scattering with five H/D isotope contrasts and empirical potential structure refinement (EPSR) to track intermolecular coordination numbers across a wide hydration range, revealing two distinct discontinuities — one at 1w (latent water) and a critical structural transition at 15w — that separate three regimes: intact DES, solvent-separated ionic clusters, and aqueous solution [s:005][s:008][s:011].
- **Counterfactual:** Without resolving nanostructure at the intermolecular level, one would assume DES properties degrade linearly with water content (Raoult's ideal entropic dissolution), missing the non-linear resistance to hydration and the sharp phase-like transition at 15w [s:010][s:014].

## 1. What Was the Problem?
Deep eutectic solvents are strongly water-miscible and hygroscopic, making latent absorbed water unavoidable and impactful on physicochemical properties like melting point [s:004]. Researchers increasingly exploit DES/water mixtures to lower viscosity, but it was unknown how far such mixtures can be hydrated before they cease to be DESs on a nanostructural level [s:004]. Only a limited compositional range had been probed experimentally in detail by NMR spectroscopy [s:004]. The fundamental question was whether hydrated DES mixtures resemble ionic liquids, ionic mixtures, or merely solutions of ions — a classification problem that remained one of the most significant unanswered questions in the field [s:004]. Without knowing the hydration threshold, researchers risked poor reproducibility and mischaracterization of DES/water systems as still being "DES" when they were actually aqueous solutions [s:004][s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior characterization relied on NMR spectroscopy, which probes only a limited compositional range and cannot resolve intermolecular-level nanostructure across a wide hydration gradient [s:004]. Bulk physicochemical property trends (melting point, viscosity) suggested an upper hydration limit existed, but these macroscopic measurements could not pinpoint the nanostructural transition point [s:004]. The key bottleneck was the absence of a technique capable of resolving atomistic coordination environments — specifically, which molecules neighbor which — across the full spectrum from pure DES to dilute aqueous mixtures [s:005]. Without intermolecular coordination numbers as a function of hydration, it was impossible to distinguish between gradual weakening of DES structure and a sharp regime change from "water-in-DES" to "DES-in-water" [s:011]. The solvophobic sequestration mechanism that protects DES nanostructure at intermediate hydration levels was invisible to bulk-property measurements alone [s:010][s:014].

## 3. What Solution Worked
The authors employed neutron total scattering on a series of choline chloride/urea/water (reline) mixtures spanning DES/water molar ratios from 1w to 30w, using five H/D isotope contrasts per composition to extract site-specific structural information [s:005]. Atomistic models were resolved to the data using empirical potential structure refinement (EPSR), yielding partial radial distribution functions (pRDFs) and coordination numbers (N_coord) for every molecular pair [s:005][s:008]. This approach revealed that DES nanostructure is retained to remarkably high water content (ca. 42 wt % H₂O) due to solvophobic sequestration of water into domains around cholinium cations [s:002]. At 15w (83 mol %, 51 wt % H₂O), a second discontinuity marks the transition from a "water-in-DES" to a "DES-in-water" regime, above which the system is best described as an aqueous solution of DES components [s:011][s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Pure deuterated reline shows two primary scattering features at Q = 1.45 and 2.15 Å⁻¹, corresponding to a major intermolecular interaction length of 4.3 Å [s:006].
2. Adding 1 molar equivalent of water causes a discontinuity: all DES interactions weaken except choline–urea hydrogen-bonding (OH⋯NH₂), which strengthens — explaining why DES-1w does not show the anticipated viscosity reduction [s:008].
3. Between 1w and 10w, DES–DES interactions weaken systematically but non-linearly, retaining on average 50 % of the pure DES nature at 10w (77 mol % water) [s:010].
4. Choline–water coordination increases super-stoichiometrically, driven by strong hydration preference relatable to aqueous solvation of ammonium salts — this solvophobic sequestration protects the DES nanostructure [s:010][s:014].
5. At 15w (83 mol %, 51 wt % H₂O), a second discontinuity occurs: choline–water N_coord falls from 15 to 10, while choline–choline N_coord rises from 2.5 to 4.4 [s:011].
6. Above 15w, water–water N_coord plateaus at the value of pure water, and DES–DES interactions continue weakening while DES–water correlations intensify — the system is now an aqueous solution [s:011][s:014].
7. Spatial density function (SDF) plots confirm that even at high hydration, preferred orientations of urea and chloride around choline are retained, but at 15w the close-range choline–water and urea–water interactions dominate and diminish choline–urea interaction [s:012].

## 5. Concrete Walkthrough / Core Equation
The key quantitative relationship is the non-linear retention of DES nanostructure versus water fraction. The paper reports that at 10w (77 mol % water), on average 50 % of the pure DES nature remains, while at 15w (83 mol % water) a sharp transition occurs [s:010][s:011]. We can model the choline–choline coordination number jump at the transition: it rises from 2.5 to 4.4, a factor of 1.76× [s:011]. Simultaneously, choline–water coordination drops from 15 to 10, a factor of 0.67× [s:011]. The ratio of these changes quantifies the regime shift. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Coordination numbers at 15w transition from paper [s:011]
choline_water_before = 15   # N_coord at 10w
choline_water_after = 10    # N_coord at 15w
choline_choline_before = 2.5  # N_coord at 10w
choline_choline_after = 4.4   # N_coord at 15w

# Compute fold-changes at the transition
cw_ratio = choline_water_after / choline_water_before   # should be 10/15 = 2/3
cc_ratio = choline_choline_after / choline_choline_before  # should be 4.4/2.5 = 1.76

# Verify exact values from the paper
assert np.isclose(cw_ratio, 2/3), f"choline-water ratio should be 2/3, got {cw_ratio}"
assert np.isclose(cc_ratio, 1.76), f"choline-choline ratio should be 1.76, got {cc_ratio}"

# Verify the discontinuity magnitude: choline-choline jump exceeds choline-water drop
assert cc_ratio > 1.0 and cw_ratio < 1.0, "Transition must show choline-choline increase and choline-water decrease"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The neutron total scattering data were validated by EPSR models that equilibrated closely to experimental data, with compositional purity confirmed to ≤0.4 mol % absorbed atmospheric H₂O by contrasting calculated and measured neutron differential scattering cross-sections [s:017]. The absence of small-angle scattering (Q = 0.01–0.5 Å⁻¹) confirms these mixtures are not classically phase-separated, ruling out macroscopic demixing as an explanation [s:006]. The transition point at 15w correlates with trends in physical properties of cholinium DES systems, providing independent corroboration [s:011]. However, the study focuses on a single DES system (reline: choline chloride/urea), and the exact transition hydration may differ for other DES compositions [s:003]. The mechanism — solvophobic sequestration around cholinium cations — is specific to systems where the cation has strong hydration preference; DESs without such cations may not exhibit the same protective nanostructure retention [s:010][s:014]. Above 15w, some DES–DES bonding persists, but the proportion is so low relative to water–water pRDFs that characterizing these systems as DESs is inappropriate [s:014].
