---
schema_version: '2.1'
id: ARXIV-2008.07521
kind: solved_problem
title: Surface Conductivity in Antiferromagnetic Semiconductor CrSb$_2$
year: 2020
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: ddf32c72c923e807c02ccd35cb5c5c5510e529682642c84cfea789f44bbb1bcb
one_sentence_insight: CrSb₂ hosts temperature-independent metallic surface states
  that dominate thin-crystal conduction despite being topologically trivial with no
  band inversion.
the_trick: Systematically polish single crystals to a controlled thickness series
  and decompose measured resistance into parallel bulk and surface conductance channels
  using a two-channel model, revealing a thickness-independent surface contribution
  that grows relative to the exponentially freezing-out bulk as samples thin. Cross-validate
  the extracted surface carrier density against ARPES and DFT slab calculations to
  confirm the states are real, metallic, and topologically trivial.
counterfactual: Without thickness-dependent transport measured alongside ARPES, the
  surface states would remain buried beneath the bulk semiconducting signal, as happened
  in FeSi where transport detected conducting states but ARPES failed to identify
  them. A single thick crystal shows only one-band behavior, masking the two-carrier
  physics entirely.
enabling_conditions:
- Controlled thickness-series polishing of single crystals enabling geometry-dependent
  conductance decomposition
- Simultaneous availability of four-probe transport, ARPES, and Hall-effect measurements
  on the same material system
- Bulk gap large enough (~101.9 meV) for exponential freeze-out to cleanly separate
  surface from bulk channels below ~15 K
- Spin-orbit-coupled DFT slab calculations capable of resolving surface-projected
  states inside the bulk gap
problem_structure:
  objects: Single-crystal samples of an antiferromagnetic narrow-gap semiconductor
    polished to varying thicknesses; parallel bulk and surface conductance channels;
    bulk energy gap Δ ≈ 101.9 meV; thermally activated bulk carrier density; temperature-independent
    surface carrier density; ARPES spectral function; Hall resistivity tensor.
  unknown: The relative magnitude and geometric scaling of surface versus bulk conductance
    as a function of temperature and sample thickness, and whether the conducting
    surface states are topological or trivial in origin.
  constraints: Total conductance must decompose as G = G_S + G_B with G_S temperature-independent
    and G_B thermally activated as exp(−Δ/k_BT). Contact geometry factors introduce
    multiplicative uncertainty in absolute resistance, requiring normalization. Surface-to-bulk
    ratio must scale with surface-area-to-volume ratio. Bulk gap must be consistent
    across all sample thicknesses.
  objective: Identify and quantify the surface conductance channel, determine its
    geometric scaling law, confirm its metallic character via independent spectroscopic
    probes, and classify its topological nature.
  regime: Narrow-gap antiferromagnetic semiconductor in the low-temperature regime
    (below ~20 K) where bulk carriers freeze out exponentially; thin-crystal transport
    regime where surface-to-volume ratio becomes significant; 3D bulk with 2D surface
    states.
  invariants: Bulk energy gap Δ = 101.9 ± 0.4 meV is invariant across all sample thicknesses
    and crystallographic orientations. Surface carrier concentration N_s = 1.59×10¹⁷
    m⁻² is invariant and cross-validated by Hall and ARPES. Surface states are topologically
    trivial (no band inversion) regardless of surface termination plane.
failed_attempts:
- approach: Resistivity plateau attributed to strong electron-phonon interaction
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: ARPES measurements showed no obvious characteristic of electron-phonon
    coupling in the spectral function, undermining the phonon-based explanation for
    the 50–80 K resistivity plateau and leaving the plateau unexplained.
  span: s:008
- approach: Bulk-only semiconductor transport model applied uniformly across all crystal
    thicknesses
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Bulk-only models could not account for the size-dependent resistivity
    where thicker crystals showed lower non-saturating resistivity while thinner crystals
    exhibited clear plateaus, making it impossible to separate the parallel surface
    conduction channel from the bulk signal.
  span: s:007
- approach: Single-band Hall analysis on thick crystals
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Thick crystals like S1 (450 μm) showed only linear single-band Hall
    behavior, which could not express the two-carrier physics that thinner samples
    revealed, masking the surface channel entirely.
  span: s:013
operator_interface:
  requires:
  - A system whose total response is a superposition of at least two channels with
    distinct temperature or scale dependencies
  - A controlled geometric parameter (e.g., thickness, cross-section) that can be
    varied to shift the relative weight of each channel
  - At least one independent probe that measures a channel-specific observable (e.g.,
    spectral, Hall) to cross-validate fitted parameters
  produces:
  - Decomposed per-channel conductance (or equivalent) as a function of the varied
    control parameter and temperature
  - A confirmed or refuted identification of each channel's physical origin via cross-probe
    consistency
  conflicts_with:
  - Systems where all channels share the same functional temperature dependence, making
    decomposition degenerate
  - Geometries where the control parameter cannot be varied without altering the intrinsic
    channel properties
  - Samples too thick or too thin for any channel to be measurable in the accessible
    parameter range
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a composite observable into parallel additive sub-channels
    by exploiting a controlled geometric scaling parameter and fitting each sub-channel''s
    distinct functional dependence, then cross-validate each sub-channel against an
    independent measurement modality.

    '
  before_state: 'A composite observable (e.g., total resistance) measured on a single-scale
    sample, where multiple sub-channels with different functional dependencies are
    superimposed and indistinguishable in the aggregate signal.

    '
  obstacle: 'The dominant sub-channel''s signal overwhelms or masks the sub-channel
    of interest at the available scale, and geometric contact or boundary factors
    introduce multiplicative uncertainty that prevents direct separation of additive
    contributions.

    '
  transformation: '(1) Systematically vary a geometric control parameter (e.g., thickness)
    across a discrete series of samples to shift the relative weight of each sub-channel.
    (2) Normalize each sample''s response to eliminate multiplicative contact factors.
    (3) Fit the normalized response to a parallel additive model with one term per
    sub-channel, each with a distinct functional form (e.g., temperature-independent
    vs. thermally activated). (4) Verify that fitted sub-channel ratios scale with
    the geometric parameter as predicted by surface-to-volume or interface-to-bulk
    arguments. (5) Cross-validate each sub-channel''s parameters against an independent
    measurement modality sensitive to that sub-channel.

    '
  invariant_exploited: 'Additive separability of parallel channels in conductance
    (G_total = Σ G_i), combined with the geometric scaling law that each channel''s
    contribution scales with a distinct power of the control parameter (e.g., surface
    channel ∝ area, bulk channel ∝ volume), creating a solvable overdetermined system
    when multiple scales are sampled.

    '
  cost_paid: 'Requires a discrete series of samples with controlled geometric variation
    (material loss from polishing or fabrication), assumes each sub-channel has a
    distinct and known functional form, and assumes inter-channel coupling (e.g.,
    interface scattering) is negligible so that parallel additivity holds.

    '
  preconditions:
  - The composite observable must be expressible as a sum of sub-channel contributions
    with distinct functional dependencies on at least one control variable (e.g.,
    temperature, frequency)
  - A geometric or structural control parameter must be available that monotonically
    shifts the relative weight of sub-channels without altering their intrinsic properties
  - Contact or boundary factors must be eliminable by normalization to a reference
    point
  failure_modes:
  - If two sub-channels share the same functional temperature or scale dependence,
    the decomposition becomes degenerate and parameters are unidentifiable
  - If the geometric control parameter cannot be varied (e.g., sample too small to
    thin further, or thinning alters intrinsic channel properties), the scaling test
    cannot discriminate sub-channels
  - If inter-channel coupling (e.g., interface resistance, proximity effect) is significant,
    the parallel-additive assumption breaks and the model systematically misattributes
    conductance
  - If no independent probe exists to cross-validate fitted sub-channel parameters,
    the decomposition remains a fit without physical confirmation and may reflect
    overfitting rather than true sub-channel separation
sources:
- id: ARXIV-2008.07521
  title: Surface Conductivity in Antiferromagnetic Semiconductor CrSb$_2$
  url: https://arxiv.org/abs/2008.07521
solves:
- P-surface-conductivity-in-antiferromagnetic-semiconductor-
uses:
- parallel-channel-conductance-decomposition
- thickness-series-normalized-fitting
- surface-to-bulk-ratio-scaling
- cross-probe-carrier-density-validation
breaks_obstacle:
- bulk-signal-masking-of-parallel-channel
- contact-geometry-uncertainty-in-resistance
- single-band-aliasing-in-thick-samples
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 63.46
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-18
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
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
- **One-Sentence Insight:** CrSb₂, an antiferromagnetic narrow-gap semiconductor, hosts temperature-independent metallic surface states that dominate electrical conduction in thin crystals, despite being topologically trivial with no band inversion [s:002].
- **The Trick:** Systematically polish single crystals to varying thicknesses and decompose the measured resistance into parallel bulk and surface conductance channels using a two-channel model, revealing a thickness-independent surface contribution that grows relative to the bulk as samples thin [s:009][s:011].
- **Counterfactual:** Without thickness-dependent transport and ARPES simultaneously, the surface states would remain hidden beneath the bulk semiconducting signal, as happened in FeSi where transport saw conducting states but ARPES failed to detect them [s:022].

## 1. What Was the Problem?
CrSb₂ is an antiferromagnetic narrow-gap semiconductor with a bulk energy gap of approximately 101.9 meV, and its resistivity drops below 20 K in a non-monotonic way that defies simple bulk semiconductor behavior [s:007][s:011]. The central puzzle was whether additional conducting channels beyond the bulk exist, and if so, whether they are topological surface states analogous to those in topological Kondo insulators like SmB₆ [s:003][s:004]. Prior work on the isostructural compound FeSb₂ had raised questions about surface conduction and Kondo insulator physics, but CrSb₂'s distinct antiferromagnetic order below T_N = 273 K demanded its own investigation [s:004]. The challenge was to disentangle bulk from surface contributions in a material where both channels conduct in parallel and where geometric contact factors introduced uncertainty [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The resistivity plateau observed between 50–80 K in CrSb₂ had previously been attributed to strong electron-phonon interaction [s:008]. However, ARPES measurements showed no obvious characteristic of electron-phonon coupling, undermining that explanation [s:012]. The real bottleneck was that bulk-only models could not account for the size-dependent resistivity: thicker crystals showed lower resistivity that did not saturate, while thinner crystals exhibited clear plateaus [s:007]. Without a framework to separate parallel conduction channels, the surface contribution remained buried in the bulk signal. Additionally, thick crystals like S1 (450 μm) showed only single-band Hall behavior, masking the two-carrier physics that thinner samples revealed [s:013][s:014].

## 3. What Solution Worked
The authors employed a parallel two-channel conductance model where total conductance G = G_S + G_B, with G_S being a temperature-independent surface contribution and G_B a thermally activated bulk contribution proportional to exp(Δ/2k_BT) [s:009]. By normalizing resistance curves to eliminate contact geometry uncertainty and fitting across multiple crystal thicknesses, they extracted a size-independent bulk gap of 101.9 ± 0.4 meV and a surface conductance ratio that scaled quadratically with cross-section for b-axis current and linearly with thickness for c-axis current [s:011]. ARPES confirmed a 2D electron-like pocket along Γ-Z absent from bulk band structure calculations, with effective mass 2.18m_e, carrier density 1.59×10¹⁷ m⁻², and Fermi velocity 2.84×10⁵ m/s [s:012]. DFT slab calculations with spin-orbit coupling reproduced metallic surface states inside the bulk gap, dominated by surface Cr 3d orbitals, confirming they are topologically trivial [s:024][s:026].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Thickness-series transport:** Single crystals were polished in controlled steps (B1–B5 along b-axis, C1–C4 along c-axis), and resistivity was measured by four-probe method, revealing that ρ(T) increased with size reduction below 20 K but showed no monotonic increase at lower temperatures [s:007].
2. **Normalized resistance fitting:** Resistance was normalized to R(T₀) to eliminate contact geometry factors, then fit to the two-channel model r = [r_S]⁻¹ + [r_B·exp(Δ/k_BT)]⁻¹, yielding a consistent bulk gap of 101.9 ± 0.4 meV across all thicknesses [s:009][s:010][s:011].
3. **Surface-to-bulk ratio scaling:** The fitted G_S/G ratio showed quadratic dependence on cross-section for b-axis and linear for c-axis, confirming surface conduction scales with surface-area-to-volume ratio [s:011].
4. **ARPES confirmation:** Angle-resolved photoemission on in-situ cleaved crystals revealed a 2D electron pocket along Γ-Z inside the bulk gap, absent in bulk band structure calculations, with effective mass 2.18m_e [s:012].
5. **Hall effect two-band crossover:** Hall resistivity transitioned from linear one-band behavior in thick S1 (450 μm) to two-band behavior in thinner S2 (345 μm) and S3 (156 μm), with fitted surface carrier concentration N_s = 1.59×10¹⁷ m⁻² matching ARPES [s:013][s:016].
6. **Low-temperature conductivity decomposition:** Below 20 K, a two-band conductivity model with Matthiessen's rule for surface mobility showed surface conductivity exceeding bulk conductivity below ~15 K crossover, explaining the resistivity plateau [s:020][s:021].
7. **DFT slab verification:** Spin-orbit-coupled slab calculations for ac, ab, and bc planes all showed metallic surface states inside the bulk gap, dominantly from surface Cr 3d orbitals, with no band inversion confirming trivial topology [s:024][s:026].

## 5. Concrete Walkthrough / Core Equation
Consider the two-channel conductance model: total conductance G = G_S + G_B, where G_S is temperature-independent and G_B = G_B₀·exp(−Δ/k_BT) [s:009]. The normalized resistance ratio is r = [r_S]⁻¹ + [r_B·exp(Δ/k_BT)]⁻¹ [s:010]. Let us construct a toy example: suppose Δ = 100 meV, and at T₀ = 300 K the surface and bulk resistances are equal (r_S = r_B = 0.5). We can verify that the model correctly predicts the crossover behavior where surface conductance dominates at low temperature. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

k_B = 8.617e-5  # eV/K
delta = 0.100   # 100 meV in eV
T0 = 300.0      # K

def surface_fraction(T):
    """Fraction of total conductance from the surface channel at temperature T.
    
    G_total = G_S + G_B(T), where G_S is constant and G_B(T) = G_B0 * exp(-Delta/(k_B*T)).
    Surface fraction = G_S / (G_S + G_B(T)).
    Normalized so that at T0, G_S = G_B (equal contribution).
    """
    # G_B(T)/G_S = exp(-Delta/(k_B*T)) / exp(-Delta/(k_B*T0))
    #            = exp(-Delta/k_B * (1/T - 1/T0))
    ratio = np.exp(-delta / k_B * (1.0 / T - 1.0 / T0))
    return 1.0 / (1.0 + ratio)

# At T0: ratio = exp(0) = 1, so surface fraction = 1/(1+1) = 0.5
assert abs(surface_fraction(T0) - 0.5) < 1e-10, \
    f"At T0 surface fraction should be 0.5, got {surface_fraction(T0)}"

# At high T (e.g., 600 K): bulk is thermally activated and dominates,
# so surface fraction should be < 0.5
assert surface_fraction(600.0) < 0.5, \
    f"Bulk should dominate at high T, got surface fraction {surface_fraction(600.0)}"

# At low T (e.g., 20 K): bulk freezes out exponentially,
# surface channel dominates, so surface fraction should be > 0.9
assert surface_fraction(20.0) > 0.9, \
    f"Surface should dominate at low T, got surface fraction {surface_fraction(20.0)}"

# Verify monotonic INCREASE of surface fraction with DEcreasing temperature.
# As T decreases, surface fraction must increase (bulk freezes out).
temps = np.array([600.0, 400.0, 300.0, 200.0, 100.0, 50.0, 20.0])  # decreasing T
fracs = np.array([surface_fraction(t) for t in temps])
# temps are in DECREASING order, so fracs should be INCREASING
assert np.all(np.diff(fracs) > 0), \
    f"Surface fraction must increase as T decreases; fracs={fracs}"

# Verify the crossover: surface fraction crosses 0.5 exactly at T0
assert abs(surface_fraction(T0) - 0.5) < 1e-10, \
    "Crossover at T0 must be exactly 0.5"
```

The key physics: at high temperature, the bulk channel is thermally activated and dominates; at low temperature, bulk freezes out exponentially and the temperature-independent surface channel takes over, producing the resistivity plateau [s:009][s:021]. [d:toy_check]

## 6. Verification & Where It Breaks
The surface states in CrSb₂ are confirmed by three independent probes: thickness-dependent resistivity showing surface-to-bulk ratio scaling with geometry, ARPES revealing a 2D electron pocket inside the bulk gap, and Hall effect transitioning from one-band to two-band behavior with thinning [s:011][s:012][s:013]. The fitted surface carrier concentration from Hall (1.59×10¹⁷ m⁻²) matches ARPES exactly, providing strong cross-validation [s:016]. However, the surface states are topologically trivial—DFT finds no band inversion, distinguishing CrSb₂ from true topological insulators [s:024][s:026]. The surface mobility (0.11–0.12 m²/Vs) is enhanced over bare electron mass but smaller than canonical topological insulators, and 5–20 times smaller than massive surface states observed in SmB₆ [s:022]. The model assumes atomically flat surface terminations in slab calculations, but real surfaces may be disordered, leading to blurred surface bands as seen in ARPES [s:026]. The crossover temperature (~15 K) below which surface conductivity exceeds bulk conductivity explains the non-monotonic low-temperature resistivity, but the exact crossover depends on sample quality and defect concentration [s:021].
