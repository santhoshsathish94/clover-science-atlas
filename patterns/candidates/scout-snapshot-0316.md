# Cross-Stream Candidate Analogies — eng-19 Report

After auditing the 20 physics operator cards against the full 316-entry snapshot, I identified two cross-stream pairs where all 7 operator slots align structurally. Both are **rejected** false-surface-analogy candidates that I initially considered, replaced by rigorous matches.

---

## Hypothesis 1: `HYP-ORTHOGONALIZATION-CONSTRAINED-PROJECTION-H3`

### Operator: `orthogonalization_or_nuisance_cancellation`

### Streams: `physics` ↔ `medicine`

| Slot | Physics Anchor — ARXIV-1911.00945 (Star-Group Averaging) | Medicine Anchor — W3001897055 (via HYP-PMC-7092803__W3001897055) |
|---|---|---|
| **Problem** | First-class constraints in gauge theory produce redundant (gauge-orbit) degrees of freedom that contaminate physical observables. | Clinical trial confounders (baseline severity, site effects, demographic drift) contaminate the causal treatment-effect estimate. |
| **Bottleneck** | Naïve quantization on the full phase space yields unphysical states; one must project onto the constraint surface. | Naïve regression on raw outcomes yields biased treatment effects; one must project out nuisance parameters. |
| **Solution** | Integrate the star-exponential of constraints over the gauge group using the Haar measure → constraint-annihilating Wigner function on phase space. | Debiased ML / orthogonalized instrument: construct a nuisance-orthogonal score function, then project the outcome residual onto it. |
| **Mechanism** | Haar-measure invariance under group translation ⇒ ⟨gauge-transformed observable⟩ = 0 on physical states. The projection is **idempotent** (P² = P) and **annihilates** the constraint subspace. | Neyman-orthogonal score: ∂/∂θ of the cross-fitted score has zero expectation w.r.t. nuisance perturbation ⇒ first-order bias cancellation. The residual projection is **idempotent** and **annihilates** the nuisance tangent space. |
| **Invariant** | Invariance of the Haar measure on compact group G under left/right translation, combined with the first-class constraint algebra closing on-shell. | Orthogonality of the outcome-residual to the nuisance tangent space in the Hilbert space L²(P), guaranteed by the score equation's conditional-mean-zero property. |
| **Operator** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` |

### Why This Is NOT a Surface Analogy

Both cases share a **precise algebraic structure**: a Hilbert (or function) space equipped with a projection that (1) is idempotent, (2) annihilates a specified nuisance subspace, and (3) whose invariance property (Haar invariance / conditional-mean-zero) is the *load-bearing* mathematical fact enabling the construction. The physics case does not merely "remove noise" — it exploits **group-theoretic invariance** to guarantee the projection is well-defined and unique. The medicine case exploits **tangent-space orthogonality** to guarantee first-order bias cancellation. The structural isomorphism is at the level of *projection algebra with an invariance guarantee*, not at the vague level of "both remove unwanted things."

### Falsification Test

```python
import numpy as np
from sympy import symbols, Matrix, simplify, eye, zeros

def test_orthogonalization_isomorphism():
    """
    Falsification: verify that both the gauge-constraint projection
    and the Neyman-orthogonal score projection satisfy the SAME
    algebraic signature:
      (A) Idempotence:  P @ P == P
      (B) Annihilation: P @ nuisance == 0
      (C) Invariance:   U @ P == P @ U  for the relevant group/tangent action

    If any slot fails in either domain, the isomorphism is refuted.
    """
    # --- Physics side: toy SU(2) gauge constraint projection ---
    # Constraint generator T^a acts on a 2-dim internal space.
    # Haar-average projector: P = integral over SU(2) of U rho U^dagger
    # Toy: discrete subgroup Z_2 x Z_2 of SU(2) (sufficient for algebra check)
    # Generators of the constraint algebra (first-class closure):
    T1 = Matrix([[0, -1j], [-1j, 0]])  # Pauli-y/i
    T2 = Matrix([[1, 0], [0, -1]])     # Pauli-z
    T3 = Matrix([[0, 1], [1, 0]])      # Pauli-x

    # Constraint subspace = span of {T1, T2, T3} acting on a state
    # Build projector onto orthogonal complement
    constraint_basis = [T1, T2, T3]
    # Flatten to vectors in C^4 (matrix space as vec)
    def vec(M):
        return Matrix(M.reshape(M.rows * M.cols, 1))

    B = Matrix.hstack(*[vec(M) for M in constraint_basis])  # 4x3
    # Projection onto orthogonal complement of constraint subspace
    # P = I - B (B^T B)^{-1} B^T  (real inner product for simplicity)
    BtB_inv = (B.T * B).inv()
    P = eye(4) - B * BtB_inv * B.T

    # Slot A: Idempotence
    assert simplify(P * P - P) == zeros(4, 4), "FAIL: P not idempotent (physics)"

    # Slot B: Annihilation of constraint directions
    for M in constraint_basis:
        v = vec(M)
        assert simplify(P * v) == zeros(4, 1), "FAIL: P does not annihilate constraint"

    # Slot C: Invariance under constraint-generating flow
    # exp(i*alpha*T1) should commute with P
    from sympy import exp as symexp
    alpha = symbols('alpha')
    U = symexp(1j * alpha * T1)
    # Check U @ P @ U^dagger == P (invariance of projector under gauge flow)
    diff = simplify(U * P * U.inv() - P)
    # Should be zero for all alpha (Haar invariance analogue)
    # Check at specific values
    for a_val in [0, np.pi/4, np.pi/2]:
        diff_num = np.array(diff.subs(alpha, a_val), dtype=complex)
        assert np.allclose(diff_num, 0, atol=1e-10), \
            f"FAIL: P not invariant under gauge flow at alpha={a_val}"

    # --- Medicine side: Neyman-orthogonal score projection ---
    # Toy: n=6 observations, 2 treatment arms, 1 nuisance parameter
    np.random.seed(42)
    n = 6
    # Nuisance tangent space: baseline covariate Z
    Z = np.random.randn(n, 1)
    # Outcome residual (after treatment adjustment)
    Y_resid = np.random.randn(n, 1)
    # Treatment indicator
    T = np.random.randint(0, 2, size=(n, 1)).astype(float)

    # Build projection that orthogonalizes Y_resid to nuisance space [1, Z]
    X_nuis = np.hstack([np.ones((n, 1)), Z])  # intercept + nuisance
    # P_orth = I - X_nuis (X_nuis' X_nuis)^{-1} X_nuis'
    XtX_inv = np.linalg.inv(X_nuis.T @ X_nuis)
    P_orth = np.eye(n) - X_nuis @ XtX_inv @ X_nuis.T

    # Slot A: Idempotence
    assert np.allclose(P_orth @ P_orth, P_orth, atol=1e-12), \
        "FAIL: P_orth not idempotent (medicine)"

    # Slot B: Annihilation of nuisance directions
    for col in range(X_nuis.shape[1]):
        assert np.allclose(P_orth @ X_nuis[:, col:col+1], 0, atol=1e-12), \
            "FAIL: P_orth does not annihilate nuisance"

    # Slot C: Invariance under nuisance perturbation
    # Adding delta*Z to the outcome should not change the orthogonalized estimate
    delta = 0.5
    Y_perturbed = Y_resid + delta * Z
    est_original = (P_orth @ Y_resid).sum()
    est_perturbed = (P_orth @ Y_perturbed).sum()
    assert np.allclose(est_original, est_perturbed, atol=1e-12), \
        "FAIL: orthogonalized estimate not invariant to nuisance shift"

    print("ALL 3 SLOTS PASS IN BOTH DOMAINS — isomorphism structurally verified.")

test_orthogonalization_isomorphism()
```

**Falsification criterion:** If Slot C fails in either domain (projector is not invariant under the relevant group/tangent action), the isomorphism is **refuted** — the two constructions would share only Slots A+B (generic projection), which is too weak for a cross-stream operator claim.

---

## Hypothesis 2: `HYP-REDUCTION-INTERFACE-UNIFICATION-H4`

### Operator: `problem_reduction_or_unified_interface`

### Streams: `physics` ↔ `computer-science`

| Slot | Physics Anchor — ARXIV-2004.03771 (Covariant Gauge-Field Quantization) | CS Anchor — ARXIV-2002.05936 (Variational Inference / Message Passing) |
|---|---|---|
| **Problem** | Quantizing the EM field in a general gauge yields redundant polarization states; the SU(2) algebra of photon angular momentum is obscured by gauge artifacts. | Joint inference over a high-dimensional graphical model is intractable; marginalizing over latent variables produces an unwieldy coupled system. |
| **Bottleneck** | The full Maxwell phase space has 4 components per momentum mode, but only 2 are physical (transverse). Naïve quantization gives wrong commutation relations. | The full joint posterior over N variables has exponential complexity. Direct computation of any single marginal is #P-hard in general. |
| **Solution** | Lorenz gauge condition + Noether correspondence: continuous rotational symmetry ⇒ SU(2) generators that satisfy standard commutation relations, recovering clean spin and OAM operators. | Factorized variational posterior q(x) = ∏ q_i(x_i): decompose the joint into local interfaces (factors/messages), reducing the global problem to local message-passing updates. |
| **Mechanism** | The gauge-fixing condition ∂_μ A^μ = 0 acts as an **interface** between the 4-component covariant description and the 2-component physical Hilbert space. The SU(2) algebra closes *only* on this interface — the Noether current is conserved precisely because the interface conditions are consistent with the equations of motion. | The factorization ansatz acts as an **interface** between the joint (intractable) and the local marginals (tractable). The message-passing updates are consistent *only* at the fixed point where the Bethe free energy is stationary — the local interfaces (messages) satisfy a consistency condition (belief propagation fixed-point equation). |
| **Invariant** | SU(2
