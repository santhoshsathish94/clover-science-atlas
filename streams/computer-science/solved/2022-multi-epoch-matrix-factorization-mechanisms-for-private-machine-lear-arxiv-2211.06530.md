---
schema_version: '2.1'
id: ARXIV-2211.06530
kind: solved_problem
title: Multi-Epoch Matrix Factorization Mechanisms for Private Machine Learning
year: 2022
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: f3267f602d3d8363890ba71be968ac7dcfc1e29273aaccded45f12c891afa154
one_sentence_insight: Requiring the encoder Gram matrix C^T C to be element-wise nonneg
  collapses multi-epoch sensitivity from an exponential search to a tractable O(bk²)
  computation.
the_trick: Impose the element-wise nonnegativity constraint X = C^T C ≥ 0 on the encoder
  Gram matrix, which guarantees the worst-case perturbation is achieved by a positive
  unit vector rather than an arbitrary sign pattern. This collapses the sensitivity
  computation from scanning exponentially many corner vectors (one per sign combination
  per participation pattern) to simply checking b positive participation patterns,
  and simultaneously enables a vector-to-scalar reduction so that multi-dimensional
  gradient sensitivity equals scalar sensitivity.
counterfactual: Without the C^T C ≥ 0 constraint, one must handle exponentially many
  Lagrange multipliers (one per corner of the participation polytope) and cannot reduce
  vector-valued gradient contributions to scalar sensitivity, making optimal factorization
  intractable for any realistic multi-epoch setting.
enabling_conditions:
- Element-wise nonnegativity of the encoder Gram matrix C^T C ≥ 0
- Fixed-epoch-order participation schema with exactly b steps between adjacent participations
- At most maxpart participations per example across all training steps
problem_structure:
  objects: A factorization A = B·C where A is the query (prefix-sum) matrix, B is
    the decoder, and C is the encoder matrix; participation patterns Π defining which
    training steps each example contributes to; the delta set Δ consisting of convex-hull
    corner vectors determined by the participation schema; the Gram matrix X = C^T
    C.
  unknown: The optimal encoder-decoder factorization (B, C) minimizing the privacy-utility
    loss L(B,C) = sens²(C)·‖B‖_F², and the exact sensitivity value sens(C) under multi-participation
    constraints.
  constraints: A = B·C must hold exactly; X = C^T C ≥ 0 element-wise for the reduction
    to apply; participation patterns are fixed with exactly b steps between adjacent
    participations; each example participates at most maxpart times; sensitivity is
    a supremum over a convex set (the delta set).
  objective: Minimize the privacy-utility loss (sensitivity squared times decoder
    norm squared) subject to exact factorization and nonnegativity constraints, yielding
    the tightest differential privacy guarantee for a given noise budget.
  regime: Multi-epoch training with T steps (up to ~10,000+), maxpart participations
    per example, and d-dimensional gradients; optimal factorization is O(T³) making
    it practical up to ~8,000 steps, while the FFT mechanism scales to larger T at
    O(T log T).
  invariants: The sensitivity under vector-valued contributions equals sensitivity
    under scalar contributions when C^T C ≥ 0; the sensitivity depends only on submatrices
    X[π,π] indexed by participation patterns; the total privacy budget (zCDP) scales
    as maxpart²·ρ regardless of participation schema.
failed_attempts:
- approach: Single-epoch matrix mechanism (prior DP-FTRL optimal factorization)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior optimal matrix factorization work was restricted to the single-epoch
    setting where each example participates at most once, which is unnatural for modern
    ML where many passes over training data are standard practice.
  span: s:005
- approach: Brute-force sensitivity computation over all corner vectors
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The corner set Δ_corners has size |Π|·2^maxpart, making brute-force
    enumeration infeasible for moderate maxpart; computing even scalar sensitivity
    under multiple participations can be NP-hard.
  span: s:025
- approach: Trivial vector-to-scalar sensitivity reduction (single-participation argument)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The simple argument that equates sensitivity under scalar and vector
    contributions holds only in the single-participation case; under multiple participations
    this reduction does not hold in general without structural conditions on C.
  span: s:009
- approach: DP-SGD with privacy amplification via shuffling or subsampling
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Achieving state-of-the-art privacy-utility tradeoffs requires privacy
    amplification techniques that demand strong assumptions on data processing which
    often fail in centralized ML pipelines and are particularly challenging in cross-device
    federated learning.
  span: s:004
operator_interface:
  requires:
  - A query matrix A (T×T) encoding the linear stream of queries to be answered
  - A participation schema Pi with bounded maxpart and fixed inter-participation gap
    b
  - Encoder Gram matrix X = C^T C with element-wise nonnegativity (X >= 0)
  produces:
  - A factorization A = B*C with certified sensitivity computable in O(b*k^2)
  - A closed-form Lagrange dual yielding optimal B,C with only T^2 + b multipliers
  - A zCDP privacy guarantee of (maxpart^2 * rho)-zCDP for the released stream
  conflicts_with:
  - Participation schemas with unbounded or stochastic (Poisson/sampling-with-replacement)
    participation patterns
  - Encoder matrices C where C^T C has negative entries (vector-to-scalar reduction
    fails)
  - Regimes requiring T >> 10000 without switching to the FFT-based approximate mechanism
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'A constrained factorization A = B·C is optimized via its Lagrange
    dual under a tractable sensitivity constraint, where element-wise nonnegativity
    of the Gram matrix C^T C collapses an exponential worst-case search into a polynomial-time
    computation over a finite set of participation patterns.

    '
  before_state: 'A linear query matrix A to be factorized into B·C, with a multi-participation
    schema where each input coordinate participates up to maxpart times. The sensitivity
    of C over the convex hull of exponentially many corner vectors (|Pi| · 2^maxpart)
    is intractable to compute, and no reduction from vector-valued to scalar sensitivity
    is available.

    '
  obstacle: 'Under multiple participations, computing even scalar sensitivity is NP-hard
    (it subsumes the ℓ∞→ℓ2 operator norm problem), and the trivial vector-to-scalar
    reduction that holds for single-participation settings breaks down, requiring
    exponentially many Lagrange multipliers for the constrained optimization.

    '
  transformation: 'Impose element-wise nonnegativity X = C^T C >= 0 on the encoder
    Gram matrix. This guarantees the worst-case delta is a positive unit vector per
    participation pattern, reducing sensitivity to max over b patterns of 1^T X[π,π]
    1 (O(b·k²) computation). Then formulate the factorization loss as a Lagrange dual
    with only T² + b multipliers, yielding closed-form optimal B and C. For large
    T, embed the prefix-sum structure into a circulant matrix diagonalized by DFT
    for O(T log T) noise generation.

    '
  invariant_exploited: 'Nonnegativity of the Gram matrix X = C^T C ensures that the
    quadratic form δ^T X δ is maximized over the corner polytope at a positive vertex,
    collapsing the sign search from 2^maxpart per pattern to a single evaluation per
    pattern. This is a monotonicity/conic-dominance invariant of nonneg bilinear forms
    over sign-symmetric constraint sets.

    '
  cost_paid: 'The nonnegativity constraint X >= 0 restricts the feasible encoder set
    (not all optimal factorizations are guaranteed to satisfy it a priori, though
    empirically they do). Optimal factorization costs O(T³) per solve, becoming expensive
    near T ≈ 10000. The FFT fallback sacrifices exact optimality for O(T log T) scalability.
    The participation schema must be fixed and regular (constant gap b), excluding
    stochastic sampling.

    '
  preconditions:
  - Query matrix A is a known linear stream (e.g., prefix-sum or sliding-window)
  - Participation schema has bounded maxpart with fixed inter-participation gap b
  - Encoder C must satisfy C^T C >= 0 element-wise for the sensitivity reduction to
    hold
  - Dimension T is moderate (T < ~10000) for exact optimization, or FFT mechanism
    is used for large T
  failure_modes:
  - If C^T C has any negative entry, the vector-to-scalar reduction fails and sensitivity
    becomes NP-hard to compute exactly
  - Stochastic or unbounded participation schemas (Poisson sampling, sampling with
    replacement) fall outside the fixed-gap participation model
  - For T >> 10000, exact Lagrange dual optimization becomes computationally infeasible
    without switching to the approximate FFT mechanism
  - The nonnegativity constraint X >= 0 is sufficient but not necessary; optimal factorizations
    violating it are excluded from the search space
sources:
- id: ARXIV-2211.06530
  title: Multi-Epoch Matrix Factorization Mechanisms for Private Machine Learning
  url: https://arxiv.org/abs/2211.06530
solves:
- P-multi-epoch-matrix-factorization-mechanisms-for-private-
uses:
- matrix-mechanism-factorization
- lagrangian-dual-optimization
- fft-circulant-embedding
- sensitivity-analysis
breaks_obstacle:
- multi-participation-sensitivity-np-hardness
- vector-to-scalar-sensitivity-reduction-failure
- exponential-corner-enumeration-intractability
depends_on: []
combines_with:
- ARXIV-2010.00064
- ARXIV-2605.28952
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 55.15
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
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Extending matrix-factorization DP mechanisms from single-epoch to multi-epoch training requires solving a fundamentally harder sensitivity problem—computing even scalar sensitivity under multiple participations can be NP-hard—but sufficient conditions on the encoder matrix $\mathbf{C}\tp\mathbf{C} \ge 0$ restore tractability and enable a clean vector-to-scalar reduction [s:009][s:023].
- **The Trick:** Impose the element-wise nonnegativity constraint $\mathbf{X} = \mathbf{C}\tp\mathbf{C} \ge 0$ on the encoder Gram matrix; this collapses the sensitivity computation from an exponential search over $|\Pi| \cdot 2^{\maxpart}$ corner vectors to a tractable $\calO(bk^2)$ calculation over only positive participation patterns, and simultaneously guarantees the vector-to-scalar sensitivity reduction holds [s:023][s:026][s:036].
- **Counterfactual:** Without this constraint, one must handle exponentially many Lagrange multipliers (one per corner of the participation polytope) and cannot reduce vector-valued gradient contributions to scalar sensitivity, making optimal factorization intractable for any realistic multi-epoch setting [s:036].

## 1. What Was the Problem?
Modern ML training involves multiple passes (epochs) over a dataset, meaning individual examples participate in gradient computation at multiple steps [s:008]. Differentially private SGD (DP-SGD) is the de facto standard, but achieving state-of-the-art privacy-utility tradeoffs requires privacy amplification via shuffling or subsampling—techniques that demand strong assumptions on data processing that often fail in centralized ML pipelines and are particularly challenging in cross-device federated learning [s:004]. The DP-FTRL framework avoided amplification-by-sampling by leveraging DP streaming of prefix sums via the matrix mechanism, but prior optimal matrix factorization work was restricted to the single-epoch setting where each example participates at most once [s:005][s:006]. Extending to multi-epoch introduces a dramatically harder sensitivity computation: under multiple participations, computing even scalar sensitivity can be NP-hard, and the trivial vector-to-scalar reduction that holds in the single-participation case does not hold in general [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The single-epoch restriction in prior matrix mechanism work is unnatural for modern ML where many passes over training data are standard [s:008]. In the single-participation case, sensitivity computation is trivial—$\calO(n)$ by inspection—and a simple argument equates sensitivity under scalar and vector contributions [s:009]. Under multiple participations, both properties break down. Computing sensitivity becomes a convex quadratic maximization over a convex set that can be NP-hard; even the simple case of every-step participation with scalar contributions is exactly the $\ell_\infty\!-\!\ell_2$ operator norm problem, which is NP-hard [s:025]. The corner set $\Dcorners^1_\Pi$ has size $|\Pi| \cdot 2^{\maxpart}$, making brute-force enumeration infeasible for moderate $\maxpart$ [s:025][s:036]. Furthermore, without structural conditions on $\mathbf{C}$, one cannot reduce the vector-valued (multi-dimensional gradient) sensitivity to the scalar case, meaning the optimization problem for finding optimal factorizations would require exponentially many Lagrange multipliers [s:036].

## 3. What Solution Worked
The authors provide three interconnected contributions. First, they establish sufficient conditions—specifically $\mathbf{C}\tp\mathbf{C} \ge 0$ elementwise—under which the vector-to-scalar sensitivity reduction holds, making sensitivity computable in $\calO(bk^2)$ time [s:023][s:026]. Second, they derive a closed-form Lagrange dual for the optimal factorization problem under multi-participation sensitivity constraints, requiring only $\dimension^2 + b$ Lagrange multipliers instead of exponentially many [s:010][s:036]. Third, for large-scale settings where optimal factorization becomes expensive (beyond $\approx 10{,}000$ steps), they design an FFT-based mechanism that leverages the circulant embedding of the prefix-sum matrix, achieving near-optimal privacy-utility tradeoffs with $\calO(\dimension \log \dimension)$ noise generation cost [s:011][s:038][s:042]. Empirically, these mechanisms outperform DP-SGD with amplification down to $\varepsilon \approx 2$ on CIFAR-10 and achieve near the folklore upper bound of full-batch DPGD at $340\times$ less compute on language modeling [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the multi-participation adaptive stream model.** Each example participates at most $\maxpart$ times with adjacent participations exactly $b$ steps apart (e.g., $\maxpartsep{3}{2}$ gives patterns $\{1,3,5\}, \{2,4,6\}$), capturing multi-epoch SGD with fixed data ordering [s:017].
2. **Establish the sensitivity framework.** For a factorization $\mathbf{A} = \mathbf{B}\mathbf{C}$, sensitivity is $\sup_{\contrib \in \deltaset} \|\mathbf{C}\contrib\|_F$; the delta set $\deltaset$ is the convex hull of corner vectors determined by the participation schema [s:021].
3. **Prove the vector-to-scalar reduction under $\mathbf{C}\tp\mathbf{C} \ge 0$.** When $\mathbf{X} = \mathbf{C}\tp\mathbf{C}$ has all nonneg entries, the worst-case delta is achieved by a positive unit vector, so $\sens_{\deltaset^\mdim_\Pi}(\mathbf{C}) = \sens_{\deltaset^1_\Pi}(\mathbf{C})$, reducing multi-dimensional sensitivity to a scalar problem [s:023].
4. **Compute exact sensitivity efficiently.** Under $\mathbf{X} \ge 0$, sensitivity equals $\max_{\pi \in \Pi} \sqrt{\mathbf{1}\tp \mathbf{X}\idx{\pi}{\pi} \mathbf{1}}$, computable in $\calO(bk^2)$ by checking each of the $b$ participation patterns [s:026].
5. **Formulate the dual optimization.** The loss $\calL(\mathbf{B},\mathbf{C}) = \sens^2(\mathbf{C})\|\mathbf{B}\|_F^2$ subject to $\mathbf{A}=\mathbf{B}\mathbf{C}$ and $\mathbf{X} \ge 0$ yields a closed-form Lagrange dual requiring only $\dimension^2 + b$ multipliers [s:034][s:036].
6. **Construct the FFT mechanism for large scale.** Embed the prefix-sum matrix into a $2n \times 2n$ circulant matrix, diagonalize via DFT as $\acirc = \fft\herm \Sigma \fft$, and factor as $\bcirc = \fft\herm\Sigma^{1/2}$, $\ccirc = \Sigma^{1/2}\fft$, giving $\calO(\dimension \log \dimension)$ noise generation [s:039][s:040].
7. **Prove DP guarantee for FFT mechanism.** Under $\maxpart$-participation, the FFT algorithm satisfies $(\maxpart^2 \rho)$-zCDP, with the optimal decoder chosen via pseudoinverse of a distributionally equivalent real-valued encoder [s:041].

## 5. Concrete Walkthrough / Core Equation
Consider a toy setting with $\dimension = 4$ steps, $\maxpart = 2$, $b = 2$ (so participation patterns are $\{1,3\}$ and $\{2,4\}$), and $\mdim = 1$. The query matrix $\mathbf{A}$ is the $4\times4$ lower-triangular all-ones prefix-sum matrix. We construct a simple encoder $\mathbf{C}$ and verify that the sensitivity formula under $\mathbf{X} = \mathbf{C}\tp\mathbf{C} \ge 0$ matches brute-force computation over all corner vectors. [d:toy_check]

```python
# [d:toy_check]
import numpy as np
import itertools

# Toy setup: T=4 steps, maxpart=2, b=2
# Participation patterns: {1,3} and {2,4} (0-indexed: {0,2} and {1,3})
T, maxpart, b = 4, 2, 2
patterns = [list(range(i, T, b)) for i in range(b)]  # [[0,2],[1,3]]

# Construct a simple encoder C (4x4) with C^T C >= 0 elementwise
# Use a banded matrix: C[i,j] = 1 if j==i, 0.5 if j==i-1, else 0
C = np.eye(T)
for i in range(1, T):
    C[i, i-1] = 0.5

# Verify C^T C >= 0 elementwise
X = C.T @ C
assert np.all(X >= 0), "C^T C must be nonneg for the reduction to hold"

# Brute-force sensitivity: max over all corner vectors in D_corners^1_Pi
# Corner vectors: for each pattern pi, each coordinate in pi is +/-1, others 0
# By symmetry, only need positive vectors (all +1 on pi)
max_sens_sq = 0.0
for pi in patterns:
    delta = np.zeros(T)
    delta[pi] = 1.0  # positive corner vector
    val = np.linalg.norm(C @ delta)**2
    max_sens_sq = max(max_sens_sq, val)

# Formula from paper: max over pi of 1^T X[pi,pi] 1
max_formula_sq = 0.0
for pi in patterns:
    X_sub = X[np.ix_(pi, pi)]
    ones = np.ones(maxpart)
    val = ones @ X_sub @ ones
    max_formula_sq = max(max_formula_sq, val)

# They must match
assert abs(max_sens_sq - max_formula_sq) < 1e-10, \
    f"Brute-force {max_sens_sq} != formula {max_formula_sq}"

# Also verify against full brute force including negative corners
max_sens_full = 0.0
for pi in patterns:
    for signs in itertools.product([-1, 1], repeat=maxpart):
        delta = np.zeros(T)
        for idx, s in zip(pi, signs):
            delta[idx] = s
        val = np.linalg.norm(C @ delta)**2
        max_sens_full = max(max_sens_full, val)

assert abs(max_sens_sq - max_sens_full) < 1e-10, \
    f"Positive-only {max_sens_sq} != full brute force {max_sens_full}"
```

The key identity verified: when $\mathbf{X} = \mathbf{C}\tp\mathbf{C} \ge 0$, the sensitivity $\max_{\contrib} \|\mathbf{C}\contrib\|^2$ equals $\max_{\pi} \mathbf{1}\tp \mathbf{X}\idx{\pi}{\pi} \mathbf{1}$, which depends only on submatrices indexed by participation patterns—reducing an exponential search to $\calO(b \cdot \maxpart^2)$ work [s:026][d:toy_check].

## 6. Verification & Where It Breaks
The sensitivity reduction $\sens_{\deltaset^\mdim_\Pi}(\mathbf{C}) = \sens_{\deltaset^1_\Pi}(\mathbf{C})$ holds only when $\mathbf{C}\tp\mathbf{C} \ge 0$ elementwise; without this condition, the vector-to-scalar reduction does not hold in general, as demonstrated by a counterexample in the paper [s:009][s:023]. The authors note that empirically $\mathbf{X} \ge 0$ holds for the optimal matrices they compute, but this is not guaranteed a priori for arbitrary encoders [s:036]. The FFT-based mechanism provides a rigorous zCDP guarantee of $(\maxpart^2 \rho)$-zCDP under any participation schema with at most $\maxpart$ participations, but when the participation schema is known in advance (as in fixed-epoch-order training), one can instead use the tighter $\mathbf{C}\tp\mathbf{C} \ge 0$ reduction for better utility [s:041]. The optimization cost of computing optimal factorizations scales as at least $\calO(\dimension^3)$, becoming practically difficult near $\dimension \approx 10{,}000$ (taking 24 hours for $\dimension = 8{,}192$), whereas the FFT mechanism factorizes $\dimension = 10{,}000$ in 146 minutes on a V100 GPU [s:042]. The participation schema assumes fixed-epoch-order patterns with exactly $b$ steps between adjacent participations; Poisson or independent sampling with replacement across steps falls outside this framework [s:017].
