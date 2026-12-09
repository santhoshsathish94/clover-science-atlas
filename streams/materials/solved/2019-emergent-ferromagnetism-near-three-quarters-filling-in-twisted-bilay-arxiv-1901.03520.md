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
one_sentence_insight: Near three-quarters filling of magic-angle twisted bilayer graphene, purely electron-electron
  interactions spontaneously produce ferromagnetic order with a giant anomalous Hall effect, despite the
  absence of any magnetic elements.
the_trick: Fabricate a clean tear-and-stack TBG device encapsulated in hBN, then align the top graphene
  sheet with the top hBN layer to break A-B sublattice symmetry and open a gap at the mini-Dirac points.
  Electrostatically gate to three-quarters filling of the moiré mini-Brillouin zone, where spin and valley
  degeneracies are spontaneously broken, yielding a correlated ferromagnetic state with chiral edge conduction
  and hysteretic anomalous Hall resistance.
counterfactual: Without the hBN alignment breaking sublattice symmetry, the mini-Dirac points remain gapless,
  no topologically nontrivial gap opens, and the three-quarters filling state cannot exhibit anomalous
  Hall hysteresis or chiral edge modes.
enabling_conditions:
- Clean tear-and-stack fabrication achieving twist angle near 1.17 degrees with hBN encapsulation
- hBN alignment to top graphene layer breaking A-B sublattice symmetry and opening a gap at mini-Dirac
  points
- Independent top and back gates enabling precise tuning of carrier density and displacement field
- Access to sub-kelvin temperatures (below ~5 K) where the ferromagnetic coherence survives
problem_structure:
  objects: Moiré minibands in twisted bilayer graphene with four-fold spin-valley degeneracy, electrostatic
    gate-tuned carrier density, out-of-plane magnetic field, and hBN-induced sublattice-symmetry-breaking
    potential.
  unknown: Whether the correlated insulating state at three-quarters filling harbors spontaneous ferromagnetic
    order and whether it supports chiral edge states with a measurable anomalous Hall resistance.
  constraints: No transition metals or heavy elements with strong spin-orbit coupling are present; the
    system is purely carbon and boron-nitrogen. The flat-band width is ~10 meV, so electron-electron interactions
    dominate over kinetic energy. Spin and valley symmetries are nominally preserved in the single-particle
    picture.
  objective: Demonstrate unambiguous ferromagnetic hysteresis and chiral edge conduction in a transition-metal-free
    graphene heterostructure, identifying the topological character of the correlated state at three-quarters
    filling.
  regime: Two-dimensional moiré superlattice at magic-angle twist (~1.17 degrees), sub-kelvin temperatures,
    carrier densities near three-quarters filling of the conduction miniband (n/n_s ≈ 0.75), out-of-plane
    magnetic fields up to ~200 mT.
  invariants: Moiré superlattice density n_s = 3.37 × 10^12 cm^-2 is fixed by the twist angle. The four-fold
    spin-valley degeneracy of the flat band is a structural invariant. Total carrier density is conserved
    under gating. The anomalous Hall resistance sign tracks magnetization direction.
failed_attempts:
- approach: Relying on conventional ferromagnetism from transition-metal or heavy-element dopants in graphene-based
    systems
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Magic-angle TBG contains no transition metals and no heavy elements with strong spin-orbit
    coupling, making conventional ferromagnetism seemingly impossible and leaving no known mechanism to
    produce spontaneous magnetic order in this purely carbon-based system.
  span: s:009
- approach: Interpreting high-resistance peaks at fractional fillings as evidence of magnetic or topological
    order
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Correlated insulating states at one-quarter, one-half, and three-quarters filling had
    been observed as high-resistance peaks, but their magnetic and topological character was completely
    unverified, leaving it impossible to distinguish trivial insulators from ferromagnetic or Chern insulating
    phases.
  span: s:004
- approach: Using magnetically doped topological insulators to realize quantum anomalous Hall effect
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Known quantum anomalous Hall systems rely on transition-metal magnetic dopants in topological
    insulators, which introduces significant disorder that degrades Hall conductance quantization, making
    it unclear whether intrinsic interaction-driven magnetism could produce a measurable anomalous Hall
    effect in a clean graphene-based heterostructure.
  span: s:024
operator_interface:
  requires:
  - A moiré superlattice with flat minibands where interaction energy exceeds bandwidth
  - A controllable sublattice-symmetry-breaking perturbation (e.g., alignment to a crystalline substrate)
  - Electrostatic gating capability to tune filling of the moiré mini-Brillouin zone
  - Low-temperature environment (k_B T below miniband interaction scale)
  produces:
  - Spontaneously broken spin-valley symmetry yielding a remanent anomalous Hall signal with hysteretic
    switching
  - Chiral edge-state conduction confirmed by nonlocal four-terminal resistance exceeding bulk prediction
  - Current-driven magnetization reversal at sub-conventional switching thresholds
  conflicts_with:
  - Sublattice symmetry cannot be broken (gapless mini-Dirac points prevent topological gap opening)
  - Twist-angle disorder broadens the flat band beyond the interaction energy scale
  - Temperature exceeds the ordering temperature where coercive field vanishes
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: interaction_driven_spontaneous_symmetry_breaking
  abstract_form: 'In a flat-band system with degenerate multi-fold flavors, electrostatic filling to a
    fractional commensurate density spontaneously breaks discrete internal symmetries (spin and valley),
    producing a remanent transverse response with hysteretic bistability and chiral edge transport, without
    any intrinsic spin-orbit coupling or magnetic dopant.

    '
  before_state: 'A two-dimensional moiré superlattice with nearly flat minibands hosting a four-fold degenerate
    (spin × valley) Fermi surface, where kinetic energy is quenched and Coulomb interactions dominate,
    but no long-range ordered state has yet formed.

    '
  obstacle: 'The system lacks any element with strong spin-orbit coupling or transition-metal magnetic
    moments, so conventional exchange-driven ferromagnetism is structurally unavailable; moreover, the
    correlated insulating states at fractional fillings have been observed only as resistance peaks whose
    magnetic and topological character is unverified.

    '
  transformation: 'Gate the flat-band system to a fractional filling where three of four spin-valley flavors
    are occupied, breaking the remaining flavor symmetry spontaneously via Coulomb exchange; simultaneously
    break sublattice symmetry by aligning one layer to a crystalline substrate to open a topological gap
    at the mini-Dirac points, converting the symmetry-broken state into a Chern-like ferromagnetic insulator
    with chiral edge channels.

    '
  invariant_exploited: 'The valley-contrasting Berry curvature of the graphene moiré bands: spontaneous
    valley polarization produces a net Berry-phase contribution to the transverse velocity, yielding a
    finite anomalous Hall conductivity proportional to the broken-symmetry order parameter, even in the
    absence of spin-orbit coupling.

    '
  cost_paid: 'Requires sub-degree twist-angle precision (±0.01°), dual-hBN encapsulation with controlled
    alignment to a specific crystalline axis, cryogenic temperatures below ~5 K, and electrostatic gating
    with independent density and displacement-field knobs; the resulting state is not a fully quantized
    Chern insulator (ρ_yx ≲ 0.4 h/e²) and exhibits significant residual dissipation (ρ_xx ≈ 0.3 h/e²).

    '
  preconditions:
  - Flat-band width must be smaller than the dominant Coulomb interaction energy (magic-angle regime)
  - A sublattice-symmetry-breaking perturbation must be available and tunable (e.g., hBN alignment)
  - Carrier density must be gate-tunable through the fractional filling of interest
  - Operating temperature must be below the magnetic ordering temperature
  failure_modes:
  - Without sublattice-symmetry breaking, mini-Dirac points remain gapless and no topological gap or chiral
    edge mode opens
  - Twist-angle inhomogeneity broadens the flat band, suppressing the interaction-driven ordering temperature
    below accessible temperatures
  - Disorder or electrostatic inhomogeneity creates domain structure, producing multiple intermediate
    switching jumps and degrading hysteresis coherence
  - Temperature increase beyond the ordering temperature causes the coercive field to vanish and the anomalous
    Hall signal to disappear
sources:
- id: ARXIV-1901.03520
  title: Emergent ferromagnetism near three-quarters filling in twisted bilayer graphene
  url: https://doi.org/10.1126/science.aaw3780
solves:
- P-emergent-ferromagnetism-near-three-quarters-filling-in-t
uses:
- moire-superlattice-band-flattening
- sublattice-symmetry-breaking-alignment
- anomalous-hall-decomposition
- chiral-edge-state-transport
breaks_obstacle:
- no-magnetic-moment-in-light-element-system
- correlated-state-magnetic-character-unverified
- disorder-degraded-quantized-anomalous-hall
depends_on: []
combines_with:
- ARXIV-1808.07865
- W2118492507
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 54.26
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-19
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Near three-quarters filling of the conduction miniband in magic-angle twisted bilayer graphene, enhanced electron-electron interactions drive an emergent ferromagnetic state, evidenced by a giant anomalous Hall effect reaching $10.4\ \mathrm{k\Omega}$ with hysteresis, despite the absence of any transition metals or heavy elements [s:002][s:009].
- **The Trick:** Fabricate a clean tear-and-stack TBG device encapsulated in hBN, align the top graphene sheet with the top hBN layer to break sublattice symmetry and open a gap at mini-Dirac points, then gate to $3/4$ filling of the moiré mini-Brillouin zone where spin and valley degeneracies are spontaneously broken, yielding a correlated state with chiral edge conduction [s:006][s:023].
- **Counterfactual:** Without the hBN alignment breaking A-B sublattice symmetry, the mini-Dirac points would remain gapless, no topologically nontrivial gap would open, and the $3/4$ filling state would not exhibit the anomalous Hall hysteresis or chiral edge modes observed here [s:023].

## 1. What Was the Problem?
Magic-angle twisted bilayer graphene hosts nearly flat minibands of ${\sim}10\ \mathrm{meV}$ width where electron-electron interactions dominate over kinetic energy [s:003]. In the single-particle picture, these flat bands are four-fold degenerate due to spin and valley symmetries [s:004]. Experiments had already revealed high-resistance states at $1/4$, $1/2$, and $3/4$ filling of the moiré mini-Brillouin zone—fillings where metallic behavior would be expected without interactions—suggesting correlated insulating states [s:004][s:008]. However, the nature of these correlated states remained mysterious. The central question was whether the $3/4$ filling state harbors spontaneous magnetic order, and if so, whether it could realize a topologically nontrivial Chern insulator phase analogous to quantum anomalous Hall systems [s:005][s:016]. No prior experiment had demonstrated unambiguous ferromagnetic hysteresis in a purely carbon-based, transition-metal-free system [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was threefold. First, magic-angle TBG contains no transition metals and no heavy elements with strong spin-orbit coupling, making conventional ferromagnetism seemingly impossible [s:009]. Second, the correlated insulating states at fractional fillings had been observed as high-resistance peaks, but their magnetic and topological character was unverified [s:004][s:008]. Third, known quantum anomalous Hall systems rely on magnetically doped topological insulators with transition-metal exchange coupling, which introduces significant disorder that degrades quantization [s:024][s:021]. Without a clean platform free of extrinsic magnetic dopants, it was unclear whether intrinsic interaction-driven magnetism could produce a measurable anomalous Hall effect in a graphene-based heterostructure [s:024].

## 3. What Solution Worked
The authors fabricated a TBG Hall bar with a target twist angle $\theta=1.17^{\circ}$, encapsulated in two hBN cladding layers, with independent top and back gates for tuning charge density and displacement field [s:006]. They discovered that near $3/4$ filling of the conduction miniband, the Hall resistance exhibits large magnetic hysteresis: sweeping the out-of-plane field to zero from a large negative value leaves a remanent anomalous Hall resistance $R_{yx}^{\text{AH}}\approx\pm 6\ \mathrm{k\Omega}$, with a coercive field of order $100\ \mathrm{mT}$ [s:009]. The anomalous Hall signal peaks sharply at $n/n_s=0.758$ with a full width at half maximum of $0.04n_s$, reaching up to $10.4\ \mathrm{k\Omega}$ [s:014]. Nonlocal transport measurements reveal large hysteretic four-terminal resistances incompatible with homogeneous bulk conduction, suggesting chiral edge states [s:018]. Remarkably, the magnetization can be reversed by a small DC current of $\pm 50\ \mathrm{nA}$, demonstrating current-driven switching analogous to spin-transfer torque [s:019][s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Device fabrication:** A tear-and-stack dry-transfer method assembled TBG at $\theta=1.17^{\circ}$ (measured as $1.20^{\circ}\pm 0.01^{\circ}$ from the superlattice filling density $n_s=3.37\times 10^{12}\ \mathrm{cm}^{-2}$), encapsulated in hBN on $\mathrm{SiO_2}/\mathrm{Si}$ with Ti/Au top gate [s:006][s:007].
2. **hBN alignment breaks sublattice symmetry:** The top graphene sheet aligns with the top hBN at $\theta_{\mathrm{hBN}}=0.83^{\circ}\pm 0.02^{\circ}$, creating a periodic moiré potential that breaks A-B sublattice symmetry and opens or enhances a gap at the mini-Dirac points [s:023][s:038].
3. **Gating to $3/4$ filling:** Electrostatic gating tunes the carrier density to $n/n_s=3/4$, where three of four spin-valley flavors are filled, spontaneously breaking spin and valley symmetries [s:023][s:008].
4. **Emergent ferromagnetism detected:** At $3/4$ filling, $R_{yx}$ shows hysteretic loops in out-of-plane field with remanent $R_{yx}^{\text{AH}}\approx\pm 6\ \mathrm{k\Omega}$, coercive field vanishing at $3.9\ \mathrm{K}$, and $R_{yx}^{\text{AH}}$ falling to zero by $5\ \mathrm{K}$ [s:009][s:012][s:013].
5. **Chiral edge states confirmed:** Four-terminal nonlocal resistance at $n/n_s=0.749$ reaches $240\ \Omega$ (upward sweep) versus $3\ \Omega$ expected from bulk, two orders of magnitude larger, with hysteresis [s:018].
6. **Current-driven switching:** A DC current of $\pm 50\ \mathrm{nA}$ reverses the magnetization, producing a hysteresis loop in $dV_{yx}/dI$ at $B=0$, orders of magnitude smaller than conventional ferromagnetic switching currents [s:019][s:020].

## 5. Concrete Walkthrough / Core Equation
The anomalous Hall resistance is extracted by separating the total Hall resistance $R_{yx}(B)$ into an ordinary component linear in field and a remanent anomalous component. The ordinary Hall slope $R_H$ is fit from the high-field linear regime, and $R_{yx}^{\text{AH}}$ is the intercept at $B=0$ [s:013]. Below we verify the decomposition identity: $R_{yx}^{\text{AH}} = R_{yx}(B=0^+) - R_H \cdot 0$, i.e., the anomalous component is simply the zero-field intercept of the ordinary Hall fit. We also verify the coercive field definition as half the difference between the up-sweep and down-sweep switching fields [s:012].

```python
# [d:toy_check]
import numpy as np

# Simulate Hall resistance: ordinary (linear) + anomalous (constant offset)
B = np.linspace(-200, 200, 401)  # mT sweep range
R_H = 0.02  # kOhm/T ordinary Hall slope (toy value)
R_AH = 6.0  # kOhm anomalous Hall remanent (toy value matching paper scale)

# Up-sweep: field starts negative, magnetization points "down"
R_yx_up = R_H * B + R_AH   # positive remanent at B=0
# Down-sweep: field starts positive, magnetization points "up"
R_yx_down = R_H * B - R_AH  # negative remanent at B=0

# Verify: anomalous component is the zero-field intercept
assert abs(R_yx_up[200] - R_AH) < 1e-12, "AH = intercept at B=0 for up-sweep"
assert abs(R_yx_down[200] + R_AH) < 1e-12, "AH = -intercept at B=0 for down-sweep"

# Coercive field: half the difference between switching fields
B_switch_up = 100.0   # mT, field where up-sweep flips
B_switch_down = -100.0  # mT, field where down-sweep flips
B_c = abs(B_switch_up - B_switch_down) / 2.0
assert abs(B_c - 100.0) < 1e-12, "Coercive field = half the switching-field difference"
```

## 6. Verification & Where It Breaks
The anomalous Hall effect is verified by its hysteresis in magnetic field, its sharp density dependence peaked at $n/n_s=0.758$, and its vanishing above $5\ \mathrm{K}$ [s:014][s:013]. The coercive field decreases monotonically with temperature and vanishes at $3.9\ \mathrm{K}$, consistent with thermally activated domain-wall motion [s:012]. Nonlocal transport provides evidence of chiral edge states: four-terminal resistance at $n/n_s=0.749$ is two orders of magnitude larger than the $3\ \Omega$ expected from homogeneous bulk conduction [s:018]. However, the system is not an ideal Chern insulator—the Hall resistance $\rho_{yx}\lesssim 0.4h/e^2$ is far from quantized to $h/e^2$, and $\rho_{xx}\approx 0.3h/e^2$ indicates significant dissipation [s:021]. The hysteresis only emerges in a narrow density window of width $0.04n_s$ around $3/4$ filling [s:014]. Multiple intermediate jumps in the hysteresis loop suggest domain structure, possibly caused by local twist-angle inhomogeneity or electrostatic potential variations [s:010]. The displacement-field dependence is not perfectly reproducible between cooldowns, likely due to disorder [s:040]. A second device intentionally misaligned to hBN was fabricated for comparison, highlighting the importance of hBN alignment [s:041][s:042].
