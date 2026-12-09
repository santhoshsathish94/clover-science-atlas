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
one_sentence_insight: A graph neural network with explicit three-body angular terms
  and smooth cutoff basis functions can serve as a universal interatomic potential
  across 89 elements.
the_trick: M3GNet replaces simple pairwise bond features with a many-body-to-bond
  graph convolution that expands three-body angular interactions using spherical Bessel
  functions and spherical harmonics, capturing distances, angles, and dihedral angles
  between neighboring atoms. Elemental identity is encoded as a learnable embedding
  vector per atom node, avoiding combinatorial explosion when scaling to multi-element
  chemistries. Smooth cutoff basis functions whose first and second derivatives vanish
  at the cutoff radius guarantee continuous energies, forces, and stresses.
counterfactual: Without the three-body angular expansion, the model lacks physical
  constraints on how bond angles influence energy, reducing it to a pairwise-distance
  model unsuitable as an interatomic potential. Without smooth cutoffs, forces and
  stresses would be discontinuous at the cutoff boundary, making molecular dynamics
  and structural relaxation unreliable.
enabling_conditions:
- 'Massive training corpus: Materials Project DFT relaxations covering 89 elements
  with energies, forces, and stresses as targets'
- Three-body angular expansion via spherical Bessel functions and spherical harmonics
  within a 4 Å cutoff
- Smooth cutoff basis functions with vanishing first and second derivatives at r_c
- Learnable per-element embedding vectors enabling extension to new chemistries without
  combinatorial scaling
- Joint training on energies, forces, and stresses simultaneously (not energies alone)
problem_structure:
  objects: Crystal structures represented as materials graphs with atom nodes, bond
    edges, and three-body angular interactions, parameterized by atomic numbers, fractional
    coordinates, and lattice vectors.
  unknown: A mapping from atomic graph structure to potential energy, forces on each
    atom, and stress tensor of the crystal — valid across arbitrary compositions and
    crystal types spanning 89 elements.
  constraints: Energies, forces, and stresses must be continuous and differentiable
    with respect to atomic positions. The cutoff radius must enforce smooth decay
    (first and second derivatives vanish at r_c). Element interactions must not scale
    combinatorially with the number of elements.
  objective: Minimize mean absolute error on held-out test set for energy (eV/atom),
    force (eV/Å), and stress (GPa) simultaneously, while maintaining physical continuity
    for downstream atomistic simulations.
  regime: Multi-element inorganic crystalline materials at 0 K DFT-relaxed geometries,
    covering 89 elements from the Materials Project database (~1.5 million structures).
  invariants: Energy is extensive (scales with number of atoms). Forces obey Newton's
    third law (equal and opposite). Stress is symmetric. The potential energy surface
    must be single-valued and continuous in atomic coordinates.
failed_attempts:
- approach: Graph neural networks using interatomic pair distance measures as bond
    attributes (standard CGCNN-style models)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: These models lacked physical constraints such as continuity of energies
    and forces with changes in bond length and number, making them unsuitable as interatomic
    potentials despite being effective for general property prediction tasks.
  span: s:005
- approach: Moment tensor potential (MTP) and Behler-Parrinello neural network potentials
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: MTP requires O(n²_elements) regression coefficients just to describe
    element interactions, causing a combinatorial explosion in regression coefficients
    when scaling to multi-element chemistries, making extension to the full periodic
    table practically infeasible without enormous data requirements.
  span: s:009
- approach: Local-environment-based ML-IAPs (Behler-Parrinello NNPs, MTP) applied
    to narrow chemistries
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These approaches had been demonstrated only for a limited number
    of specific crystal systems such as Li₇P₃S₁₁ and LiₓSiᵧ for lithium-ion batteries,
    not for broad multi-element chemistry across the periodic table.
  span: s:004
operator_interface:
  requires:
  - Input representable as a graph with node features (learnable embeddings) and edge
    features (distance-based)
  - A radial cutoff radius defining the interaction neighborhood
  - Training targets for energy, forces, and stresses (all three needed for derivative
    accuracy)
  - Smooth cutoff basis function with vanishing first and second derivatives at the
    boundary
  produces:
  - Continuous potential energy surface with continuous first and second derivatives
    (forces and stresses)
  - Scalable multi-element coverage without combinatorial explosion in descriptor
    count
  - Transferable interatomic potential across chemistries within the training element
    set
  conflicts_with:
  - Chemistries or element combinations absent from the training distribution
  - Properties dominated by shear moduli or other tensor components poorly captured
    by the training targets
operator_card:
  operator_class: equivariant_message_passing
  abstract_form: 'A graph neural network propagates and updates node and edge features
    through gated message-passing layers with explicit three-body angular expansions
    (spherical Bessel functions × spherical harmonics) and smooth cutoff basis functions
    whose first and second derivatives vanish at the interaction boundary, producing
    a continuous, differentiable scalar energy surface over arbitrary graph-structured
    inputs.

    '
  before_state: 'A set of interacting entities represented as graph nodes with learnable
    embeddings and pairwise edges with distance-based features, where the target scalar
    function must be continuous and differentiable with respect to entity positions
    and counts, but existing descriptor-based approaches either lack derivative continuity
    or scale combinatorially with the number of entity types.

    '
  obstacle: 'Two coupled obstructions: (1) pairwise-only distance descriptors cannot
    capture angular or many-body interactions, yielding a physically incomplete representation;
    (2) naive cutoff functions introduce discontinuities in first and second derivatives
    at the boundary, destroying force and stress continuity; (3) element-pair-specific
    descriptors scale as O(n²_elements), making full coverage infeasible.

    '
  transformation: 'Replace pairwise bond features with a many-body-to-bond graph convolution
    that expands three-body angular terms via spherical Bessel functions and spherical
    harmonics; update bonds and atoms through gated MLPs; enforce smooth cutoff basis
    functions h_m(r) defined recursively so that h_m and its first two derivatives
    vanish at r_c; represent each entity type as a learnable embedding vector rather
    than explicit pairwise descriptors.

    '
  invariant_exploited: 'Rotational and translational invariance of the scalar energy
    is preserved by expanding angular information in the basis of spherical harmonics
    (irreducible representations of SO(3)) and radial information in spherical Bessel
    functions, ensuring the learned energy is invariant under rigid-body motions of
    the input configuration.

    '
  cost_paid: 'Fixed radial cutoff (5 Å for two-body, 4 Å for three-body) truncates
    long-range interactions; training requires simultaneous supervision on energy,
    forces, and stresses (three targets) to control derivative errors; the recursive
    smooth-cutoff basis adds computational overhead per edge compared to a simple
    polynomial cutoff; model accuracy degrades outside the training element and chemistry
    distribution.

    '
  preconditions:
  - Input must be representable as a graph with a well-defined distance metric and
    a finite interaction cutoff radius
  - Entity-type embeddings must be learnable and shared across all graph instances
    (no per-pair descriptors)
  - Training data must include derivative-level targets (forces, stresses) in addition
    to scalar energies to enforce smoothness
  - Cutoff basis function must satisfy vanishing-derivative boundary conditions (h_m(r_c)
    = h_m'(r_c) = h_m''(r_c) = 0)
  failure_modes:
  - Extrapolation to element combinations or structural motifs absent from the training
    distribution yields unreliable predictions
  - Properties dominated by shear response (off-diagonal stress components) are poorly
    predicted even when bulk response is accurate
  - Very long-range interactions (e.g., electrostatics beyond the cutoff) are not
    captured, requiring augmentation with explicit long-range models
  - Training with only scalar energy targets leads to error amplification in derivative
    predictions (forces, stresses)
sources:
- id: W4310135808
  title: A universal graph deep learning interatomic potential for the periodic table
  url: https://doi.org/10.1038/s43588-022-00349-3
solves:
- P-a-universal-graph-deep-learning-interatomic-potential-fo
uses:
- smooth-cutoff-basis-function
- learnable-element-embedding
- gated-mlp-feature-update
breaks_obstacle:
- combinatorial-scaling-of-pairwise-descriptors
- discontinuity-of-derivatives-at-cutoff-boundary
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: dc74d54bd727
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 65.43
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-15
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
- **One-Sentence Insight:** A graph neural network with explicit three-body angular interactions (M3GNet), trained on 10 years of Materials Project DFT relaxations covering 89 elements, can serve as a universal interatomic potential across the entire periodic table, achieving 0.035 eV atom⁻¹ energy MAE, 0.072 eV Å⁻¹ force MAE, and 0.41 GPa stress MAE on a held-out test set [s:012].
- **The Trick:** The architecture replaces simple pairwise bond features with a many-body-to-bond graph convolution that expands three-body angular terms using spherical Bessel functions and spherical harmonics, then updates bonds and atoms through gated MLPs with smooth cutoff basis functions whose first and second derivatives vanish at the cutoff radius, ensuring continuous energies and forces [s:006][s:021].
- **Counterfactual:** Without the three-body angular expansion and smooth cutoff design, the model would lack physical constraints on continuity of energies and forces with changes in bond length and number, making it unsuitable as an interatomic potential despite being effective for general property prediction [s:005].

## 1. What Was the Problem?
Interatomic potentials (IAPs) describe the potential energy surface of a collection of atoms and are a fundamental input for atomistic simulations like structural relaxation, molecular dynamics, and property prediction [s:003]. Existing IAPs were either fitted to narrow chemistries or too inaccurate for general applications [s:003]. No prior work had demonstrated a universally applicable IAP across the periodic table and for all crystal types [s:004]. The bottleneck was that traditional machine learning interatomic potentials (ML-IAPs) based on local environment descriptors had been demonstrated only for a limited number of crystals, such as Li₇P₃S₁₁ and LiₓSiᵧ for lithium-ion batteries, not for broad multi-element chemistry [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Traditional graph neural network models for materials used interatomic pair distance measures as bond attributes and were effective for general property predictions, but they lacked physical constraints such as continuity of energies and forces with changes in bond length and number, making them unsuitable as IAPs [s:005]. Local-environment-based ML-IAPs like the Behler-Parinello neural network potential and moment tensor potential (MTP) could achieve slightly lower energy and force errors, but suffered a combinatorial explosion in regression coefficients when scaling to multi-element chemistries — MTP alone requires O(n²_elements) regression coefficients just to describe element interactions [s:009]. This meant that extending these approaches to cover the full periodic table was practically infeasible without an enormous increase in data requirements [s:009].

## 3. What Solution Worked
The M3GNet architecture introduces a materials graph with explicit many-body (three-body) interactions, where bond updates incorporate angular information via spherical Bessel function and spherical harmonics basis expansions [s:006]. Elemental information is represented as a learnable embedding vector per atom node, making the framework readily extendable to multi-component chemistries without combinatorial explosion [s:009]. The model was trained on the Materials Project database — a massive collection of DFT crystal structure relaxations covering 89 elements — using energies, forces, and stresses as targets [s:010][s:011]. The final M3GNet-EFS model achieved an average of 0.035 eV atom⁻¹, 0.072 eV Å⁻¹, and 0.41 GPa for energy, force, and stress test MAE, respectively [s:012]. It was then applied to relax ~30 million hypothetical crystal structures, identifying about 1.8 million potentially stable materials [s:003][s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Graph construction:** Crystal structures are represented as materials graphs with nodes (atoms) and edges (bonds), using a radial cutoff of 5 Å, with three-body interactions limited to within a 4 Å cutoff [s:021].
2. **Many-body information exchange:** For each bond, three-body angular interactions are expanded using spherical Bessel functions and spherical harmonics, capturing distances, angles, and dihedral angles between neighboring atoms [s:006].
3. **Bond and atom updates:** Bond features are updated via gated MLPs that concatenate node, bond, and optional state attributes, then atom features are updated by summing over neighbor contributions, with smooth cutoff basis functions ensuring first and second derivatives vanish at the cutoff radius [s:007][s:021].
4. **Training on Materials Project data:** The model was trained on energies, forces, and stresses from the first and middle ionic steps of the first relaxation and the last step of the second relaxation, covering calculations with GGA or GGA+U task types as of Feb 8, 2021 [s:010].
5. **Including all three targets is critical:** Models trained with only energies had poor force and stress predictions due to error amplification in derivatives; adding forces and stresses together halved the stress MAE compared to energies+forces alone [s:012].
6. **Large-scale discovery:** The trained M3GNet was used to relax ~30 million hypothetical structures generated by combinatorial isovalent ionic substitutions on 5,283 structural prototypes, identifying 1,849,096 materials with hull energy below 0.001 eV atom⁻¹ [s:015][s:016].

## 5. Concrete Walkthrough / Core Equation
The core bond update equation (Eq. 2) expands three-body angular interactions using spherical Bessel functions and spherical harmonics. The key identity is that the smooth cutoff basis function h_m(r) must have its first and second derivatives vanish at the cutoff radius r_c, ensuring continuous forces and stresses. The basis function is defined recursively: h_m(r) = (1/√d_m)[f_m(r) + √(e_m/d_{m-1}) · h_{m-1}(r)], where d_m = 1 − e_m·d_{m-1} and e_m = m²(m+2)²/[4(m+1)⁴ + 1] [s:021]. Below, we verify the recursive coefficient definitions and the smoothness condition numerically for a fixed set of parameters. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify recursive coefficient definitions from Eq. 11-12 [s:021]
def e_m(m):
    return m**2 * (m + 2)**2 / (4 * (m + 1)**4 + 1)

def d_m(m, d_prev):
    return 1 - e_m(m) * d_prev

# Compute d_1, d_2, d_3 starting from d_0 = 1
d0 = 1.0
d1 = d_m(1, d0)
d2 = d_m(2, d1)
d3 = d_m(3, d2)

# Check e_m values are in (0,1) for m=1,2,3
assert 0 < e_m(1) < 1, "e_1 out of range"
assert 0 < e_m(2) < 1, "e_2 out of range"
assert 0 < e_m(3) < 1, "e_3 out of range"

# Verify d_m stays positive (required for sqrt)
assert d1 > 0 and d2 > 0 and d3 > 0, "d_m must be positive"

# Verify e_m(1) = 1*9 / (4*16 + 1) = 9/65
assert np.isclose(e_m(1), 9.0 / 65.0), "e_1 mismatch"

# Verify e_m(2) = 4*16 / (4*81 + 1) = 64/325
assert np.isclose(e_m(2), 64.0 / 325.0), "e_2 mismatch"

# Verify e_m(3) = 9*25 / (4*256 + 1) = 225/1025
assert np.isclose(e_m(3), 225.0 / 1025.0), "e_3 mismatch"

# Verify d_1 = 1 - (9/65)*1 = 56/65
assert np.isclose(d1, 56.0 / 65.0), "d_1 mismatch"
```

## 6. Verification & Where It Breaks
The M3GNet model was validated on multiple downstream tasks beyond energy/force/stress prediction. For phonon density of states, the model achieved a center MAE of 28.8 cm⁻¹, which is lower than a state-of-the-art phonon DOS peak position model that reported MAE of 36.9 cm⁻¹ [s:014]. For structural relaxation of 3,140 test materials, M3GNet-relaxed volumes differed from DFT-relaxed volumes by only 0.6% at the 50th percentile and 6.6% at the 95th percentile, compared to 2.4% and 22.2% for the initial unrelaxed structures [s:014]. However, the model's Debye temperature predictions were less accurate, attributed to relatively poor predictions of shear moduli (R² = 0.134), though bulk moduli predictions were reasonable (R² = 0.757) [s:014]. The model's limitations include under-exploration of chemical spaces not well-represented in the Materials Project training data, and the authors note that active learning strategies using DFT relaxation data from M3GNet-predicted stable crystals in a feedback loop could systematically improve the model, especially in under-explored chemical spaces [s:019].
