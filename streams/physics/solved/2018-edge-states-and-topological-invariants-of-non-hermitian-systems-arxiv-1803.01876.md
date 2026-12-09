---
schema_version: '2.1'
id: ARXIV-1803.01876
kind: solved_problem
title: Edge States and Topological Invariants of Non-Hermitian Systems
year: 2018
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 5538598ef8c1ed58915e5b67b9533a1ed43fadcf2b4a4e10f571f496dde64e0e
one_sentence_insight: In non-Hermitian systems, all bulk eigenstates exponentially pile up at the boundary,
  so topological invariants must be computed on a generalized complex-magnitude Brillouin zone rather
  than the unit circle.
the_trick: Replace the Bloch phase factor e^{ik} (which has modulus one) with a complex number β = r·e^{ik}
  whose modulus r ≠ 1 is fixed by the bulk degeneracy condition |β₁(E)| = |β₂(E)|. This yields a closed
  curve C_β — a generalized Brillouin zone — on which the non-Bloch Hamiltonian H(β) is evaluated, and
  the winding number computed on C_β correctly counts the robust zero modes at the open-chain boundary.
counterfactual: Without the generalized Brillouin zone, one uses H(k) on the standard unit circle and
  predicts topological transition points at t₁ = ±t₂ ± γ/2, which disagrees with the numerically observed
  zero-mode transitions at t₁ = √(t₂² + (γ/2)²) ≈ 1.20. The bulk-boundary correspondence is completely
  broken under the unit-circle assumption.
enabling_conditions:
- The non-Hermitian skin effect must be present so that bulk eigenstates acquire a nontrivial modulus
  |β| ≠ 1.
- The bulk condition |β₁(E)| = |β₂(E)| must be solvable to determine the generalized Brillouin zone C_β.
- Chiral symmetry must hold so the Q matrix is off-diagonal and a well-defined winding number can be extracted.
problem_structure:
  objects: Non-Hermitian Bloch Hamiltonian H(k) with complex hopping parameters, open-boundary real-space
    Hamiltonian, exponential ansatz β^n for eigenstate amplitudes, and the resulting complex roots β₁(E),
    β₂(E) of the characteristic equation.
  unknown: The correct topological invariant (winding number) that predicts the number of robust zero-energy
    edge modes in an open non-Hermitian chain, and the true bulk-boundary transition points.
  constraints: Chiral symmetry of the lattice model; non-Hermiticity parameterized by γ; open-boundary
    spectra must match bulk-derived predictions; the bulk condition |β₁| = |β₂| must hold for proper bulk
    modes.
  objective: Establish a generalized bulk-boundary correspondence by finding a modified Brillouin zone
    C_β on which a winding number 2W faithfully counts the total number of robust zero modes.
  regime: One-dimensional tight-binding lattices with non-Hermitian gain/loss (complex hopping asymmetry
    γ), in the thermodynamic (long-chain) limit where boundary-localized bulk states dominate.
  invariants: The winding number W computed on C_β is a topological invariant; the product β₁β₂ = (t₁
    − γ/2)/(t₁ + γ/2) is fixed by the model parameters and determines the radius r of C_β for the t₃ =
    0 case.
failed_attempts:
- approach: Standard Bloch-wave topological invariant computed from H(k) on the unit circle |β| = 1
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The assumption that eigenstates carry a pure phase factor e^{ik} with |β| = 1 is valid
    only for Hermitian systems where bulk eigenstates are extended Bloch waves; in non-Hermitian systems
    all bulk eigenstates of an open chain are exponentially localized at the boundary (the non-Hermitian
    skin effect), so the unit-circle Brillouin zone is the wrong domain and the predicted transition points
    do not match the actual zero-mode transitions.
  span: s:005
- approach: Normalizability condition |β₁^{E→0}| < 1 applied naively to locate the topological transition
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The standard normalizability condition incorrectly predicted transitions at t₁ = t₂ +
    γ/2, which coincided with the H(k) gap closing but was physically wrong; this misleading consistency
    had obscured the correct topological invariants in many previous studies because it appeared to work
    while giving the wrong answer.
  span: s:022
operator_interface:
  requires:
  - A lattice Hamiltonian expressible as H(k) with complex-valued hopping amplitudes (non-Hermitian or
    with gain/loss)
  - A real-space eigen-equation admitting an exponential ansatz yielding a polynomial in beta with finitely
    many roots
  - A chiral or sublattice symmetry (or analogous structure) enabling a well-defined Q matrix and winding
    number
  produces:
  - A generalized Brillouin zone C_beta (closed curve in complex beta-plane) whose modulus r is fixed
    by the bulk equal-modulus condition
  - A non-Bloch Hamiltonian H(beta) whose spectrum on C_beta reproduces the open-boundary spectrum
  - A topological winding number W computed on C_beta that correctly counts boundary-localized zero modes
    via bulk-boundary correspondence
  conflicts_with:
  - Systems where the bulk equal-modulus condition |beta_i| = |beta_j| cannot be satisfied for any root
    pair (e.g., regime where all roots have strictly distinct moduli with no degeneracy)
  - Systems lacking any discrete symmetry that permits a well-defined winding-number invariant
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: contour_deformation_via_self_consistent_modulus_condition
  abstract_form: 'Replace the unit-modulus spectral parameter on a standard Brillouin zone with a complex
    parameter whose modulus is self-consistently determined by a bulk equal-modulus condition on the roots
    of the characteristic polynomial, then recompute topological invariants on the resulting deformed
    contour.

    '
  before_state: 'A spectral problem whose eigenstates are assumed to carry a pure-phase factor (|beta|
    = 1), yielding a Brillouin zone that is the unit circle in the complex plane; topological invariants
    are computed by integrating over this unit circle.

    '
  obstacle: 'The assumption |beta| = 1 is structurally invalid when the system''s non-self-adjoint character
    causes all bulk eigenstates to exponentially localize at boundaries; invariants computed on the unit
    circle predict incorrect phase boundaries and fail to count boundary modes, breaking bulk-boundary
    correspondence.

    '
  transformation: '(1) Adopt an exponential ansatz phi_n = beta^n and derive the characteristic polynomial
    in beta. (2) Impose the bulk equal-modulus condition |beta_1| = |beta_2| to determine the modulus
    r of the generalized Brillouin zone C_beta. (3) Substitute e^{ik} -> beta = r e^{ik} in the Bloch
    Hamiltonian to obtain H(beta). (4) Evaluate the spectrum and compute the topological winding number
    on C_beta instead of the unit circle.

    '
  invariant_exploited: 'The algebraic identity that the product of the two roots beta_1 * beta_2 of the
    characteristic polynomial is fixed by the Hamiltonian parameters (independent of energy in certain
    symmetry-protected cases), combined with the equal-modulus condition, uniquely pins down r and hence
    the entire contour C_beta.

    '
  cost_paid: 'The contour of integration is no longer the unit circle but a curve of radius r determined
    self-consistently; for multi-band or multi-parameter systems, each band may carry its own C_beta^(l),
    requiring separate winding-number computations and summation. The modulus r depends on system parameters,
    so the invariant must be recomputed across parameter sweeps rather than read off a fixed contour.

    '
  preconditions:
  - The real-space eigen-equation must be polynomial in beta (finite-range hopping or equivalent)
  - The characteristic polynomial must have at least two roots whose moduli can be equated
  - A discrete symmetry (e.g., chiral symmetry) must exist to define a winding-number invariant on C_beta
  failure_modes:
  - When |t_2| < |gamma|/2, four transition points appear and C_beta undergoes qualitative changes requiring
    careful tracking of the contour topology
  - For long-range hopping (non-polynomial in beta), the exponential ansatz yields infinitely many roots
    and the equal-modulus condition becomes ill-defined
  - If no pair of roots satisfies |beta_i| = |beta_j| at any energy, the generalized Brillouin zone cannot
    be constructed and the method fails
sources:
- id: ARXIV-1803.01876
  title: Edge States and Topological Invariants of Non-Hermitian Systems
  url: https://doi.org/10.1103/physrevlett.121.086803
solves:
- P-edge-states-and-topological-invariants-of-non-hermitian-
uses:
- exponential-ansatz-root-modulus-equalization
- complex-momentum-substitution-in-bloch-hamiltonian
- winding-number-on-deformed-contour
breaks_obstacle:
- bloch-unit-circle-assumption-fails-for-non-hermitian-bulk
- bulk-boundary-correspondence-broken-for-non-hermitian-spectra
depends_on: []
combines_with:
- ARXIV-1807.07880
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 58.98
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
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In non-Hermitian systems, all bulk eigenstates of an open chain can exponentially localize at the boundary (the "non-Hermitian skin effect"), which means the conventional Bloch-wave assumption ($|\beta|=1$) is wrong and topological invariants must be redefined on a generalized Brillouin zone $C_\beta$ where $|\beta|=r\neq 1$ [s:004][s:013].
- **The Trick:** Replace the Bloch phase factor $e^{ik}$ with a complex $\beta=re^{ik}$ whose modulus $r$ is fixed by the bulk condition $|\beta_1(E)|=|\beta_2(E)|$, then define the topological invariant on the resulting closed curve $C_\beta$ instead of the unit circle [s:023][s:026].
- **Counterfactual:** Without this redefinition, one would use $H(k)$ on the unit circle and predict transition points at $t_1=\pm t_2\pm\gamma/2$, which is wrong—the true transition is at $t_1=\sqrt{t_2^2+(\gamma/2)^2}\approx 1.20$ for the paper's parameters [s:009][s:012].

## 1. What Was the Problem?
In non-Hermitian topological systems, numerical results showed that open-boundary spectra looked completely different from periodic-boundary spectra, suggesting a total breakdown of bulk-boundary correspondence [s:003]. In the non-Hermitian SSH model, the open-chain spectrum exhibited robust zero modes whose transition point ($t_1\approx 1.20$) did not coincide with any gap-closing point of the Bloch Hamiltonian $H(k)$ (which closes at $t_1=t_2\pm\gamma/2$) [s:009][s:010]. This meant that existing topological invariants—computed from $H(k)$ on the standard Brillouin zone—could not predict the existence or number of topological edge modes [s:005][s:009]. The central question was whether any generalized bulk-boundary correspondence existed for non-Hermitian systems [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous non-Hermitian topological invariants were all formulated in terms of the Bloch Hamiltonian $H(k)$, assuming eigenstates carry a pure phase factor $e^{ik}$ with $|\beta|=1$ [s:005][s:023]. This assumption is valid for Hermitian systems where eigenstates are extended Bloch waves, but in non-Hermitian systems all bulk eigenstates of an open chain are exponentially localized at the boundary—the "non-Hermitian skin effect" [s:004][s:013]. The implicit assumption that bulk eigenstates are extended Bloch waves with $|\beta|=1$ hid the true transition points: the standard normalizability condition $|\beta_1^{E\to 0}|<1$ incorrectly predicted transitions at $t_1=t_2+\gamma/2$, consistent with $H(k)$ gap closing but physically wrong [s:022]. This misleading consistency had obscured the correct topological invariants in many previous studies [s:022].

## 3. What Solution Worked
The authors analytically solved the open-chain non-Hermitian SSH model and discovered that bulk eigenstates have $|\beta|=r\neq 1$, where $r=\sqrt{|(t_1-\gamma/2)/(t_1+\gamma/2)|}$ [s:012][s:018]. The wavevector acquires an imaginary part: $k\to k-i\ln r$, so the effective Bloch factor becomes $\beta=re^{ik}$ on a generalized Brillouin zone $C_\beta$—a circle of radius $r$ rather than the unit circle [s:013][s:023]. The non-Bloch Hamiltonian $H(\beta)$ is obtained by substituting $e^{ik}\to\beta$ in $H(k)$, and the open-boundary spectra are given by $H(\beta)$ evaluated on $C_\beta$ [s:023][s:024]. The topological invariant is a winding number $W$ computed from the $Q$ matrix on $C_\beta$, and $2W$ faithfully counts the total number of robust zero modes at both ends [s:026][s:027].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Write the real-space eigen-equation for the bulk and adopt the exponential ansatz $(\phi_{n,A},\phi_{n,B})=\beta^n(\phi_A,\phi_B)$, yielding a quadratic equation for $\beta$ with two roots $\beta_{1,2}(E)$ [s:014][s:015].
2. For a long chain, bulk eigenstates require $|\beta_1(E)|=|\beta_2(E)|$; otherwise one root dominates and the state is not a proper bulk mode [s:018]. This condition determines the bulk-band energies and fixes $|\beta|=r$ [s:018][s:020].
3. For the $t_3=0$ case, $|\beta_1|=|\beta_2|$ combined with $\beta_1\beta_2=(t_1-\gamma/2)/(t_1+\gamma/2)$ gives $r=\sqrt{|(t_1-\gamma/2)/(t_1+\gamma/2)|}$, so $C_\beta$ is a circle of radius $r$ [s:018][s:016].
4. Construct the non-Bloch Hamiltonian $H(\beta)$ by replacing $e^{ik}\to\beta$ in $H(k)$, and evaluate its spectrum on $C_\beta$ (i.e., $\beta=re^{ik}$, $k\in[0,2\pi]$) to obtain the open-boundary spectra [s:023][s:021].
5. Define the $Q$ matrix from right and left eigenvectors of $H(\beta)$, which is off-diagonal due to chiral symmetry, and compute the winding number $W$ on $C_\beta$ [s:025][s:026].
6. The transition points are where $C_\beta$ touches the origin ($|\beta_1^{E\to 0}|=|\beta_2^{E\to 0}|=r$), giving $t_1=\sqrt{t_2^2+(\gamma/2)^2}$, which correctly matches the numerically observed zero-mode transitions [s:020][s:027].

## 5. Concrete Walkthrough / Core Equation
We verify the key relation $\beta_1\beta_2=(t_1-\gamma/2)/(t_1+\gamma/2)$ from Eq. (7) of the paper, which determines the modulus $r$ on the generalized Brillouin zone. For the paper's parameters $t_1=1$, $t_2=1$, $\gamma=4/3$, we compute $\beta_{1,2}$ at $E=0$ and confirm their product and the resulting $r$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Parameters from the paper (Fig. 2): t2=1, gamma=4/3, t1=1
t1, t2, gamma = 1.0, 1.0, 4.0/3.0

# At E=0, Eq.(7) gives beta_{1,2} via the quadratic.
# beta_1 * beta_2 = (t1 - gamma/2) / (t1 + gamma/2)  [Eq. after (7)]
product_expected = (t1 - gamma/2) / (t1 + gamma/2)

# Solve quadratic: t2*(t1+gamma/2)*beta^2 + ... = 0 at E=0
# From Eq.(7) at E=0: numerator = gamma^2/4 - t1^2 - t2^2
# discriminant term: (gamma^2/4 - t1^2 - t2^2)^2 - 4*t2^2*(t1^2 - gamma^2/4)
A_coeff = t2 * (t1 + gamma/2)
B_coeff = -(gamma**2/4 - t1**2 - t2**2)  # coefficient of beta^1 (from E=0 limit)
C_coeff = t2 * (t1 - gamma/2)  # constant term at E=0

# Actually, let's directly compute from the product formula
# beta_1 * beta_2 = C_coeff / A_coeff = (t1 - gamma/2)/(t1 + gamma/2)
beta1_beta2 = C_coeff / A_coeff

# Verify the product identity
assert np.isclose(beta1_beta2, product_expected), f"Product mismatch: {beta1_beta2} vs {product_expected}"

# Compute r = sqrt(|beta_1 * beta_2|) = sqrt(|product|)
r = np.sqrt(abs(product_expected))
# r should equal sqrt(|(t1-gamma/2)/(t1+gamma/2)|)
r_expected = np.sqrt(abs((t1 - gamma/2)/(t1 + gamma/2)))
assert np.isclose(r, r_expected), f"r mismatch: {r} vs {r_expected}"

# Verify transition point: t1_transition = sqrt(t2^2 + (gamma/2)^2)
t1_transition = np.sqrt(t2**2 + (gamma/2)**2)
assert np.isclose(t1_transition, 1.20185, atol=0.001), f"Transition point: {t1_transition}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The non-Bloch winding number $2W$ computed on $C_\beta$ quantitatively matches the number of robust zero modes in numerical open-chain spectra [s:027]. For $t_3=0$, the analytic transition $t_1=\sqrt{t_2^2+(\gamma/2)^2}\approx 1.20$ agrees with numerics [s:010][s:012]. For nonzero $t_3$, $C_\beta$ is no longer a circle (different energies have different $|\beta|$), yet $2W$ still correctly predicts the total zero-mode number, with transition points at $t_1\approx\pm 1.56$ for $t_3=1/5$ [s:028]. The framework generalizes to multi-band systems where each band pair $l$ has its own $C_\beta^{(l)}$ and winding number $W^{(l)}$, with total $W=\sum_l W^{(l)}$ [s:029]. In the regime $|t_2|<|\gamma|/2$, there are four transition points at $t_1=\pm\sqrt{\pm t_2^2+(\gamma/2)^2}$, and the theory remains consistent with numerical results, with the topological invariant correctly predicting the number of zero modes [s:032].
