---
schema_version: '2.1'
id: ARXIV-1310.2363
kind: solved_problem
title: Atomic mechanism of the semiconducting-to-metallic phase transition in single-layered MoS2
year: 2014
streams:
- materials
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: dab57d2dd9ca6ca72737b499340417ff69f3407928c713539cca13f3c56b37c2
raw_observation:
  what_was_getting_in_the_way: The actual dynamical process of the 2H-to-1T transformation involving intra-layer
    atomic plane gliding had never been experimentally proved nor the atomic process of phase transition
    investigated in situ [s:008].
  what_changed: The authors operated an aberration-corrected STEM at 60 kV to visualize the dynamic process
    of atomic motions in SL-MoS2 while heating specimens to 400–700 °C in high vacuum [s:009].
  what_moved: The transformed phase area follows A ∝ e^{σ(D−D₀)} with threshold dose D₀ ≈ 40 MeV/nm² and
    σ ≈ 0.028–0.061, enabling controllable 1T domain growth [s:026].
one_sentence_insight: The 2H-to-1T transition in MoS₂ requires an indispensable α-phase precursor of 3–4
  constricted Mo zigzag chains before any S/Mo plane gliding can nucleate the metallic phase [s:015].
the_trick: 'Using a focused e-beam at elevated temperature to drive S out-of-plane displacement, triggering
  α-phase nucleation preferentially at Re dopant sites, then watching β/γ boundaries migrate to expand
  the 1T domain [s:015][s:016]. The α-phase acts as a strain-relief gateway: when two non-parallel α-phases
  meet at an acute angle, atoms become dense and glide toward less concentrated areas, releasing stress
  and nucleating the triangular 1T phase [s:011].'
counterfactual: Without the α-phase intermediate, direct 2H-to-1T gliding would lack the strain-relief
  pathway needed to initiate the transition; the authors note α-phase hardly forms at room temperature,
  confirming thermal activation is essential [s:016]. Without the e-beam to displace S atoms out-of-plane,
  no phase transformation occurs at all [s:011][s:016].
enabling_conditions:
- Aberration-corrected STEM at 60 kV providing atomic-resolution in situ imaging during the transition
  [s:009]
- Elevated temperature (400–700 °C) to thermally activate α-phase precursor formation [s:016]
- Presence of Re substitution dopants that create out-of-plane protuberances facilitating S displacement
  [s:015][s:016]
- High vacuum environment to prevent surface contamination during heating [s:009]
- Focused e-beam dose above threshold D₀ ≈ 40 MeV/nm² to drive the transformation [s:026]
problem_structure:
  objects: Single-layer MoS₂ polymorphs (2H semiconducting with trigonal prismatic D₃h symmetry, 1T metallic
    with octahedral O_h symmetry), α-phase precursor chains, β-boundary (four-coordinated S in Mo-S four-membered
    rings), γ-boundary (three-coordinated S in constricted zigzag chains), and Re substitution dopants.
  unknown: 'The atomic-scale mechanism of the 2H-to-1T phase transition: which planes glide, what intermediate
    structures form, how phase boundaries migrate, and the dose-dependence of domain growth.'
  constraints: The transition requires intra-layer atomic plane gliding involving transversal displacement
    of one S-plane [s:005]. No massive atom loss occurs during the reversible 2H↔α-phase transformation
    [s:016]. The α-phase always consists of exactly 3–4 MoS₂ zigzag chains and never expands in width
    [s:016]. Thermal activation (400–700 °C) is indispensable [s:016].
  objective: Identify the complete atomic mechanism of the 2H-to-1T phase transition including nucleation
    pathway, boundary structures, and growth kinetics, verified by in situ atomic-resolution imaging and
    EELS.
  regime: Single-layer MoS₂ at 400–700 °C under focused e-beam irradiation in high vacuum, observed at
    atomic resolution via aberration-corrected STEM at 60 kV [s:009].
  invariants: MoS₂ stoichiometry is preserved during the reversible 2H↔α-phase transition with no atom
    loss [s:016]. The α-phase precursor always maintains 3–4 constricted zigzag chains with ~15% Mo-Mo
    in-plane shrinkage [s:015]. The exponential dose-dependence A ∝ e^{σ(D−D₀)} holds with fixed threshold
    D₀ ≈ 40 MeV/nm² [s:026].
failed_attempts:
- approach: Macroscopic viewpoint analysis of phase transitions in solids
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Phase transition in a solid undergoes with collective atomic displacement, and such atomic
    process had been so far investigated by macroscopic viewpoints only, making it impossible to identify
    nucleation points, boundary structures, or gliding planes [s:004].
  span: s:004
- approach: Chemical intercalation methods (Li/K) to produce 1T-MoS₂
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Chemical intercalation could produce 1T but offered no spatial control and no atomic-scale
    view of the transformation pathway, leaving the actual dynamical process of the transformation involving
    intra-layer atomic plane gliding experimentally unproved [s:005][s:008].
  span: s:008
- approach: Study of coexisting metallic and semiconducting phases in chemically exfoliated MoS₂
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The coexistence of metallic and semiconducting phases was reported in chemically exfoliated
    MoS₂, but the actual dynamical process of the transformation had never been experimentally proved,
    and without atomic-resolution imaging during the transition the specific gliding planes, intermediate
    phases, and boundary structures remained completely unknown [s:008].
  span: s:008
operator_interface:
  requires:
  - A two-phase system where a direct transition between stable phases is blocked by a high-energy collective-displacement
    barrier
  - An external energy source capable of locally displacing atoms or units out of equilibrium planes
  - A thermal activation window (temperature range) enabling precursor nucleation
  - Atomic-scale spatial resolution to observe intermediate structures below the critical nucleation size
  produces:
  - A verified multi-step transition pathway with identified intermediate precursor phases and boundary
    structures
  - A quantitative dose-dependent growth law (exponential with threshold) for the new phase domain area
  - Spatially resolved phase-boundary atomic structures (coordination environments of each boundary type)
  conflicts_with:
  - Conditions where thermal activation is absent (room temperature), preventing precursor nucleation
  - Systems where the external energy source causes material loss (sputtering/ablation) rather than displacement
  - Phase pairs where no constricted-chain or equivalent topological precursor can form at the interface
operator_card:
  operator_class: catalytic_or_intermediate_relay
  abstract_form: 'A direct transition between two stable states is blocked by a collective-displacement
    barrier; an externally driven, thermally activated precursor phase nucleates at defect sites, relieves
    local strain, and enables boundary-mediated growth of the target state through a multi-step relay
    mechanism.

    '
  before_state: 'A system in a stable initial phase where transformation to a target phase requires a
    collective, coordinated displacement of multiple structural units across an energy barrier that cannot
    be overcome by thermal fluctuations alone at the operating scale.

    '
  obstacle: 'The direct transition demands simultaneous collective displacement of structural units (e.g.,
    atomic planes gliding past each other), creating a high activation barrier with no known low-energy
    pathway; intermediate structures and boundary geometries are entirely unobserved, making energetic
    or mechanistic modeling impossible.

    '
  transformation: '(1) External energy input at localized sites drives out-of-plane displacement of one
    structural sub-unit, nucleating a constricted-chain precursor phase (α) at defect/dopant sites where
    local strain is pre-concentrated. (2) When two non-parallel precursors intersect, dense atomic accumulation
    at the acute-angle corner triggers stress-relieving gliding toward less-concentrated regions. (3)
    A triangular nucleus of the target phase forms at the intersection. (4) Two distinct boundary types
    (β: both sub-units glide; γ: only one sub-unit glides) migrate outward, converting the initial phase
    to the target phase domain by domain. Domain area grows exponentially with cumulative external dose
    above a threshold.

    '
  invariant_exploited: 'The precursor phase preserves all atoms (no mass loss during formation or elongation),
    maintaining stoichiometric and topological continuity; the exponential dose-area relation A ∝ exp(σ(D
    − D₀)) reflects a constant nucleation-to-growth ratio above threshold, consistent with a fixed activation
    energy per unit dose.

    '
  cost_paid: 'Requires sustained elevated temperature (400–700 °C) for thermal activation of precursor
    nucleation; requires a focused external energy probe (e-beam) at sufficient dose density (≥40 MeV/nm²
    threshold) to drive out-of-plane displacement; prolonged exposure beyond the controlled regime causes
    structural degradation (loss of a structural chain and surface agglomeration), bounding the usable
    dose window.

    '
  preconditions:
  - Two distinct stable phases of the same material exist with different local coordination/symmetry
  - The transition requires a collective in-plane or out-of-plane displacement of structural sub-units
    (not merely point-defect diffusion)
  - Defect or dopant sites exist that locally lower the nucleation barrier for the precursor phase
  - Thermal energy is available to activate precursor formation (the precursor does not nucleate at ambient
    temperature)
  - Atomic-resolution imaging or equivalent probe is available to resolve intermediate structures at the
    nucleation scale
  failure_modes:
  - At temperatures below the thermal activation window, the precursor phase does not nucleate and the
    transition is completely blocked
  - Excessive cumulative dose causes irreversible structural degradation (chain loss, surface agglomeration)
    rather than controlled phase growth
  - The specific intermediate boundary structures (β vs γ) have not been confirmed to persist outside
    the imaging environment; transfer and contamination remain unresolved
  - The reverse transition pathway (target → initial) and secondary transitions between non-initial phases
    remain unobserved
sources:
- id: ARXIV-1310.2363
  title: Atomic mechanism of the semiconducting-to-metallic phase transition in single-layered MoS2
  url: https://doi.org/10.1038/nnano.2014.64
solves:
- P-atomic-mechanism-of-the-semiconducting-to-metallic-phase
uses:
- missing-intermediate-transition-bias
breaks_obstacle:
- missing-intermediate-transition-bias
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 024a4f79d814
  domain_engineer:
    role: eng-05
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 63.43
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
    exec_on: eng-08
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** The actual dynamical process of the transformation between 2H and 1T phases involving the intra-layer atomic plane gliding had never been experimentally proved nor the atomic process of phase transition investigated in situ [s:008].
- **What Changed:** The authors operated an aberration-corrected STEM at 60 kV to visualize the dynamic process of atomic motions in SL-MoS2 while heating specimens to 400–700 °C in high vacuum [s:009].
- **What Moved:** The transformed phase area follows $A \propto e^{\sigma(D-D_0)}$ with threshold dose $D_0 \approx 40\ \text{MeV/nm}^2$ and $\sigma \approx 0.028\text{–}0.061$, enabling controllable 1T domain growth [s:026].
- **One-Sentence Insight:** The 2H→1T transition requires an indispensable α-phase precursor (3–4 constricted Mo zigzag chains) before any S/Mo plane gliding can nucleate the metallic phase [s:015].
- **The Trick:** Using a focused e-beam at elevated temperature to drive S out-of-plane displacement, triggering α-phase nucleation preferentially at Re dopant sites, then watching β/γ boundaries migrate to expand the 1T domain [s:015][s:016].
- **Counterfactual:** Without the α-phase intermediate, direct 2H→1T gliding would lack the strain-relief pathway; the authors note α-phase hardly forms at room temperature, confirming thermal activation is essential [s:016].

## 1. What Was the Problem?
MoS₂ exists in two polymorphs with completely different electronic structures: 2H is semiconducting (trigonal prismatic $D_{3h}$) while 1T is metallic (octahedral $O_h$) [s:005]. Converting between them requires an intra-layer atomic plane glide involving a transversal displacement of one of the S-planes [s:005]. Prior to this work, the 1T phase was first reported to transform from 2H-MoS₂ by Li and K intercalation, but the actual dynamical process of the transformation involving the intra-layer atomic plane gliding had never been experimentally proved nor the atomic process of phase transition investigated in situ [s:008]. Without knowing the atomic mechanism—specifically which planes glide, what intermediate structures form, and how phase boundaries migrate—it was impossible to design future low-dimensional devices with controlled metallic/semiconducting domains [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Phase transition in a solid undergoes with collective atomic displacement, and such atomic process had been so far investigated by macroscopic viewpoints only [s:004]. To deeply understand how the new phase nucleates and then grows from the initial phase, in situ observation during the phase transition is definitively required with atomic resolution [s:004]. Identifying the atomic structures of the nucleate point and the boundary of the transition frontier is quite prerequisite for energetic considerations of the phase transitions [s:004]. Chemical intercalation methods (Li/K) could produce 1T but offered no spatial control and no atomic-scale view of the transformation pathway [s:005]. The coexistence of metallic and semiconducting phases was reported in chemically exfoliated MoS₂, but the actual dynamical process had never been experimentally proved [s:008]. Without atomic-resolution imaging during the transition, the specific gliding planes, intermediate phases, and boundary structures remained completely unknown.

## 3. What Solution Worked
The authors used in situ aberration-corrected STEM at 60 kV to observe the 2H↔1T transformation atom-by-atom at temperatures of 400–700 °C [s:009]. They identified three elemental steps: (1) α-phase formation as an indispensable precursor consisting of 3–4 constricted MoS₂ zigzag chains with ~15% Mo-Mo in-plane shrinkage [s:015]; (2) β-boundary migration involving Mo-S four-membered rings where S atoms are four-coordinated [s:017]; and (3) γ-boundary migration consisting of two constricted MoS₂ zigzag chains with three-coordinated S atoms [s:019]. The phase transformation area follows $A \propto e^{\sigma(D-D_0)}$ where $D_0 \approx 40\ \text{MeV/nm}^2$ is the threshold dose before triggering the transition [s:026]. EELS confirmed the β-boundary has fourfold-coordinated S (S-Mo₄) with distinct L₂,₃-edge hybridization, while γ-boundary S remains threefold but vertically misaligned [s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Specimen heated to 600 °C under e-beam; initial 2H lattice shows hexagonal structure with clear hollow centers (HC) [s:010].
2. At t = 100 s, two α-phase precursors form along zigzag directions at 60° angle, consisting of 3–4 constricted MoS₂ zigzag chains with ~15% Mo-Mo distance shrinkage [s:010][s:015].
3. α-phase nucleates preferentially near Re substitution dopants; the out-of-plane protuberance of Re-S bond helps S out-of-plane displacement [s:015][s:016].
4. When two non-parallel α-phases contact, atoms at the acute angle corner become dense, triggering gliding toward less concentrated areas to release stress [s:011].
5. A triangular 1T phase (~1.08 nm²) nucleates at the acute corner between two α-phases at t = 110 s [s:012].
6. β-boundary (four-coordinated S, Mo-S four-membered rings) forms when both Mo-plane and S-plane glide during 2H→1T transition [s:017][s:018].
7. γ-boundary (two constricted zigzag chains, three-coordinated S) forms when only one S-plane glides [s:018][s:019].
8. Boundary migration drives domain growth: Mo + S atoms glide across β-boundary; top S atoms glide toward γ-boundary [s:018][s:019].
9. Transformed area grows exponentially with dose above threshold $D_0 \approx 40\ \text{MeV/nm}^2$ [s:026].
10. EELS distinguishes β-boundary (S-Mo₄, flattened second L₂,₃ peak at 178 eV) from γ-boundary (threefold S, no significant L-edge difference) [s:023][s:024].

## 5. Concrete Walkthrough / Core Equation
The phase transformation area follows an exponential dose-dependence: $A \propto e^{\sigma(D-D_0)}$ [s:026]. We verify this identity with fixed parameters from the paper. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from [s:026]: D0 ≈ 40 MeV/nm², σ ≈ 0.028–0.061
D0 = 40.0  # MeV/nm² threshold
sigma = 0.04  # within reported range 0.028–0.061

# Verify exponential growth identity: A(D) = A0 * exp(sigma * (D - D0))
# For D >= D0, area grows; for D < D0, area is negligible
D_above = 80.0  # MeV/nm², well above threshold
D_below = 20.0  # MeV/nm², below threshold

A_above = np.exp(sigma * (D_above - D0))
A_below = np.exp(sigma * (D_below - D0))

# Above threshold: area should be large (>1)
assert A_above > 1.0, f"A_above={A_above} should be >1"
# Below threshold: area should be small (<1)
assert A_below < 1.0, f"A_below={A_below} should be <1"
# Verify ratio matches exp(sigma * delta_D)
delta_D = D_above - D_below
ratio = A_above / A_below
assert np.isclose(ratio, np.exp(sigma * delta_D)), "Exponential identity failed"
# Verify threshold behavior: at D=D0, A should equal 1 (normalized)
A_at_threshold = np.exp(sigma * (D0 - D0))
assert np.isclose(A_at_threshold, 1.0), "Threshold normalization failed"
```

## 6. Verification & Where It Breaks
The α-phase precursor is indispensable: it always consists of three or four MoS₂ zigzag chains and never expands in width, with no atom loss during formation and elongation [s:016]. The reversible transformation between 2H and α-phase (where the left part of a bottom α-phase disappears and recovers to original 2H) proves no massive atom loss occurs [s:016]. However, prolonged e-beam irradiation occasionally leads to loss of a MoS₂ zigzag chain and forms an agglomerated structure on the surface [s:016]. The α-phase hardly forms at room temperatures, confirming thermal activation (400–700 °C) is essential [s:016]. The phase transformation happens only at the e-beam scanning area, meaning the e-beam is definitely required to displace S atoms out-of-plane [s:011][s:016]. These structures were so far fabricated only in an electron microscope and their functions have not yet been experimentally confirmed; the transfer process and preventing surface contaminations are still obstacles to go beyond [s:031]. The 1T→1T' transition structure has not been found yet [s:030].
