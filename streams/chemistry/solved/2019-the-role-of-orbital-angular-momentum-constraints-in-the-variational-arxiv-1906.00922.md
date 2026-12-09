---
schema_version: '2.1'
id: ARXIV-1906.00922
kind: solved_problem
title: The role of orbital angular momentum constraints in the variational optimization
  of the two-electron reduced-density matrix
year: 2019
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 8316ff14864ba30d640bbeac3dbed810cd9e37f01aa86ec42c2b34d15807203a
one_sentence_insight: Variational 2-RDM optimization for states with non-zero orbital
  angular momentum requires complex-valued RDMs and explicit angular momentum constraints,
  without which those states are inaccessible or qualitatively wrong.
the_trick: Map the complex Hermitian semidefinite program onto a real SDP via the
  isomorphism that replaces each complex matrix with a doubled real block matrix,
  then add linear equality constraints on ⟨L̂²⟩ = L(L+1) and ⟨L̂_z⟩ = M_L expressed
  through one-electron and two-electron integrals contracted with 1-RDM and 2-RDM
  elements. For states where the expectation value alone is insufficient, impose the
  additional variance constraint (ΔL_z)² = 0 to enforce a true eigenstate.
counterfactual: Without angular momentum constraints, v2RDM methods cannot access
  excited states with non-zero M_L at all, and for molecular oxygen the real-valued
  approach incorrectly predicts the singlet Δ state below the triplet Σ ground state
  by nearly 0.2 eV instead of the correct 0.924 eV gap.
enabling_conditions:
- The angular momentum operators L̂_z and L̂² are expressible as linear functionals
  of the 1-RDM and 2-RDM via one-electron integrals over L̂_ξ and L̂²_ξ.
- The boundary-point SDP solver can be generalized to complex Hermitian matrices,
  or equivalently the complex problem can be mapped to a real block-matrix problem
  of doubled dimension.
- One-electron integrals over L̂_ξ² can be evaluated numerically on Lebedev-Treutler
  quadrature grids even when standard quantum chemistry packages lack them.
- The N-representability conditions (PQG) are supplemented by explicit angular momentum
  constraints to prevent the optimizer from drifting to mixed or incorrect angular
  momentum states.
problem_structure:
  objects: Two-electron reduced-density matrix (2-RDM) and one-electron reduced-density
    matrix (1-RDM), treated as complex Hermitian matrices constrained by N-representability
    conditions (PQG positivity) and spin symmetry.
  unknown: The ground-state or excited-state 2-RDM that minimizes the electronic energy
    subject to particle number, spin, and orbital angular momentum constraints.
  constraints: Hard linear equality constraints on ⟨L̂²⟩ = L(L+1) and ⟨L̂_z⟩ = M_L,
    optionally (ΔL_z)² = 0 for eigenstate enforcement; spin trace conditions; PQG
    N-representability positivity; the 2-RDM must be complex-valued for non-zero M_L
    states.
  objective: Minimize the electronic energy expressed as a linear functional of the
    1-RDM and 2-RDM, subject to all representability and symmetry constraints, yielding
    the tightest lower bound to the true energy.
  regime: Finite orbital basis sets (e.g., cc-pVDZ) for atoms and linear molecules
    with non-zero orbital angular momentum; second-row atoms and small diatomics benchmarked
    against full CI.
  invariants: Total particle number N, total spin S and its z-projection M_S, and
    the orbital angular momentum quantum numbers L and M_L are conserved across the
    optimization.
failed_attempts:
- approach: Real-valued 2-RDM optimization without angular momentum constraints
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The angular momentum operator L̂_z is pure imaginary, so any RDM
    representing a state with non-zero M_L must be complex-valued; a real-valued 2-RDM
    cannot encode these states, making them entirely inaccessible to the optimizer.
  span: s:013
- approach: Complex 2-RDM with only the L̂² constraint (no L̂_z constraint)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The N-representability conditions alone do not adequately constrain
    the 2-RDM to a specific orbital angular momentum projection; without an explicit
    ⟨L̂_z⟩ constraint the optimizer drifts to states with mixed or incorrect angular
    momentum character, as shown by the nitrogen ⁴S→⁴P excitation energy being too
    low by 5.78 eV.
  span: s:005
- approach: Standard boundary-point SDP solver restricted to real symmetric matrices
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The original boundary-point SDP algorithm was defined only for real
    symmetric matrices, so it could not natively handle the complex Hermitian 2-RDMs
    required for non-zero M_L states, requiring a non-trivial generalization or a
    real-block-matrix embedding.
  span: s:010
operator_interface:
  requires:
  - A convex optimization problem whose decision variables are complex-valued Hermitian
    matrices subject to linear equality constraints
  - A target symmetry sector specified by eigenvalues of one or more Hermitian symmetry
    operators expressible as linear functionals of the decision variables
  - A real-symmetric or boundary-point SDP solver that can accept complex Hermitian
    eigendecompositions or operate on the doubled real block representation
  produces:
  - A complex-valued optimized matrix constrained to a specific symmetry sector (eigenvalue
    of the symmetry operator)
  - A guaranteed lower-bound energy within the targeted symmetry sector, with state
    ordering consistent with the constrained quantum number
  conflicts_with:
  - Systems where the symmetry operator has no simple one- or two-body integral representation
    in the chosen basis
  - Problems requiring exact degeneracy across all magnetic-quantum-number projections
    within a symmetry multiplet (the method yields a convex energy landscape in the
    constrained quantum number, breaking degeneracy)
  - Regimes where approximate N-representability conditions already fail (e.g., fractional-charge
    dissociation limits), since adding symmetry constraints does not repair the underlying
    representability gap
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Constrain a convex optimization over complex-valued Hermitian matrices
    by adding linear equality conditions that pin the expectation value of a symmetry
    operator to a prescribed eigenvalue, optionally supplemented by a variance-annihilation
    condition, thereby restricting the feasible set to a single symmetry sector and
    recovering correct state ordering.

    '
  before_state: 'A convex (semidefinite) optimization problem over a real-valued matrix
    variable, where the target physical state carries a non-trivial symmetry quantum
    number whose associated operator is purely imaginary, making the true solution
    complex-valued and therefore outside the feasible set of the real-valued solver.

    '
  obstacle: 'The symmetry operator is purely imaginary, so any state with a non-zero
    eigenvalue of that operator requires a complex-valued decision variable; a real-valued
    solver cannot represent such states, and even with complex variables, generic
    N-representability (or analogous positive-semidefiniteness) constraints alone
    do not confine the optimizer to the desired symmetry sector—the optimizer drifts
    to mixed or incorrect quantum-number states.

    '
  transformation: '(1) Extend the decision variable from real symmetric to complex
    Hermitian, either by direct complex eigendecomposition or by the 2×2 real block
    isomorphism M → [[Re(M), −Im(M)], [Im(M), Re(M)]] that doubles dimension but preserves
    the algebra. (2) Append linear equality constraints ⟨Ô⟩ = λ (and optionally Var(Ô)
    = 0) expressed as linear functionals of the matrix elements via known one- and
    two-body integrals of the symmetry operator. (3) Solve the resulting constrained
    SDP with a boundary-point or interior-point method that handles the complex (or
    doubled-real) structure.

    '
  invariant_exploited: 'The symmetry operator is Hermitian and its expectation value
    is a linear functional of the density matrix; therefore the constraint ⟨Ô⟩ = λ
    is a linear equality on the optimization variables, compatible with convex SDP
    structure. The variance condition Var(Ô) = ⟨Ô²⟩ − ⟨Ô⟩² = 0 is also a linear constraint
    on the two-body density matrix elements, exploiting the fact that a pure eigenstate
    of Ô has zero variance.

    '
  cost_paid: 'Doubling of matrix dimension when using the real-block isomorphism (or
    ~30% overhead for direct complex eigendecomposition relative to real of double
    size); additional molecular integral evaluation for the symmetry operator (requiring
    custom numerical quadrature); the constrained optimization landscape is convex
    in the constrained quantum number, so the method yields a lower bound only for
    the maximal-projection state and does not recover full multiplet degeneracy.

    '
  preconditions:
  - The symmetry operator must be expressible as a one- or two-body operator in the
    chosen orbital basis so that its expectation value is a linear functional of the
    1-RDM and 2-RDM elements
  - The optimization problem must remain convex (semidefinite) after adding the linear
    equality constraints
  - A numerical quadrature or analytic formula for the symmetry-operator integrals
    must be available or computable
  failure_modes:
  - When the symmetry operator cannot be decomposed into one- and two-body integrals
    in the available basis, the linear constraint cannot be formulated
  - At dissociation or in strongly correlated regimes where approximate N-representability
    conditions already break down, adding symmetry constraints does not restore correct
    physics (e.g., different symmetry sectors converge to different energies at the
    dissociation limit)
  - The method yields a convex energy landscape in the constrained quantum number,
    so states with non-maximal projection are systematically higher in energy, breaking
    the physical degeneracy of a symmetry multiplet
sources:
- id: ARXIV-1906.00922
  title: The role of orbital angular momentum constraints in the variational optimization
    of the two-electron reduced-density matrix
  url: https://arxiv.org/abs/1906.00922
solves:
- P-the-role-of-orbital-angular-momentum-constraints-in-the-
uses:
- complex-to-real-block-isomorphism
- linear-equality-constraint-enforcement
- variance-annihilation-constraint
- boundary-point-sdp-optimization
breaks_obstacle:
- imaginary-operator-incompatibility-with-real-solver
- unconstrained-optimizer-drift-across-symmetry-sectors
- insufficient-n-representability-for-angular-momentum-selection
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 54.53
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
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
- **One-Sentence Insight:** For systems with orbital angular momentum symmetry, the direct variational optimization of the two-electron reduced-density matrix (2-RDM) requires complex-valued RDMs and explicit constraints on $\langle \hat{L}^2 \rangle$ and $\langle \hat{L}_z \rangle$ to correctly describe states with non-zero orbital angular momentum projection, without which those states are either inaccessible or qualitatively wrong [s:003].
- **The Trick:** Map the complex-valued semidefinite programming (SDP) problem onto a real SDP via the isomorphism $\Re(\mathbf{M}) + i\Im(\mathbf{M}) \simeq \begin{bmatrix} \Re(\mathbf{M}) & -\Im(\mathbf{M}) \\ \Im(\mathbf{M}) & \Re(\mathbf{M}) \end{bmatrix}$, doubling the matrix dimension, and then apply a standard boundary-point SDP solver with added linear equality constraints on the expectation values of $\hat{L}^2$ and $\hat{L}_z$ expressed through 1-RDM and 2-RDM elements [s:013][s:011].
- **Counterfactual:** Without these constraints, v2RDM methods cannot access excited states with non-zero orbital angular momentum projection at all, and for molecular oxygen in a cc-pVDZ basis the real-valued approach incorrectly predicts the singlet $\Delta$ state to be lower in energy than the triplet $\Sigma$ ground state by almost 0.2 eV, whereas imposing $\langle \hat{L}_z \rangle$ constraints restores the correct ordering with a gap of 0.924 eV [s:033][s:035].

## 1. What Was the Problem?
The direct variational determination of the 2-RDM is a promising approach to electronic structure because the 2-RDM is a compact object that still contains enough information to exactly specify the electronic energy for any many-electron system [s:004]. However, a critical deficiency arises for systems possessing orbital angular momentum symmetry—such as atoms and linear molecules—where states with well-defined, non-zero $z$-projection of orbital angular momentum require a complex-valued 2-RDM [s:003]. Standard v2RDM computations assume the 2-RDM is real-valued, which means they cannot describe states with non-zero $M_L$ (the $z$-projection of orbital angular momentum) because the angular momentum operator $\hat{L}_z$ is pure imaginary [s:013]. Without angular momentum constraints, v2RDM methods also cannot reliably compare states that share the same total spin but differ in their orbital angular momentum character, and known $N$-representability conditions do not constrain the 2-RDMs representing these states equally [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck is twofold. First, the angular momentum operator $\hat{L}_z$ is pure imaginary, so any RDM representing a state with non-zero $M_L$ must be complex-valued [s:013]. The original boundary-point SDP algorithm for v2RDM was defined only for real symmetric matrices, so extending it to complex Hermitian matrices was a non-trivial implementation challenge [s:010]. Second, even with complex RDMs, the $N$-representability conditions (such as the PQG conditions) alone do not adequately constrain the 2-RDM to represent a specific orbital angular momentum state [s:005]. Without explicit constraints on $\langle \hat{L}^2 \rangle$ and $\langle \hat{L}_z \rangle$, the optimizer can drift to states with mixed or incorrect angular momentum character. For example, in the nitrogen atom, the $^4S \to {}^4P$ excitation energy computed with only an $\hat{L}^2$ constraint was too low by 5.78 eV compared to full CI, showing that the $\hat{L}^2$ constraint alone is insufficient [s:026]. The molecular integrals over $\hat{L}_\xi^2$ were also not implemented in standard quantum chemistry packages, requiring a new numerical evaluation step [s:019].

## 3. What Solution Worked
The authors generalized the boundary-point SDP solver to handle complex-valued RDMs by exploiting the isomorphism between complex matrices and $2 \times 2$ real block matrices, effectively doubling the matrix dimension [s:013]. They then added linear equality constraints on $\langle \hat{L}^2 \rangle = L(L+1)$ and $\langle \hat{L}_z \rangle = M_L$, expressed entirely in terms of 1-RDM and 2-RDM elements using one-electron integrals over $\hat{L}_\xi$ and $\hat{L}_\xi^2$ [s:011]. For states where $\langle \hat{L}_z \rangle = 0$ alone is insufficient, they also imposed a variance constraint $(\Delta L_z)^2 = 0$ to ensure the RDM represents a true eigenstate of $\hat{L}_z$ [s:012]. The complex SDP was solved efficiently by noting that diagonalizing a complex Hermitian matrix of dimension $n$ takes roughly 30% of the time needed for a real symmetric matrix of dimension $2n$, making the complex approach faster than the real-block-matrix alternative [s:015]. The implementation was packaged as a plugin to the Psi4 electronic structure software [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Express the energy as a linear functional of the 1-RDM and 2-RDM** using two-electron repulsion integrals $(pr|qs)$ and one-electron integrals $h_{pq}$, summing over spin components $\alpha$ and $\beta$ [s:008].
2. **Enforce spin constraints** via the total spin trace condition $\sum_{pq} {}^2D^{p_\alpha q_\beta}_{q_\alpha p_\beta} = \frac{1}{2}(N_\alpha + N_\beta) + M_S^2 - S(S+1)$ and maximal spin-projection conditions $\hat{S}^+|\Psi\rangle = 0$ [s:009].
3. **Add orbital angular momentum constraints** as linear equalities on the RDM elements: $\sum_{\xi} \sum_{\sigma\tau}\sum_{pqrs} {}^2D^{p_\sigma r_\tau}_{q_\sigma s_\tau} [L_\xi]^p_q [L_\xi]^r_s + \sum_{\sigma}\sum_{pq} {}^1D^{p_\sigma}_{q_\sigma} [L_\xi^2]^p_q = L(L+1)$ for $\hat{L}^2$, and an analogous expression for $\hat{L}_z$ [s:011].
4. **Optionally add the variance constraint** $(\Delta L_z)^2 = \langle \hat{L}_z^2 \rangle - M_L^2 = 0$ to ensure the RDM is a true eigenstate of $\hat{L}_z$, not merely one with the correct expectation value [s:012].
5. **Map the complex SDP to a real problem** via the $2 \times 2$ block isomorphism, or equivalently modify the boundary-point solver to handle complex Hermitian eigendecompositions directly, solving the conjugate gradient equations for $\Re(\mathbf{y})$ and $\Im(\mathbf{y})$ independently since the constraints do not couple real and imaginary parts [s:013][s:015].
6. **Evaluate $\hat{L}_\xi^2$ integrals numerically** on Lebedev-Treutler (75,302) quadrature grids since these integrals are not available in standard packages [s:019].
7. **Apply the method to atoms and linear molecules**, showing that $\langle \hat{L}_z \rangle$ constraints dramatically improve accuracy for atoms (reducing errors by more than a factor of two for B, C, O) and are essential for correctly ordering states of O$_2$ and describing both $^1\Sigma$ and $^1\Delta$ states of C$_2$ [s:023][s:033][s:042].

## 5. Concrete Walkthrough / Core Equation
Consider a minimal toy system: a single electron in a $p_z$ orbital, where we want to verify that the $\hat{L}_z$ constraint $\langle \hat{L}_z \rangle = M_L$ is correctly enforced through the 1-RDM. For a single spatial orbital, the 1-RDM is a scalar $D^p_q = \langle \Psi | \hat{a}^\dagger_p \hat{a}_q | \Psi \rangle$. If the electron occupies a $p_z$ orbital with $m_l = 1$, then $\langle \hat{L}_z \rangle = 1$. The constraint from Eq. (LzRDM) reduces to $\sum_{pq} D^p_q [L_z]^p_q = M_L$ [s:011]. We construct a toy $L_z$ matrix for a $p$-orbital basis ($m_l = -1, 0, +1$) where $L_z$ is diagonal with eigenvalues $-1, 0, +1$, and verify that a 1-RDM representing a pure $m_l = +1$ state satisfies the constraint [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy L_z operator for p-orbitals (m_l = -1, 0, +1)
Lz = np.diag([-1.0, 0.0, 1.0])

# 1-RDM for a pure m_l = +1 state: electron in the third orbital
D = np.zeros((3, 3))
D[2, 2] = 1.0  # occupation of m_l = +1 orbital

# Compute <L_z> = sum_{pq} D^p_q * [L_z]^p_q
# For a diagonal L_z, this is sum_p D^p_p * Lz^p_p
Lz_expectation = np.sum(D * Lz)  # element-wise product then sum

# Verify the constraint <L_z> = M_L = +1
assert np.isclose(Lz_expectation, 1.0), f"Expected <L_z>=1.0, got {Lz_expectation}"

# Verify that a mixed state (e.g., 50% m_l=0, 50% m_l=+1) gives <L_z>=0.5, not an eigenvalue
D_mixed = np.zeros((3, 3))
D_mixed[1, 1] = 0.5
D_mixed[2, 2] = 0.5
Lz_mixed = np.sum(D_mixed * Lz)
assert np.isclose(Lz_mixed, 0.5), f"Expected <L_z>=0.5, got {Lz_mixed}"

# Verify variance constraint: (Delta L_z)^2 = <L_z^2> - <L_z>^2
# For pure m_l=+1: <L_z^2> = 1, <L_z>^2 = 1, variance = 0
Lz2 = Lz @ Lz
variance_pure = np.sum(D * Lz2) - Lz_expectation**2
assert np.isclose(variance_pure, 0.0), f"Expected variance=0, got {variance_pure}"

# For mixed state: <L_z^2> = 0.5, <L_z>^2 = 0.25, variance = 0.25
variance_mixed = np.sum(D_mixed * Lz2) - Lz_mixed**2
assert np.isclose(variance_mixed, 0.25), f"Expected variance=0.25, got {variance_mixed}"

print("All assertions passed. Toy check verified.")
```

## 6. Verification & Where It Breaks
The method was validated against full CI and MRCISD+Q benchmarks across second-row atoms and linear molecules. For atomic ground states, the $\langle \hat{L}_z \rangle$ constraint reduced v2RDM energy errors by more than a factor of two for boron, carbon, and oxygen relative to full CI at the cc-pVDZ level [s:023][s:025]. For excited states, the $^4S \to {}^4P$ transition in nitrogen went from an error of 5.78 eV (with only $\hat{L}^2$) to agreement within 0.01 eV of full CI when $\langle \hat{L}_z \rangle$ was also constrained [s:026]. For molecular oxygen, the real-valued v2RDM triplet/singlet gap in cc-pVDZ was $-0.196$ eV (wrong ordering), while the $\langle \hat{L}_z \rangle$-constrained result gave 0.924 eV and the variance-constrained result gave 0.940 eV, compared to full CI at 1.049 eV [s:035]. However, the method has clear limitations: the v2RDM energies for different $M_L$ projections within the same $L$-state are not degenerate—the energy is a convex function of $\langle \hat{L}_z \rangle$ with maximal projection states giving the best lower bound [s:031]. At dissociation, the $^3\Sigma$, $^1\Delta$, and $^5\Pi$ states of O$_2$ fail to converge to the same energy, reflecting the known inability of approximate $N$-representability conditions to handle fractional charges and bond dissociation correctly [s:038][s:040]. The variance constraint $(\Delta L_z)^2 = 0$ improves state ordering within a spin manifold but cannot fully fix the dissociation limit problem [s:037].
