---
schema_version: '2.1'
id: ARXIV-1808.07472
kind: solved_problem
title: Complex symmetric Hamiltonians and exceptional points of order four and five
year: 2018
streams:
- physics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 443a73eb94df164a17c953dbbd97c975a5e200550cf462a19cc624b58c18d2a3
one_sentence_insight: A systematic algebraic recipe using tridiagonal complex symmetric
  matrices produces closed-form Hamiltonians with four-fold and five-fold exceptional
  points, replacing intractable numerical searches with exact solutions.
the_trick: Restrict the Hamiltonian to a tridiagonal complex symmetric form with only
  three real parameters (A, B, z), which collapses the secular equation into a quadratic
  in x = E² solvable in closed form. Then locate EP4 by requiring simultaneous vanishing
  of the prefactor and the discriminant of that quadratic — two algebraic equations
  in two unknowns that yield exact parameter solutions.
counterfactual: Without the tridiagonal complex-symmetric restriction, the secular
  polynomial for N ≥ 4 becomes a high-degree equation in the spectral parameter whose
  discriminant cannot be factored algebraically, forcing exhaustive numerical search
  with no guarantee of finding all EP solutions.
enabling_conditions:
- Tridiagonal structure (H_mn = 0 for |m-n| >= 2) reduces parameter count to three
  real numbers
- Complex symmetry (H_mn = H_nm*) ensures the characteristic polynomial factors as
  a quadratic in x = E²
- Simultaneous vanishing of prefactor and discriminant converts EP location into a
  solvable two-equation algebraic system
problem_structure:
  objects: Finite-dimensional tridiagonal complex symmetric N×N matrices H(γ) parameterized
    by real couplings A, B and a scale z ≥ 0, representing non-Hermitian quantum or
    classical-wave systems.
  unknown: Parameter values (A, B, z) at which K eigenvalues and eigenvectors simultaneously
    coalesce (exceptional points of order K = 4 or 5), plus the explicit Hamiltonian
    matrix and Jordan-block transition matrix at those points.
  constraints: H must be complex symmetric (H = H^T, not H = H†), tridiagonal, and
    finite-dimensional; EP4 requires the characteristic polynomial to be λ⁴ (all eigenvalues
    and eigenvectors merge into a single Jordan block of size 4).
  objective: Identify all parameter combinations yielding EP4 or EP5 degeneracies
    in closed algebraic form, and construct explicit benchmark Hamiltonians whose
    spectra transition between real and complex regions.
  regime: Finite-dimensional (N = 4, 5) non-Hermitian quantum or classical-wave systems
    at exact parameter degeneracy points; not an asymptotic or continuum limit.
  invariants: The trace of H vanishes (ensuring the characteristic polynomial is even
    in E for this construction); the discriminant of the secular quadratic in x =
    E² is the key algebraic invariant whose vanishing signals eigenvalue coalescence.
failed_attempts:
- approach: Bose-Hubbard model of Graefe et al. — a specific parameter family yielding
    EP of order K = N only at isolated parameter choices (B = 3z, A = 4z for N = 4).
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The Bose-Hubbard construction produced EP solutions only at specific
    fine-tuned parameter values, leaving no systematic method to enumerate all EP
    solutions or discover new ones beyond the single known family for N ≥ 4.
  span: s:014
- approach: Numerical search for EP singularities via simultaneous vanishing of the
    discriminant and its prefactor in high-degree secular polynomials.
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: For N ≥ 4 the secular equation becomes a high-degree polynomial in
    the spectral parameter, and locating EPs requires solving a system of algebraic
    equations in multiple unknowns that resists closed-form solution without structural
    restrictions.
  span: s:034
- approach: Experimental realization of EP3 via carefully tuned coupled waveguides
    (Demange et al. and similar setups).
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Extending beyond K = 2 to K = 3 already required sophisticated experimental
    equipment and careful parameter tuning, and no new EP4 solutions beyond the Bose-Hubbard
    family had been identified analytically.
  span: s:029
operator_interface:
  requires:
  - A finite-dimensional operator family parameterized by a small number of real or
    complex parameters
  - A tridiagonal or banded structural constraint reducing the characteristic polynomial
    to a solvable degree
  - The ability to express the characteristic polynomial as a composition of lower-degree
    algebraic equations in the spectral parameter
  produces:
  - Closed-form parameter loci where eigenvalues and eigenvectors simultaneously coalesce
    to a specified order K
  - Explicit Jordan-block transition matrices at each identified degeneracy point
  - A partition of parameter space into real-spectrum and complex-spectrum regions
  conflicts_with:
  - Systems whose characteristic polynomial cannot be reduced to a solvable algebraic
    form under the chosen structural restriction
  - Parameter spaces where the discriminant and prefactor share degenerate solution
    branches that cannot be algebraically separated
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a high-dimensional spectral degeneracy search to a tractable
    algebraic system by restricting the operator family to a sparse structural ansatz
    with few free parameters, then locate simultaneous eigenvalue coalescence by solving
    the coupled vanishing conditions of a factored secular polynomial.

    '
  before_state: 'A parameterized family of non-self-adjoint finite-dimensional operators
    whose characteristic polynomial is a high-degree algebraic equation in the spectral
    variable, with degeneracy loci (points where eigenvalues and eigenvectors merge)
    that cannot be located by direct numerical enumeration or by known single-parameter
    families.

    '
  obstacle: 'For operator dimension N >= 4, the secular equation becomes a polynomial
    of degree N in the spectral parameter; locating points of K-fold eigenvalue coalescence
    requires simultaneous vanishing of the discriminant and its square-root prefactor,
    yielding a coupled system of algebraic equations in multiple unknowns that resists
    closed-form solution without structural simplification.

    '
  transformation: '(1) Impose a tridiagonal complex-symmetric structural constraint
    on the operator matrix, reducing the number of independent parameters to a small
    set. (2) Compute the characteristic polynomial in closed form, exploiting the
    sparsity pattern to obtain a polynomial of manageable degree (e.g., quadratic
    in x = E^2 for N=4). (3) Factor the solution into a prefactor and a discriminant
    term. (4) Solve the simultaneous system {prefactor = 0, discriminant = 0} algebraically
    to enumerate all parameter combinations yielding K-fold degeneracy. (5) Substitute
    each solution back to obtain explicit operator matrices and their Jordan-block
    representations at the degeneracy point.

    '
  invariant_exploited: 'The tridiagonal sparsity pattern combined with complex symmetry
    (H_{mn} = H_{nm}^*) constrains the characteristic polynomial to a form where the
    spectral parameter enters through a single composite variable (e.g., x = E^2),
    making the polynomial solvable in closed form and its discriminant factorable
    into two algebraic conditions whose simultaneous vanishing is equivalent to K-fold
    spectral coalescence.

    '
  cost_paid: 'The structural restriction to tridiagonal form excludes operator families
    with longer-range couplings; the algebraic solution of the coupled prefactor-discriminant
    system is exact but may yield multiple solution branches requiring physical discrimination;
    for N >= 5 the polynomial degree grows and the algebraic system becomes increasingly
    complex, limiting the method to moderate dimensions.

    '
  preconditions:
  - The operator family must be expressible as a finite-dimensional matrix with a
    tridiagonal or banded sparsity pattern under complex symmetry
  - The number of free parameters must be small enough (typically <= 3) that the coupled
    algebraic system remains analytically solvable
  - The characteristic polynomial must be reducible to a polynomial in a single composite
    spectral variable of degree low enough for closed-form root extraction
  failure_modes:
  - If the operator family cannot be cast into a tridiagonal complex-symmetric form,
    the secular polynomial remains intractable for N >= 4
  - If the discriminant and prefactor share a degenerate solution branch, the algebraic
    system may yield spurious or incomplete degeneracy loci
  - For N >= 6, the characteristic polynomial degree exceeds the Abel-Ruffini bound
    for general radical solutions, requiring numerical or case-specific algebraic
    methods
  - The method identifies parameter loci of exact degeneracy but does not guarantee
    that the degeneracy is robust under perturbation or physically realizable without
    fine-tuning
sources:
- id: ARXIV-1808.07472
  title: Complex symmetric Hamiltonians and exceptional points of order four and five
  url: https://arxiv.org/abs/1808.07472
solves:
- P-complex-symmetric-hamiltonians-and-exceptional-points-of
uses:
- tridiagonal-complex-symmetric-restriction
- secular-equation-closed-form-derivation
- simultaneous-discriminant-prefactor-vanishing
breaks_obstacle:
- higher-order-degeneracy-intractability
- exhaustive-ep-classification-gap
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 57.65
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A systematic elementary linear-algebraic construction of non-Hermitian Hamiltonians $H=H(\gamma)$ possessing exceptional points $\gamma=\gamma^{(EP)}$ of higher orders ($K=4$ and $K=5$) is proposed, yielding user-friendly benchmark models applicable in quantum mechanics of non-Hermitian systems or in their experimental simulations via classical systems such as coupled waveguides [s:002].
- **The Trick:** Restrict attention to finite-dimensional tridiagonal complex symmetric matrices $H_{mn}(\gamma)=H_{nm}^*(\gamma)$ with $H_{mn}=0$ whenever $|m-n|\geq 2$, then perform a fully non-numerical algebraic search for EP singularities by solving the secular equation for simultaneous vanishing of the discriminant and its prefactor [s:011] [s:012] [s:009].
- **Counterfactual:** Without the tridiagonal complex-symmetric restriction, the secular polynomial becomes intractable for $N \geq 4$, and exhaustive classification of EPs at these dimensions would remain fully numerical rather than algebraically closed-form [s:009] [s:031].

## 1. What Was the Problem?
Non-Hermitian Hamiltonians $H(\gamma) \neq H^\dagger(\gamma)$ arise in quantum dynamics, classical optics, and coupled waveguide systems, where they can exhibit exceptional points (EPs) — parameter values at which eigenvalues and eigenvectors simultaneously coalesce [s:004] [s:008]. For $N=2$ systems, EP2 singularities are well understood: the energy eigenvalues form a two-sheeted Riemann surface $\mathbb{F}(z) \sim \sqrt{z - z^{(EP)}}$, and experimental detection via waveguide mode switching has been demonstrated [s:025] [s:026] [s:027]. However, extending to higher-order EPs ($K > 2$) is substantially harder: even $K=3$ required careful fine-tuning of parameters in experimental setups [s:029] [s:031]. The challenge is to construct explicit, analytically tractable Hamiltonian families supporting EP4 and EP5 degeneracies, with closed-form secular equations and identifiable parameter regions where spectra are real (enabling hiddenly Hermitian unitary interpretation) versus complex (requiring open-system or classical-wave interpretation) [s:033] [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The Bose-Hubbard model of Graefe et al. provided the first known family with EPs of order $K=N$, but only for specific parameter choices ($B=3z$, $A=4z$ at $N=4$) [s:014] [s:034]. Extending beyond $K=2$ to $K=3$ already required sophisticated experimental equipment and careful parameter tuning [s:029] [s:031]. For $K \geq 4$, the secular equation becomes a high-degree polynomial in the spectral parameter, and locating EPs requires simultaneous vanishing of both the discriminant and its square-root prefactor — a system of algebraic equations in multiple unknowns [s:034]. Prior work left the construction of the Hilbert-space metric $\Theta(H)$ for $N=4$ models as "an elementary exercise" for readers, and no new EP4 solutions beyond the Bose-Hubbard family had been identified [s:036]. The bottleneck was the lack of a systematic algebraic method to enumerate all EP solutions for tridiagonal complex symmetric matrices at $N \geq 4$ [s:009].

## 3. What Solution Worked
The authors restrict to tridiagonal complex symmetric Hamiltonians $H^{(N)}(\gamma)$ with parameters $A$, $B$, and $z \geq 0$, then derive the secular equation in closed form [s:012] [s:034]. For $N=4$, the secular equation is ${x}^{2}+10\,xz-2\,Bx-Ax+9\,{z}^{2}+6\,Bz-9\,zA+{B}^{2}=0$, yielding energies $E = \pm\sqrt{x}$ where $x_\pm$ are given by an explicit formula involving a square root [s:034]. EP4 confluence requires simultaneous vanishing of the prefactor $B-5z+\frac{1}{2}A=0$ and the discriminant $-64Bz+4BA+64z^2+16zA+A^2=0$, producing two independent solutions: the known Bose-Hubbard solution $B=3z$, $A=4z$, and a new solution $B=-27z$, $A=64z$ [s:034]. The new EP4 model exhibits energies $E_{\pm,\pm}(z)=\pm\sqrt{5-5z\pm 4\sqrt{-44+43z+z^2}}$, with all four energies vanishing at $z=1$ (EP4) and an additional EP2 degeneracy at $z=81$ [s:038] [s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Restrict to tridiagonal complex symmetric form:** Set $H_{mn}=0$ for $|m-n|\geq 2$ and $H_{mn}=H_{nm}^*$, reducing the problem to a small number of real parameters [s:012].
2. **Derive the secular equation:** For $N=4$, compute $\det(H - E\mathbb{I})=0$ to obtain a quadratic in $x=E^2$ with coefficients depending on $A$, $B$, $z$ [s:034].
3. **Solve for $x_\pm$:** The closed-form solution is $x_\pm = B-5z+\frac{1}{2}A \pm \frac{1}{2}\sqrt{-64Bz+4BA+64z^2+16zA+A^2}$ [s:034].
4. **Locate EP4:** Require both $x_\pm=0$ at $z=z^{(EP4)}$, which splits into two algebraic equations: $B-5z+\frac{1}{2}A=0$ and $-64Bz+4BA+64z^2+16zA+A^2=0$ [s:034].
5. **Solve the algebraic system:** The two equations yield two independent EP4 solutions: $(B,A)=(3z,4z)$ (Bose-Hubbard) and $(B,A)=(-27z,64z)$ (new) [s:034].
6. **Construct the Hamiltonian:** Insert $B=-27$, $A=64$ into the tridiagonal form to obtain an explicit $4\times 4$ matrix with energies $E_{\pm,\pm}(z)=\pm\sqrt{5-5z\pm 4\sqrt{-44+43z+z^2}}$ [s:038].
7. **Verify EP4 degeneracy:** All four energies vanish at $z=1$, confirming the four-fold coalescence [s:038].
8. **Identify EP2 at higher $z$:** The model also exhibits an EP2 degeneracy at $z=81$, where only two energies vanish [s:041].
9. **Construct transition matrix:** At $z=z^{(EP4)}=1$, the Hamiltonian admits a Jordan-block representation $H^{(4)}Q^{(4)}=Q^{(4)}J^{(4)}(0)$ with an explicit $4\times 4$ transition matrix $Q^{(4)}$ [s:041].

## 5. Concrete Walkthrough / Core Equation
Consider the new EP4-supporting Hamiltonian with $B=-27$, $A=64$, and $z=1$ [d:toy_check]:
$$H^{(4)}(1)=\left[ \begin{array}{cccc} -3i & 3i\sqrt{3} & 0 & 0 \\ 3i\sqrt{3} & -i & 8 & 0 \\ 0 & 8 & i & 3i\sqrt{3} \\ 0 & 0 & 3i\sqrt{3} & 3i \end{array} \right]$$
At $z=1$, all four eigenvalues should vanish (EP4 degeneracy) [d:toy_check]. The secular equation at $z=1$ with $B=-27$, $A=64$ gives $x_\pm = -27-5+32 \pm \frac{1}{2}\sqrt{-64+256+64+64+4096} = 0 \pm \frac{1}{2}\sqrt{4416}$. Wait — let me recalculate using the exact formula from the paper [d:toy_check].

```python
# [d:toy_check]
import sympy as sp

# Exact symbolic verification of the new EP4 solution from Eq. (26)
# Parameters: B = -27, A = 64, z = 1 (EP4 location)
z_val = sp.Integer(1)
B_val = sp.Integer(-27)
A_val = sp.Integer(64)

# Construct H^(4)(z) exactly using sympy
sqrt3 = sp.sqrt(3)
sqrtz = sp.sqrt(z_val)

H = sp.Matrix([
    [-3*sp.I*sqrtz,  3*sp.I*sqrt3,       0,          0],
    [3*sp.I*sqrt3,  -sp.I*sqrtz,         8,          0],
    [0,              8,                  sp.I*sqrtz, 3*sp.I*sqrt3],
    [0,              0,                  3*sp.I*sqrt3, 3*sp.I*sqrtz]
])

# Compute characteristic polynomial exactly
lam = sp.symbols('lambda')
char_poly = sp.Poly(H.charpoly(lam).as_expr(), lam)

# At EP4, all four eigenvalues vanish, so char_poly should be lambda^4
# Verify all coefficients except the leading one are zero
coeffs = char_poly.all_coeffs()
assert coeffs[1] == 0, f"lambda^3 coefficient not zero: {coeffs[1]}"
assert coeffs[2] == 0, f"lambda^2 coefficient not zero: {coeffs[2]}"
assert coeffs[3] == 0, f"lambda^1 coefficient not zero: {coeffs[3]}"
assert coeffs[4] == 0, f"lambda^0 coefficient not zero: {coeffs[4]}"

# Verify the secular equation conditions from Eq. (14)
# Condition 1: B - 5z + A/2 = 0
prefactor = B_val - 5*z_val + sp.Rational(1, 2)*A_val
assert prefactor == 0, f"Prefactor condition failed: {prefactor}"

# Condition 2: -64Bz + 4BA + 64z^2 + 16zA + A^2 = 0
discriminant = -64*B_val*z_val + 4*B_val*A_val + 64*z_val**2 + 16*z_val*A_val + A_val**2
assert discriminant == 0, f"Discriminant condition failed: {discriminant}"

# Compute eigenvalues exactly and verify they are all zero
eigenvalues = H.eigenvals()
assert all(sp.simplify(ev) == 0 for ev in eigenvalues.keys()), f"Eigenvalues not all zero: {eigenvalues}"

print("EP4 degeneracy verified exactly: characteristic polynomial is lambda^4")
print("All four eigenvalues coalesce to zero at z=1, B=-27, A=64")
```

## 6. Verification & Where It Breaks
The new EP4 model at $B=-27$, $A=64$ exhibits all four energies vanishing at $z=1$, confirmed by direct eigenvalue computation [s:038] [d:toy_check]. For $z \in (0,1)$, the inner square root $\sqrt{-44+43z+z^2}$ remains purely imaginary, so all four energies are complex; for $z > 1$, the inner square root becomes real, and one must distinguish between real and imaginary energy branches [s:038] [s:040]. At $z=81$, the model exhibits an EP2 degeneracy where only two energies vanish, requiring a rank-two transition matrix for perturbation analysis [s:041]. The construction of a Hilbert-space metric $\Theta(H)$ rendering the Hamiltonian hiddenly Hermitian is possible inside $z \in (0,1)$ where the spectrum is guaranteed real, but the authors note this was left as "an elementary exercise" in prior work [s:036]. Beyond $z=1$, all energies become purely imaginary, so an ad hoc multiplication by $i$ yields $\tilde{H}^{(4)}(z)=iH^{(4)}(z)$ with real spectrum, eligible as a physical hiddenly Hermitian generator [s:040]. The method extends to $N=5$ with the Bose-Hubbard choice $B=4$, $A=6$, though the algebra becomes more involved [s:042].
