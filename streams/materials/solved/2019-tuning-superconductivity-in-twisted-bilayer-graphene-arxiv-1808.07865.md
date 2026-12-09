---
schema_version: '2.1'
id: ARXIV-1808.07865
kind: solved_problem
title: Tuning superconductivity in twisted bilayer graphene
year: 2019
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 00d60b0c1e7c4bf98f08f59e9eb07739e9b953dcdf963a41d4c028aa52e46969
one_sentence_insight: Hydrostatic pressure compresses interlayer spacing in twisted
  bilayer graphene, narrowing the flat-band width independently of twist angle and
  inducing superconductivity at non-magic angles.
the_trick: Apply hydrostatic pressure to reduce interlayer separation, which increases
  interlayer hybridization strength and narrows the flat-band bandwidth without changing
  the twist angle. This decouples bandwidth control from the single geometric knob
  of twist angle, allowing a device fabricated at 1.27° to recover flat-band correlated
  physics at ~1.33 GPa.
counterfactual: Without pressure tuning, correlated phases remain confined to a narrow
  twist-angle window near 1.1°, making it impossible to independently vary interlayer
  coupling or systematically improve device homogeneity by choosing larger moiré periods.
enabling_conditions:
- BN-encapsulated dual-gate device fabricated via tear-and-stack below 180°C to prevent
  Bernal relaxation
- Hydrostatic pressure cell capable of reaching 2.21 GPa uniformly on the device
- Base temperature of 300 mK to resolve superconducting transitions
- Theoretical bandwidth-minimum predictions for 1.27° tBLG providing a target pressure
  window (1.3–1.5 GPa)
problem_structure:
  objects: 'Twisted bilayer graphene moiré superlattice with two independent bandwidth-tuning
    parameters: twist angle (momentum-space Dirac-cone mismatch) and interlayer spacing
    (hybridization strength).'
  unknown: The pressure-dependent bandwidth map W(θ, d) and the resulting correlated
    phase diagram as a function of carrier density, displacement field, and hydrostatic
    pressure.
  constraints: Twist angle is fixed post-fabrication; interlayer spacing is tunable
    only via external pressure; charge inhomogeneity and moiré-period spatial variations
    impose percolation artifacts; displacement field has negligible effect due to
    strong interlayer hybridization.
  objective: Identify the pressure at which flat-band width is minimized for a given
    twist angle, and determine whether superconductivity and correlated insulating
    states emerge as functions of doping and pressure.
  regime: Moiré mini-band regime near charge neutrality in encapsulated dual-gated
    devices at millikelvin temperatures and pressures up to ~2.2 GPa.
  invariants: Moiré superlattice periodicity scales inversely with twist angle; carrier
    density per moiré cell (n_s) is fixed by the superlattice unit-cell area; flux
    quantization in superconducting regions follows Φ₀ = h/2e.
failed_attempts:
- approach: Fabricating devices at twist angles away from 1.1° to explore bandwidth
    dependence
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Devices at non-magic twist angles showed only weakly insulating states
    at commensurate fillings and no superconductivity because the flat band was too
    wide for electron correlations to dominate.
  span: s:019
- approach: Using displacement field to tune interlayer coupling and superconductivity
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The displacement field had little effect on superconductivity due
    to strong interlayer hybridization, removing it as a viable tuning knob for bandwidth
    or coupling strength.
  span: s:012
- approach: Relying on twist angle alone as the bandwidth knob at the magic angle
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Significant charge inhomogeneity and spatial moiré-period variations
    at 1.1° produced percolating superconducting networks with quantum interference
    artifacts that masked the intrinsic phase diagram, making it impossible to disentangle
    disorder effects from intrinsic physics.
  span: s:013
operator_interface:
  requires:
  - A bilayer or multilayer system whose interlayer coupling strength depends on interlayer
    separation distance
  - A tunable external compression parameter (pressure, strain) that varies interlayer
    spacing continuously and independently of the intrinsic geometric mismatch (twist
    angle, lattice mismatch)
  - A correlated electronic phase whose existence is gated by a bandwidth-to-interaction
    ratio crossing a threshold
  produces:
  - Continuously tunable bandwidth narrowing at fixed geometric mismatch, enabling
    access to correlation-driven phases outside the intrinsic parameter window
  - Improved spatial homogeneity when the compression shifts the system to a larger
    moiré period, reducing mesoscopic fluctuations
  conflicts_with:
  - Compression beyond the optimal bandwidth window degrades the correlated phase
    (T_c diminishes past the bandwidth minimum)
  - Systems where interlayer coupling is dominated by rigid covalent bonding insensitive
    to sub-Ångström spacing changes
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'Apply isotropic external compression to reduce the separation between
    two coupled subsystems, thereby increasing their inter-subsystem hybridization
    strength and narrowing the bandwidth of the resulting flat band, decoupling bandwidth
    control from the intrinsic geometric mismatch parameter.

    '
  before_state: 'Two coupled subsystems with a fixed geometric mismatch (angular or
    lattice) that places the hybridized band width above the correlation threshold,
    preventing emergent ordered phases; bandwidth is controllable only through the
    geometric mismatch parameter, which is fixed post-fabrication.

    '
  obstacle: 'The bandwidth of the hybridized flat band depends on two independent
    parameters — geometric mismatch and interlayer coupling strength — but only the
    geometric mismatch was experimentally accessible post-fabrication, confining correlated
    phases to a narrow window of mismatch values and preventing systematic bandwidth
    exploration or homogeneity improvement.

    '
  transformation: 'Apply hydrostatic pressure to uniformly compress the interlayer
    separation, increasing interlayer hopping amplitudes and thereby narrowing the
    flat-band bandwidth at fixed twist angle, until the bandwidth-to-interaction ratio
    crosses the threshold for correlated insulating and superconducting phases.

    '
  invariant_exploited: 'The interlayer hybridization strength scales inversely with
    interlayer distance (exponentially for tunneling through a barrier), providing
    a continuous, independently tunable knob on bandwidth that is orthogonal to the
    geometric mismatch parameter; the two-parameter bandwidth landscape has a minimum
    along the pressure axis at each fixed twist angle.

    '
  cost_paid: 'Requires a pressure cell compatible with electrical transport measurements;
    T_c is non-monotonic in pressure with a narrow optimal window (~1.3–1.5 GPa for
    1.27°); electron-doped superconducting pocket has much lower T_c, limiting exploration;
    pressure medium may introduce non-hydrostatic strain and disorder.

    '
  preconditions:
  - Interlayer coupling must be sensitive to sub-Ångström changes in interlayer separation
    (van der Waals or weakly bonded interfaces)
  - The system must possess a geometric mismatch parameter that sets a moiré or superlattice
    period, producing flat bands via zone folding
  - Device fabrication must tolerate pressures up to ~2 GPa without structural relaxation
    or delamination
  - Base temperature must be low enough to resolve the emergent T_c (typically < 5
    K)
  failure_modes:
  - Over-compression beyond the bandwidth minimum widens the band again or induces
    structural transitions, destroying the correlated phase
  - Non-hydrostatic strain components break rotational symmetry of the moiré pattern,
    introducing anisotropic disorder that masks intrinsic physics
  - If the geometric mismatch is already at the intrinsic optimum, pressure provides
    no additional bandwidth reduction and may only add strain disorder
  - At very large twist angles, the moiré Brillouin zone becomes too large for the
    flat band to remain isolated from remote bands even under compression
sources:
- id: ARXIV-1808.07865
  title: Tuning superconductivity in twisted bilayer graphene
  url: https://doi.org/10.1126/science.aav1910
solves:
- P-tuning-superconductivity-in-twisted-bilayer-graphene
uses:
- hydrostatic-pressure-interlayer-spacing-compression
- flat-band-width-tuning-via-interlayer-hybridization
- fraunhofer-junction-area-extraction
breaks_obstacle:
- twist-angle-only-bandwidth-control
- correlated-phase-narrow-angle-window
- charge-inhomogeneity-percolation-masking
depends_on: []
combines_with:
- ARXIV-2204.09811
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 50.91
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Hydrostatic pressure can compress the interlayer spacing of twisted bilayer graphene at any twist angle, independently of the twist angle itself, to recover the flat-band condition and induce superconductivity even at angles (e.g., 1.27°) where correlated phases are otherwise absent [s:002][s:018].
- **The Trick:** Apply hydrostatic pressure to reduce interlayer separation, thereby increasing interlayer hybridization strength and narrowing the flat-band width, decoupling bandwidth control from the twist angle alone [s:018].
- **Counterfactual:** Without pressure tuning, correlated phases are confined to a narrow twist-angle window near 1.1°, making it impossible to explore bandwidth dependence or improve device homogeneity by reducing the moiré period [s:007][s:038].

## 1. What Was the Problem?
Twisted bilayer graphene at the "magic angle" of ~1.1° hosts isolated flat bands where strong electron correlations produce superconducting and correlated insulating phases [s:004]. However, realizing these phases requires fabricating devices at precisely the right twist angle, and the relationship between twist angle, interlayer coupling, and bandwidth was not experimentally tunable in a single device [s:005]. Prior work had only observed superconductivity in the hole-doped band, and device disorder obscured the intrinsic phase diagram [s:011][s:006]. The central problem was that twist angle was the sole experimental knob for bandwidth, making it impossible to disentangle the roles of interlayer coupling strength versus angular misalignment, or to systematically improve sample quality [s:018].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Devices fabricated at twist angles away from 1.1° showed only weakly insulating states at commensurate fillings and no superconductivity, because the flat band was too wide for correlations to dominate [s:019]. At the magic angle, significant charge inhomogeneity and spatial moiré-period variations plagued devices, producing percolating superconducting networks that masked the intrinsic phase diagram with quantum interference artifacts [s:013][s:015]. The displacement field — expected to tune interlayer coupling — turned out to have little effect on superconductivity due to strong interlayer hybridization, removing a potential tuning knob [s:012]. Crucially, no method existed to independently vary interlayer spacing after device fabrication, locking researchers to a single twist angle per sample [s:018].

## 3. What Solution Worked
The authors applied hydrostatic pressure to a 1.27° device (D2) to compress the interlayer spacing, recovering flat-band physics at an angle far from the magic angle [s:007][s:019]. At 1.33 GPa, strongly insulating states emerged at ±n_s/2 and +3n_s/4, and superconductivity appeared with T_c reaching ~3 K — nearly an order of magnitude higher than in their 1.14° device D1 [s:020][s:021]. This pressure matched theoretical predictions for minimum bandwidth at 1.27° (1.3–1.5 GPa), confirming layer compression as a viable bandwidth-engineering route [s:021]. Additionally, the larger twist angle under pressure yielded a more homogeneous device with clean quantum oscillations and no junction-limited interference, revealing an intrinsic phase diagram with a metallic region separating superconducting and insulating phases [s:025][s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Flat-band bandwidth depends on two parameters:** the momentum-space mismatch between Dirac cones (set by twist angle) and the interlayer hybridization strength (set by interlayer spacing). Pressure reduces interlayer spacing while keeping twist angle fixed, narrowing the bandwidth [s:018].
2. **Device fabrication:** BN-encapsulated tBLG with dual graphite gates via "tear and stack" assembly, maintaining temperature below 180°C to prevent relaxation to Bernal stacking [s:008][s:042].
3. **Pressure application:** Hydrostatic pressure up to 2.21 GPa applied to device D2 (1.27°). At ambient pressure, only weak conductance minima appeared at ±n_s/2; at 2.21 GPa, strongly insulating states developed at multiple rational fillings [s:019].
4. **Superconductivity emergence:** At 1.33 GPa, hole doping slightly beyond −n_s/2 showed resistance dropping to ~10 Ω, with T_c peaking at ~3 K — matching theoretical bandwidth-minimum predictions of 1.3–1.5 GPa for 1.27° [s:020][s:021].
5. **Homogeneity gain:** The larger moiré period at higher twist angle under pressure reduced spatial fluctuations, yielding clean Fraunhofer-free critical-current behavior and robust insulating states insensitive to displacement field [s:025].
6. **Quantum oscillations revealed new Fermi surfaces:** At commensurate fillings, independent Landau fans with reduced degeneracy (2-fold at ±n_s/2, no additional degeneracy at ±3n_s/4) emerged, indicating interaction-modified band reconstruction [s:026][s:027].

## 5. Concrete Walkthrough / Core Equation
The superconducting flux quantum Φ₀ = h/2e governs the Fraunhofer interference period ΔB observed in device D1, where junction area S relates to the oscillation period via S = Φ₀/ΔB [s:015]. For a measured period of ΔB = 2–4 mT, the effective junction area is S ≈ 0.5–1 μm², constituting ~40% of the device area [s:015]. We verify this arithmetic identity below. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Exact CODATA values
h = 6.62607015e-34   # Planck constant (J·s)
e = 1.602176634e-19  # elementary charge (C)
Phi0 = h / (2 * e)   # superconducting flux quantum h/(2e) ≈ 2.0678e-15 Wb

# Measured Fraunhofer oscillation periods from [s:015]: ΔB = 2–4 mT
delta_B_2mT = 2e-3   # 2 mT → larger junction area
delta_B_4mT = 4e-3   # 4 mT → smaller junction area

# Junction area S = Φ₀ / ΔB  [s:015]
S_2mT = Phi0 / delta_B_2mT * 1e12   # in μm²
S_4mT = Phi0 / delta_B_4mT * 1e12   # in μm²

# Paper states S ≈ 0.5–1 μm²; exact values are ~0.52 and ~1.03 μm²
# Use 5% tolerance to account for rounding in the paper's "~" statement
assert 0.45 < S_4mT < 0.60, f"S(4 mT) = {S_4mT:.3f} μm² — outside expected range"
assert 0.95 < S_2mT < 1.10, f"S(2 mT) = {S_2mT:.3f} μm² — outside expected range"

# Verify the paper's stated ratio: S(2 mT) / S(4 mT) = 2
ratio = S_2mT / S_4mT
assert abs(ratio - 2.0) < 1e-10, f"Area ratio = {ratio}, expected exactly 2"

print(f"S(ΔB=4 mT) = {S_4mT:.3f} μm², S(ΔB=2 mT) = {S_2mT:.3f} μm², ratio = {ratio:.1f}")
```

## 6. Verification & Where It Breaks
The pressure-tuning result is validated by the agreement between the experimentally optimal pressure (1.33 GPa) and theoretical bandwidth-minimum predictions (1.3–1.5 GPa) for 1.27° tBLG [s:021]. The emergence of both insulating and superconducting phases at commensurate fillings under pressure, absent at ambient pressure, confirms that bandwidth narrowing — not twist angle alone — drives correlations [s:019][s:020]. However, the approach has limits: T_c diminishes beyond 1.33 GPa, suggesting an optimal bandwidth window [s:020]. The electron-doped superconducting pocket under pressure has a much lower T_c than the hole-doped one, preventing detailed study given the 300 mK base temperature [s:020]. The intrinsic superconducting domain remains restricted to |n| > |±n_s/2|, and its coincidence with two-fold degenerate quantum oscillations suggests that the reduced-degeneracy Fermi surface at half-filling is essential — a constraint any theory must satisfy [s:037]. The nonlinear, approximately parabolic closing of the insulating gap under parallel field rules out simple spin- or valley-polarized ordering, indicating that isospin physics alone is insufficient [s:033].
