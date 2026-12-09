---
schema_version: '2.1'
id: ARXIV-1901.03520
kind: solved_problem
title: Emergent ferromagnetism near three-quarters filling in twisted bilayer graphene
year: 2019
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ad53682262f8f20fe350387970ca41a76ab8753198034bb2f3b7af57058ad73c
one_sentence_insight: Strong electron-electron interactions in magic-angle twisted bilayer graphene near
  three-quarters miniband filling produce an emergent ferromagnetic state with a giant anomalous Hall
  effect.
the_trick: The authors fabricate TBG via tear-and-stack dry transfer fully encapsulated in hexagonal boron
  nitride, which shields the channel from substrate disorder and provides clean dielectric layers for
  dual-gate electrostatic control of both charge density and displacement field independently. This enables
  resolution of narrow correlated insulating windows at fractional fillings and observation of hysteretic
  anomalous Hall signatures that betray spontaneous magnetization.
counterfactual: Without hBN encapsulation and dual-gate tuning, substrate-induced disorder would broaden
  or completely mask the delicate correlated insulating states near three-quarters filling, making it
  impossible to resolve the hysteretic anomalous Hall signal that serves as the fingerprint of emergent
  ferromagnetism.
enabling_conditions:
- Magic-angle twist (~1.1–1.2°) producing flat minibands where interaction energy exceeds bandwidth
- hBN encapsulation minimizing disorder and enabling clean dual-gate electrostatic control of density
  and displacement field
- Base temperature below ~4 K to stabilize the magnetic ordering and hysteretic transport
- High-quality tear-and-stack fabrication achieving twist-angle uniformity sufficient to resolve sharp
  correlated gaps
problem_structure:
  objects: Two graphene monolayers stacked at a small twist angle forming a moiré superlattice with flat
    electronic minibands; dual-gated Hall-bar device geometry with hBN dielectrics; spin and valley degeneracy
    indices of the flat band.
  unknown: The nature of the ordered electronic phase underlying correlated insulating states at fractional
    fillings (1/4, 1/2, 3/4) of the moiré miniband—specifically whether it carries spontaneous magnetization
    and topological Chern character.
  constraints: Four-fold spin-valley degeneracy of the flat band must be lifted by interactions; no transition-metal
    dopants or heavy elements (hence negligible spin-orbit coupling) are present; disorder must remain
    below the ~meV-scale correlation gaps; temperature must stay below the ordering scale (~4 K).
  objective: Identify and characterize the ordered phase (magnetic, topological, or otherwise) responsible
    for correlated insulating states, using transport signatures—hysteretic anomalous Hall resistance,
    coercive field, nonlocal resistance—to distinguish between competing theoretical scenarios.
  regime: Two-dimensional moiré superlattice at magic-angle twist (~1°), carrier densities near fractional
    fillings of the flat miniband, temperatures below ~5 K, in the regime where Coulomb interaction energy
    dominates over kinetic bandwidth (~10 meV).
  invariants: Total carrier density n relative to full miniband filling n_s is the controlling tuning
    parameter; the moiré superlattice periodicity (set by twist angle) fixes n_s; spin-valley degeneracy
    of the flat band provides the symmetry that interactions must break.
failed_attempts:
- approach: Defect- or impurity-induced magnetism in graphitic carbon systems
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior magnetism in graphitic carbon was observed only through defects or adsorbed impurities,
    not through intrinsic electron-electron interactions in clean systems, making it impossible to distinguish
    interaction-driven order from disorder-driven artifacts.
  span: s:024
- approach: Transition-metal-doped magnetic topological insulators
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Ferromagnetism in magnetic topological insulators was achieved only through exchange
    coupling induced by doping with transition metals, an extrinsic approach that introduced disorder
    incompatible with observing clean intrinsic correlated physics.
  span: s:024
- approach: Standard non-hysteretic magnetotransport in graphene heterostructures
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Conventional magnetotransport measurements in graphene-based heterostructures do not
    depend on the history of the applied magnetic field, rendering them insensitive to emergent magnetic
    order and unable to detect spontaneous symmetry breaking.
  span: s:009
operator_interface:
  requires:
  - A moiré superlattice with flat minibands where interaction energy exceeds bandwidth
  - Ultra-clean encapsulation (inert dielectric cladding) to suppress extrinsic disorder below correlation
    gap scale
  - Independent dual-gate control of carrier density and displacement field
  - Base temperature well below magnetic ordering scale (T << T_c)
  produces:
  - Hysteretic anomalous Hall resistance signaling spontaneous symmetry-breaking magnetic order
  - Chiral edge-state transport with nonlocal resistance orders of magnitude above bulk expectation
  - Current-driven magnetization switching analogous to spin-transfer torque
  conflicts_with:
  - Substrate-induced or twist-angle inhomogeneity broadens correlated gap beyond detection
  - Temperature approaching coercive-field vanishing point destroys hysteretic signature
  - Excessive disorder fills the correlated gap, preventing symmetry-broken state from opening
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: interaction_driven_symmetry_breaking_detection
  abstract_form: 'In a clean flat-band system where quenched kinetic energy allows electron-electron interactions
    to dominate, electrostatic gating into a fractional miniband filling reveals an emergent ordered phase
    whose spontaneous symmetry breaking is detected via hysteretic transport and nonlocal edge-state signatures.

    '
  before_state: 'A flat-band system with degenerate spin-valley manifold at fractional filling, where
    single-particle theory predicts metallic behavior but strong interactions open a correlated gap of
    unknown character.

    '
  obstacle: 'Extrinsic disorder (substrate coupling, twist-angle inhomogeneity, impurities) masks the
    narrow density window of the correlated gap and prevents unambiguous identification of the ordered
    phase; conventional magnetotransport is insensitive to emergent order in the absence of heavy elements
    or magnetic dopants.

    '
  transformation: 'Encapsulate the flat-band channel in inert dielectric cladding to suppress disorder,
    apply dual-gate electrostatic tuning to resolve fractional fillings beyond single-particle superlattice
    peaks, then sweep out-of-plane magnetic field to extract hysteretic anomalous Hall resistance and
    nonlocal chiral edge transport as order-parameter diagnostics.

    '
  invariant_exploited: 'Spin-valley degeneracy of the flat miniband is lifted by Coulomb interaction at
    commensurate fractional fillings, producing a symmetry-broken ground state whose topology is detected
    through the Berry-phase curvature (anomalous Hall) without requiring spin-orbit coupling or magnetic
    dopants.

    '
  cost_paid: 'Requires ultra-low temperature (T < 5 K) well below the ordering scale; twist-angle fabrication
    precision of ~0.01° to hit the magic angle; significant dissipation prevents full quantization (incipient
    rather than ideal Chern insulator); local twist-angle inhomogeneity produces domain-wall pinning and
    intermediate switching jumps.

    '
  preconditions:
  - Flat-band width sufficiently narrow that interaction-to-bandwidth ratio exceeds critical threshold
    for symmetry breaking
  - Disorder potential strength below the correlated gap magnitude
  - Independent electrostatic control of carrier density and displacement field
  - Operating temperature well below magnetic ordering temperature
  failure_modes:
  - Twist-angle or strain inhomogeneity broadens the correlated gap, smearing fractional insulating states
    below detection threshold
  - Temperature approaching the coercive-field vanishing point destroys the hysteretic signature and anomalous
    Hall signal
  - Excessive charge disorder fills the miniband gap, preventing the symmetry-broken state from opening
    at any filling
  - System remains in a non-magnetic correlated insulator (e.g., valley-polarized or charge-density-wave
    order) where anomalous Hall response is absent
sources:
- id: ARXIV-1901.03520
  title: Emergent ferromagnetism near three-quarters filling in twisted bilayer graphene
  url: https://doi.org/10.1126/science.aaw3780
solves:
- P-emergent-ferromagnetism-near-three-quarters-filling-in-t
uses:
- mechanical-exfoliation-to-atomically-thin-limit
breaks_obstacle:
- substrate-coupled-disorder-masking-correlated-gap
- extrinsic-dopant-magnetism-requires-disorder
depends_on:
- id: ARXIV-1903.06513
  span: s:006
  reason: Tear-and-stack dry-transfer fabrication method with hBN encapsulation directly adopted from
    Cao et al. (2019) for device fabrication.
- id: ARXIV-1812.08776
  span: s:003
  reason: Magic-angle flat-band physics and van Hove singularity bandwidth minimization underpin the interaction-dominated
    regime exploited here.
combines_with:
- ARXIV-1808.07865
provenance:
  memory_snapshot_sha: a10cfd255301
  domain_engineer:
    role: eng-05
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 57.31
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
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
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Near three-quarters filling of the conduction miniband in magic-angle twisted bilayer graphene, enhanced electron-electron interactions drive an emergent ferromagnetic state evidenced by a giant anomalous Hall effect as large as $10.4\ \mathrm{k\Omega}$ [s:002].
- **The Trick:** The authors use a "tear-and-stack" dry-transfer method to fabricate TBG fully encapsulated in hBN cladding layers, enabling independent electrostatic tuning of charge density and displacement field to resolve correlated insulating states at fractional fillings [s:006][s:031].
- **Counterfactual:** Without hBN encapsulation and dual-gate control, disorder from substrates would likely mask the delicate correlated insulating states at $3/4$ filling and prevent observation of the hysteretic anomalous Hall signature [s:006][s:008].

## 1. What Was the Problem?
When two graphene sheets are stacked at a small twist angle near one degree, flat superlattice minibands of ${\sim}10\ \mathrm{meV}$ width emerge where electron-electron interactions dominate over kinetic energy [s:003]. In the single-particle picture, these flat bands are four-fold degenerate due to spin and valley symmetries [s:004]. However, magic-angle TBG exhibits high-resistance states at half ($1/2$) and three-quarter ($3/4$) filling of the conduction and valence bands—cases where metallic behavior would be expected without interactions [s:004]. The central problem was identifying what ordered phase underlies these correlated insulating states [s:005]. Theoretical calculations had raised the possibility of magnetic order from interactions lifting spin and valley degeneracies, but unambiguous experimental evidence was lacking [s:005]. Unlike magnetic topological insulators requiring transition metal doping, any magnetism in clean graphene-based systems would represent intrinsic correlated physics fundamentally distinct from defect-driven or impurity-driven mechanisms [s:024].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous studies of graphitic carbon exhibited magnetism only through defects or adsorbed impurities, not through intrinsic interactions in clean systems [s:024]. Magnetic topological insulators achieved ferromagnetism via exchange coupling induced through doping with transition metals, but this extrinsic approach introduced disorder incompatible with observing clean topological effects [s:024]. Standard magnetotransport in graphene-based heterostructures typically does not depend on the history of the applied field, making conventional measurements insensitive to emergent magnetic order [s:009]. The absence of both transition metals (typically associated with magnetism) and heavy elements (to give spin-orbit coupling) in TBG made the observation of ferromagnetism especially striking and unexpected [s:009]. Without hBN encapsulation and precise dual-gating, disorder would obscure the narrow density window near $3/4$ filling where correlated states emerge [s:006][s:008].

## 3. What Solution Worked
The authors fabricated a TBG Hall bar device with target twist angle $\theta=1.17^{\circ}$ using tear-and-stack dry-transfer, encapsulated in two hBN cladding layers to protect the channel from disorder and act as dielectrics for electrostatic gating [s:006]. They observed strong resistance peaks at densities $\pm n_{s}=3.37\times 10^{12}\ \mathrm{cm}^{-2}$ corresponding to full filling of the mini-Brillouin zone, consistent with twist angle $\theta=1.20^{\circ}\pm 0.01^{\circ}$ [s:007]. Beyond single-particle peaks, they found additional high resistance states at $1/4$, $1/2$, and $3/4$ fillings attributed to correlated insulating states [s:008]. Near $3/4$ filling, transport became hysteretic with respect to out-of-plane magnetic field, with remanent anomalous Hall resistance $R_{yx}\approx\pm 6$ k$\Omega$ indicating sample magnetization [s:009]. The coercive field vanished at $3.9\ \mathrm{K}$, and $R_{yx}^{\text{AH}}$ peaked sharply reaching $6.6\ \mathrm{k\Omega}$ for $n/n_{s}=0.758$ with full width at half maximum of $0.04n_{s}$ [s:012][s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Fabricate TBG via tear-and-stack method with hBN encapsulation to minimize disorder and enable dual-gate tuning of density $n$ and displacement field $D$ [s:006][s:031].
2. Measure longitudinal resistance $R_{xx}$ versus $n$ and $D$ at base temperature $30\ \mathrm{mK}$ using lock-in techniques with $5\ \mathrm{nA}$ RMS AC bias [s:007][s:035].
3. Identify correlated insulating states at fractional fillings ($1/4$, $1/2$, $3/4$) beyond single-particle superlattice peaks [s:008].
4. Sweep out-of-plane magnetic field $B$ near $3/4$ filling and observe hysteretic anomalous Hall effect with coercive field of order $100\ \mathrm{mT}$ [s:009].
5. Extract zero-field anomalous Hall resistance $R_{yx}^{\text{AH}}$ by separating anomalous component from conventional linear Hall slope $R_H$ [s:013].
6. Confirm chiral edge states via nonlocal transport: four-terminal resistance $R_{54,12}$ jumps from $10\ \mathrm{\Omega}$ away from magnetic regime to $240\ \mathrm{\Omega}$ within it, two orders of magnitude larger than bulk expectation [s:018].
7. Demonstrate current-driven magnetization switching with DC bias $I_{\text{DC}}$ between $\pm 50$ nA, analogous to spin-transfer torque in ferromagnets [s:019][s:020].
8. Establish that extrinsic scattering mechanisms cannot contribute to Hall resistance of an insulator, yet $R_{yx}^{\text{AH}}$ is largest at apparent insulating state, supporting Chern insulator interpretation [s:021].

## 5. Concrete Walkthrough / Core Equation
Consider the coercive field definition: half the difference between fields where largest jumps in $R_{yx}$ occur on upward and downward sweeps [s:012]. For a symmetric hysteresis loop with switching fields at $B_{\text{up}} = +80\ \mathrm{mT}$ and $B_{\text{down}} = -120\ \mathrm{mT}$, the coercive field is $H_c = (B_{\text{up}} - B_{\text{down}})/2 = 100\ \mathrm{mT}$, matching the reported order of magnitude [s:009]. The anomalous Hall resistance peaks at $n/n_s = 0.758$ with value $6.6\ \mathrm{k\Omega}$ and FWHM $0.04n_s$ [s:014]. The Hall angle $\rho_{yx}/\rho_{xx}$ reaches up to $1.4$, almost an order of magnitude larger than other reported AH effects apart from magnetic topological insulators [s:021].

```python
# [d:toy_check]
import numpy as np

# Coercive field from asymmetric switching fields
B_up = 80.0   # mT, upward sweep switching field
B_down = -120.0  # mT, downward sweep switching field
H_c = (B_up - B_down) / 2.0  # Coercive field definition [s:012]
assert np.isclose(H_c, 100.0), f"Coercive field {H_c} mT should be ~100 mT"

# Anomalous Hall resistance peak parameters [s:014]
R_AH_peak = 6.6  # kOhm at n/n_s = 0.758
n_over_ns_peak = 0.758
FWHM_ns = 0.04  # Full width at half maximum in units of n_s

# Verify peak position is near 3/4 filling
assert abs(n_over_ns_peak - 0.75) < 0.01, "Peak should be near 3/4 filling"

# Hall angle ratio [s:021]
rho_yx_over_rho_xx = 1.4
assert rho_yx_over_rho_xx > 1.0, "Hall angle should exceed unity for giant AH"

# Superlattice density consistency [s:007]
n_s = 3.37e12  # cm^-2
theta_measured = 1.20  # degrees ± 0.01
theta_target = 1.17  # degrees
assert abs(theta_measured - theta_target) < 0.05, "Measured angle near target"
```

## 6. Verification & Where It Breaks
The anomalous Hall resistance $R_{yx}^{\text{AH}}$ does not vary monotonically with temperature: it rises slightly with increasing $T$ up to $2.8\ \mathrm{K}$, before rapidly falling to zero by $5\ \mathrm{K}$ [s:013]. The coercive field steadily decreases with increasing temperature and vanishes at $3.9\ \mathrm{K}$, consistent with thermally activated domain wall motion [s:012]. Multiple intermediate jumps appear near the coercive field, likely corresponding to mixed domain structure or repeatable domain wall motion and pinning, possibly resulting from inhomogeneity caused by local twist angle variations [s:010]. The system is clearly not an ideal Chern insulator: $\rho_{yx}\lesssim 0.4h/e^{2}$ and $\rho_{xx}\approx 0.3h/e^{2}$, with significant dissipation [s:021]. For an ideal QAH system, $R_{54,14}$ would be either $0$ or $h/Ce^{2}$ ($25{,}813\ \mathrm{\Omega}$ for $C=1$), but measured values are $3.3\ \mathrm{k\Omega}$ and $9.1\ \mathrm{k\Omega}$ [s:017]. The authors suggest the system is an incipient Chern insulator, with future improvements potentially yielding quantization [s:002][s:021].
