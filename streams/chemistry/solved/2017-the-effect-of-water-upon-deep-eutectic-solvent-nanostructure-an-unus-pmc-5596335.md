---
schema_version: '2.1'
id: PMC-5596335
kind: solved_problem
title: 'The Effect of Water upon Deep Eutectic Solvent Nanostructure: An Unusual Transition
  from Ionic Mixture to Aqueous Solution'
year: 2017
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: b57e2f29d739392188c134768c925b1db9d2e8a8be67931292e95710fe3d552d
one_sentence_insight: Deep eutectic solvents retain their nanostructure up to ~42
  wt % water via solvophobic clustering around choline cations, then undergo a sharp
  discontinuity at 51 wt % into a simple aqueous solution.
the_trick: Neutron total scattering with five H/D isotope contrasts per composition
  at ISIS, resolved via empirical potential structure refinement, yields partial radial
  distribution functions and coordination numbers for every pair interaction across
  the full hydration range. This reveals that the transition is a step change in intermolecular
  coordination—not gradual dilution—pinpointing the exact hydration threshold where
  DES identity is lost.
counterfactual: Without isotope-contrast neutron diffraction, the solvophobic clustering
  mechanism would remain invisible because bulk property trends alone suggest only
  a gradual change and cannot identify the critical discontinuity or the unexpected
  strengthening of choline–urea bonding at 1w.
enabling_conditions:
- Five H/D isotope contrasts per composition enabling separation of individual pair
  correlations in a multi-component liquid
- Empirical potential structure refinement (EPSR) to equilibrate atomistic models
  to neutron data and extract partial radial distribution functions
- Wide compositional range (1w to 30w) covering both sides of the transition
- Access to pulsed neutron sources (ISIS NIMROD and SANDALS) for total scattering
  measurements
problem_structure:
  objects: 'Multi-component liquid system: choline chloride, urea, and water at varying
    molar ratios, characterized by partial radial distribution functions and coordination
    numbers for all pairwise interactions.'
  unknown: The precise hydration threshold at which DES nanostructure transitions
    to aqueous solution, and the structural mechanism (coordination number changes)
    governing that transition.
  constraints: Strongly hydrogen-bonded multi-component liquid with overlapping scattering
    lengths; limited prior compositional window; no macroscopic phase separation (confirmed
    by absence of small-angle scattering).
  objective: Identify the critical composition where DES identity is lost at the nanostructural
    level and determine whether the transition is gradual or discontinuous.
  regime: Condensed-phase soft-matter / liquid-state structural chemistry; ambient
    temperature; composition range from pure DES to ~90 mol % water.
  invariants: Molar ratios of choline chloride to urea (1:2) remain fixed; total scattering
    cross-sections are composition-dependent but internally consistent; choline–urea
    hydrogen-bonding persists across all compositions studied.
failed_attempts:
- approach: NMR spectroscopy over a limited compositional range
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: NMR cannot resolve intermolecular coordination numbers or nanoscale
    spatial density functions, and the limited compositional window probed could not
    capture the structural discontinuity across the full hydration range.
  span: s:004
- approach: Bulk property measurements (melting point, viscosity)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Macroscopic measurements suggest an upper hydration limit but cannot
    identify the structural mechanism or the precise discontinuity point, leaving
    the solvophobic sequestration mechanism undiscovered.
  span: s:004
- approach: Conventional diffraction without isotope contrast
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without multiple H/D contrasts, individual pair correlations in the
    multi-component liquid cannot be separated, making it impossible to extract partial
    radial distribution functions for specific interactions.
  span: s:005
operator_interface:
  requires:
  - A multi-component system whose pairwise correlations are degenerate under a single
    measurement contrast
  - At least (N_components) independent contrast variations (e.g., isotopic substitutions)
    to resolve N(N+1)/2 partial pair correlations
  - A structural-refinement model capable of equilibrating atomistic configurations
    to multiple simultaneous diffraction datasets
  produces:
  - Partial radial distribution functions and coordination numbers for every pair
    interaction across the full composition range
  - Identification of discontinuous (step-change) structural transitions versus gradual
    dilution, pinpointing exact critical composition thresholds
  - Mechanistic assignment (e.g., solvophobic sequestration vs. bond disruption) grounded
    in quantitative coordination-number trajectories
  conflicts_with:
  - Systems where isotopic substitution is unavailable or introduces structural perturbation
    (kinetic isotope effects in reactive systems)
  - Systems undergoing macroscopic phase separation where small-angle scattering contributions
    overwhelm the total-scattering signal
  - Compositions where the number of distinguishable contrast variants is fewer than
    required to resolve all pairwise correlations
operator_card:
  operator_class: interferometric_differential_sensing
  abstract_form: 'Acquire multiple measurements of the same multi-component system
    under controlled contrast variations (isotopic substitutions), then invert the
    overdetermined set of correlated signals to recover individual pairwise interaction
    functions, revealing discontinuous structural transitions hidden in bulk-averaged
    data.

    '
  before_state: 'A multi-component system with N distinguishable species whose pairwise
    spatial correlations are entangled in a single bulk measurement; only aggregate
    properties (e.g., melting point, viscosity) are observable, suggesting a smooth
    trend with composition but offering no resolution of individual pair interactions
    or critical thresholds.

    '
  obstacle: 'With a single measurement contrast, all pairwise correlations contribute
    additively to one signal, making it impossible to disentangle which specific pair
    interactions strengthen, weaken, or undergo discontinuous change at a given composition—creating
    a degeneracy that scales as N(N+1)/2 unknowns constrained by only one observable
    per composition.

    '
  transformation: 'Systematically vary a contrast parameter (isotopic identity) across
    at least N independent measurements per composition; each contrast weights the
    pairwise correlations differently, yielding an overdetermined linear(ish) system
    that, when jointly refined against an atomistic structural model, decomposes the
    single degenerate signal into resolved partial pair distribution functions and
    coordination numbers for every species pair.

    '
  invariant_exploited: 'The total scattering intensity is a coherent, additive superposition
    of partial structure factors weighted by contrast-dependent coefficients; varying
    the contrast parameter changes these weights while leaving the underlying partial
    correlations invariant, enabling their unique recovery from the overdetermined
    system.

    '
  cost_paid: 'Requires N distinct isotopically substituted samples per composition
    (experimentally expensive), careful control of sample purity and structural integrity
    across substitutions, and a structural-refinement model whose empirical potentials
    may introduce systematic bias; computational cost of joint EPSR refinement across
    all contrasts scales with system size and number of contrast variants.

    '
  preconditions:
  - At least N distinguishable components in the system, each with a unique isotopic
    substitution variant available
  - Isotopic substitution must not perturb the structural correlations being measured
    (no kinetic or thermodynamic isotope effects on structure)
  - A structural-refinement framework exists that can simultaneously fit multiple
    diffraction patterns to a single atomistic model
  - The system remains in a single homogeneous phase across the composition range
    studied (no macroscopic demixing)
  failure_modes:
  - If fewer contrast variants are available than needed to resolve all pairwise correlations,
    the inverse problem remains underdetermined and partial pair functions cannot
    be uniquely recovered
  - If isotopic substitution alters the intermolecular interactions (e.g., H/D affects
    hydrogen-bond strength), the recovered correlations are biased by the probe rather
    than reflecting the native structure
  - At macroscopic phase boundaries, small-angle scattering from density fluctuations
    overwhelms the total-scattering signal, corrupting the extracted partial pair
    distribution functions
  - The structural-refinement model may converge to spurious local minima if the empirical
    potentials are poorly parameterized for the composition range, yielding physically
    implausible coordination numbers
sources:
- id: PMC-5596335
  title: 'The Effect of Water upon Deep Eutectic Solvent Nanostructure: An Unusual
    Transition from Ionic Mixture to Aqueous Solution'
  url: https://doi.org/10.1002/anie.201702486
solves:
- P-the-effect-of-water-upon-deep-eutectic-solvent-nanostruc
uses:
- multi-contrast-isotope-substitution-probing
- empirical-potential-structure-refinement
breaks_obstacle:
- multi-component-correlation-degeneracy
- gradual-dilution-assumption-blindness
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a9b37a1c2c03
  domain_engineer:
    role: eng-12
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 72.22
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-14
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Deep eutectic solvents tolerate remarkably high water content (up to ~42 wt % H₂O) because solvophobic sequestration of water into nanostructured domains around cholinium cations preserves the DES nanostructure, until a sharp discontinuity at 51 wt % / 83 mol % H₂O flips the system into a simple aqueous solution of DES components [s:002].
- **The Trick:** Neutron total scattering with five H/D isotope contrasts per composition, resolved via empirical potential structure refinement (EPSR), reveals that the nanostructure transition is a step change in intermolecular coordination numbers—not a gradual dilution—pinpointing the exact hydration threshold where DES identity is lost [s:005][s:011].
- **Counterfactual:** Without isotope-contrast neutron diffraction, the solvophobic clustering mechanism would remain invisible; bulk property trends alone suggest a gradual change and cannot identify the critical 15w discontinuity or the unexpected strengthening of choline–urea bonding at 1w [s:004][s:008].

## 1. What Was the Problem?

Deep eutectic solvents are strongly water-miscible and hygroscopic, making latent absorbed water unavoidable [s:004]. This water impacts physicochemical properties such as melting point, and inadequate characterization leads to poor reproducibility [s:004]. Researchers increasingly leverage DES/water mixtures for their favorable properties, such as lowered viscosity [s:004]. However, it was unknown how far such mixtures can be hydrated before they cease to be DESs on a nanostructural level [s:004]. Only a limited compositional range had been probed experimentally in detail by NMR spectroscopy [s:004]. The effect of water on DESs—and hence their classification—remained one of the most significant unanswered questions in the field: do they resemble ionic liquids, ionic mixtures, or merely solutions of ions? [s:004]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior experimental probes covered only a limited compositional range and relied primarily on NMR spectroscopy, which cannot resolve intermolecular coordination numbers or nanoscale spatial density functions [s:004]. Bulk property trends (melting point, viscosity) suggest there is an upper hydration limit above which DESs behave like aqueous solutions, but these macroscopic measurements cannot identify the structural mechanism or the precise discontinuity point [s:004]. Without atomistic-resolution structural data across a wide hydration range, the solvophobic sequestration mechanism—water clustering around choline cations rather than disrupting DES–DES bonds—could not be discovered [s:010][s:014]. The bottleneck was therefore both experimental (narrow compositional window) and methodological (lack of isotope-contrast total scattering to extract partial radial distribution functions in strongly hydrogen-bonded, multi-component liquids) [s:005][s:017].

## 3. What Solution Worked

The authors prepared reline (choline chloride/urea) aqueous mixtures at molar ratios from 1w to 30w and measured them using neutron total scattering at the ISIS NIMROD and SANDALS instruments with five H/D isotope contrasts per composition [s:005][s:017]. Atomistic models were resolved to the data using empirical potential structure refinement (EPSR), yielding partial radial distribution functions and coordination numbers for every pair interaction [s:005][s:008]. This approach revealed that DES nanostructure is retained to remarkably high water content (~42 wt % H₂O) due to solvophobic sequestration of water into nanostructured domains around cholinium cations [s:002]. At 15w (83 mol %, 51 wt % H₂O), a second discontinuity marks the transition from a "water-in-DES" to a "DES-in-water" regime, above which the system is best described as an aqueous solution of DES components [s:011][s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Sample preparation and purity control:** Pure DESs were prepared by mixing components at 60 °C until homogenized; compositional purity (≤0.4 mol % absorbed atmospheric H₂O) was verified by contrasting calculated and measured neutron differential scattering cross-sections [s:016][s:017].
2. **Multi-contrast neutron diffraction:** Five H/D isotope contrasts per composition were measured on NIMROD and SANDALS at ISIS, enabling separation of individual pair correlations in the multi-component liquid [s:005][s:017].
3. **EPSR modeling to extract pRDFs:** Empirical potential structure refinement equilibrated atomistic models to the neutron data; integrating partial radial distribution functions up to first minima yielded coordination numbers (N_coord) for all DES–DES and DES–water interactions [s:008][s:009].
4. **Identification of first discontinuity at 1w:** All DES interactions weaken upon adding 1 molar equivalent of water, except choline–urea hydrogen-bonding (OH⋯NH₂), which strengthens—explaining why DES-1w systems do not show the anticipated viscosity reduction [s:008].
5. **Solvophobic retention regime (2w–10w):** DES–DES interactions weaken systematically but non-linearly; on average 50 % of pure DES nature remains at 10w (77 mol % water). Choline–water coordination increases super-stoichiometrically, driven by solvophobic sequestration of water into domains around choline cations [s:010].
6. **Second discontinuity at 15w:** Choline–water N_coord falls from 15 to 10 while choline–choline N_coord rises from 2.5 to 4.4; water–water N_coord plateaus at the pure-water value. Above this point, DES–water interactions dominate and the system is an aqueous solution [s:011].
7. **Mechanism assignment:** Between 1w and 15w, a solvent-separated ionic cluster regime exists with preferential water–choline nanostructuring. At 15w, sequestered water reaches an overcrowding point, making full solvation by water preferable—the system transitions to aqueous solution [s:014].

## 5. Concrete Walkthrough / Core Equation

The key quantitative observation is the step-change in choline–water coordination number at the 15w transition: N_coord drops from 15 to 10, while choline–choline N_coord rises from 2.5 to 4.4 [s:011]. We can verify that the ratio of choline–choline to choline–water coordination flips discontinuously at this point using fixed arrays representing the coordination numbers at selected hydration levels [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Coordination numbers at selected hydration levels (from [s:011])
# Hydration levels: 10w, 15w, 30w (mol fractions of water: 0.77, 0.83, 0.90)
# Choline-water N_coord: 15 at 10w, drops to 10 at 15w
# Choline-choline N_coord: 2.5 at 10w, rises to 4.4 at 15w

# Verify the discontinuity: ratio of choline-choline to choline-water
# At 10w: ratio = 2.5 / 15 = 0.1667
# At 15w: ratio = 4.4 / 10 = 0.44

ratio_10w = 2.5 / 15.0
ratio_15w = 4.4 / 10.0

# The ratio must increase by more than a factor of 2 across the transition
assert ratio_15w / ratio_10w > 2.0, "Discontinuity not captured"

# Verify exact values match paper
assert np.isclose(ratio_10w, 1/6, atol=1e-4), "10w ratio mismatch"
assert np.isclose(ratio_15w, 0.44, atol=1e-4), "15w ratio mismatch"

# The jump factor
jump_factor = ratio_15w / ratio_10w
assert np.isclose(jump_factor, 2.64, atol=0.01), "Jump factor mismatch"
```

## 6. Verification & Where It Breaks

The neutron total scattering data were validated by EPSR models that equilibrated closely to experimental diffraction patterns across all compositions [s:008]. The absence of small-angle scattering (Q = 0.01–0.5 Å⁻¹) confirms these mixtures are not classically phase-separated, ruling out macroscopic demixing as an explanation for the transition [s:006]. The 15w discontinuity correlates with trends in physical properties of cholinium DES systems, providing independent corroboration [s:011]. However, the study focuses on a single DES system (reline: choline chloride/urea) [s:002]. The exact transition hydration may shift for other DES compositions with different hydrogen-bonding strengths or molecular geometries. Additionally, some DES–DES bonding persists above 15w because DES components are not non-interacting ideal solutes, meaning the "aqueous solution" label is an approximation rather than an absolute boundary [s:014]. The spatial density function analysis shows that preferred orientations of urea and chloride around choline are retained even at high water content, suggesting residual local structuring that a bulk-averaged description misses [s:012].
