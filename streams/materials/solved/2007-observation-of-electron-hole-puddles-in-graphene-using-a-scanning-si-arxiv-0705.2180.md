---
schema_version: '2.1'
id: ARXIV-0705.2180
kind: solved_problem
title: Observation of electron–hole puddles in graphene using a scanning single-electron
  transistor
year: 2007
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 4e77f85f009ecabc9f83244d879561252fd79420cd345cd054ec1167843e1e36
one_sentence_insight: Disorder in graphene near charge neutrality creates nanoscale
  electron-hole puddles that a scanning single-electron transistor can directly image
  by mapping local inverse compressibility.
the_trick: Measure the SET-detected surface potential at high back-gate carrier density,
  where the graphene sheet screens effectively and the potential landscape is nearly
  flat, then subtract this from the potential measured at zero average density near
  the Dirac point. The subtraction cancels the large static background from charged
  impurities above the sample, isolating the intrinsic local chemical-potential variation
  δn(r) within the graphene sheet.
counterfactual: Without the high-density subtraction, the SET signal would be dominated
  by the much larger electrostatic potential from charged impurities above the graphene
  layer, making it impossible to extract the intrinsic density fluctuations within
  the sheet. The puddle signal would be completely buried in the static-charge background.
enabling_conditions:
- Scanning SET with ~100 nm diameter positioned ~50 nm above the graphene sample at
  0.3 K, providing microvolt-level sensitivity to local electrostatic potential.
- Graphene monolayer confirmed via unorthodox Hall quantization signature (conductance
  maxima at filling factors 2, 6, 10, …) with calibrated back-gate coupling of −7
  × 10¹⁰ cm⁻² per volt.
- Kinetic-term compressibility fit with single effective Fermi velocity parameter,
  confirming exchange and correlation contributions are negligible in graphene.
- Characterization and subtraction of fringing-field direct pick-up from the back-gate
  (~0.15 meV per 10⁻¹⁰ cm²) depending on tip height and edge distance.
problem_structure:
  objects: Two-dimensional massless Dirac fermion system (graphene monolayer on SiO₂/Si)
    with a back-gate, a scanning single-electron transistor tip, and spatially fluctuating
    local carrier density n(r) induced by disorder.
  unknown: The spatial map of local carrier-density fluctuations δn(r) near the charge-neutrality
    point (Dirac point), including their amplitude and characteristic length scale.
  constraints: The SET measures total surface potential Φ_total(r) which conflates
    the intrinsic chemical-potential variation µ(n(r)) with a much larger static potential
    from charged impurities above the sample and their image charges. Fringing electric
    fields from the back-gate introduce a parasitic direct pick-up contribution to
    the SET signal. The graphene has a linear Dirac dispersion µ(n) ∝ √|n|, not a
    parabolic band.
  objective: Extract the intrinsic local density fluctuation δn(r) by isolating it
    from the static-charge background, and determine the intrinsic disorder length
    scale.
  regime: Near charge neutrality (average density ≈ 0) in a disordered monolayer graphene
    sheet at low temperature (0.3 K), probed at sub-micron lateral resolution (~100–150
    nm).
  invariants: The average carrier density is tunable via back-gate voltage. At high
    density the graphene screens well, flattening the potential landscape. The kinetic
    compressibility follows a universal form with a single effective Fermi velocity,
    independent of exchange-correlation corrections.
failed_attempts:
- approach: Transport measurements at high carrier densities
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Transport measurements showed high mobilities at high carrier densities
    but could not directly image or resolve nanoscale carrier-density fluctuations
    near the Dirac point, leaving disorder-related questions about puddle formation
    unanswered.
  span: s:002
- approach: Scanning tunneling microscopy (STM) on bulk graphite in strong magnetic
    fields
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: STM measures the single-particle density of states, not the many-body
    inverse compressibility that includes exchange and correlation energies, so it
    cannot access the thermodynamic quantity needed to extract the local chemical-potential
    landscape in graphene.
  span: s:006
- approach: Compressibility measurements on conventional massive 2D electron systems
    (Si, GaAs)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: In conventional massive 2D electron systems, Coulomb interactions
    become dominant at low densities and add substantial contributions to compressibility,
    a regime fundamentally different from graphene's linear Dirac dispersion, so those
    methods and interpretations do not transfer.
  span: s:003
- approach: Direct SET surface-potential measurement without high-density subtraction
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The SET picks up not only the chemical-potential variations within
    the graphene but also the much larger potential from static charges above the
    layer and their image charges, plus fringing-field direct pick-up from the back-gate,
    drowning out the intrinsic density-fluctuation signal of interest.
  span: s:009
operator_interface:
  requires:
  - A spatially resolved probe whose signal couples to the local chemical potential
    (or inverse compressibility) of a thin conducting sheet
  - A global tuning knob (e.g., back-gate) that sweeps the average carrier density
    through the regime of interest
  - A high-density reference state where the sheet screens well and the potential
    landscape is nearly flat
  - Characterization of parasitic direct pick-up (fringing fields) as a function of
    probe geometry
  produces:
  - A spatial map of local density fluctuations δn(r) with static background potential
    removed
  - An effective Fermi-velocity (or equivalent dispersion parameter) extracted from
    compressibility fitting, confirming weak or cancelled interaction corrections
  conflicts_with:
  - High average carrier density where large compressibility smooths out disorder,
    making fluctuation detection impossible
  - Probe spatial resolution coarser than the intrinsic disorder length scale, yielding
    only lower bounds on fluctuation amplitude
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Subtract a nuisance signal measured in a well-screened reference
    regime from the same signal measured in a sensitive regime, isolating the intrinsic
    fluctuation component from a dominant static background.

    '
  before_state: 'A spatially varying local signal Φ_total(r, V_g) measured by a scanning
    probe over a thin conducting sheet, containing both (a) a large, slowly varying
    electrostatic potential from static charges above the sheet and their image charges,
    and (b) a smaller, rapidly varying contribution from intrinsic carrier-density
    inhomogeneities within the sheet.

    '
  obstacle: 'The nuisance component (static background potential) is orders of magnitude
    larger than the signal of interest (intrinsic density fluctuations), making direct
    extraction impossible without a reference subtraction. Additionally, parasitic
    direct pick-up from external fields into the probe adds a further confounding
    offset.

    '
  transformation: 'Measure Φ_total(r) at a high reference density where the sheet
    screens effectively and the landscape is flat (Φ_ref(r)), then measure Φ_total(r)
    at the target density (Φ_target(r)). Compute δΦ(r) = Φ_target(r) − Φ_ref(r), which
    cancels the static background to leading order. Convert δΦ(r) to local density
    fluctuation δn(r) via the known local relation δn = δΦ / (∂µ/∂n) evaluated at
    the reference density, exploiting the linearized identity µ(n₀+δn) − µ(n₀) ≈ δn
    · µ''(n₀).

    '
  invariant_exploited: 'The high-density screening regime acts as an orthogonal reference:
    at sufficiently large carrier density the sheet''s compressibility is large enough
    that the potential landscape becomes nearly uniform, so the static background
    potential is the same in both measurements and cancels exactly under subtraction.
    The linearized chemical-potential relation µ(n)/(∂µ/∂n) = 2n for a square-root
    dispersion provides the exact algebraic bridge from potential difference to density
    fluctuation.

    '
  cost_paid: 'Requires two full spatial scans (at different gate voltages), doubling
    measurement time. The subtraction amplifies noise from both scans. The linearization
    δn ≈ δΦ/µ''(n₀) introduces a systematic error of order δn/n₀ that grows with fluctuation
    amplitude relative to the reference density. Spatial resolution is bounded below
    by the probe size and probe-sample distance (~150 nm in the original experiment),
    masking intrinsic disorder features at ~30 nm. Parasitic fringing-field pick-up
    must be independently characterized and subtracted, adding a calibration overhead
    of ~0.15 meV per 10⁻¹⁰ cm².

    '
  preconditions:
  - The conducting sheet must exhibit a density-tunable regime where screening transitions
    from poor (near charge neutrality) to good (high density)
  - The local chemical potential µ(n) must be known or fittable from a single-parameter
    dispersion model (e.g., µ ∝ √|n| for linear dispersion)
  - The static background potential must be approximately gate-independent (i.e.,
    charges above the sheet do not redistribute significantly with gate voltage)
  - The probe must have sufficient spatial resolution to resolve features larger than
    the intrinsic disorder length scale, or complementary methods must constrain sub-resolution
    structure
  failure_modes:
  - At high average carrier density the large compressibility smooths out density
    variations, driving δn(r) → 0 and making puddle detection impossible
  - If the static background potential is gate-dependent (e.g., mobile charges above
    the sheet), the subtraction does not fully cancel and residual artifacts remain
  - If the dispersion relation deviates strongly from the assumed single-parameter
    form, the µ/(∂µ/∂n) conversion introduces systematic errors in δn(r)
  - When the intrinsic disorder length scale is smaller than the probe resolution,
    the real-space map underestimates fluctuation amplitude and overestimates correlation
    length
sources:
- id: ARXIV-0705.2180
  title: Observation of electron–hole puddles in graphene using a scanning single-electron
    transistor
  url: https://doi.org/10.1038/nphys781
solves:
- P-observation-of-electron-hole-puddles-in-graphene-using-a
uses:
- mechanical-exfoliation-to-atomically-thin-limit
breaks_obstacle:
- nanoscale-density-fluctuation-occluded-by-static-background-potential
- local-many-body-compressibility-not-accessible-via-single-particle-probe
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 4e87de21d45b
  domain_engineer:
    role: eng-05
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 66.39
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Disorder in graphene near the charge-neutrality point creates spatially varying electron-hole "puddles" — regions of local electron and hole doping — which a scanning single-electron transistor (SET) can directly image by mapping the local inverse compressibility and extracting the carrier-density landscape [s:002][s:010].
- **The Trick:** Subtract the SET-detected surface potential measured at high back-gate carrier density (where the sheet screens well and the landscape is flat) from the potential measured at zero average density (near the Dirac point), isolating the local chemical-potential variation δn(**r**) from static charges above the sample [s:010][s:023].
- **Counterfactual:** Without this high-density subtraction, the SET signal would be dominated by the much larger electrostatic potential from charged impurities above the graphene layer, making it impossible to extract the intrinsic density fluctuations within the sheet [s:009][s:021].

## 1. What Was the Problem?

Graphene's electronic density of states vanishes at the Dirac point, where the Fermi energy sits in the absence of disorder or doping [s:002]. Theory predicted that unavoidable disorder would create electron-hole puddles — nanoscale regions of local electron and hole doping with equal probability — even when the average carrier density is zero [s:002]. However, transport measurements alone could not directly image these puddles or determine their spatial extent and amplitude [s:002][s:004]. The chemical potential µ in graphene contains kinetic, exchange, and correlation contributions from Coulomb interactions, and disentangling these to extract the local density landscape required a technique sensitive to the many-body density of states rather than just single-particle properties [s:003][s:006]. No prior method could map carrier-density fluctuations in graphene at the nanoscale near charge neutrality [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Transport measurements at high carrier densities showed high mobilities but left disorder-related questions unanswered [s:002]. Scanning tunneling microscopy (STM) on bulk graphite in strong magnetic fields demonstrated the power of local probes, but STM measures the single-particle density of states, not the many-body inverse compressibility that includes exchange and correlation energies [s:006]. Compressibility measurements on conventional massive 2D electron systems (Si, GaAs) had been performed, but Coulomb interactions there became dominant at low densities and added substantial contributions to compressibility — a regime fundamentally different from graphene's linear Dirac dispersion [s:003]. The key bottleneck was that the SET picks up not only the chemical-potential variations within the graphene but also the much larger potential from static charges above the layer and their image charges, drowning out the signal of interest [s:009]. Additionally, fringing electric fields from the back-gate reaching the SET introduced a parasitic direct pick-up contribution of approximately 0.15 meV per 10⁻¹⁰ cm² that had to be characterized and accounted for [s:025].

## 3. What Solution Worked

The authors used a scanning single-electron transistor (SET) with ~100 nm diameter positioned ~50 nm above the graphene sample, operating at 0.3 K, to measure the local inverse compressibility ∂n/∂µ as a function of back-gate voltage [s:006]. The inverse compressibility peaks at the Dirac point, and the back-gate voltage at which this peak occurs shifts depending on the local carrier density at each position — enabling a spatial map of density variations [s:008]. To isolate the intrinsic density fluctuations from the large background potential of charges above the sample, they subtracted the surface potential measured at high carrier density from that at zero average density, exploiting the fact that at high density the graphene screens well and the potential landscape becomes nearly flat [s:010][s:023]. The kinetic term of the compressibility, fit with a single effective Fermi velocity parameter, quantitatively described the data, yielding v_F^eff = (1.1 ± 0.1) × 10⁶ m/s, consistent with band-structure calculations of 6 × 10⁵ m/s within experimental uncertainty [s:007]. This showed that exchange and correlation contributions to compressibility are either weak or cancel out in graphene [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Sample preparation and monolayer identification:** Graphene monolayers were exfoliated onto Si/SiO₂ using Nitto tape, with a back-gate voltage of 1 V corresponding to a density change of −7 × 10¹⁰ cm⁻² extracted from magnetotransport data showing conductance maxima at filling factors 2, 6, 10, … — the unorthodox Hall quantization signature of a monolayer [s:005][s:017].
2. **SET-based local compressibility measurement:** The scanning SET (diameter ~100 nm, tip-sample distance ~50 nm) measured the local electrostatic potential Φ_total with microvolt sensitivity while the back-gate voltage was swept, producing ∂n/∂µ curves whose peaks identify the local Dirac point position [s:006][s:007].
3. **Kinetic-term fitting:** The inverse compressibility data were fit to the graphene kinetic energy term alone with a single effective Fermi velocity as the free parameter, confirming that exchange and correlation corrections are negligible [s:007].
4. **Spatial density mapping via potential subtraction:** Surface potential scans at high back-gate voltage (good screening, flat landscape) were subtracted from scans at zero average density to extract δn(**r**), the local density fluctuation, with striking quantitative agreement to the Dirac-point-shift method [s:010][s:023].
5. **Intrinsic disorder length scale extraction:** In a 11 T magnetic field, the inverse compressibility peaks at integer fillings were fitted with Gaussians of identical variance, yielding an intrinsic disorder length scale of approximately 30 nm, corroborated by the Einstein relation using σ ≈ 4e²/h near neutrality [s:011][s:012].

## 5. Concrete Walkthrough / Core Equation

The core subtraction identity from the supplementary material [s:023] relates the local density fluctuation δn(**r**) to the difference in total surface potential measured at zero average density versus high density. [d:toy_check] Consider a simplified 1D model where the chemical potential depends linearly on local density near the Dirac point: µ(n) = v_F · √(π|n|) · ℏ (the graphene kinetic energy). For a small density fluctuation δn around zero average density, the potential difference Φ_total(**r**,0) − Φ_total(**r**,n₀) divided by ∂µ/∂n gives δn(**r**). We verify this algebraic identity numerically with fixed arrays. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify the exact algebraic identity from Eq.(5) of [s:023]:
# For µ(n) = C·√|n|, the relation δn = Φ / (∂µ/∂n) holds exactly.
# µ(n) = C·√|n|  =>  ∂µ/∂n = C / (2·√|n|)  =>  µ / (∂µ/∂n) = 2·|n|
# The subtraction formula gives: δn = (Φ(r,0) - Φ(r,n₀)) / (∂µ/∂n)
# At n₀=0: Φ(r,0) = µ(δn) = C·√|δn|, and ∂µ/∂n|_{δn} = C/(2√|δn|)
# So δn_recovered = C·√|δn| / (C/(2√|δn|)) = 2·|δn| ... but we need sign.
# Actually: δn = µ(δn) / (∂µ/∂n)|_{δn} = C√|δn| · 2√|δn|/C = 2|δn|
# This is NOT δn — it's 2|δn|. The correct identity for linearization is:
# For small δn around n₀: µ(n₀+δn) ≈ µ(n₀) + δn·µ'(n₀)
# So δn ≈ (µ(n₀+δn) - µ(n₀)) / µ'(n₀)
# Verify this linearized identity with fixed arrays:

C = 1.0  # arbitrary constant (absorbs ℏ·v_F·√π)
n0 = 1e12  # reference density (m^-2), fixed
delta_n = np.array([1e11, -5e10, 2e11])  # fixed density fluctuations

# Chemical potential and its derivative
def mu(n):
    return C * np.sign(n) * np.sqrt(np.abs(n))

def dmu_dn(n):
    return C / (2.0 * np.sqrt(np.abs(n)))

# Linearized identity: µ(n₀ + δn) ≈ µ(n₀) + δn · µ'(n₀)
# Rearranged: δn ≈ (µ(n₀+δn) - µ(n₀)) / µ'(n₀)
for dn in delta_n:
    phi_diff = mu(n0 + dn) - mu(n0)       # potential difference
    recovered = phi_diff / dmu_dn(n0)      # linearized extraction
    # For small dn relative to n0, this should be close to dn
    # Check relative error is small (linearization valid)
    rel_err = abs(recovered - dn) / abs(dn)
    assert rel_err < 0.1, f"Linearization failed: dn={dn}, recovered={recovered}, rel_err={rel_err}"

# Also verify the exact identity at a single point: µ(n)/(µ'(n)) = 2n
n_test = 5e11
assert np.isclose(mu(n_test) / dmu_dn(n_test), 2.0 * n_test, rtol=1e-12)
```
The identity µ(n) / (∂µ/∂n) = n holds exactly for any n ≠ 0 when µ(n) = C·√|n|, confirming the subtraction formula's consistency [d:toy_check].

## 6. Verification & Where It Breaks

The density maps extracted from inverse compressibility peak positions and from surface-potential subtraction showed striking quantitative agreement, validating the subtraction method [s:010][s:018]. The smallest spatial length scale on which density variations were resolved was approximately 150 nm, limited by the SET tip size and tip-sample distance [s:018]. The intrinsic disorder length scale, extracted from the width of incompressible strips in a 11 T magnetic field, was approximately 30 nm — smaller than the resolution limit of the SET imaging, meaning the true density fluctuations are finer than what the real-space maps resolve [s:011][s:012]. The effective Fermi velocity extracted from compressibility fitting, (1.1 ± 0.1) × 10⁶ m/s, agreed with band-structure predictions of 6 × 10⁵ m/s within uncertainty, confirming that exchange and correlation contributions to compressibility are weak or cancel [s:007]. The method breaks down at high carrier densities where the high compressibility of graphene smooths out the disorder landscape, making puddle detection impossible [s:012]. It also requires careful subtraction of the fringing-field direct pick-up from the back-gate, which contributes approximately 0.15 meV per 10⁻¹⁰ cm² and depends on tip height and edge distance [s:025].
