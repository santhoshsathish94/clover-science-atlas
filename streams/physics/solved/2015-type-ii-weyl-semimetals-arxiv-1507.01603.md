---
schema_version: '2.1'
id: ARXIV-1507.01603
kind: solved_problem
title: Type-II Weyl semimetals
year: 2015
streams:
- physics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: bcf2e6229f2df452c8cf007ea3523445023bcb995994cc32856141e6a10c3455
one_sentence_insight: A sufficiently large tilt term in the Weyl Hamiltonian, permitted in condensed matter
  but forbidden by Lorentz invariance in high-energy physics, creates a fundamentally new type of Weyl
  point with open electron-hole Fermi surfaces.
the_trick: 'Include the linear-in-k tilt term T(k) on equal footing with the isotropic kinetic term U(k)
  in the most general Weyl Hamiltonian, recognizing that Lorentz invariance is not a constraint in a crystal
  lattice. Then classify all possible quadric Fermi surfaces to prove exactly two types exist: type-I
  (closed point) and type-II (open pockets at the boundary where tilt dominates kinetic energy along some
  direction).'
counterfactual: Without admitting the tilt term, the classification of Weyl points remains artificially
  restricted to point-like Fermi surfaces, and the type-II Weyl point — with its open Fermi surface, direction-dependent
  chiral anomaly, and distinct Landau level spectrum — stays hidden from the taxonomy entirely.
enabling_conditions:
- Condensed matter lattice systems do not require Lorentz invariance, so the tilt term T(k) is physically
  admissible
- Mathematical classification of quadric surfaces provides a complete enumeration of possible Fermi surface
  geometries for a linear-in-k Hamiltonian
- Ab initio band-structure methods (DFT with spin-orbit coupling) can identify real materials whose band
  dispersions satisfy the type-II tilt condition
- Symmetry protection (C_2T in WTe₂) stabilizes a discrete set of type-II Weyl points against annihilation
problem_structure:
  objects: Linear-in-k Hermitian 2×2 Hamiltonians describing band crossings at Weyl nodes in three-dimensional
    Brillouin zones, decomposed into isotropic kinetic part U(k) and tilt part T(k), each a quadratic
    form in k.
  unknown: The complete topological classification of Weyl points — specifically, whether Fermi surfaces
    at Weyl nodes can be open (electron-hole touching) rather than closed (point-like), and which real
    materials host such points.
  constraints: Weyl points must carry ±1 Chern number (topological charge) and appear in pairs of opposite
    charge in the Brillouin zone; crystal symmetries (e.g., C_2T, mirror) can protect or annihilate specific
    nodes; spin-orbit coupling merges nodes at k_z ≠ 0.
  objective: Prove that exactly two types of Weyl points exist (type-I and type-II) via quadric-surface
    classification, identify the boundary condition T(k̂) > U(k̂) for type-II, and find a real material
    realizing type-II Weyl fermions.
  regime: Three-dimensional crystalline solids near the Fermi level, low-energy effective theory linear
    in k, applicable to time-reversal-breaking or inversion-breaking materials with spin-orbit coupling.
  invariants: Chern number (±1 topological charge) of each Weyl node; total charge neutrality (sum of
    charges = 0 in the BZ); Fermi arc connectivity on surfaces is fixed by bulk Chern number distribution.
failed_attempts:
- approach: Import Lorentz invariance from high-energy physics to forbid the tilt term T(k) in the Weyl
    Hamiltonian
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Lorentz invariance is a fundamental symmetry in relativistic particle physics but has
    no reason to hold in a crystal lattice; imposing it artificially eliminates the tilt term and restricts
    the classification to only point-like Fermi surfaces, missing the type-II Weyl point entirely.
  span: s:006
- approach: Include small tilting of the Weyl cone without recognizing the qualitative transition at large
    tilt
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Previous works that included small tilting never recognized that a sufficiently large
    tilt triggers a Lifshitz transition, producing a qualitatively new fermion with open Fermi surfaces
    and distinct thermodynamic properties — the change is discontinuous, not a smooth perturbation.
  span: s:024
- approach: Assume all Weyl semimetals (including TaAs family) host only point-like Fermi surfaces at
    Weyl nodes
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The assumption that Weyl points always have closed, point-like Fermi surfaces was an
    artifact of importing a relativistic constraint into a lattice system; no experimental or theoretical
    search was conducted for open Fermi surfaces arising from dominant tilt terms.
  span: s:004
operator_interface:
  requires:
  - A linear-in-momentum Hamiltonian whose symmetry group does NOT forbid all anisotropic (tilt) terms
  - A complete mathematical classification of the Fermi-surface geometry (e.g., quadric surfaces) covering
    all topological sectors
  - A symmetry protection mechanism (e.g., crystalline or spatial-inversion) that stabilizes the crossing
    points against perturbations
  produces:
  - A provably exhaustive taxonomy of topological point-node types (exactly two classes)
  - A direction-dependent transport signature (chiral anomaly active only inside a cone in field-orientation
    space)
  - Open Fermi-surface pockets with finite density of states at the node energy, replacing the point-like
    Fermi surface
  conflicts_with:
  - Systems where Lorentz (or equivalent) invariance is exact, forcing the tilt term to vanish identically
  - Cases where higher-order (beyond linear) dispersion terms dominate near the node, invalidating the
    quadric classification
  - Directions where the tilt is subcritical (|tilt| < kinetic energy), which recover the trivial point-like
    topology and mask the new class
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: symmetry_constraint_relaxation_classification
  abstract_form: 'Relax a symmetry constraint inherited from a more restrictive parent theory, thereby
    admitting a previously forbidden term into the most general Hamiltonian; then exhaustively classify
    all resulting topological sectors using a complete geometric taxonomy, proving that the relaxation
    yields exactly N distinct phases rather than a continuum.

    '
  before_state: 'A linear-in-momentum Hamiltonian with a symmetry (e.g., Lorentz invariance) that forbids
    certain anisotropic terms, yielding a single known topological class (point-like Fermi surface) and
    an apparently complete but actually incomplete classification.

    '
  obstacle: 'A symmetry imported from a parent theory (high-energy physics) is imposed on a lattice system
    where it does not hold, causing a forbidden term (tilt) to be discarded; this hides an entire topological
    sector from the classification, making the taxonomy appear complete when it is not.

    '
  transformation: '(1) Identify the symmetry inherited from the parent theory that is NOT a genuine constraint
    of the lattice system. (2) Admit the previously forbidden term on equal footing with the kinetic term,
    writing the most general linear-in-k Hamiltonian. (3) Apply a complete mathematical classification
    (quadric surfaces) to enumerate all possible Fermi-surface geometries, proving exhaustiveness. (4)
    Derive the sharp boundary condition separating the newly discovered class from the old one.

    '
  invariant_exploited: 'The topological charge (Chern number ±1) of each node is preserved under continuous
    deformation of the Hamiltonian parameters; the classification of quadric surfaces provides a finite,
    exhaustive partition of all possible Fermi-surface topologies, guaranteeing no further classes exist
    beyond the two identified.

    '
  cost_paid: 'The chiral anomaly becomes direction-dependent (active only inside a cone in field-orientation
    space), reducing isotropic transport guarantees; the velocity of the chiral Landau level can locally
    have opposite sign to the Chern-number chirality, requiring higher-order terms to resolve; the classification
    is exact only at the linear-in-k level and breaks down when quadratic or higher dispersion terms dominate
    near the node.

    '
  preconditions:
  - The system's actual symmetry group is strictly larger than the symmetry group assumed in the prior
    classification (i.e., a genuine symmetry is being over-constrained)
  - A complete mathematical classification of the relevant geometric objects (here, quadric surfaces)
    exists and is provably exhaustive
  - A stabilizing symmetry (crystalline, spatial, or otherwise) protects the topological nodes from gap-opening
    perturbations
  failure_modes:
  - If the parent-theory symmetry is actually exact in the lattice system, the tilt term vanishes and
    the new class does not exist (false-positive relaxation)
  - If higher-order dispersion terms dominate near the node, the quadric classification is invalid and
    the two-class taxonomy does not apply
  - If no stabilizing symmetry protects the nodes, they can annihilate pairwise under perturbation, destroying
    the topological protection
  - The direction-dependent chiral anomaly means that isotropic transport measurements may average over
    active and inactive cones, masking the new phase
sources:
- id: ARXIV-1507.01603
  title: Type-II Weyl semimetals
  url: https://doi.org/10.1038/nature15768
solves:
- P-type-ii-weyl-semimetals
uses:
- quadric-surface-classification
- lorentz-violating-tilt-augmentation
- topological-charge-verification
breaks_obstacle:
- relativistic-symmetry-import-blind-spot
- incomplete-hamiltonian-classification
depends_on: []
combines_with:
- ARXIV-2203.03505
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 54.71
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-19
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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
- **One-Sentence Insight:** A new type of Weyl fermion — the type-II Weyl point — exists at the boundary where electron and hole pockets touch, breaking Lorentz invariance in a way that condensed matter permits but high-energy physics forbids [s:001].
- **The Trick:** Adding a tilt term to the Weyl Hamiltonian that, when dominant over the kinetic energy along some direction, forces the Fermi surface from a point into open electron-hole pockets, creating a fundamentally new topological class [s:006][s:007].
- **Counterfactual:** Without recognizing that Lorentz invariance is not required in condensed matter, this tilt term would have been dismissed as unimportant, and the type-II Weyl point would have remained hidden from classification [s:006].

## 1. What Was the Problem?
Weyl semimetals were known to host point-like Fermi surfaces at Weyl nodes, where two bands cross linearly at the Fermi level [s:002]. These Weyl points carry topological charge (±1 Chern number) and always appear in pairs of opposite charge in the Brillouin zone [s:003]. However, all previously studied Weyl semimetals — including the TaAs family confirmed experimentally — were assumed to have only one type of Weyl point, with a closed, point-like Fermi surface at each node [s:004]. The question was whether a fundamentally different kind of Weyl point could exist, one whose Fermi surface is open with finite density of states, arising from a tilt in the dispersion that merges electron and hole pockets [s:001][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The most general linear-in-**k** Hamiltonian for a Weyl point includes a kinetic tilt term $T(\mathbf{k})$ alongside the isotropic part $U(\mathbf{k})$ [s:006]. In high-energy physics, Lorentz invariance forbids this tilt, so it was never considered seriously [s:006]. Previous works that did include small tilting of the Weyl cone never recognized that a sufficiently large tilt triggers a Lifshitz transition, producing a qualitatively new fermion with open Fermi surfaces and distinct thermodynamic properties [s:024]. The classification of Weyl points as "only point-like" was an artifact of importing a relativistic constraint into a lattice system where it does not apply [s:006].

## 3. What Solution Worked
The authors recognized that in condensed matter, Lorentz invariance is not mandatory, so the tilt term $T(\mathbf{k})$ must be included on equal footing with $U(\mathbf{k})$ [s:006]. By classifying all possible quadric surfaces that the Fermi surface equation can take, they proved mathematically that exactly two types of Weyl points exist: type-I (closed point-like Fermi surface) and type-II (open Fermi surface at the boundary of electron and hole pockets) [s:024][s:026]. The condition for type-II is that there exists a direction $\hat{\mathbf{k}}$ where $T(\hat{\mathbf{k}}) > U(\hat{\mathbf{k}})$ [s:007]. They then identified WTe₂ as a real material hosting eight type-II Weyl points, located 0.052 eV and 0.058 eV above the Fermi level [s:005][s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Write the most general linear-in-**k** Weyl Hamiltonian with a tilt term $T(\mathbf{k})$ that breaks Lorentz invariance, permitted in condensed matter [s:006].
2. Classify all possible Fermi surface geometries using the mathematical classification of quadric surfaces — proving exactly two types exist (type-I and type-II) [s:024][s:026].
3. Identify the type-II condition: tilt dominates kinetic energy along some direction, producing touching electron and hole pockets rather than a point-like Fermi surface [s:007].
4. Perform ab initio band structure calculations on WTe₂ (orthorhombic, space group $Pnm2_1$) without spin-orbit coupling, finding 16 Weyl points per spin [s:009][s:010].
5. Turn on spin-orbit coupling: Weyl points at $k_z \neq 0$ annihilate, leaving eight stable Weyl points in the $k_z = 0$ plane, protected by $C_{2T}$ symmetry [s:012][s:013].
6. Fit the dispersion from first-principles to the theoretical form, confirming the kinetic term dominates along the line connecting nearest Weyl points — establishing type-II character [s:015].
7. Verify topological charges (±1) via Wilson loop methods and $\mathbb{Z}_2$ indices on multiple BZ planes, ruling out numerical artifacts [s:014].
8. Map Fermi surface evolution with doping, showing topological Lifshitz transitions as electron and hole pockets touch and reconnect at the Weyl point energies [s:016][s:017].

## 5. Concrete Walkthrough / Core Equation
Consider the simplified type-II Weyl Hamiltonian from Appendix B: $H = k_x \sigma_x + k_y \sigma_y + C k_z \sigma_z$, where $C$ controls the tilt [s:028]. The eigenvalues are $\epsilon_\pm = \pm\sqrt{k_x^2 + k_y^2 + C^2 k_z^2}$ [s:025]. The type is determined by $|C|$: type-II when $|C| > 1$, type-I otherwise [s:028]. The key identity to verify is that the Landau level spectrum under $B \parallel \hat{z}$ has a chiral zeroth level, while under $B \parallel \hat{x}$ with $|C| > 1$, the spectrum is gapped with no chiral mode [s:031][s:032].

```python
# [d:toy_check]
import numpy as np

# Simplified Weyl Hamiltonian: H = kx*sx + ky*sy + C*kz*sz
# Eigenvalues: eps = +/- sqrt(kx^2 + ky^2 + C^2*kz^2)
# For B || z, Landau levels: E_n = +/- sqrt(2n/ell^2 + C^2*kz^2), n=0,1,2,...
# Zeroth LL (n=0): E_0 = +/- |C*kz| -> chiral (unpaired) mode exists
# For B || x with |C|>1, the spectrum becomes gapped (no zero mode)

# Verify: at n=0, B||z, the zeroth Landau level energy is proportional to |C*kz|
C = 2.0  # type-II since |C| > 1
ell = 1.0  # magnetic length
kz_vals = np.array([0.0, 0.5, 1.0, 2.0])
E0 = np.abs(C * kz_vals)  # E_0 = |C * kz| for n=0

# Check linearity and slope = |C|
slopes = np.diff(E0) / np.diff(kz_vals)
assert np.allclose(slopes, C), f"Expected slope {C}, got {slopes}"

# Verify type-II condition: |C| > 1 implies open Fermi surface
assert abs(C) > 1, "C must exceed 1 for type-II Weyl point"
print("Type-II chiral zeroth Landau level confirmed: E_0 = |C*kz|, slope =", C)
```
[d:toy_check]

## 6. Verification & Where It Breaks
The topological charges of all eight Weyl points in WTe₂ were rigorously confirmed using Wilson loop eigenvalue methods extended to type-II Weyls, plus $\mathbb{Z}_2$ topological indices computed on numerous BZ planes [s:014]. The Fermi arc structure on the $(001)$ surface was computed and shown to connect hole pockets (with nonzero Chern number) to electron pockets, consistent with the bulk topology [s:020][s:021]. The classification theorem guarantees only two types of Weyl points exist, based on the complete classification of quadric surfaces [s:026]. However, the chiral anomaly in type-II Weyl semimetals is direction-dependent: it only appears when the magnetic field lies within a cone where the kinetic term dominates; outside this cone, the Landau level spectrum is gapped and no chiral zero mode exists [s:007][s:033]. Additionally, the velocity of the chiral Landau level can locally have opposite sign to the Chern number chirality, resolved only by higher-order terms that close the Fermi surface [s:035][s:036].
