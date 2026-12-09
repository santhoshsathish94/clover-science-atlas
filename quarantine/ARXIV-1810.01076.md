---
schema_version: '2.1'
id: ARXIV-1810.01076
kind: solved_problem
title: Necessary and sufficient conditions for flat bands in $M$-dimensional $N$-band lattices with complex-valued
  nearest-neighbour hopping
year: 2018
streams:
- materials
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: ac4b0cfcc9ad764943ec30cdb87a79ef8d5456df962887c8e7662b0d08dd6b1a
one_sentence_insight: A flat band exists in an M-dimensional N-band tight-binding lattice if and only
  if every coefficient of the characteristic polynomial, expanded as a Laurent series in the Bloch phase,
  vanishes identically.
the_trick: 'Instead of hunting for real-space compact localized states, the authors work entirely in momentum
  space: they expand det(H(q) − E_FB·I) as a Laurent polynomial in η = e^{iq} and force every coefficient
  to zero, which is simultaneously necessary and sufficient for a dispersionless eigenvalue. This converts
  a geometric classification problem into a finite set of coupled algebraic equations in the Hamiltonian
  matrix elements, valid for arbitrary N and M with complex-valued hopping.'
counterfactual: Without the momentum-space reformulation, one remains trapped in real-space compact-localized-state
  enumeration, whose combinatorial complexity grows rapidly with both dimensionality and the support size
  U, making exhaustive classification intractable beyond the simplest cases.
enabling_conditions:
- The Bloch Hamiltonian is a finite Laurent polynomial in the phase factors η_m = e^{i q·R_m}, so identically-zero
  determinant is equivalent to all coefficients vanishing.
- The Hermiticity of the Hamiltonian guarantees real-valued determinant, imposing conjugate-pair symmetry
  on Laurent coefficients and halving the number of independent conditions.
- Nearest-neighbour hopping restricts the Laurent polynomial degree to at most N, bounding the number
  of coefficient equations.
problem_structure:
  objects: N×N Bloch Hamiltonian matrices H_0 (intra-cell) and H_1 (inter-cell hopping) in M spatial dimensions,
    with complex-valued nearest-neighbour amplitudes; the characteristic polynomial det(H(q) − E·I) expanded
    as a multivariate Laurent series in phase variables η_m = e^{i q·R_m}.
  unknown: The complete set of algebraic constraints on the matrix elements of H_0 and H_1 (and the flat-band
    energy E_FB) that are necessary and sufficient for a dispersionless eigenvalue across the entire Brillouin
    zone.
  constraints: H_0 must be Hermitian; H_1 is an arbitrary complex N×N matrix; the determinant must vanish
    identically for all crystal momenta q in the Brillouin zone; the Laurent expansion is truncated at
    degree ±N due to nearest-neighbour hopping only.
  objective: Derive a finite, exhaustive, and closed-form set of polynomial equations in the Hamiltonian
    matrix elements whose simultaneous satisfaction is equivalent to the existence of at least one flat
    band.
  regime: Arbitrary spatial dimension M ≥ 1 and arbitrary number of bands N ≥ 2, with complex-valued nearest-neighbour
    hopping; no restriction on the compact-localized-state support size U.
  invariants: The flat-band energy E_FB is momentum-independent by definition; the determinant of a Hermitian
    matrix is real for all q; the Laurent coefficients satisfy x̃_k = x̃_{−k}* (conjugate symmetry); the
    total number of independent coefficient equations is bounded by 2N + 1 in one dimension.
failed_attempts:
- approach: Classification of flat bands by compact localized state support size U
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Complete characterization was achieved only for U=1, and the U=2 case was solved only
    for one-dimensional two-band lattices; in higher dimensions the number of distinct CLS shapes grows
    rapidly with both system complexity and U itself, making exhaustive enumeration intractable.
  span: s:005
- approach: Dividing the momentum-space Hamiltonian by one of its eigenstates to force a flat band
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: This operation produces a real-space Hamiltonian with unphysical long-range hopping terms,
    destroying the nearest-neighbour structure that defines the original lattice model.
  span: s:004
- approach: Lattice-specific geometric constructions (line graphs, local cell construction, origami rules
    on decorated lattices)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods are tied to particular lattice geometries and lack generality; none provides
    a complete, exhaustive, and dimension-independent set of necessary and sufficient conditions applicable
    to arbitrary N and M with complex-valued hopping amplitudes.
  span: s:004
operator_interface:
  requires:
  - A finite-band tight-binding or equivalent linear operator whose matrix elements are parameterized
    by a compact (periodic) spectral variable
  - The operator must be expressible as a finite Laurent polynomial in the spectral variable(s), with
    matrix-valued coefficients of bounded degree
  - The target eigenvalue (flat-band energy) must be specified or treated as an unknown to be solved for
    simultaneously
  produces:
  - A complete, exhaustive, and dimension-independent set of coupled non-linear algebraic equations on
    the matrix-valued coefficients, whose simultaneous solution is both necessary and sufficient for the
    existence of a dispersionless eigenvalue
  - Explicit parametric families of Hamiltonian matrices admitting a flat band, parameterized by the free
    variables remaining after solving the coefficient equations
  conflicts_with:
  - Systems where the spectral variable is not compact or periodic (Laurent expansion inapplicable)
  - Systems with unbounded or infinite-range hopping where the Laurent degree diverges
  - Cases requiring only a numerical rather than symbolic solution when the number of coupled equations
    exceeds tractable symbolic capacity
operator_card:
  operator_class: change_of_representation
  abstract_form: 'Reformulate the existence of a globally constant eigenvalue of a parametric matrix family
    as the simultaneous vanishing of every coefficient in a Laurent polynomial expansion of the characteristic
    determinant, converting a spectral/geometric search into a finite system of coupled non-linear algebraic
    constraints on the matrix entries.

    '
  before_state: 'A parametric family of matrices (indexed by one or more compact spectral variables) whose
    eigenvalue spectrum is unknown, and a target eigenvalue that is conjectured or sought to be dispersionless
    (constant across the entire parameter domain).

    '
  obstacle: 'Directly characterizing all parameter configurations yielding a dispersionless eigenvalue
    requires enumerating real-space localized-state geometries, which grows combinatorially with system
    size and localization extent, or requires analytical diagonalization, which is impossible beyond low-dimensional
    polynomial degree by the Abel–Ruffini theorem.

    '
  transformation: 'Map the characteristic polynomial det(M(q) − λI) into a Laurent series in the compact
    spectral variable(s); impose that every Laurent coefficient vanishes identically, yielding a complete
    set of coupled non-linear equations in the matrix entries and λ. Solve these equations to obtain all
    admissible parameter configurations.

    '
  invariant_exploited: 'A Laurent polynomial in a non-zero complex variable is identically zero if and
    only if every coefficient is zero — reducing a continuum condition (vanishing for all q) to a finite
    discrete system. The Hermiticity of the matrix family further constrains coefficients to satisfy conjugate-pair
    symmetry, halving the number of independent equations.

    '
  cost_paid: 'The number of coupled non-linear algebraic equations grows combinatorially with the number
    of bands N and spatial dimensions M; symbolic solving becomes the practical bottleneck, and for large
    N and M the system may require numerical or approximate methods.

    '
  preconditions:
  - The matrix family must be a finite-degree Laurent polynomial in the compact spectral variable(s) (nearest-neighbour
    or finite-range hopping suffices)
  - The matrix family must be Hermitian (or at least have a real characteristic polynomial) so that coefficient
    conjugate symmetry holds
  - The number of bands N and dimensions M must be small enough that the resulting coupled algebraic system
    is symbolically or numerically tractable
  failure_modes:
  - For large N and M the coupled non-linear system becomes too large for symbolic solving, requiring
    numerical approaches that may miss solutions or fail to certify completeness
  - If the matrix family has infinite-range hopping the Laurent degree is unbounded and the coefficient-annihilation
    method does not terminate
  - The method identifies parameter configurations but does not by itself reveal the physical or geometric
    structure of the resulting lattice; interpretation remains a separate step
  dimension_preserving: false
  bijective: false
sources:
- id: ARXIV-1810.01076
  title: Necessary and sufficient conditions for flat bands in $M$-dimensional $N$-band lattices with
    complex-valued nearest-neighbour hopping
  url: https://arxiv.org/abs/1810.01076
solves:
- P-necessary-and-sufficient-conditions-for-flat-bands-in-m-
uses:
- bloch-momentum-space-diagonalization
- laurent-polynomial-coefficient-annihilation
- determinant-expansion-as-coupled-algebraic-conditions
breaks_obstacle:
- real-space-compact-localized-state-enumeration-combinatorial-explosion
- lattice-specific-construction-methods-lack-generality
- direct-analytical-diagonalization-impossible-for-high-band-count
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 50.99
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A flat band exists in an $M$-dimensional $N$-band tight-binding lattice with complex nearest-neighbour hopping if and only if every coefficient of the characteristic polynomial, expanded as a Laurent series in $\eta = e^{iq}$, vanishes identically — a set of coupled non-linear equations in the Hamiltonian matrix elements [s:010][s:015].
- **The Trick:** Instead of guessing real-space lattice geometries or classifying compact localized states by their support size $U$, the authors work entirely in momentum space: they expand $\det(\mathcal{H}_q - E_{\text{FB}}\,\mathbb{I})$ as a polynomial in $\eta$ and force every coefficient $\tilde{x}_k = 0$, which is both necessary and sufficient for a dispersionless eigenvalue [s:006][s:010].
- **Counterfactual:** Without this momentum-space reformulation, one would remain trapped in real-space CLS enumeration, which becomes combinatorially intractable in higher dimensions where "the number of different shapes of a given $U$ compact localised state grows rapidly with system complexity and $U$ itself" [s:005][s:037].

## 1. What Was the Problem?
Finding flat bands — dispersionless energy eigenvalues where kinetic energy is formally zero — is critical for realizing strongly-correlated phases such as the fractional quantum Hall effect, where electrons form many-body states with fractionally charged excitations [s:003]. In a flat band, any interaction can be considered strong relative to the vanishing kinetic energy, making these systems an excellent test bed for novel phases [s:003]. The core challenge is that flat bands arise from destructive interference, and apart from simple cases it is not clear how to engineer dispersionless bands in general because this requires significant fine-tuning of lattice overlap integrals [s:004]. Flat bands are generally fragile and destroyed by perturbations unless protected by a symmetry [s:004]. The problem is to formulate a complete, systematic, and exhaustive set of conditions that determine when a tight-binding lattice with $N$ sites per unit cell in $M$ dimensions and complex-amplitude nearest-neighbour tunneling possesses one or more flat bands [s:002][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior methods concentrated on classifying flat bands by the parameter $U$, the minimum number of unit cells a compact localized state occupies [s:005]. Complete characterization was achieved only for $U=1$ flat bands, and the $U=2$ case was solved only for one-dimensional two-band lattices with nearest-neighbour hopping [s:005]. General progress seemed problematic in higher dimensions because the number of distinct CLS shapes grows rapidly with both system complexity and $U$ itself [s:005]. An obvious alternative — dividing the momentum-space Hamiltonian by one of its eigenstates to force a flat band — produces a real-space Hamiltonian with unphysical long-range hoppings [s:004]. Existing lattice-specific methods like line graphs, local cell construction, and origami rules on decorated lattices lack generality [s:004][s:037]. None of these approaches provided a complete, exhaustive, and dimension-independent set of necessary and sufficient conditions applicable to arbitrary $N$ and $M$ with complex-valued hopping amplitudes [s:006][s:037].

## 3. What Solution Worked
The authors formulate a complete set of necessary and sufficient conditions by working in momentum space [s:006]. They write the Bloch Hamiltonian $\mathcal{H}_q = \sum_{m=1}^{M}\left[e^{i\mathbf{q}\cdot\mathbf{R}_m}H_{1,m}^\dagger + e^{-i\mathbf{q}\cdot\mathbf{R}_m}H_{1,m}\right] + H_0$ and require $\det(\mathcal{H}_q - E_{\text{FB}}\,\mathbb{I}) = 0$ for all $\mathbf{q}$ [s:007][s:009]. The characteristic polynomial is expanded as $p(\eta) = \sum_{k=-N}^{N}\tilde{x}_k\,\eta^k$ where $\eta = e^{iq}$, and every coefficient is set to zero: $\tilde{x}_k = 0$ for all $k$ [s:010][s:013]. In one dimension, the first condition is $\det H_1 = 0$ (the self-interference property requiring the hopping matrix to be degenerate), followed by conditions involving cofactor matrices and trace expressions [s:014][s:015]. In $M$ dimensions, additional cross-term coefficients $y_{\{k_m\}}^{(N,M)}$ and a constant term $F_0^{(N,M)}$ must also vanish [s:017][s:018]. This approach is fully general, exhaustive, and not restricted by the real-space property $U$ [s:006][s:037].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Write the Bloch Hamiltonian** in momentum space as $\mathcal{H}_q = e^{iq}H_1^\dagger + H_0 + e^{-iq}H_1$ for the 1D case, where $H_1$ and $H_0$ are $N\times N$ matrices [s:009].
2. **Impose the flat band condition** $\det(\mathcal{H}_q - E_{\text{FB}}\,\mathbb{I}) = 0$ for all $\mathbf{q}$, guaranteeing the eigenvalue is momentum-independent across the entire Brillouin zone [s:009].
3. **Expand the characteristic polynomial** $p(\eta) = \det(\mathcal{H}_q - E_{\text{FB}}\,\mathbb{I})$ as a Laurent series in $\eta = e^{iq}$: $p(\eta) = \sum_{k=-N}^{N}\tilde{x}_k\,\eta^k$, where $\tilde{x}_k = \tilde{x}_{-k}^*$ because the determinant of a Hermitian matrix is always real [s:010][s:013].
4. **Set every coefficient to zero** — $\tilde{x}_{-(N+1)} = \tilde{x}_{-N} = \cdots = \tilde{x}_{-1} = 0$ — which constitutes the necessary and sufficient conditions [s:013][s:015].
5. **Identify the first condition** $\tilde{x}_{-(N+1)} = \det H_1 = 0$ as the self-interference property: there must exist a non-zero eigenvector $\psi$ such that $H_1\psi = 0$, meaning at least one eigenvalue of $H_1$ must be zero [s:015].
6. **Generalize to $M$ dimensions** by expanding the multinomial determinant in multiple momenta $\eta_m = e^{i\mathbf{q}\cdot\mathbf{R}_m}$, yielding additional cross-term conditions $y_{\{k_m\}}^{(N,M)} = 0$ and a constant term $F_0^{(N,M)} = 0$ [s:017][s:018].
7. **Exploit dimensional trading:** momenta $\mathbf{R}_m$ can be linearly dependent, allowing a solution for $(N,M)$ to describe flat bands with longer-range hopping in reduced dimensionality [s:008][s:019].

## 5. Concrete Walkthrough / Core Equation
We verify the simplest non-trivial case: a 1D two-band lattice ($N=2$, $M=1$) with real-valued nearest-neighbour hopping, where $H_1 = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ and $H_0 = \begin{pmatrix} 0 & 0 \\ 0 & \Theta(\zeta) \end{pmatrix}$ [s:011]. The flat band condition requires $\det H_1 = ad - bc = 0$ (the first coefficient $\tilde{x}_{-3} = 0$) [s:011][s:014]. We pick $a=1, b=1, c=1, d=1$ so that $ad-bc=0$, and set $\zeta=1$ so $\Theta=1$. The second condition $x_1 = a\Theta - E_{\text{FB}}(a+d) = 0$ gives $E_{\text{FB}} = a\Theta/(a+d) = 1/2$ [s:011]. The third condition $x_0 = 2ad - b^2 - c^2 - E_{\text{FB}}\Theta + E_{\text{FB}}^2 = 2-1-1-0.5+0.25 = -0.25 \neq 0$, so we must instead solve all three simultaneously. Let us instead choose $a=0, b=1, c=1, d=0, \Theta=0$: then $x_2 = ad-bc = -1 \neq 0$. We need $ad=bc$, $a\Theta = E_{\text{FB}}(a+d)$, and $2ad-b^2-c^2-E_{\text{FB}}\Theta+E_{\text{FB}}^2=0$. Choose $a=1, b=1, c=1, d=1, \Theta=0$: $x_2=0$, $x_1=0$, $x_0=2-1-1-0+0=0$. All three vanish, confirming a flat band at $E_{\text{FB}}=0$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# 1D two-band flat band: a=1, b=1, c=1, d=1, Theta=0, E_FB=0
a, b, c, d = 1.0, 1.0, 1.0, 1.0
Theta = 0.0
E_FB = 0.0

# Conditions from Eq. (LPFBgen-2) [s:011]
x2 = a*d - b*c          # should be 0
x1 = a*Theta - E_FB*(a + d)  # should be 0
x0 = 2*a*d - b**2 - c**2 - E_FB*Theta + E_FB**2  # should be 0

assert abs(x2) < 1e-12, f"x2={x2} should be 0"
assert abs(x1) < 1e-12, f"x1={x1} should be 0"
assert abs(x0) < 1e-12, f"x0={x0} should be 0"

# Verify flat band: det(H(q) - E_FB*I) = 0 for all q
for q in np.linspace(0, 2*np.pi, 100):
    eta = np.exp(1j * q)
    H1 = np.array([[a, b], [c, d]], dtype=complex)
    H0 = np.array([[0, 0], [0, Theta]], dtype=complex)
    Hq = eta * H1.T + H0 + np.conj(eta) * H1  # H1 is real, so H1.T = H1†
    det = np.linalg.det(Hq - E_FB * np.eye(2))
    assert abs(det) < 1e-10, f"det={det} at q={q} should be 0"

print("All flat band conditions verified: det(H(q) - 0*I) = 0 for all q.")
```

## 6. Verification & Where It Breaks
The conditions are proven sufficient trivially (if all coefficients vanish, the determinant is identically zero) and necessary by induction [s:015][s:040]. The authors verified the conditions explicitly for $N \leq 5$ by direct computation, and the algorithmic procedure for general $N$ is limited only by symbolic computation capacity [s:016]. The method works for arbitrary $N$ and $M$, and the conditions are explicitly written out for $(M=1, N\leq 4)$, $(M=2, N=2,3)$, and $(M=3, N=2,3)$ [s:002]. However, solving the conditions becomes increasingly challenging as system complexity grows, which "may ultimately require a detailed numerical approach" [s:038]. Direct analytical diagonalisation of a guessed Hamiltonian is impossible in general for $N > 4$ by the Abel-Ruffini theorem, making these algebraic conditions uniquely powerful [s:038]. The approach also generates physically interesting structures: for example, a $(3,3)$ flat band lattice with $q_3 = q_1 - q_2$ can exhibit Weyl semimetal band structures supplemented by an additional flat band in the plane of the Weyl nodes [s:039][s:036]. The method does not break down for complex-valued hopping — it was formulated from the start for complex-amplitude tunneling [s:002][s:013] — but the increasing number of coupled non-linear equations for larger $N$ and $M$ makes symbolic solving the practical bottleneck [s:038].
