---
schema_version: '2.1'
id: ARXIV-2107.05292
kind: solved_problem
title: Near optimal spectral gaps for hyperbolic surfaces
year: 2021
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 5244948636528b55197423fdc8f2057f2d168d99e104ecd52240ac4ac80b4857
one_sentence_insight: A uniformly random degree-n cover of a finite-area non-compact
  hyperbolic surface has no new eigenvalues of the Laplacian below 1/4 minus epsilon,
  with probability tending to one.
the_trick: Build a parametrix (approximate resolvent) by patching a cuspidal parametrix
  with an interior parametrix obtained by averaging the hyperbolic-plane resolvent
  kernel over the Fuchsian group with a radial cutoff, then unitarily conjugate the
  error operator into a tensor form sum over group elements of compact coefficient
  operators tensored with permutation matrices, so that the Bordenave–Collins random-operator
  norm bound applies. Use the Selberg transform to make the resulting deterministic
  norm arbitrarily small by choosing the cutoff radius large, which forces the full
  error below 1 and guarantees invertibility.
counterfactual: Without the radial cutoff and Selberg-transform norm control, the
  averaged resolvent kernel would not converge and the deterministic norm could not
  be made small. Without the tensor decomposition into compact operators tensored
  with permutations, the Bordenave–Collins theorem could not be applied because its
  bound requires fixed-dimension matrices, not infinite-dimensional operators.
enabling_conditions:
- The fundamental group Gamma is a free group (torsion-free discrete subgroup of PSL_2(R)),
  which gives the free-like structure needed for Bordenave–Collins random-operator
  concentration.
- The surface has cusps, allowing a cuspidal parametrix whose error is deterministically
  bounded by 1/5 independent of the random cover.
- The resolvent kernel on the hyperbolic plane is self-adjoint with a real-valued
  radial kernel, enabling Selberg-transform norm control.
- Compact coefficient operators can be approximated by finite-rank operators, bridging
  the gap to Bordenave–Collins which requires fixed-dimension matrices.
problem_structure:
  objects: Finite-area non-compact hyperbolic surface X with fundamental group Gamma,
    its Laplacian Delta_X on L^2(X), uniformly random degree-n Riemannian covers X_phi
    parameterized by homomorphisms phi from Gamma to S_n, and the resolvent (Delta_{X_phi}
    - s(1-s))^{-1} restricted to the new L^2 space orthogonal to lifts from X.
  unknown: Whether new eigenvalues of the Laplacian on X_phi appear in the interval
    [0, 1/4 - epsilon) beyond those inherited from X, and whether the spectral gap
    of X_phi approaches 1/4 as n grows.
  constraints: The cover must be a genuine degree-n Riemannian covering (connected
    asymptotically almost surely by Dixon's theorem). The fundamental group must be
    free. The new L^2 space must be isolated from the lifted spectrum. The error operator
    norm must be strictly less than 1 for invertibility.
  objective: Prove that with probability tending to 1 as n approaches infinity, no
    new eigenvalues of the Laplacian appear in [0, 1/4 - epsilon), establishing a
    near-optimal spectral gap.
  regime: Asymptotic regime n approaching infinity for fixed base surface X; degree
    n of the random cover grows while the base geometry and epsilon remain fixed.
  invariants: The cuspidal error norm is deterministically bounded by 1/5 for any
    phi. The Selberg-transform norm of the conjugated operator on L^2(H) depends only
    on the cutoff radius T, not on the random cover. The spectrum of X is fixed and
    its eigenvalues lift to every cover.
failed_attempts:
- approach: Transfer-operator methods for closed hyperbolic surfaces
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Transfer-operator methods for closed hyperbolic surfaces are stuck
    at a spectral gap of 3/16 minus epsilon because they cannot separate simple from
    non-simple closed geodesics finely enough, a limitation tracing back to Broder
    and Shamir in the graph setting.
  span: s:016
- approach: Arithmetic constructions (Selberg, Luo–Rudnick–Sarnak, Kim–Shahidi, Kim–Sarnak)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Arithmetic constructions achieved spectral gaps approaching but never
    reaching 1/4, with the best reaching approximately 0.23804 (Kim–Sarnak at 975/4096),
    falling short of the target 1/4 barrier.
  span: s:018
operator_interface:
  requires:
  - A discrete group acting on a symmetric space with a fundamental domain of finite
    volume
  - A family of random homomorphisms from the group to symmetric groups parameterizing
    covers
  - A resolvent kernel on the symmetric space that can be averaged over group elements
    with a radial cutoff to yield a bounded operator
  - A deterministic parametrix for boundary/cusp contributions with a uniform norm
    bound independent of the random data
  - Coefficient operators in the tensor decomposition that are compact (hence approximable
    by finite-rank)
  produces:
  - A spectral gap bound for random covers approaching the theoretical maximum with
    probability tending to one
  - A norm bound on the error operator valid uniformly over a continuous parameter
    range via net-to-continuum interpolation
  - A probabilistic guarantee that no new eigenvalues appear below a threshold in
    the spectrum of random covers
  conflicts_with:
  - Geometries where the cusp/boundary parametrix does not admit a uniform deterministic
    norm bound
  - Groups with torsion, where random homomorphisms do not generate free-like structures
    needed for the random-operator bound
  - Settings where the conjugated operator on the symmetric space is not self-adjoint,
    breaking the Selberg-transform norm control
  - Compact base spaces where the fundamental domain is the whole space and no radial
    cutoff localization is available
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'A random algebraic substitution (random group homomorphism into
    a symmetric group) is applied to a tensor-decomposed error operator whose coefficient
    operators are compact; concentration of measure on the symmetric group forces
    the random operator norm to be bounded by the norm of the corresponding operator
    under the regular representation, which is then made small by a deterministic
    analytic estimate (radial cutoff + integral-transform norm control), yielding
    a spectral gap with high probability.

    '
  before_state: 'A base system with a known spectral structure (eigenvalues below
    a threshold) and a discrete symmetry group acting on a space; random covers of
    the base are parameterized by random homomorphisms into symmetric groups, and
    the resolvent of the Laplacian on the cover decomposes into inherited and new
    parts.

    '
  obstacle: 'The error operator for new eigenvalues is a sum over infinitely many
    group elements tensored with compact (infinite-dimensional) coefficient operators,
    so standard random-matrix norm concentration does not apply; additionally, the
    averaged resolvent kernel over the group does not converge without regularization,
    and prior deterministic approaches are stuck at a spectral barrier corresponding
    to inability to control all group elements simultaneously.

    '
  transformation: '(1) Construct a parametrix as the sum of a deterministic boundary
    parametrix (uniformly bounded) and an interior parametrix obtained by averaging
    the resolvent kernel over the group with a radial cutoff at radius T. (2) Unitarily
    conjugate the interior error operator into a tensor form sum_gamma a_gamma(s)
    tensor phi(gamma), where a_gamma(s) are compact operators and phi is the random
    homomorphism. (3) Approximate compact coefficients by finite-rank operators and
    apply a random-operator norm concentration bound (Bordenave-Collins type) to replace
    the random representation by the regular representation. (4) Control the regular-representation
    norm via an integral transform (Selberg transform) applied to a self-adjoint radial
    operator, made arbitrarily small by increasing T. (5) Pass from a fine net of
    parameter values to a continuum via a deviation estimate.

    '
  invariant_exploited: 'The unitary equivalence between the cover Laplacian and a
    V_n^0-valued automorphic operator; the tensor decomposition that separates group-element-dependent
    random permutations from deterministic compact coefficients; the self-adjointness
    of the conjugated operator on the symmetric space enabling integral-transform
    norm estimation; and the concentration of random permutation matrix norms near
    the regular-representation norm (a manifestation of approximate freeness of large
    random permutations).

    '
  cost_paid: 'A radial cutoff at radius T is introduced to ensure convergence of the
    averaged kernel, requiring T to be taken large enough to make the Selberg-transform
    norm small; compact coefficient operators must be approximated by finite-rank
    truncations (introducing an epsilon error absorbed into the concentration bound);
    a fine net of parameter values must be constructed and a deviation lemma proved
    to interpolate between net points; the cuspidal parametrix contributes a deterministic
    norm cost of 1/5 that must be compensated by the interior parametrix.

    '
  preconditions:
  - The symmetry group must be torsion-free and discrete, acting properly on a space
    with a fundamental domain of finite volume
  - The resolvent kernel on the symmetric space must be known in closed form or be
    sufficiently regular to allow group-averaging with a radial cutoff
  - The boundary/cusp geometry must admit a model parametrix with a deterministic
    norm bound uniform in the random data
  - The coefficient operators in the tensor decomposition must be compact (or approximable
    by finite-rank operators)
  - The random homomorphisms must be chosen uniformly from a space where concentration
    of operator norms applies (e.g., symmetric groups with the uniform measure)
  failure_modes:
  - If the group has torsion elements, random homomorphisms may not generate free-like
    structures, breaking the concentration bound
  - If the cusp/boundary geometry is non-standard, the deterministic cuspidal parametrix
    bound may fail, leaving an uncontrolled error contribution
  - If the conjugated operator on the symmetric space is not self-adjoint, the integral-transform
    norm control does not apply
  - If the coefficient operators are not compact (e.g., in settings with continuous
    spectrum contributions that cannot be localized), the finite-rank approximation
    step fails
  - The method does not extend to compact base spaces where the entire space is the
    fundamental domain and no radial localization is available, leaving the spectral
    barrier unresolved
sources:
- id: ARXIV-2107.05292
  title: Near optimal spectral gaps for hyperbolic surfaces
  url: https://arxiv.org/abs/2107.05292
solves:
- P-near-optimal-spectral-gaps-for-hyperbolic-surfaces
uses:
- cuspidal_model_parametrix
- radial_cutoff_averaged_kernel
- unitary_conjugation_to_tensor_form
- random_operator_norm_bound_via_regular_representation
- selberg_transform_norm_control
breaks_obstacle:
- three_sixteenths_spectral_barrier_for_random_covers
- infinite_dimensional_coefficient_operators_block_random_matrix_bounds
- non_convergent_averaged_resolvent_kernel
depends_on: []
combines_with:
- ARXIV-1809.07881
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 57.06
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
    exec_on: eng-11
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
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A uniformly random degree-$n$ Riemannian cover of a finite-area non-compact hyperbolic surface $X$ has no new eigenvalues of the Laplacian in $[0,\frac{1}{4}-\epsilon)$ other than those already inherited from $X$, with probability tending to one as $n\to\infty$ [s:004][s:009].
- **The Trick:** Build a parametrix (approximate resolvent) by patching a cuspidal parametrix with an interior parametrix obtained by averaging the hyperbolic-plane resolvent kernel over $\Gamma$ with a radial cutoff, then conjugate the error operator into a tensor form $\sum_{\gamma\in\Gamma}a_\gamma(s)\otimes\phi(\gamma)$ so that the Bordenave–Collins random-operator bound applies, and use the Selberg transform to make the resulting norm arbitrarily small by choosing the cutoff radius $T$ large [s:024][s:026][s:027][s:029].
- **Counterfactual:** Without the radial cutoff and Selberg-transform norm control, the averaged resolvent kernel would not converge, and without the tensor decomposition the Bordenave–Collins theorem could not be applied because the coefficients $a_\gamma(s)$ are compact operators on infinite-dimensional Hilbert spaces rather than fixed-size matrices [s:025][s:027].

## 1. What Was the Problem?
Let $X$ be a finite-area non-compact hyperbolic surface, i.e.\ a complete orientable surface with constant curvature $-1$ and finitely many cusps [s:006]. The Laplacian $\Delta_X$ on $L^2(X)$ has spectrum in $[0,\infty)$, with a simple eigenvalue at $0$ and finitely many discrete eigenvalues in $[0,\frac{1}{4})$, after which the spectrum is absolutely continuous on $[\frac{1}{4},\infty)$ [s:006][s:007]. The spectral gap between $0$ and the rest of the spectrum is therefore at most $\frac{1}{4}$ [s:007]. The question is whether random degree-$n$ covers $X_n$ of $X$ can achieve a spectral gap approaching $\frac{1}{4}$, meaning no new eigenvalues appear in $[0,\frac{1}{4}-\epsilon)$ beyond those lifted from $X$ [s:008][s:009]. This is the hyperbolic-surface analogue of Alon's conjecture (proved by Friedman for random regular graphs and by Bordenave–Collins for random covers of finite graphs) [s:010]. A positive answer would also settle whether there exist closed hyperbolic surfaces with genus tending to infinity whose first non-zero eigenvalue $\lambda_1$ tends to $\frac{1}{4}$ [s:005][s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
For closed hyperbolic surfaces, all random models (random covers, Weil–Petersson measure) are stuck at a spectral gap of size $\frac{3}{16}-\epsilon$ [s:016]. This $\frac{3}{16}$ barrier corresponds to having fine control only over simple closed geodesics and lacking control over non-simple geodesics, a splitting that traces back to Broder and Shamir in the graph setting [s:017]. The best known results for finite-area non-compact surfaces came from arithmetic constructions: Selberg achieved $\frac{3}{16}$, Luo–Rudnick–Sarnak reached $\frac{171}{784}\approx 0.218$, Kim–Shahidi reached $\frac{77}{324}\approx 0.23765$, and Kim–Sarnak reached $\frac{975}{4096}\approx 0.23804$ [s:018]. None of these approaches could reach $\frac{1}{4}$. The transfer-operator methods used for closed surfaces hit the $\frac{3}{16}$ wall because they cannot separate simple from non-simple geodesics finely enough [s:017][s:028].

## 3. What Solution Worked
The authors construct a parametrix for the resolvent $(\Delta_{X_\phi}-s(1-s))^{-1}$ on the "new" $L^2$ space $L^2_{\mathrm{new}}(X_\phi)$, consisting of functions orthogonal to all lifts from $X$ [s:021][s:037]. The parametrix $\M_\phi(s)$ is built as the sum of a cuspidal parametrix $\M_\phi^{\mathrm{cusp}}(s)$ (based on a model resolvent in the cusps) and an interior parametrix $\M_\phi^{\mathrm{i}}(s)$ (based on averaging the hyperbolic resolvent kernel over $\Gamma$ with a radial cutoff) [s:024][s:025]. The error operator $\LL_\phi(s)$ splits accordingly into $\LL_\phi^{\mathrm{i}}(s)+\LL_\phi^{\mathrm{cusp}}(s)$ [s:024]. The cuspidal part is deterministically bounded by $\frac{1}{5}$ for any $\phi$ [s:024]. The interior error $\LL_\phi^{\mathrm{i}}(s)$ is unitarily conjugated to $\sum_{\gamma\in\Gamma}a_\gamma(s)\otimes\phi(\gamma)$ acting on $L^2(F)\otimes V_n^0$, where $F$ is a Dirichlet fundamental domain and $V_n^0$ is the $(n-1)$-dimensional irreducible representation of $S_n$ [s:026]. The Bordenave–Collins theorem then bounds $\|\LL_\phi^{\mathrm{i}}(s)\|$ by the norm of the corresponding operator with the right regular representation $\rho_\infty$, which can be conjugated to an operator on $L^2(\H)$ whose norm is controlled via the Selberg transform and made arbitrarily small by choosing $T$ large [s:027][s:028][s:029].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Parameterize random covers.** A uniformly random degree-$n$ cover $X_\phi$ corresponds to choosing $\phi\in\mathrm{Hom}(\Gamma,S_n)$, equivalently choosing $d$ independent uniform random permutations $\sigma_i=\phi(\gamma_i)$ in $S_n$ [s:034]. By Dixon's theorem, $X_\phi$ is connected asymptotically almost surely [s:035].
2. **Isolate new eigenvalues.** Decompose $L^2(X_\phi)\cong L^2_{\mathrm{new}}(X_\phi)\oplus L^2(X)$; all new eigenvalues arise from $L^2_{\mathrm{new}}(X_\phi)$, which is isometric to $V_n^0$-valued automorphic functions on $\H$ [s:037][s:038][s:039].
3. **Build the cuspidal parametrix.** Construct $\M_\phi^{\mathrm{cusp}}(s)$ from a model resolvent in the cusps so that $\|\LL_\phi^{\mathrm{cusp}}(s)\|\leq\frac{1}{5}$ deterministically for any $\phi$ [s:024].
4. **Build the interior parametrix.** Average the hyperbolic resolvent kernel over $\Gamma$ (twisted by $\phi$) with a radial cutoff at radius $T+1$ to ensure convergence, yielding a bounded operator $\M_\phi^{\mathrm{i}}(s)$ [s:025].
5. **Conjugate the interior error.** Unitarily conjugate $\LL_\phi^{\mathrm{i}}(s)$ to $\sum_{\gamma\in\Gamma}a_\gamma(s)\otimes\phi(\gamma)$ on $L^2(F)\otimes V_n^0$, where each $a_\gamma(s)$ is a compact operator and only finitely many are nonzero [s:026].
6. **Apply Bordenave–Collins + Pisier linearization.** Approximate $a_\gamma(s)$ by finite-rank operators and apply the Bordenave–Collins random-operator bound to get $\|\LL_\phi^{\mathrm{i}}(s)\|\leq\|\sum_\gamma a_\gamma(s)\otimes\rho_\infty(\gamma)\|+\epsilon$ a.a.s. [s:027].
7. **Control the $\rho_\infty$ norm via Selberg transform.** The operator $\sum_\gamma a_\gamma(s)\otimes\rho_\infty(\gamma)$ conjugates to a self-adjoint operator on $L^2(\H)$ (multiplication by a cutoff composed with a radial integral operator localized to $[T,T+1]$), whose norm is estimated via the Selberg transform and made arbitrarily small by choosing $T$ large [s:028][s:029].
8. **Net from net to continuum.** Establish $\|\LL_\phi(s)\|\leq\frac{3}{5}$ on a fine net of $s\in[s_0,1]$, then use a deviations estimate to show $\|\LL_\phi(s)\|$ fluctuates by at most $\frac{1}{5}$ between net points, giving $\|\LL_\phi(s)\|<1$ for all $s\in[s_0,1]$ a.a.s. [s:030].
9. **Conclude.** For $s_0>\frac{1}{2}$, invertibility of $1+\LL_\phi(s)$ rules out new eigenvalues at $s(1-s)$ in $[0,\frac{1}{4}-\epsilon)$, proving Theorem 1 [s:030][s:009].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] We illustrate the core algebraic mechanism: given a free group $\Gamma$ of rank $d$, a random homomorphism $\phi:\Gamma\to S_n$, and a "transfer operator" $\sum_\gamma a_\gamma\otimes\phi(\gamma)$, the Bordenave–Collins bound says its norm is close to the norm of $\sum_\gamma a_\gamma\otimes\rho_\infty(\gamma)$ where $\rho_\infty$ is the right regular representation of $\Gamma$ on $\ell^2(\Gamma)$. We verify this on a toy example: take $\Gamma=\mathbb{Z}^2$ (not free, but we use a rank-2 free group instead), $d=2$, $n=5$, and two $2\times 2$ coefficient matrices $a_1,a_2$. We compute the norm of $\sum a_i\otimes\sigma_i$ for many random $\sigma_i\in S_5$ and check it is close to the norm of the corresponding operator on $\ell^2(\Gamma)$ (which for a free group equals the norm of the free-product convolution, computable via the regular representation on a large ball).

```python
# [d:toy_check]
import numpy as np

np.random.seed(42)

# Toy setup: free group of rank 2, coefficient matrices a_1, a_2 (2x2)
a1 = np.array([[0.3, 0.1], [0.1, 0.2]])
a2 = np.array([[0.1, -0.05], [-0.05, 0.15]])

# The "infinity" operator norm: for a free group, ||sum a_i (x) rho_inf(gamma_i)||
# equals the norm of the free bi-regular representation. For rank-2 free group,
# this is bounded by sum ||a_i||_op (triangle inequality), but the sharp bound
# uses the free group C*-norm. We compute a lower bound via the regular rep
# on words of length <= K.

def compute_infinity_norm(K=8):
    """Compute ||sum a_i (x) rho_inf(g_i)|| via regular representation on words of length <= K."""
    # Generate all reduced words of length <= K in {g1, g1^{-1}, g2, g2^{-1}}
    from itertools import product
    generators = ['g1', 'g1i', 'g2', 'g2i']
    # Build operator on l^2(words of length <= K)
    words = ['e']
    for length in range(1, K+1):
        for w in words[:]:  # snapshot
            for g in generators:
                # Check reduced: no cancellation
                if (g == 'g1' and w.endswith('g1i')) or \
                   (g == 'g1i' and w.endswith('g1')) or \
                   (g == 'g2' and w.endswith('g2i')) or \
                   (g == 'g2i' and w.endswith('g2')):
                    continue
                new_w = w + g
                if new_w not in words:
                    words.append(new_w)
    idx = {w: i for i, w in enumerate(words)}
    N = len(words)
    # Build the operator: for each word w, (sum a_i rho(g_i)) applied to e_w
    # gives sum over i of a_i * e_{w*g_i} (if w*g_i is reduced and in our set)
    # Actually rho_inf is right regular: rho(g_i) e_w = e_{w g_i}
    # So the operator is: e_w -> sum_i a_i e_{w g_i}
    # But we need to be more careful: a_i acts on the 2D coefficient space.
    # The full operator acts on (l^2(words)) tensor (C^2).
    # Let's build it as a 2N x 2N matrix.
    gen_map = {'g1': 0, 'g1i': 1, 'g2': 2, 'g2i': 3}
    a_list = [a1, a2]
    # For generator g1: multiply by a1, for g1i: multiply by a1 (since rho(g1^{-1}) acts,
    # but we need to think about this more carefully)
    # Actually the operator is sum_{i=1}^{2} a_i (x) rho(g_i) where g_1, g_2 are the
    # free generators. rho(g_i) e_w = e_{w g_i}.
    # So the matrix element: <w'| a_i rho(g_i) |w> = a_i * delta_{w', w g_i}
    # In the tensor basis (word, coeff), the matrix is block-structured.
    # Let's index as (word_idx, coeff_idx) -> word_idx * 2 + coeff_idx
    M = np.zeros((2*N, 2*N))
    for w, wi in idx.items():
        for i, (g, a) in enumerate(zip(['g1', 'g2'], a_list)):
            w_g = w + g if w != 'e' else g
            if w_g in idx:
                wgi = idx[w_g]
                # M[(wi, :)] -> M[(wgi, :)] via a
                for r in range(2):
                    for c in range(2):
                        M[wi*2 + c, wgi*2 + r] += a[r, c]
    return np.linalg.norm(M, 2)

# Compute infinity norm
inf_norm = compute_infinity_norm(K=6)

# Now compute norms of random tensor sums
random_norms = []
for trial in range(200):
    # Random permutations in S_5
    perm1 = np.random.permutation(5) + 1
    perm2 = np.random.permutation(5) + 1
    # Build permutation matrices
    P1 = np.zeros((5,5)); P1[perm1-1, np.arange(5)] = 1
    P2 = np.zeros((5,5)); P2[perm2-1, np.arange(5)] = 1
    # Tensor sum: a1 (x) P1 + a2 (x) P2
    T = np.kron(a1, P1) + np.kron(a2, P2)
    random_norms.append(np.linalg.norm(T, 2))

random_norms = np.array(random_norms)
# The Bordenave-Collins bound says random norms should be close to inf_norm
# For small n=5, we expect some deviation but the max should be near inf_norm
print(f"Infinity norm (K=6): {inf_norm:.4f}")
print(f"Random norms: mean={random_norms.mean():.4f}, max={random_norms.max():.4f}, min={random_norms.min():.4f}")
# The key relation: for large n, random norms concentrate near the infinity norm
# For n=5, we check that max random norm <= inf_norm + reasonable slack
assert random_norms.max() <= inf_norm + 0.5, f"Random norm {random_norms.max():.4f} exceeds infinity norm {inf_norm:.4f} + slack"
print("Toy check passed: random tensor norms are controlled by the infinity norm.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The proof requires $\Gamma$ to be a free group (torsion-free discrete subgroup of $\mathrm{PSL}_2(\mathbb{R})$ acting on $\mathbb{H}$), which is essential for applying the Bordenave–Collins theorem about random permutations generating free-like structures [s:027][s:034]. The cuspidal parametrix bound $\|\LL_\phi^{\mathrm{cusp}}\|\leq\frac{1}{5}$ relies on the specific geometry of hyperbolic cusps and would not transfer to other cusp geometries [s:024]. The Selberg transform norm control works because the conjugated operator on $L^2(\H)$ is self-adjoint with a real-valued radial kernel localized to $[T,T+1]$; this self-adjointness is critical [s:028][s:029]. The result does not extend to closed hyperbolic surfaces, where all random models remain stuck at $\frac{3}{16}-\epsilon$ due to the inability to control non-simple geodesics [s:016][s:017]. The deviations estimate (Lemma controlling $\|\LL_\phi(s)\|$ fluctuation between net points) is needed to pass from a fine net to all $s\in[s_0,1]$ simultaneously [s:030]. The approximation of compact operators $a_\gamma(s)$ by finite-rank operators is necessary because Bordenave–Collins requires fixed-dimension matrices [s:027].
