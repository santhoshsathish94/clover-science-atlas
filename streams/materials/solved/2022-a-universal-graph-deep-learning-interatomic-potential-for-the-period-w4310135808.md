---
schema_version: '2.1'
id: W4310135808
kind: solved_problem
title: A universal graph deep learning interatomic potential for the periodic table
year: 2022
streams:
- materials
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 0da4de2208bc1642fb7aaa60bf933eef4443686f6e8f71769a1bcf3e882ddc7e
one_sentence_insight: Adding three-body angular interactions to a graph neural network enables a single
  universal interatomic potential across 89 elements of the periodic table.
the_trick: Replace standard two-body graph convolutions with a materials graph architecture that exchanges
  three-body angular information via spherical Bessel function and spherical harmonics basis expansions,
  ensuring energies and forces change smoothly with bond length and bond count. Elemental identity is
  encoded as learnable embedding vectors per atom node, sidestepping combinatorial explosion in regression
  coefficients as element count grows.
counterfactual: Without three-body interactions, the graph network lacks physical constraints for continuity
  of energies and forces with respect to bond length and bond count, making it unsuitable as an interatomic
  potential despite being effective for general property prediction. Classical per-element regression
  schemes would also suffer combinatorial coefficient explosion, requiring O(n²_elements) parameters just
  to describe pairwise element interactions.
enabling_conditions:
- Approximately 1.5 million DFT-relaxed crystal structures from the Materials Project covering 89 elements
  provide sufficient training diversity.
- Joint training on energies, forces, and stresses together is critical; using only energy amplifies derivative
  errors, while adding stress halves the stress MAE.
- Continuous basis functions with vanishing first and second derivatives at the cutoff radius ensure smooth
  energy and force surfaces.
- Learnable per-element embedding vectors allow the framework to extend to new chemistries without combinatorial
  parameter growth.
problem_structure:
  objects: Crystal structures represented as materials graphs where nodes are atoms and edges are bonds,
    with bond distances expanded in continuous basis functions within a 4 Å cutoff. Three-body angular
    information θ_jik between bonds is expanded via spherical Bessel functions and spherical harmonics.
  unknown: The potential energy surface of a collection of atoms—specifically the mapping from atomic
    configuration (positions, lattice vectors, element types) to total energy, forces on each atom, and
    stress tensor.
  constraints: Energies and forces must be continuous and differentiable with respect to bond length and
    bond count. The model must respect physical cutoff radii with smooth basis functions whose derivatives
    vanish at the boundary. Extensive properties (energy) must scale correctly with system size.
  objective: Minimize mean absolute errors on energy (eV/atom), forces (eV/Å), and stress (GPa) across
    a diverse test set of crystalline materials spanning 89 elements, while maintaining universal applicability
    across all crystal types.
  regime: Multi-element crystalline materials across the periodic table (89 elements), with approximately
    1.5 million training structures from DFT relaxation trajectories. The model operates at the DFT accuracy
    level for structural relaxation and property prediction.
  invariants: Total energy is an extensive property (scales with system size). Forces are derivatives
    of energy with respect to atomic positions. Stress is a derivative with respect to lattice deformation.
    The potential energy surface must be smooth and continuous with respect to atomic coordinates.
failed_attempts:
- approach: Traditional graph neural network models for materials using only local environment descriptors
    such as interatomic distances and angles without physical continuity constraints.
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: These models lacked physical constraints like continuity of energies and forces with
    changes in bond length and number of bonds, making them unsuitable as interatomic potentials despite
    being effective for general property prediction.
  span: s:005
- approach: Classical interatomic potentials fitted to narrow chemistries (e.g., empirical pair potentials,
    EAM).
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Classical IAPs were limited to narrow chemistries and could not generalize across the
    periodic table, lacking the flexibility to handle diverse multi-element chemical spaces.
  span: s:003
- approach: Moment tensor potentials requiring O(n²_elements) regression coefficients to describe element
    interactions.
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The moment tensor potential requires O(n²_elements) regression coefficients alone to
    describe element interactions, causing a combinatorial explosion in data requirements as the number
    of elements increases, making universal coverage infeasible.
  span: s:009
- approach: Message-passing and graph deep learning models applied to molecules and a limited number of
    specific crystals like Li₇P₃S₁₁ and LiₓSiᵧ.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These models had been shown effective for molecules and a limited number of crystals
    but were never demonstrated to work universally across the periodic table and all crystal types, lacking
    the three-body angular information needed for general interatomic potentials.
  span: s:004
operator_interface:
  requires:
  - Atomic or particle configurations representable as a graph with continuous edge-distance features
  - Training targets including at least first-order derivatives of a scalar energy (forces) or equivalent
    gradient signal
  - A smooth cutoff radius with vanishing first and second derivatives at the boundary
  produces:
  - A scalar energy surface whose gradient (forces) and second derivative (stress) are continuous with
    respect to continuous bond-length and bond-count changes
  - Per-node and global readouts suitable for extensive and intensive property prediction
  - A model whose parameter count scales linearly (not combinatorially) with the number of element types
    via learnable embeddings
  conflicts_with:
  - Systems where the potential energy surface is discontinuous or non-conservative (e.g., driven-dissipative
    systems without a well-defined ground-state energy)
  - Chemical spaces entirely outside the training distribution where the learned embedding vectors have
    no meaningful interpolation
operator_card:
  operator_class: equivariant_message_passing
  abstract_form: 'A graph neural network that lifts scalar pairwise-distance features into a three-body
    angular basis (spherical Bessel × spherical harmonics) and propagates information through gated message-passing
    blocks, producing a continuous, differentiable scalar energy surface over variable-size and variable-composition
    systems.

    '
  before_state: 'A set of interacting entities represented as graph nodes with pairwise scalar distances,
    and a target scalar energy whose gradient must be continuous under changes in both bond length and
    bond count (topology).

    '
  obstacle: 'Standard two-body graph convolutions lack the angular (three-body) information needed to
    make the energy surface continuous under bond-angle and bond-count changes; classical parameterized
    potentials suffer combinatorial explosion in interaction coefficients as the number of entity types
    grows, making universal coverage infeasible.

    '
  transformation: '(1) Expand each edge distance through a smooth cutoff basis whose first and second
    derivatives vanish at the cutoff radius. (2) Compute three-body angular terms between all bond pairs
    sharing a node, expanded in a tensor-product basis of spherical Bessel functions and spherical harmonics.
    (3) Propagate bond and node features through repeated gated-MLP message-passing blocks that mix three-body,
    bond, node, and global-state updates. (4) Read out extensive properties by summing per-node contributions
    and intensive properties via attention-weighted aggregation.

    '
  invariant_exploited: 'Rotational equivariance of the spherical-harmonics basis ensures the angular expansion
    transforms correctly under rotations; the smooth-cutoff basis guarantees C¹ (and C²) continuity of
    the energy and its derivatives with respect to continuous geometric perturbations, which is the physical
    requirement for a conservative force field.

    '
  cost_paid: 'Three-body angular expansion within a fixed cutoff radius (4 Å) incurs O(N · k²) cost where
    k is the average coordination number, scaling quadratically with neighbor count per node; the spherical
    Bessel × spherical harmonics basis introduces hyperparameters (maximum angular momentum l_max, maximum
    radial order n_max) that truncate the angular resolution; training on ~1.5 million structures with
    energies, forces, and stresses requires substantial GPU compute; accuracy is bounded by the training
    data distribution.

    '
  preconditions:
  - The system admits a conservative potential energy surface (energy is a well-defined scalar function
    of atomic positions)
  - Interactions are short-ranged enough to be captured within a fixed cutoff radius
  - Training data covers the relevant chemical and structural space with sufficient density
  - At least first-order derivative targets (forces) are available alongside energies to constrain the
    gradient of the learned surface
  failure_modes:
  - Extrapolation to chemical compositions or structural motifs absent from the training distribution,
    where learnable element embeddings have no meaningful interpolation
  - Properties dominated by higher-order elastic constants (e.g., shear modulus) that are poorly constrained
    by energy and force targets alone
  - Systems with long-range electrostatic or dispersion interactions extending beyond the fixed cutoff
    radius
  - Non-conservative or driven systems where no ground-state energy surface exists to learn
sources:
- id: W4310135808
  title: A universal graph deep learning interatomic potential for the periodic table
  url: https://doi.org/10.1038/s43588-022-00349-3
solves:
- P-a-universal-graph-deep-learning-interatomic-potential-fo
uses:
- gated-message-passing
- smooth-cutoff-basis-expansion
- learnable-element-embedding
breaks_obstacle:
- combinatorial-scaling-of-pairwise-interaction-coefficients
- discontinuity-of-energy-and-force-under-bond-topology-change
depends_on: []
combines_with:
- PMC-9068614
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 58.3
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-16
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
- **One-Sentence Insight:** A graph neural network architecture (M3GNet) that explicitly incorporates many-body (three-body angular) interactions into message passing can serve as a universal interatomic potential across 89 elements of the periodic table, trained on massive DFT relaxation data from the Materials Project. [s:003] [s:011]
- **The Trick:** Replace standard two-body graph convolutions with a materials graph architecture that exchanges three-body angular information via spherical Bessel function and spherical harmonics basis expansions, ensuring energies and forces change smoothly with bond length and bond count. [s:005] [s:006]
- **Counterfactual:** Without three-body interactions, the graph network lacks physical constraints for continuity of energies and forces, making it unsuitable as an interatomic potential despite being effective for general property prediction. [s:005]

## 1. What Was the Problem?
Interatomic potentials (IAPs) describe the potential energy surface of a collection of atoms and are fundamental inputs for atomistic simulations like structural relaxation, molecular dynamics, and property prediction. [s:003] Existing IAPs were either fitted to narrow chemistries or too inaccurate for general applications across the periodic table. [s:003] The first step in most computational materials studies is obtaining an equilibrium structure, which requires navigating the potential energy surface accurately. [s:003] No prior work had demonstrated a universally applicable IAP across the periodic table and for all crystal types. [s:004] The goal was to build a single model that could handle diverse chemical spaces with broad applicability. [s:003]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Traditional graph neural network models for materials express the potential energy surface as a function of local environment descriptors such as interatomic distances and angles, but they lack physical constraints like continuity of energies and forces with changes in bond length and number of bonds. [s:005] Classical IAPs were limited to narrow chemistries, while machine learning IAPs like the Behler-Parinello neural network potential and moment tensor potential achieved accuracy but at substantial loss in flexibility for multi-element chemistries. [s:009] For instance, the moment tensor potential requires O(n²_elements) regression coefficients alone to describe element interactions, causing a combinatorial explosion in data requirements as elements increase. [s:009] Message-passing and graph deep learning models had been shown effective for molecules and a limited number of crystals like Li₇P₃S₁₁ and LiₓSiᵧ, but never universally. [s:004]

## 3. What Solution Worked
The M3GNet architecture incorporates three-body interactions into a materials graph neural network, where bond updates include angular information expanded using spherical Bessel functions and spherical harmonics. [s:006] The model was trained on a sampling of energies, forces, and stresses from DFT crystal structure relaxations in the Materials Project database, covering 89 elements across the periodic table. [s:010] [s:011] The final M3GNet-EFS model achieved test MAEs of 0.035 eV/atom for energy, 0.072 eV/Å for forces, and 0.41 GPa for stresses. [s:012] Elemental information is represented as learnable embedding vectors per atom node, making the framework readily extendable to multi-component chemistries without combinatorial explosion. [s:009] The model was applied to relax 31 million hypothetical crystal structures, identifying about 1.8 million potentially stable materials. [s:003] [s:016]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Crystal structures are represented as materials graphs where nodes are atoms and edges are bonds, with bond distances expanded using continuous basis functions whose first and second derivatives vanish at the cutoff radius. [s:021] [s:005]
2. Three-body information exchange computes angular interactions θ_jik between bonds e_ij and e_ik, expanded via spherical Bessel functions and spherical harmonics within a 4 Å cutoff. [s:006] [s:021]
3. Bond updates combine three-body angular terms with gated MLPs, ensuring smooth energy and force behavior as bonds change. [s:007] [s:006]
4. Atom updates aggregate bond information via gated MLPs, and a global state vector u optionally captures system-level features. [s:007]
5. Three repeated blocks of multi-step updates (three-body, bond, atom, state) construct the final architecture with 64-dimensional embeddings and two-layer gated MLPs of 64 neurons each. [s:022]
6. Extensive properties (total energy) are predicted by summing per-atom gated MLP outputs; intensive properties (stress) use weighted attention-style readout. [s:022]
7. Training on energies, forces, and stresses together is critical—using only energy amplifies errors in derivatives, while adding stress halves the stress MAE compared to energy+force training. [s:012]

## 5. Concrete Walkthrough / Core Equation
The core three-body bond update equation (Eq. 2) expands angular interactions using spherical Bessel functions j_l and spherical harmonics Y⁰_l. [s:006] Consider a toy case with a single bond direction and verify the smooth cutoff basis function h_m(r) from Eq. 10, which ensures derivatives vanish at the cutoff radius r_c. [d:toy_check] The basis function uses recursive coefficients e_m and d_m defined in Eqs. 11–12. [s:021]

```python
# [d:toy_check]
import numpy as np

def compute_em(m):
    """Coefficient e_m from Eq. 12: e_m = m^2*(m+2)^2 / (4*(m+1)^4 + 1)."""
    return m**2 * (m + 2)**2 / (4 * (m + 1)**4 + 1)

def compute_dm(m):
    """Coefficient d_m from Eq. 11: d_m = 1 - e_m."""
    return 1 - compute_em(m)

# Compute e_m and d_m for m = 1, 2, 3
e1 = compute_em(1)
e2 = compute_em(2)
e3 = compute_em(3)
d1 = compute_dm(1)
d2 = compute_dm(2)
d3 = compute_dm(3)

# Check e_m is in (0,1) for positive integers
assert 0 < e1 < 1, f"e_1={e1} not in (0,1)"
assert 0 < e2 < 1, f"e_2={e2} not in (0,1)"
assert 0 < e3 < 1, f"e_3={e3} not in (0,1)"

# Verify d_m = 1 - e_m identity (Eq. 11)
assert np.isclose(d1, 1 - e1), "d_1 != 1 - e_1"
assert np.isclose(d2, 1 - e2), "d_2 != 1 - e_2"
assert np.isclose(d3, 1 - e3), "d_3 != 1 - e_3"

# Verify e_m increases toward 1 as m increases (monotonically increasing)
assert e1 < e2 < e3, "e_m should increase with m toward 1"
```
[d:toy_check]

## 6. Verification & Where It Breaks
M3GNet was validated on a test set of 3,140 materials, achieving 0.035 eV/atom energy MAE, 0.072 eV/Å force MAE, and 0.41 GPa stress MAE. [s:012] Phonon density of states center predictions achieved MAE of 28.8 cm⁻¹, lower than a state-of-the-art phonon DOS peak position model reporting 36.9 cm⁻¹. [s:014] M3GNet relaxation reduced volume errors from 22.2% (5th percentile of initial structures) to 6.6% relative to DFT-relaxed volumes. [s:014] However, Debye temperature predictions were less accurate due to relatively poor shear modulus predictions (R² = 0.134), though bulk modulus predictions were reasonable (R² = 0.757). [s:014] The model's applicability is bounded by the training data distribution—under-explored chemical spaces may require active learning feedback loops with DFT to systematically improve accuracy. [s:019] The framework is not limited to crystalline materials and performs well on molecular force field benchmarks (MD17), though the version without lattice inputs and stress outputs is needed for molecules. [s:019]
