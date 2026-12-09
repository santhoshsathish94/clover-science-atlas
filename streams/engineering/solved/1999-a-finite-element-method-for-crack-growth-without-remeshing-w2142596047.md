---
schema_version: '2.1'
id: W2142596047
kind: solved_problem
title: A finite element method for crack growth without remeshing
year: 1999
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: ed80f9ba89a03dab44d6a7e6c391ea3a6a41777981b2ce37805f96158bd3f059
one_sentence_insight: A fixed finite element mesh can model arbitrarily growing cracks
  without remeshing by enriching the displacement approximation with a discontinuous
  jump function and near-tip asymptotic fields.
the_trick: The crack is represented as a geometric entity completely independent of
  the mesh; nodes whose supports are cut by the crack receive a Haar step function
  H(x) that equals +1 on one face and −1 on the other, while nodes whose supports
  contain a crack tip receive four near-tip asymptotic functions capturing the singular
  stress field. This exploits the partition of unity property of finite element shape
  functions so that the enriched approximation remains conforming while the crack
  geometry is encoded entirely in the enrichment, not the mesh topology.
counterfactual: Without this enrichment, modelling a moving discontinuity requires
  the mesh to be updated to match the crack geometry at every growth increment, making
  fatigue crack growth in complex geometries like engine blocks prohibitively expensive
  and error-prone. Standard continuous shape functions simply cannot represent a displacement
  jump across an arbitrary crack path without explicit mesh conformity.
enabling_conditions:
- Partition of unity property of finite element shape functions (Melenk & Babuška)
  allowing arbitrary enrichment functions to be multiplied by standard shape functions
- Linear elastic fracture mechanics framework providing known near-tip asymptotic
  fields in polar coordinates
- Accurate sub-element quadrature via subdivision of cut elements into subpolygons
  on each side of the discontinuity
- Domain-form interaction integral for extracting stress intensity factors without
  requiring mesh-aligned crack-tip elements
problem_structure:
  objects: A two-dimensional linear elastic domain discretized by a fixed mesh of
    quadrilateral or triangular finite elements, with an embedded crack represented
    as a geometric line discontinuity Γ_c that may cut through arbitrary elements
    at arbitrary angles, plus crack-tip singular fields in local polar coordinates
    (r, θ).
  unknown: The displacement field u_h(x) enriched with discontinuous jump and near-tip
    asymptotic contributions, and the stress intensity factors K_I and K_II at the
    crack tip governing growth direction and rate.
  constraints: The mesh topology is fixed and never modified; the displacement approximation
    must satisfy the partition of unity; the weak form of equilibrium must be integrated
    over elements cut by the crack using subdivided subpolygons; the crack faces must
    be traction-free.
  objective: Compute accurate stress intensity factors and predict crack growth direction
    and increment on a fixed mesh, enabling simulation of arbitrary crack paths through
    complex geometries without remeshing.
  regime: Two-dimensional linear elastic fracture mechanics with moderate crack growth
    increments relative to element size; the method assumes small-scale yielding so
    that the K-dominant near-tip field is valid within a few element lengths of the
    crack tip.
  invariants: The mesh connectivity and node positions remain unchanged throughout
    crack propagation; the partition of unity of the shape functions is preserved;
    the enriched degrees of freedom (jump magnitudes b_j and tip coefficients c_k^l)
    evolve but the underlying approximation space structure is fixed.
failed_attempts:
- approach: Belytschko and Black's near-tip asymptotic enrichment with a mapping of
    the discontinuous near-tip field for curved cracks
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The approach relied on a mapping of the discontinuous near-tip field
    for curved cracks, which was less elegant and harder to generalize to arbitrary
    crack paths through arbitrary meshes without remeshing.
  span: s:019
- approach: Oliver's step functions introduced into the displacement field via a multi-field
    approach with an assumed strain field at the element level
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Oliver treated effects at the element level via a multi-field approach
    with an assumed strain field rather than maintaining a global displacement field,
    which did not cleanly separate the crack geometry from the mesh in a way that
    allowed arbitrary crack paths through arbitrary meshes without remeshing.
  span: s:003
- approach: Standard finite element method with continuous shape functions requiring
    mesh conformity to crack geometry
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Standard finite element shape functions are continuous across element
    boundaries, making them incapable of representing the displacement jump across
    crack faces without explicitly conforming the mesh to the crack geometry, which
    demands remeshing at every growth increment.
  span: s:002
operator_interface:
  requires:
  - A fixed background partition-of-unity (mesh) whose supports tile the domain
  - A known or evolving geometric locus of discontinuity (curve/surface) and singular
    points (tips)
  - A known analytical near-singular basis for the field at the singular points
  - A variational (weak-form) formulation amenable to enriched trial/test spaces
  produces:
  - A continuous global approximation space that represents arbitrary internal discontinuities
    and near-tip singularities without mesh modification
  - Accurate extraction of singular-field intensity factors (e.g. stress intensity
    factors) on a fixed mesh
  - A representation where the discontinuity geometry is a purely geometric descriptor
    independent of the discretization
  conflicts_with:
  - Problems where the near-singular asymptotic field is unknown or non-analytical
  - Strongly nonlinear bulk constitutive laws where the enriched basis does not capture
    the nonlinearity
  - Cases where multiple discontinuities intersect or coalesce within a single element
    support, causing linear dependence of enriched DOFs
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: partition_of_unity_enrichment
  dimension_preserving: false
  bijective: false
  abstract_form: 'Enrich a fixed partition-of-unity approximation space with locally
    supported discontinuous and near-singular basis functions, so that the representation
    of a moving internal boundary and its singular tips is decoupled from the underlying
    discretization.

    '
  before_state: 'A continuous approximation space (e.g. standard finite element shape
    functions) defined on a fixed mesh, where the trial space cannot represent a displacement
    jump across an internal surface or capture a near-tip singular field, requiring
    the mesh to be conformed to the geometry of the discontinuity at every evolution
    step.

    '
  obstacle: 'The admissible function space is constrained to be continuous across
    element boundaries, making it impossible to represent an arbitrary internal discontinuity
    or a near-singular field without explicitly remeshing to align element edges with
    the discontinuity geometry at each increment.

    '
  transformation: 'Augment the standard partition-of-unity basis {S_i} with (1) a
    signed step function H(x) attached to nodes whose supports are cut by the discontinuity
    locus, and (2) a set of known near-singular asymptotic functions {F_l} attached
    to nodes whose supports contain a singular point, yielding an enriched space u_h
    = Σ u_i S_i + Σ b_j S_j H(x) + Σ S_k Σ c_k^l F_l(x) that spans both the continuous
    and the discontinuous/singular parts of the solution.

    '
  invariant_exploited: 'The partition-of-unity property of the underlying basis (Σ
    S_i = 1 on the support) guarantees that multiplying any enrichment function by
    a shape function still yields a valid approximation, so the enriched functions
    inherit the approximation power of the mesh without modifying it; the jump function
    H(x) is a Haar-type step that is exactly discontinuous across the locus, preserving
    the strong form of the discontinuity.

    '
  cost_paid: 'Additional degrees of freedom at each enriched node (1 extra DOF per
    jump-enriched node, 4 extra DOFs per tip-enriched node); sub-element subdivision
    of cut elements for accurate quadrature; the enriched stiffness matrix loses sparsity
    pattern uniformity and becomes problem-dependent; the method assumes the near-singular
    asymptotic form is known analytically.

    '
  preconditions:
  - A partition-of-unity basis (mesh) exists on the domain and remains fixed throughout
    the evolution
  - The discontinuity locus (curve or surface) can be described geometrically independent
    of the mesh
  - The near-singular asymptotic field at singular points is known in closed analytical
    form
  - The bulk problem admits a weak (variational) formulation compatible with enriched
    trial and test functions
  failure_modes:
  - If the near-singular asymptotic field is unknown or non-analytical, the tip enrichment
    cannot be constructed
  - When multiple discontinuities intersect or coalesce within a single element support,
    the enriched DOFs become linearly dependent, requiring additional constraints
    or blending
  - In strongly nonlinear bulk regimes, the enriched basis captures only the discontinuity
    and singularity but not the nonlinear bulk response, limiting accuracy
  - The method is restricted to problems where the discontinuity is representable
    as a sharp (co-dimension-one) interface; diffuse or thick-interface processes
    are not captured without further enrichment
sources:
- id: W2142596047
  title: A finite element method for crack growth without remeshing
  url: https://doi.org/10.1002/(sici)1097-0207(19990910)46:1<131::aid-nme726>3.0.co;2-j
solves:
- P-a-finite-element-method-for-crack-growth-without-remeshi
uses:
- partition-of-unity-enrichment
- successive-convex-approximation
breaks_obstacle:
- mesh-conformity-for-discontinuity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 5496c1a7d8f1
  domain_engineer:
    role: eng-06
    exec_on: eng-08
    box: BoxC
    port: '19008'
    tok_s: 58.28
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A standard finite element mesh can model an arbitrarily growing crack without ever remeshing, by enriching the displacement approximation with a discontinuous jump function and near-tip asymptotic fields via the partition of unity method [s:002].
- **The Trick:** The crack is represented as a geometric entity completely independent of the mesh; nodes whose supports are cut by the crack receive a Haar step function $H(x)$, and nodes whose supports contain a crack tip receive four near-tip asymptotic functions, so the entire crack geometry is captured without mesh modification [s:003][s:007].
- **Counterfactual:** Without this enrichment, modelling a moving discontinuity in the finite element method is cumbersome because the mesh must be updated to match the geometry of the discontinuity at every growth increment, making fatigue crack growth in complex geometries like an engine block prohibitively burdensome [s:002][s:020].

## 1. What Was the Problem?

Modelling crack growth with the standard finite element method requires the mesh to track the crack geometry as it evolves. Every time the crack advances, the mesh must be remeshed to align element edges with the new crack faces, a process that is computationally expensive and error-prone, especially for curved or branching cracks in complex geometries [s:002]. The weak form of equilibrium demands that the admissible displacement space $\mathcal{U}$ explicitly allow discontinuities across the crack line $\Gamma_c$, but standard continuous shape functions cannot represent such a jump [s:004]. The challenge is to represent an arbitrary crack path — not aligned with element edges, potentially curving through many elements — while keeping the mesh fixed and still computing accurate stress intensity factors for growth prediction [s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck is that standard finite element shape functions are continuous across element boundaries, making them incapable of representing the displacement jump across crack faces without explicitly conforming the mesh to the crack geometry [s:002]. Prior work by Belytschko and Black introduced near-tip asymptotic enrichment but relied on a mapping of the discontinuous near-tip field for curved cracks, which was less elegant and harder to generalize [s:019]. An alternative by Oliver introduced step functions into the displacement field but treated effects at the element level via a multi-field approach with an assumed strain field, rather than maintaining a global displacement field [s:003]. Neither approach cleanly separated the crack geometry from the mesh in a way that allowed arbitrary crack paths through arbitrary meshes without remeshing [s:003][s:019].

## 3. What Solution Worked

The solution enriches a standard displacement-based finite element approximation by incorporating two types of local enrichment functions through the partition of unity property identified by Melenk and Babuška [s:003]. The first enrichment is a discontinuous jump function $H(x)$, a Haar step function equal to $+1$ on one side of the crack and $-1$ on the other, applied to nodes whose supports are intersected by the crack [s:006][s:008]. The second enrichment consists of four near-tip asymptotic functions $\sqrt{r}\sin(\theta/2)$, $\sqrt{r}\cos(\theta/2)$, $\sqrt{r}\sin(\theta/2)\sin\theta$, $\sqrt{r}\cos(\theta/2)\sin\theta$ applied to nodes whose supports contain a crack tip [s:007]. The enriched approximation is $u_h = \sum_{i \in I} u_i S_i + \sum_{j \in J} b_j S_j H(x) + \sum_{k \in K} S_k \sum_{l=1}^{4} c_k^l F_l(x)$, where $I$, $J$, and $K$ are the sets of standard, jump-enriched, and tip-enriched nodes respectively [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the enriched approximation space.** The displacement field is written as a sum of standard shape function contributions, jump-enriched contributions $S_j H(x)$ for nodes cut by the crack, and tip-enriched contributions $S_k F_l(x)$ for nodes containing a crack tip, exploiting the partition of unity property of finite elements [s:003][s:007].
2. **Identify enriched node sets.** Set $K_1 = \{k \in I : \mathbf{x}_1 \in \boxplus_k\}$ for nodes whose support contains crack tip 1, $K_2$ analogously for tip 2, and $J$ for nodes whose support is intersected by the crack but not in $K_1$ or $K_2$ [s:008].
3. **Define the jump function sign.** For a point $\mathbf{x}$, find the closest point $\mathbf{x}^*$ on the crack, construct the local normal $\mathbf{e}_n$, and set $H(x) = +1$ if $(\mathbf{x} - \mathbf{x}^*) \cdot \mathbf{e}_n > 0$ and $-1$ otherwise; at kinks, use a cone of normals [s:008].
4. **Modify quadrature for cut elements.** Elements cut by the crack are subdivided into subpolygons on each side of the discontinuity, which are then triangulated for accurate Gauss integration of the weak form [s:010].
5. **Compute stress intensity factors via the interaction integral.** Use the domain-form interaction integral $I^{(1,2)} = \int_A [\sigma_{ij}^{(1)} \partial u_i^{(2)}/\partial x_1 + \sigma_{ij}^{(2)} \partial u_i^{(1)}/\partial x_1 - W^{(1,2)} \delta_{1j}] \partial q / \partial x_j \, dA$ with a weight function $q$ over elements within a domain radius $r_d$ set to twice the characteristic element length $h_{\text{local}}$ of the crack tip [s:013].
6. **Predict crack growth direction.** Apply the maximum circumferential stress criterion: set the shear stress to zero to find the critical angle $\theta_c$, then propagate the crack by one increment $\Delta a$ in that direction [s:011].
7. **Advance the crack without remeshing.** Simply add new crack segments to the geometry; the enrichment automatically updates which nodes are in sets $J$, $K_1$, $K_2$, and the mesh remains unchanged [s:003].

## 5. Concrete Walkthrough / Core Equation

Consider a single enriched node with shape function $S_j$ whose support is cut by a straight crack along $y = 0$. The enriched approximation at a point $(x, y)$ contributes $b_j S_j(x,y) H(y)$, where $H(y) = +1$ for $y > 0$ and $H(y) = -1$ for $y < 0$ [s:006]. The jump in displacement across the crack at this node is $u_h(x, 0^+) - u_h(x, 0^-) = 2\, b_j\, S_j(x, 0)$, which is exactly twice the enriched degree of freedom times the shape function value [d:toy_check]. We verify this algebraically with a simple linear shape function.

```python
# [d:toy_check]
import numpy as np

# Linear shape function on a 1D element of length h, node at x=0
h = 2.0
def S_j(x):
    return 1.0 - np.abs(x) / h  # hat function, S_j(0)=1

# Jump function H(y): +1 above crack, -1 below
def H(y):
    return np.where(y >= 0, 1.0, -1.0)

# Enriched DOF
b_j = 3.5

# Evaluate displacement just above and just below crack at x=0
x0 = 0.0
y_above = 0.01
y_below = -0.01

u_above = b_j * S_j(x0) * H(y_above)
u_below = b_j * S_j(x0) * H(y_below)

# Jump should equal 2 * b_j * S_j(x0)
jump = u_above - u_below
expected_jump = 2.0 * b_j * S_j(x0)

assert np.isclose(jump, expected_jump), f"Jump mismatch: {jump} vs {expected_jump}"
# S_j(0) = 1.0, so expected_jump = 2*3.5 = 7.0
assert np.isclose(expected_jump, 7.0)
```

## 6. Verification & Where It Breaks

The method was verified on several benchmark problems. In a robustness study on a plate with an edge crack ($a/W = 1/2$, $L/W = 16/7$) on a $24 \times 48$ uniform quadrilateral mesh, the crack was translated in $x$ and $y$ by sub-element amounts, and the normalized $K_I$ showed less than 1 per cent variation among all configurations tested [s:014][s:015]. For a shear edge crack, normalized $K_I$ and $K_{II}$ values were tabulated across structured and unstructured meshes at three domain sizes ($r_d/h_{\text{local}}$), and the results were described as excellent in terms of overall accuracy and domain-independence for each discretization [s:016][s:017]. For a plate with an angled centre crack ($W = 10$ in, $a = 0.5$ in, $40 \times 40$ mesh), $K_I$ and $K_{II}$ were computed for varying crack angles using the same mesh [s:017]. Crack growth simulations on a plate with two holes showed good correlation between coarse ($\Delta a = 0.1$ in) and fine meshes [s:018][s:019][s:020]. The method's accuracy with relatively coarse meshes makes it promising for fatigue crack growth in complex geometries such as engine blocks where remeshing would be prohibitively burdensome [s:020]. The approach is limited to cases where the crack can be described as a line or surface discontinuity within a linear elastic framework; extension to nonlinear materials and three dimensions is noted as straightforward but was not demonstrated in this work [s:019].
