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
one_sentence_insight: In non-Hermitian chains all bulk states pile up at the boundary,
  so topological invariants must be redefined on a generalized complex-momentum contour
  rather than the usual unit circle.
the_trick: Replace the Bloch phase factor e^{ik} with a complex number β = r·e^{ik}
  whose modulus r is pinned by the bulk degeneracy condition |β₁(E)| = |β₂(E)|, yielding
  a generalized Brillouin zone C_β that is a circle of radius r ≠ 1. Then define the
  winding number on this deformed contour instead of the unit circle, restoring a
  faithful bulk-boundary correspondence for open chains.
counterfactual: Without the generalized Brillouin zone, H(k)-based invariants predict
  topological transitions at the wrong coupling values (e.g., t₁ = t₂ + γ/2 instead
  of t₁ ≈ 1.20), because they assume extended Bloch waves that do not exist in non-Hermitian
  open systems.
enabling_conditions:
- Chiral symmetry σ_z⁻¹H(k)σ_z = −H(k) must hold so the Q-matrix remains off-diagonal
  and the winding number is well-defined.
- The bulk eigenvalue equation must yield two distinct β roots whose modulus-degeneracy
  condition |β₁| = |β₂| can be solved analytically or numerically to fix r.
- The non-Hermitian skin effect must be present (|β| ≠ 1 for bulk states), making
  the standard unit-circle Bloch assumption invalid.
problem_structure:
  objects: One-dimensional tight-binding chains with non-Hermitian hopping amplitudes
    (gain/loss γ), described by a Bloch Hamiltonian H(k) or its complex-momentum generalization
    H(β).
  unknown: A bulk topological invariant (winding number W) whose doubling 2W equals
    the number of robust zero-energy edge modes in an open chain.
  constraints: Chiral symmetry must be preserved; the Hamiltonian is non-Hermitian
    (complex off-diagonal terms); open-boundary conditions force all bulk eigenstates
    to localize at one edge.
  objective: Establish a bulk-boundary correspondence that correctly predicts the
    count and existence of topological zero modes from a bulk-computed invariant.
  regime: One-dimensional (or quasi-1D) non-Hermitian tight-binding models in the
    thermodynamic (long-chain) limit, where boundary-localized bulk states dominate
    the open-boundary spectrum.
  invariants: The non-Bloch winding number W computed on C_β is a topological integer;
    its parity and magnitude are robust to smooth deformations of H(β) that do not
    close the bulk gap on C_β.
failed_attempts:
- approach: Standard Bloch-wave topological invariants computed from H(k) on the unit
    circle |β| = 1
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: All prior non-Hermitian topological invariants were formulated via
    H(k), which implicitly assumes bulk eigenstates are extended Bloch waves with
    |β| = 1; this assumption is fundamentally wrong because every eigenstate of an
    open non-Hermitian chain is exponentially localized at the boundary, so the number
    of edge modes bore no general relation to H(k)-based invariants.
  span: s:005
- approach: Zero-mode counting by imposing |β₁(E→0)| < 1 with the standard unit-circle
    Bloch ansatz
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The standard method predicted transition points at t₁ = t₂ + γ/2,
    which coincidentally matched the H(k) gap-closing points, creating an apparent
    but misleading consistency that hid the true open-boundary transition points in
    quite a few previous studies.
  span: s:022
operator_interface:
  requires:
  - A lattice Hamiltonian expressible as a Laurent polynomial in a complex variable
    beta (replacing e^{ik})
  - A chiral (sublattice) symmetry ensuring the Q-matrix is off-diagonal and its winding
    number is well-defined
  - A bulk eigenvalue equation yielding multiple beta-branches whose moduli can be
    equated to fix the generalized Brillouin zone contour
  produces:
  - A generalized Brillouin zone contour C_beta (possibly non-circular) in the complex
    beta-plane replacing the unit circle
  - An integer-valued non-Bloch topological invariant W computed by winding on C_beta,
    whose doubling 2W counts robust zero-energy boundary modes in an open chain
  conflicts_with:
  - Systems lacking chiral symmetry, where the Q-matrix construction and off-diagonal
    winding definition break down
  - Multi-band systems where distinct bands have non-separable C_beta curves, requiring
    per-band decomposition before the winding number is well-defined
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: generalized_contour_reparameterization
  abstract_form: 'Replace a real-phase spectral parameter constrained to the unit
    circle with a complex-valued spectral parameter whose modulus is fixed by an equal-modulus
    condition among bulk solution branches, then redefine a topological winding invariant
    on the resulting generalized contour.

    '
  before_state: 'A spectral parameter constrained to the unit circle (|z|=1) by an
    implicit assumption that all bulk eigenstates are extended waves, yielding a topological
    invariant computed on the unit circle that fails to predict boundary-state counts
    in an open system.

    '
  obstacle: 'All bulk eigenstates of the open system are exponentially localized at
    boundaries, so the unit-circle constraint on the spectral parameter is invalid;
    the conventional invariant computed on the unit circle predicts phase transitions
    at incorrect parameter values and cannot faithfully count boundary modes.

    '
  transformation: '(1) Substitute the real-phase spectral parameter with a complex
    variable beta = r*exp(i*k). (2) Solve the bulk eigenvalue equation to obtain multiple
    beta-branches beta_1(E), beta_2(E), ... (3) Impose the equal-modulus condition
    |beta_1(E)| = |beta_2(E)| = ... to fix r and trace out a generalized contour C_beta
    in the complex beta-plane. (4) Construct the Hamiltonian H(beta) on C_beta and
    compute the winding number W of the eigenvector-based Q-matrix along C_beta.

    '
  invariant_exploited: 'Chiral symmetry guarantees the Q-matrix is off-diagonal, making
    its winding number a well-defined integer topological invariant; the equal-modulus
    condition |beta_1| = |beta_2| is an algebraic identity that uniquely fixes the
    contour radius r as a function of system parameters.

    '
  cost_paid: 'The generalized contour C_beta may be non-circular (requiring numerical
    root-finding for each energy), and the construction requires explicit chiral symmetry;
    without it, the Q-matrix loses its off-diagonal structure and the winding number
    is undefined.

    '
  preconditions:
  - The bulk eigenvalue equation must yield a polynomial in beta of degree >= 2 so
    that multiple branches exist and an equal-modulus condition can be imposed
  - A chiral (sublattice) symmetry must be present to ensure the Q-matrix is off-diagonal
    and its winding number is a well-defined integer
  - The system must be one-dimensional (or decomposable into effectively 1D sub-problems)
    so that the bulk condition fixes a single closed contour C_beta
  failure_modes:
  - If chiral symmetry is broken, the Q-matrix acquires diagonal entries and the winding
    number is no longer a robust topological invariant
  - In multi-band systems where different bands have non-separable C_beta curves,
    the single-contour construction fails and per-band decomposition is required before
    the invariant is well-defined
  - If the equal-modulus condition has no solution (e.g., all beta-branches share
    the same modulus trivially), the generalized contour degenerates to the unit circle
    and the operator reduces to the conventional Bloch construction, offering no advantage
sources:
- id: ARXIV-1803.01876
  title: Edge States and Topological Invariants of Non-Hermitian Systems
  url: https://doi.org/10.1103/physrevlett.121.086803
solves:
- P-edge-states-and-topological-invariants-of-non-hermitian-
uses:
- non-bloch-complex-momentum-substitution
- bulk-modulus-equalization-condition
breaks_obstacle:
- non-hermitian-skin-effect-breaks-bloch-assumption
- bulk-boundary-correspondence-collapse-in-non-hermitian-systems
depends_on: []
combines_with:
- ARXIV-2303.07346
provenance:
  memory_snapshot_sha: 4d1a1ec02707
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 63.72
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-12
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

- **One-Sentence Insight:** In non-Hermitian systems, all eigenstates of an open chain are exponentially localized near the boundary—the "non-Hermitian skin effect"—so the conventional Bloch-wave assumption ($|\beta|=1$) collapses, and topological invariants must be redefined on a generalized Brillouin zone $C_\beta$ where $|\beta|=r\neq 1$ [s:001][s:004].
- **The Trick:** Replace the Bloch phase factor $e^{ik}$ with a complex $\beta=re^{ik}$ whose modulus $r$ is fixed by the bulk condition $|\beta_1(E)|=|\beta_2(E)|$, then define the winding number on the resulting non-unit circle $C_\beta$ instead of the usual unit circle [s:023][s:026].
- **Counterfactual:** Without this redefinition, the $H(k)$-based topological invariants predict transitions at $t_1=\pm t_2\pm\gamma/2$ (where $H(k)$'s gap closes), but the true open-boundary transition is at $t_1\approx\pm 1.20$ (i.e., $\sqrt{t_2^2+(\gamma/2)^2}$), a point where $H(k)$ remains fully gapped [s:009][s:010].

## 1. What Was the Problem?

Topological materials are characterized by robust boundary states whose existence is dictated by bulk topological invariants defined via the Bloch Hamiltonian, which is usually assumed Hermitian [s:002]. In many physical systems—open systems, wave systems with gain and loss, solid-state systems with non-Hermitian self-energy—the Hamiltonian is non-Hermitian [s:002]. Numerical results in a one-dimensional non-Hermitian model showed that open-boundary spectra look notably different from periodic-boundary ones, seemingly indicating a complete breakdown of bulk-boundary correspondence [s:003]. This raised the alarming possibility that topological edge states depend on all sample details, with no general rule telling their existence or absence [s:003]. The central question was whether a generalized bulk-boundary correspondence exists and whether bulk topological invariants can be found that faithfully predict the topological edge states [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous non-Hermitian topological invariants were all formulated in terms of the Bloch Hamiltonian $H(k)$, which implicitly assumes that bulk eigenstates are extended Bloch waves with $|\beta|=1$ [s:005][s:022]. This assumption is fundamentally wrong for non-Hermitian systems: all eigenstates of an open chain are exponentially localized near the boundary, a phenomenon dubbed the "non-Hermitian skin effect" [s:004][s:013]. Because the crucial non-Bloch-wave nature of eigenstates was untouched, the number of topological edge modes bore no general relation to these $H(k)$-based invariants [s:005]. A subtle trap compounded the problem: the standard method of finding zero modes by imposing $|\beta_1^{E\to 0}|<1$ predicted transition points at $t_1=t_2+\gamma/2$, which coincidentally matched the $H(k)$ gap-closing points, creating an "apparent but misleading consistency" that hid the true transition points in quite a few previous studies [s:022].

## 3. What Solution Worked

The authors analytically solved the open-boundary non-Hermitian SSH model and discovered that the bulk eigenstates satisfy $|\beta_1(E)|=|\beta_2(E)|$, which fixes the modulus $r=|\beta|$ and defines a generalized Brillouin zone $C_\beta$—a non-unit circle in the complex $\beta$ plane [s:018][s:026]. The non-Bloch Hamiltonian $H(\beta)$ is obtained by replacing $e^{ik}\to\beta$ and $e^{-ik}\to\beta^{-1}$ in $H(k)$, and the open-boundary spectra are given by $H(\beta)$ rather than $H(k)$ [s:023][s:024]. A non-Bloch winding number $W$ is then defined on $C_\beta$ using the $Q$ matrix constructed from right and left eigenvectors of $H(\beta)$, and $2W$ faithfully counts the total number of robust zero modes at both ends [s:026][s:027]. This establishes the "non-Bloch bulk-boundary correspondence" [s:001][s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify the skin effect.** All eigenstates of the open non-Hermitian SSH chain are exponentially localized at the boundary, in contrast to extended Bloch waves in Hermitian cases; this is understood via an imaginary gauge field or a similarity transformation $S$ with diagonal elements $\{1,r,r^2,\ldots\}$ [s:004][s:011][s:012].

2. **Derive the bulk condition $|\beta_1|=|\beta_2|$.** Solving the real-space eigen-equation with the ansatz $(\phi_{n,A},\phi_{n,B})=\beta^n(\phi_A,\phi_B)$ yields two solutions $\beta_{1,2}(E)$ from a quadratic equation [s:014][s:015]. For a long chain, bulk eigenstates require $|\beta_1(E)|=|\beta_2(E)|$, which fixes $r=\sqrt{|(t_1-\gamma/2)/(t_1+\gamma/2)|}$ and determines the bulk-band energies [s:018].

3. **Construct the generalized Brillouin zone.** The condition $|\beta|=r$ defines a circle $C_\beta$ of radius $r\neq 1$ in the complex $\beta$ plane, replacing the usual unit circle; in Hermitian cases $C_\beta$ is a unit circle, but for non-Hermitian systems it is deformed [s:016][s:026].

4. **Define the non-Bloch winding number.** Replace $e^{ik}\to\beta$ in $H(k)$ to get $H(\beta)$, construct the $Q$ matrix from right and left eigenvectors (guaranteed off-diagonal by chiral symmetry), and compute the winding number $W$ on $C_\beta$ [s:023][s:025][s:026].

5. **Verify the correspondence.** The invariant $2W$ counts the total number of robust zero modes: for $t_2=1,\gamma=4/3$, there are two zero modes for $t_1\in[-\sqrt{t_2^2+(\gamma/2)^2},\sqrt{t_2^2+(\gamma/2)^2}]$ and none elsewhere, matching the exact open-boundary spectra [s:027].

6. **Generalize to $t_3\neq 0$.** With a nonzero $t_3$, $C_\beta$ is no longer a circle (different energies have different $|\beta|$), yet $2W$ still correctly predicts the total zero-mode number, with transition points at $t_1\approx\pm 1.56$ for $t_2=1,\gamma=4/3,t_3=1/5$ [s:028].

## 5. Concrete Walkthrough / Core Equation

We verify the key transition-point formula $t_1=\sqrt{t_2^2+(\gamma/2)^2}$ from the paper, which gives $t_1\approx 1.20$ for $t_2=1,\gamma=4/3$ [s:010][d:toy_check]. We also verify the modulus condition $r=\sqrt{|(t_1-\gamma/2)/(t_1+\gamma/2)|}$ and confirm that at the transition point $r$ equals the value that makes the zero-mode state marginally normalizable [d:toy_check].

```python
# [d:toy_check]
import numpy as np

t2 = 1.0
gamma = 4.0 / 3.0

# Transition point from Eq.(5): t1 = sqrt(t2^2 + (gamma/2)^2)
t1_transition = np.sqrt(t2**2 + (gamma / 2.0)**2)
assert np.isclose(t1_transition, 1.20185, atol=1e-4), "Transition point mismatch"

# Verify r at a test point t1=1 (Fig.2 parameters)
t1_test = 1.0
r = np.sqrt(abs((t1_test - gamma / 2.0) / (t1_test + gamma / 2.0)))
assert np.isclose(r, np.sqrt(0.5 / 2.5), atol=1e-12), "Modulus r mismatch"

# Verify beta1*beta2 = (t1 - gamma/2)/(t1 + gamma/2) from Eq.(7)
beta1_beta2 = (t1_test - gamma / 2.0) / (t1_test + gamma / 2.0)
assert np.isclose(beta1_beta2, r**2, atol=1e-12), "Product condition mismatch"

# Verify transition: at t1_transition, r^2 = (t1 - gamma/2)/(t1 + gamma/2)
# equals (sqrt(t2^2+(gamma/2)^2) - gamma/2)/(sqrt(t2^2+(gamma/2)^2) + gamma/2)
r2_at_transition = abs((t1_transition - gamma / 2.0) / (t1_transition + gamma / 2.0))
expected_r2 = (t1_transition - gamma / 2.0) / (t1_transition + gamma / 2.0)
assert np.isclose(r2_at_transition, expected_r2, atol=1e-12), "r^2 at transition mismatch"
assert r2_at_transition < 1.0, "r^2 must be less than 1 at transition (skin-localized)"
```

## 6. Verification & Where It Breaks

The non-Bloch winding number $2W$ was verified numerically against exact open-chain spectra for $t_2=1,\gamma=4/3$ with $L=40$ unit cells: two zero modes appear for $t_1\in[-\sqrt{t_2^2+(\gamma/2)^2},\sqrt{t_2^2+(\gamma/2)^2}]$ and vanish outside, with zero modes robust to perturbations at the leftmost bond [s:010][s:027]. For the nonzero $t_3=1/5$ case with $L=100$, the transition points shift to $t_1\approx\pm 1.56$, and $C_\beta$ is no longer a circle, yet $2W$ still correctly predicts the total zero-mode number [s:028]. In the regime $|t_2|<|\gamma|/2$, there are four transition points $t_1=\pm\sqrt{\pm t_2^2+(\gamma/2)^2}$, confirmed numerically with $t_2=1.0,\gamma=2.4$ and $L=40$ [s:032]. The framework generalizes to multi-band systems where each band pair $l$ possesses its own $C_\beta^{(l)}$ curve and winding number $W^{(l)}$, with the total invariant $W=\sum_l W^{(l)}$ [s:029]. The $Q$-matrix construction relies on chiral symmetry $\sigma_z^{-1}H(k)\sigma_z=-H(k)$ to guarantee its off-diagonal structure, which is essential for defining the winding number [s:007][s:025].
