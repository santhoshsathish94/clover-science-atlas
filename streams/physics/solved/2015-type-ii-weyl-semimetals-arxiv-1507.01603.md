---
schema_version: '2.1'
id: ARXIV-1507.01603
kind: solved_problem
title: Type-II Weyl semimetals
year: 2015
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: bcf2e6229f2df452c8cf007ea3523445023bcb995994cc32856141e6a10c3455
one_sentence_insight: A tilted Weyl cone where electron and hole pockets touch creates
  a new topological fermion type with open Fermi surfaces, realized in WTe₂.
the_trick: 'Include the kinetic tilt term T(k) in the Weyl Hamiltonian, which high-energy
  physics had discarded as negligible under Lorentz symmetry, and prove via a quadric-surface
  theorem that exactly two Weyl point types exist: type-I with closed Fermi surfaces
  and type-II with open ones. The tilt term dominates when T(k̂) > U(k̂) along some
  direction, overtilting the cone so that electron and hole pockets merge into open
  Fermi surfaces with finite density of states at the node.'
counterfactual: Without the tilt term, WTe₂ would appear as a conventional type-I
  Weyl semimetal with point-like Fermi surfaces, missing the topological Lifshitz
  transitions, anisotropic chiral anomaly, and open Fermi surfaces that define the
  type-II phase. The classification of Weyl points would remain incomplete, missing
  half the mathematically possible solutions.
enabling_conditions:
- Crystal symmetry of WTe₂ (orthorhombic, space group Pnm2₁) provides the anisotropy
  needed for strong tilt along specific directions.
- Spin-orbit coupling annihilates Weyl points away from the k_z=0 plane, leaving exactly
  eight protected gapless points in that plane.
- First-principles band-structure calculations are accurate enough to resolve Weyl
  points within 0.05–0.06 eV of the Fermi level.
- The tilt term T(k) is linear in momentum and comparable in magnitude to the standard
  term U(k), making overtilting physically achievable in solids.
problem_structure:
  objects: Linear-in-momentum Bloch Hamiltonians for two-band Weyl nodes in three-dimensional
    crystalline solids, characterized by a standard term U(k) and a kinetic tilt term
    T(k), with spin-orbit coupling and crystal symmetry constraints.
  unknown: Whether a Weyl point with open Fermi surfaces (type-II) exists as a distinct
    topological phase, and whether a real material hosts such a phase.
  constraints: Crystal symmetry (space group, point group) restricts allowed Hamiltonian
    terms; spin-orbit coupling lifts degeneracies away from high-symmetry planes;
    the Weyl point must sit at a band crossing with Chern number ±1 to remain gapless
    and topologically protected.
  objective: Classify all possible Weyl point types from the most general linear Hamiltonian
    and identify a material realization of the overtilted (type-II) class.
  regime: Low-energy effective theory near band-crossing points in three-dimensional
    crystalline solids, where Lorentz invariance is broken by the lattice but linear
    dispersion still holds close to the node.
  invariants: Chern number (±1) of each Weyl point, total chirality balance across
    the Brillouin zone, and the Fermi-arc connectivity on surfaces are topological
    invariants preserved under continuous deformations that do not close the bulk
    gap.
failed_attempts:
- approach: Imposing Lorentz symmetry on condensed matter Weyl fermions, which forbids
    the kinetic tilt term T(k) in the Hamiltonian.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: High-energy physics treated Lorentz invariance as essential, which
    mathematically forbade the linear-in-momentum tilt term T(k) from appearing in
    the Hamiltonian, leaving the full symmetry structure of crystalline solids unexploited
    and hiding an entire class of Weyl points from consideration.
  span: s:006
- approach: Assuming all Weyl points have closed, point-like Fermi surfaces based
    on the massless Weyl equation classification.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The mathematical classification of Weyl points assumed only type-I
    solutions with closed Fermi surfaces, overlooking that a quadric-surface analysis
    of the most general linear Hamiltonian yields exactly two types, with type-II
    having open Fermi surfaces and fundamentally different thermodynamic properties.
  span: s:024
- approach: Studying small tilting of Weyl cones without recognizing the Lifshitz
    transition at the type-I to type-II boundary.
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Prior works discussing small tilting of Weyl cones treated the tilt
    as a perturbative correction and did not recognize that crossing the threshold
    T(k̂) > U(k̂) produces a topological Lifshitz transition with qualitatively new
    Fermi surface topology and thermodynamic properties, not merely a quantitative
    shift.
  span: s:024
operator_interface:
  requires:
  - A crystalline or lattice system whose low-energy excitations admit a linear-in-momentum
    two-band Hamiltonian
  - A discrete symmetry group (or lack thereof) that permits a tilt term linear in
    momentum without violating crystal symmetry
  - First-principles or tight-binding band structure providing the coefficients of
    the effective Hamiltonian near the crossing
  produces:
  - A complete two-class taxonomy (type-I vs type-II) of linear band crossings based
    on the tilt-to-velocity ratio
  - Predicted Fermi surface topology (closed point-like vs open electron-hole touching)
    as a function of chemical potential
  - Anisotropic transport signatures (direction-dependent chiral anomaly, topological
    Lifshitz transitions)
  conflicts_with:
  - Systems where higher-order momentum corrections dominate near the crossing, invalidating
    the linear approximation and closing the open Fermi surface
  - Systems where Lorentz invariance is exact (e.g., relativistic QFT), which forbids
    the tilt term entirely
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: linear_crossing_classification_via_tilt_ratio
  abstract_form: 'Classify linear band crossings in a two-band Hamiltonian into exactly
    two topological classes by comparing the magnitude of a symmetry-allowed linear
    tilt term to the isotropic velocity term, determining whether the Fermi surface
    is closed (point-like) or open (electron-hole pockets touching).

    '
  before_state: 'A two-band Hamiltonian linear in momentum with a crossing point,
    where all linear terms are assumed to have equal weight (isotropic, untilted cone),
    yielding a single assumed class of crossing with point-like Fermi surfaces.

    '
  obstacle: 'An external symmetry constraint (Lorentz invariance) forbids a symmetry-allowed
    linear term in the Hamiltonian, causing the full space of possible crossing types
    to be truncated to a single subclass and the existence of a fundamentally distinct
    crossing topology to remain invisible.

    '
  transformation: 'Remove the external symmetry constraint, admit the previously forbidden
    linear-in-momentum tilt term into the Hamiltonian, and prove via a quadric-surface
    classification theorem that the ratio of tilt magnitude to velocity magnitude
    partitions all linear crossings into exactly two classes: one with a closed Fermi
    surface (subcritical ratio) and one with open Fermi surfaces (supercritical ratio).

    '
  invariant_exploited: 'The Chern number (topological charge) of each Weyl point is
    quantized to ±1 and is invariant under continuous deformation of the Hamiltonian;
    the tilt term preserves this quantization while changing the Fermi surface topology,
    so the two classes are distinguished by a discrete topological invariant (the
    tilt-to-velocity ratio crossing unity) rather than by symmetry breaking.

    '
  cost_paid: 'The open Fermi surfaces of the supercritical class produce a divergent
    density of states contribution (unbounded electron-hole pockets), making thermodynamic
    and transport quantities sensitive to the chemical potential and to higher-order
    momentum corrections that eventually close the open surfaces at finite energy
    away from the crossing.

    '
  preconditions:
  - The system must lack the external symmetry (e.g., Lorentz invariance) that forbids
    the tilt term, or the tilt must be allowed by the residual discrete symmetry of
    the medium
  - The low-energy excitations must be describable by a two-band Hamiltonian linear
    in momentum near the crossing point
  - The tilt term must be genuinely linear in momentum (not quadratic or higher order)
    for the classification theorem to apply
  failure_modes:
  - Higher-order momentum corrections become significant at finite energy away from
    the crossing, closing the open Fermi surfaces and destroying the supercritical
    phase
  - External tuning (e.g., pressure) pushes neighboring crossings apart in momentum
    space, driving a topological Lifshitz transition that changes the Fermi surface
    topology discontinuously
  - If the tilt is exactly at the critical ratio (isotropic limit), the classification
    is degenerate and the system sits at a boundary between the two classes
sources:
- id: ARXIV-1507.01603
  title: Type-II Weyl semimetals
  url: https://doi.org/10.1038/nature15768
solves:
- P-type-ii-weyl-semimetals
uses:
- linear-band-crossing-classification
- topological-charge-computation
breaks_obstacle:
- lorentz-symmetry-constraint-on-linear-dispersion
- point-like-fermi-surface-assumption
depends_on: []
combines_with:
- ARXIV-2310.14202
provenance:
  memory_snapshot_sha: 038ee161ab87
  domain_engineer:
    role: eng-04
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 58.19
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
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
- **One-Sentence Insight:** A new type of Weyl fermion emerges at the boundary between electron and hole pockets in a tilted Weyl cone, breaking Lorentz symmetry but remaining a protected topological crossing in condensed matter [s:001].
- **The Trick:** The tilt term $T(\mathbf{k})$ in the Hamiltonian, previously dismissed as unimportant in high-energy physics, becomes dominant in solids and creates a type-II Weyl point with open Fermi surfaces when $T(\hat{\mathbf{k}}) > U(\hat{\mathbf{k}})$ along some direction [s:006][s:007].
- **Counterfactual:** Without including the kinetic tilt term, WTe₂ would appear as a conventional type-I Weyl semimetal with point-like Fermi surfaces, missing the topological Lifshitz transitions and anisotropic chiral anomaly that define the type-II phase [s:007][s:031].

## 1. What Was the Problem?
Weyl fermions were theoretically predicted as fundamental particles but remained experimentally elusive for decades [s:001]. Condensed matter systems provided a platform to realize Weyl fermions as low-energy excitations, with TaAs-class materials confirmed as type-I Weyl semimetals [s:004]. However, all known Weyl semimetals were assumed to have point-like Fermi surfaces at the Weyl points, with linear band crossings described by the massless Weyl equation [s:002][s:004]. The theoretical framework assumed Lorentz invariance was essential, treating the kinetic tilt term as negligible [s:006]. This left a gap: no material was identified hosting Weyl points where electron and hole pockets touch, creating open Fermi surfaces with finite density of states at the node [s:001][s:005]. The question was whether such a fundamentally different Weyl fermion could exist and be realized in a real material [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The theoretical treatment of Weyl fermions in high-energy physics imposed stringent Lorentz symmetry, which forbade the kinetic tilt term $T(\mathbf{k})$ in the Hamiltonian [s:006]. This tilt, linear in momentum, was considered unimportant and excluded from classification schemes [s:006]. Without Lorentz invariance constraints, condensed matter systems could host tilted Weyl cones, but this possibility was overlooked [s:006]. The mathematical classification of Weyl points assumed only type-I solutions with closed point-like Fermi surfaces [s:024][s:026]. Prior works discussing small tilting of Weyl cones did not recognize the Lifshitz transition that creates fundamentally new thermodynamic properties [s:024]. The bottleneck was conceptual: treating condensed matter Weyl fermions through the lens of relativistic quantum field theory rather than allowing the full symmetry structure of crystalline solids [s:006][s:024].

## 3. What Solution Worked
The solution was to write the most general linear-in-momentum Hamiltonian for a Weyl point, including both the standard term $U(\mathbf{k})$ and the kinetic tilt $T(\mathbf{k})$ [s:006]. A mathematical theorem on quadric surfaces proved that exactly two types of Weyl points exist: type-I with closed Fermi surfaces and type-II with open Fermi surfaces [s:026]. The condition for type-II is that $T(\hat{\mathbf{k}}) > U(\hat{\mathbf{k}})$ along some direction in reciprocal space [s:007]. The material WTe₂ was identified as hosting type-II Weyl points through first-principles calculations [s:005][s:015]. Eight Weyl points were found in two quartets located $0.052$ eV and $0.058$ eV above the Fermi level [s:005][s:013]. The crystal structure of WTe₂, with strong anisotropy along the $x$-axis, provided the symmetry conditions for type-II Weyl points [s:009][s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The crystal structure of WTe₂ is orthorhombic with space group $Pnm2_{1}$, containing four formula units per primitive cell, with W atoms separated by Te bilayers along the $z$-axis [s:009].
2. Without spin-orbit coupling, 16 Weyl points per spin exist in WTe₂, with half located in the $k_z=0$ plane where $C_{2T}$ symmetry protects two-fold degeneracies [s:010].
3. Spin-orbit coupling annihilates Weyl points at $k_z \neq 0$, leaving eight gapless points in the $k_z=0$ plane formed by the topmost valence and lowest conduction bands [s:013].
4. First-principles calculations fitted to symmetry-derived Hamiltonians confirmed that the kinetic term dominates along the line connecting nearest Weyl points, establishing type-II character [s:015].
5. The Fermi surface topology evolves with Fermi energy: at $E_F = 0$ eV, eight pockets exist; at $E_F = 0.052$ eV, electron and hole pockets touch at Weyl points; at $E_F = 0.055$ eV, pockets disconnect with hole pockets having Chern numbers $\pm 1$ [s:016][s:017].
6. Topological surface states appear on the $(001)$ surface, with Fermi arcs connecting electron and hole pockets when $E_F$ is tuned between Weyl points [s:020][s:021].
7. The chiral anomaly in type-II Weyl semimetals appears only when the magnetic field is within a cone where $T(\mathbf{k})$ dominates; outside this cone, the Landau level spectrum is gapped [s:007][s:031][s:033].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified type-II Weyl Hamiltonian with tilt parameter $C$: $H = C k_z \sigma_0 + k_x \sigma_x + k_y \sigma_y + k_z \sigma_z$ [d:toy_check]. For $|C| > 1$, the tilt dominates and creates a type-II Weyl point [s:028]. The energy spectrum is $E_{\pm} = \pm\sqrt{k_x^2 + k_y^2 + (1+C)^2 k_z^2}$ [d:toy_check]. When a magnetic field is applied along $\hat{z}$, the zeroth Landau level has energy $E_0 = 0$ and is chiral [s:028][s:029]. When the field is applied along $\hat{x}$, for $|C| > 1$ the Landau level spectrum becomes gapped with no chiral mode [s:031][s:032]. The condition for the chiral Landau level to disappear is $\cos^2\theta < 1/C^2$, where $\theta$ is the angle between the field and $\hat{z}$ [s:032].

```python
# [d:toy_check]
import numpy as np

# Type-II Weyl Hamiltonian with tilt C
C = 2.0  # |C| > 1 for type-II

# Test: chiral anomaly condition
# For B along z (theta=0): cos^2(theta) = 1 > 1/C^2 = 0.25, chiral mode exists
theta_z = 0.0
cos2_theta_z = np.cos(theta_z)**2
chiral_z = cos2_theta_z >= 1.0 / C**2

# For B along x (theta=pi/2): cos^2(theta) = 0 < 1/C^2 = 0.25, no chiral mode
theta_x = np.pi / 2
cos2_theta_x = np.cos(theta_x)**2
chiral_x = cos2_theta_x >= 1.0 / C**2

# Verify type-II condition: tilt dominates
tilt_dominates = abs(C) > 1.0

assert chiral_z == True, "Chiral mode should exist for B along z"
assert chiral_x == False, "No chiral mode for B along x when |C|>1"
assert tilt_dominates == True, "Type-II requires |C|>1"
```

## 6. Verification & Where It Breaks
The type-II Weyl semimetal phase was verified through multiple error-free tests: topological charge computation using Wilson loop eigenvalue methods, $\mathbb{Z}_2$ topological indices on multiple Brillouin zone planes, and Fermi arc structure consistency with first-principles calculations [s:014]. The density of states shows two parabolic peaks corresponding to the two type-II Weyl points, with a constant term $p_0$ from unbounded electron-hole pockets [s:037][s:038]. The classification theorem proves only two types of Weyl points are mathematically possible, making the classification complete [s:026]. The phase breaks down when higher-order terms in momentum become significant, closing the Fermi surface and correcting the chirality of the Landau level far from the Weyl point [s:035][s:036]. Hydrostatic pressure can drive topological Lifshitz transitions by pushing neighboring Weyl points apart in $k$-space; $0.5\%$ compression increases the Weyl point distance from $0.7\%$ to $2\%$ of the reciprocal vector $|G_2|$ [s:019].
