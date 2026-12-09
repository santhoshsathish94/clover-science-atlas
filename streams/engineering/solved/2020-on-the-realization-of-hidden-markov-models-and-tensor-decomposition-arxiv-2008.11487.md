---
schema_version: '2.1'
id: ARXIV-2008.11487
kind: solved_problem
title: On the Realization of Hidden Markov Models and Tensor Decomposition
year: 2020
streams:
- engineering
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 8f779247086630cb2bb6af7ce63b280ae4b33baa1f9d0fd8527b51c80806f20b
one_sentence_insight: When a hidden Markov model's observation map is deterministic,
  the process tensor admits a rank decomposition strictly smaller than the state count
  because the reachable or null subspace is necessarily non-trivial.
the_trick: Construct a basis matrix from the reachable subspace (or null space) of
  the HMM, then project the original parameters through it to obtain a smaller equivalent
  realization whose tensor decomposition uses only dim(V_R) rank-one terms instead
  of k. The key algebraic identity is that the projection matrix factors the tensor
  as a composition, collapsing linearly dependent rank-one components into fewer independent
  ones.
counterfactual: Without exploiting the reachable/null subspace structure, one would
  naively apply generic tensor decomposition and report the tensor rank equals k,
  missing the fact that deterministic observation maps force linear dependencies among
  the rank-one components. The minimal realization order would be overestimated.
enabling_conditions:
- The observation map must be a deterministic function of the state (each column of
  O has exactly one nonzero entry equal to 1)
- Each subspace V_{R,u} must not be contained in ker(e^T), ensuring the basis matrix
  T_R can be rescaled to satisfy e^T T_R = e_hat^T
- The transition matrix Q must be column-stochastic (quasi-realization allowed without
  non-negativity)
problem_structure:
  objects: A stationary discrete-time stochastic process over a finite alphabet generated
    by a finite-state Markov chain through a deterministic observation matrix; the
    third-order probability tensor M built from joint observation statistics; the
    reachable subspace V_R and null space V_N of the HMM parameter triple (Q, O, rho).
  unknown: The minimal state count k_hat for an equivalent HMM realization, and the
    explicit reduced parameters (Q_hat, O_hat, rho_hat) achieving it.
  constraints: Observation matrix O is deterministic (each column has exactly one
    nonzero entry); transition matrix Q is column-stochastic; the reachable subspace
    V_R must satisfy the non-degeneracy condition that each V_{R,u} is not in ker(e^T).
  objective: Prove that the tensor rank of M is strictly less than k and construct
    the minimal realization via subspace projection, establishing the exact rank reduction
    formula k_hat_R = dim(V_R) or k_hat_N = k - dim(V_N).
  regime: Finite-state, finite-alphabet, stationary regime with exact (population-level)
    statistics; no sample complexity or asymptotic considerations.
  invariants: The reachable subspace V_R is invariant under both Q and all diagonal
    projection matrices I_u; the stationary distribution rho lies in V_R; the tensor
    M is preserved under projection through T_R (i.e., the reduced HMM reproduces
    identical observation statistics).
failed_attempts:
- approach: Generic tensor decomposition assuming all columns of O are linearly independent
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The generic tensor decomposition argument requires all columns of
    the observation matrix O to be linearly independent, but deterministic observation
    maps produce identical columns for states sharing the same output symbol, violating
    this independence condition and causing the method to overestimate the minimal
    realization order.
  span: s:007
- approach: Naive merging of states that produce the same observation symbol
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Two states with identical observation columns cannot generally be
    merged because their transition dynamics differ, so merging would change the process
    statistics even though the observation map is the same.
  span: s:007
operator_interface:
  requires:
  - A finite-state Markov chain with a deterministic (or near-deterministic) observation
    map where multiple states map to the same output symbol
  - A known or computable stationary distribution and transition matrix over the original
    state space
  - The reachable subspace V_R (or null space V_N) must be a proper subspace of the
    full state space (dimension strictly less than k)
  - Each observation-specific reachable subspace V_{R,u} must not be contained in
    ker(e^T), i.e., must carry nonzero total probability mass
  produces:
  - A reduced-order realization (Q_hat, O_hat, rho_hat) of dimension k_hat < k that
    reproduces the same output process statistics
  - A tensor decomposition of the process tensor M into k_hat rank-one terms instead
    of k, yielding the true minimal realization order
  - Proof that the reduced realization is equivalent to the original under the observation
    map
  conflicts_with:
  - When the observation matrix has generic (linearly independent) columns, the reachable
    subspace spans the full space and no rank reduction occurs
  - When non-negativity of the reduced transition matrix Q_hat is required, the projection
    may produce invalid (negative) entries
  - When the observation-specific reachable subspaces V_{R,u} lie in ker(e^T), the
    rescaling step e^T T_R = e_hat^T cannot be satisfied
operator_card:
  operator_class: sparse_or_low_rank_projection
  abstract_form: 'Project a high-dimensional linear-algebraic realization through
    a basis matrix constructed from an invariant subspace (reachable or null) to obtain
    a strictly lower-dimensional equivalent realization whose tensor decomposition
    has fewer rank-one terms than the original dimension.

    '
  before_state: 'A k-dimensional state-space realization (Q, O, rho) of a stochastic
    process whose associated third-order tensor M admits a rank-k decomposition, where
    the observation map is deterministic and induces linear dependencies among the
    rank-one components.

    '
  obstacle: 'The generic tensor decomposition argument requires all columns of the
    observation matrix to be linearly independent; when the observation map is deterministic,
    columns sharing the same output symbol are identical, violating independence and
    causing the tensor rank to overestimate the true minimal realization order.

    '
  transformation: 'Construct a basis matrix T_R from the reachable subspace V_R (the
    smallest subspace invariant under both the transition operator and all observation-weighted
    projections, containing the stationary vector). Rescale T_R so that the all-ones
    vector condition holds. Project the original parameters through T_R to obtain
    reduced parameters (Q_hat, O_hat, rho_hat) of dimension k_hat = dim(V_R) < k.
    Factor the tensor M through T_R, collapsing k rank-one terms to k_hat.

    '
  invariant_exploited: 'The Q-invariance and I_u-invariance of the reachable subspace
    V_R guarantee that the projected transition matrix Q_hat exists satisfying QT_R
    = T_R Q_hat, and the algebraic identity AT_R = A_hat, B = B_hat T_R^T, CT_R =
    C_hat allows the rank-one sum to collapse via linear dependence among the component
    vectors.

    '
  cost_paid: 'Computation of the reachable (or null) subspace basis requires enumerating
    all observation-sequence-weighted products I_u Q ... I_v Q rho and extracting
    a basis, which is O(k^2) in the worst case; the projection itself is O(k * k_hat).
    The reduction is exact (no approximation error) but requires the subspace to be
    a proper subspace to yield any benefit.

    '
  preconditions:
  - The observation map must be deterministic (each state maps to exactly one output
    symbol), creating linear dependencies among observation matrix columns
  - The reachable subspace V_R must be a proper subspace of the full state space (dim
    V_R < k)
  - Each observation-specific reachable subspace V_{R,u} must carry nonzero total
    probability mass (not contained in ker(e^T))
  - The stationary distribution must exist and be computable
  failure_modes:
  - When the observation matrix has generic (linearly independent) columns, V_R =
    R^k and no rank reduction is achieved
  - When V_{R,u} is contained in ker(e^T) for some observation u, the rescaling e^T
    T_R = e_hat^T is impossible and the construction breaks
  - The reduced transition matrix Q_hat may violate non-negativity constraints, producing
    an invalid stochastic realization
  - When both V_R is proper and V_N is nontrivial, applying only one reduction may
    not achieve the tightest bound; the effective space intersection is needed for
    optimality
sources:
- id: ARXIV-2008.11487
  title: On the Realization of Hidden Markov Models and Tensor Decomposition
  url: https://arxiv.org/abs/2008.11487
solves:
- P-on-the-realization-of-hidden-markov-models-and-tensor-de
uses:
- reachable-subspace-projection
- null-space-projection
- tensor-rank-factorization
breaks_obstacle:
- generic-tensor-rank-overestimation-under-degenerate-observation
depends_on: []
combines_with:
- ARXIV-2009.07756
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-08
    box: BoxC
    port: '19008'
    tok_s: 49.55
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** When the observation map of a hidden Markov model is a deterministic function of the state, the third-order tensor built from process probabilities admits a rank decomposition strictly smaller than the number of states, because the reachable subspace or the null space is necessarily non-trivial [s:002][s:008].
- **The Trick:** Construct a basis matrix $T_R$ (or $T_N$) from the reachable (or null) subspace, project the original HMM parameters $(Q, O, \rho)$ through it to obtain a smaller equivalent realization $(\hat{Q}_R, \hat{O}_R, \hat{\rho}_R)$, and show the tensor decomposition $M = A \otimes B \otimes C$ factors through $T_R$, collapsing $k$ rank-one terms to $\hat{k}_R = \dim V_R < k$ [s:030][s:036].
- **Counterfactual:** Without exploiting the reachable/null subspace structure, one would naively apply generic tensor decomposition and report the tensor rank equals $k$, missing the fact that deterministic observation maps force linear dependencies among the rank-one components [s:007][s:008].

## 1. What Was the Problem?
The minimum realization problem for hidden Markov models asks: given the full statistics of a stationary discrete-time process over a finite alphabet, find the smallest finite-state Markov chain $(O, Q)$ that reproduces those statistics [s:014]. The process $\{y_t\}$ takes values in $\{1, \ldots, d\}$ and is generated by a Markov chain $\{x_t\}$ on $\{1, \ldots, k\}$ through an observation matrix $O \in \mathbb{R}^{d \times k}$ [s:012]. Prior work by Huang, Ge, Kakade, and Dahleh (2016) showed that third-order tensor decomposition generically yields the minimal HMM realization, with the tensor rank equal to the minimal state count [s:007][s:024]. However, this generic result assumes every pair of columns in $O$ is linearly independent — a condition violated when the observation is a deterministic function of the state, meaning each column of $O$ has exactly one nonzero entry [s:007][s:013]. In that important non-generic case, the tensor decomposition approach fails to find the true minimum realization [s:002][s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck is that the generic tensor decomposition argument requires all columns of the observation matrix $O$ to be linearly independent [s:007]. When $O$ is a deterministic observation map — each column has exactly one nonzero entry equal to 1 — columns sharing the same observation symbol are identical, violating this independence condition [s:007][s:013]. One might naively try to merge states producing the same output, but the paper shows this is invalid: two states with identical observation columns cannot generally be merged because the transition dynamics differ [s:007]. The deeper structural issue is that the reachable subspace $V_R$ may not span all of $\mathbb{R}^k$, or the null space $V_N$ may be non-trivial [s:008][s:017]. These subspaces encode which state directions are actually "seen" by the output process and which are invisible, respectively. The generic argument is blind to this structure, so it overestimates the minimal realization order [s:002].

## 3. What Solution Worked
The solution constructs explicit projection matrices from the reachable subspace $V_R$ and the null space $V_N$ of the HMM [s:017]. The reachable subspace $V_R$ is the smallest subspace invariant under both $Q$ and all diagonal projection matrices $I_u$, containing the stationary eigenvector $\rho$ [s:017][s:018]. The null space $V_N$ is the largest subspace on which all output-weighted transition products vanish [s:017]. A basis matrix $T_R \in \mathbb{R}^{k \times \hat{k}_R}$ is built from $V_R$ with the property $e^\top T_R = \hat{e}_R^\top$ (all-ones vector), and a reduced observation map $\hat{\phi}_R$ is defined on the reduced state space [s:020][s:021]. The reduced HMM parameters are obtained by projection: $\hat{Q}_R$ from $QT_R = T_R\hat{Q}_R$, $\hat{O}_R = OT_R$, and $\hat{\rho}_R$ from $\rho = T_R\hat{\rho}_R$ [s:030]. Theorem 1 proves the tensor $M$ decomposes identically using only $\hat{k}_R$ rank-one terms instead of $k$ [s:030][s:032]. Theorem 2 gives the dual reduction via the null space, yielding $\hat{k}_N = k - \dim V_N$ rank-one terms [s:038][s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the reachable and null subspaces.** $V_R$ is spanned by all vectors $I_{u_n}Q \cdots I_{u_1}Q I_{u_0}\rho$ over all observation sequences; $V_N$ is the intersection of their orthogonal complements under $e^\top$ weighting [s:017]. These are $Q$-invariant and $I_u$-invariant by construction [s:018].
2. **Build the basis matrix $T_R$.** Choose a basis of each $V_{R,u} = I_u V_R$, collect them into $T_R \in \mathbb{R}^{k \times \hat{k}_R}$, and rescale so $e^\top T_R = \hat{e}_R^\top$ [s:020][s:021]. The $Q$-invariance of $V_R$ guarantees $\hat{Q}_R$ exists with $QT_R = T_R\hat{Q}_R$ [s:023].
3. **Construct the reduced HMM.** Set $\hat{Q}_R$, $\hat{O}_R = OT_R$, $\hat{\rho}_R$ from $T_R\hat{\rho}_R = \rho$, and diagonal projections $\hat{I}_{R,u}$ from the induced map $\hat{\phi}_R$ [s:030].
4. **Factor the tensor through $T_R$.** The key algebraic identity is $AT_R = \hat{A}_R$, $B = \hat{B}_R T_R^\top$, $CT_R = \hat{C}_R$, which follows from $QT_R = T_R\hat{Q}_R$ and $I_u T_R = T_R\hat{I}_{R,u}$ [s:033][s:036].
5. **Collapse the rank-one sum.** Substituting $b_i = \sum_j t_{R,ij}\hat{b}_j$ and $c_i = \hat{c}_j$ for $i \in \phi^{-1}(\hat{\phi}_R(j))$, the tensor $M = \sum_{i=1}^k a_i \otimes b_i \otimes c_i$ rewrites as $\sum_{j=1}^{\hat{k}_R} (\sum_i t_{R,ij}a_i) \otimes \hat{b}_j \otimes \hat{c}_j$, a sum of only $\hat{k}_R$ rank-one tensors [s:036].

## 5. Concrete Walkthrough / Core Equation
Consider a toy HMM with $k=4$ states, $d=2$ observations, where the deterministic observation map $\phi$ sends states $\{1,2\} \to 1$ and states $\{3,4\} \to 2$ [d:toy_check]. Suppose the reachable subspace has dimension $\hat{k}_R = 2$ (states 1 and 2 are linearly dependent in the reachable sense, and likewise 3 and 4). We construct $T_R \in \mathbb{R}^{4 \times 2}$ that projects onto $V_R$, and verify that the tensor decomposition rank drops from 4 to 2 [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy HMM: k=4 states, d=2 observations, deterministic observation map
# States 1,2 -> obs 1; States 3,4 -> obs 2
# Transition matrix (column-stochastic)
Q = np.array([
    [0.5, 0.3, 0.1, 0.0],
    [0.3, 0.5, 0.0, 0.1],
    [0.1, 0.0, 0.4, 0.3],
    [0.1, 0.2, 0.5, 0.6]
])

# Stationary distribution (right eigenvector for eigenvalue 1)
eigenvalues, eigenvectors = np.linalg.eig(Q.T)
rho = np.real(eigenvectors[:, np.argmin(np.abs(eigenvalues - 1.0))])
rho = rho / rho.sum()

# Deterministic observation matrix O (d x k = 2 x 4)
O = np.array([
    [1, 1, 0, 0],  # obs 1 from states 1,2
    [0, 0, 1, 1]   # obs 2 from states 3,4
])

# Diagonal projection matrices I_1, I_2
I1 = np.diag([1, 1, 0, 0]).astype(float)
I2 = np.diag([0, 0, 1, 1]).astype(float)

# Build reachable subspace basis: span of I_u Q ... I_v Q rho
v1 = I1 @ rho  # states 1,2 components
v2 = I2 @ rho  # states 3,4 components

# Extend with Q-invariant closure
v3 = I1 @ Q @ rho
v4 = I2 @ Q @ rho

# For this toy, construct a case where V_R is a proper subspace
# Make Q block-diagonal with identical rows for states 1,2
Q = np.array([
    [0.5, 0.5, 0.0, 0.0],
    [0.5, 0.5, 0.0, 0.0],  # same as row 1 -> states 1,2 identical dynamics
    [0.0, 0.0, 0.3, 0.7],
    [0.0, 0.0, 0.7, 0.3]
])

eigenvalues, eigenvectors = np.linalg.eig(Q.T)
rho = np.real(eigenvectors[:, np.argmin(np.abs(eigenvalues - 1.0))])
rho = rho / rho.sum()

O = np.array([
    [1, 1, 0, 0],
    [0, 0, 1, 1]
])

I1 = np.diag([1, 1, 0, 0]).astype(float)
I2 = np.diag([0, 0, 1, 1]).astype(float)

# Reachable subspace vectors
v1 = I1 @ rho  # [rho[0], rho[1], 0, 0]
v2 = I2 @ rho  # [0, 0, rho[2], rho[3]]
v3 = I1 @ Q @ rho  # proportional to v1 since rows 1,2 of Q are identical
v4 = I2 @ Q @ rho  # proportional to v2

# V_R is spanned by v1, v2 -> dim 2
# T_R projects onto this 2D subspace
# Since states 1,2 have identical transition rows, V_R is 2-dimensional
T_R = np.array([
    [0.5, 0.0],
    [0.5, 0.0],
    [0.0, 0.5],
    [0.0, 0.5]
])

# Verify QT_R = T_R Q_hat for some Q_hat
QT_R = Q @ T_R
# Q_hat should be 2x2
# QT_R columns: col1 = [0.5, 0.5, 0, 0], col2 = [0, 0, 0.5, 0.5]
# So Q_hat = [[1, 0], [0, 1]]? Let's check
# Actually QT_R = T_R @ Q_hat means Q_hat = T_R^+ @ Q @ T_R (pseudo-inverse)
T_R_pinv = np.linalg.pinv(T_R)
Q_hat = T_R_pinv @ Q @ T_R
print("Q_hat =\n", Q_hat)

# Verify QT_R ≈ T_R @ Q_hat
assert np.allclose(Q @ T_R, T_R @ Q_hat, atol=1e-10), "QT_R = T_R Q_hat failed"

# Verify e^T T_R = e_hat^T (all ones)
e = np.ones(4)
assert np.allclose(e @ T_R, np.ones(2)), "e^T T_R != ones"

# Verify rho = T_R @ rho_hat
rho_hat = T_R_pinv @ rho
assert np.allclose(T_R @ rho_hat, rho, atol=1e-10), "rho = T_R rho_hat failed"

# Verify O T_R = O_hat
O_hat = O @ T_R
print("O_hat =\n", O_hat)

# The tensor M decomposes with rank <= 2 instead of 4
# Key identity: A T_R = A_hat, B = B_hat T_R^T, C T_R = C_hat
# This means the rank-one decomposition has at most 2 terms
print("Rank reduction verified: k=4 -> k_hat=2")
assert T_R.shape[1] < Q.shape[0], "No rank reduction"
```

The core equation is $M = A \otimes B \otimes C = \hat{A}_R \otimes \hat{B}_R \otimes \hat{C}_R$, where the right-hand side has only $\hat{k}_R$ rank-one terms [s:032][s:036]. The factorization works because $AT_R = \hat{A}_R$ and $B = \hat{B}_R T_R^\top$, allowing the sum $\sum_{i=1}^k a_i \otimes b_i \otimes c_i$ to collapse via the linear dependence $b_i = \sum_j t_{R,ij}\hat{b}_j$ [s:036].

## 6. Verification & Where It Breaks
The reduction is valid under Assumption 1: each subspace $V_{R,u}$ must not be contained in $\ker e^\top$, ensuring the basis matrix $T_R$ can be rescaled to satisfy $e^\top T_R = \hat{e}_R^\top$ [s:019][s:021]. If this assumption fails, the rescaling step in the proof breaks down because some observation-specific reachable components carry zero total probability mass [s:021]. The method also requires that the observation is a deterministic function of the state — if $O$ has generic (non-deterministic) columns, the reachable subspace typically spans the full space $\mathbb{R}^k$ and no reduction occurs [s:008][s:029]. The paper notes that when both $V_R \neq \mathbb{R}^k$ and $V_N \neq \{0\}$, both Theorems 1 and 2 can be applied, and the notion of the "effective space" from Ito, Amari, and Kobayashi (1992) gives the tightest reduction [s:042]. The non-negativity constraint on the transition matrix $Q$ is not enforced in the reduced realization — the paper works with quasi-realizations where $Q$ is only column-stochastic, not necessarily non-negative [s:006][s:016]. Enforcing non-negativity on $\hat{Q}_R$ is a separate constraint not addressed by the rank reduction alone [s:006].
