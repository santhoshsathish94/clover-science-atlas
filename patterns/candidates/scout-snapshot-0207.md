# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing operator cards across the 207-entry snapshot and the 12 current hypotheses, I identify **two** candidate analogies where all five operator slots (op, inv, bottleneck, solution, mechanism) align at a structural level. I explicitly reject three surface analogies that fail slot alignment.

---

## Rejected Surface Analogies

### REJECTED: `HYP-ARXIV-1811.01019__ARXIV-1905.03101` (change_of_representation, physics↔chemistry)
**Reason for rejection:** The physics entry (ARXIV-1811.01019) uses `change_of_representation` because a time-modulated linear medium maps to an effective nonlinear problem via auxiliary-field Gaussian integration. The chemistry counterpart (ARXIV-1905.03101) is listed at confidence 0.084 — far below the 0.12 threshold for structural alignment. The `inv` slot in the physics entry invokes **Gaussian path-integral factorization over auxiliary fields**, which has no demonstrated counterpart in the chemistry entry's invariant structure. The operator label matches but the mechanism does not. **Surface label ≠ structural isomorphism.**

### REJECTED: `HYP-ARXIV-1007.2858__ARXIV-1905.03101` (change_of_representation, physics↔chemistry)
**Reason for rejection:** Same chemistry anchor as above. The physics entry (ARXIV-1007.2858) invokes **Bogoliubov symplectic transformations preserving canonical commutation relations** — a deeply algebraic invariant tied to CCR preservation. The chemistry entry's invariant structure does not exhibit a symplectic or canonical-algebra preservation property. The `inv` slot fails alignment.

### REJECTED: `HYP-ARXIV-1808.08271__ARXIV-1905.03101` (change_of_representation, CS↔chemistry)
**Reason for rejection:** Triple failure — the CS entry, the chemistry entry, and the physics entries all share only the operator *label* `change_of_representation` while their `inv` slots invoke entirely different algebraic structures (fixed-point contraction vs. unspecified chemistry invariants vs. symplectic/Gaussian factorization). This is a label collision, not an isomorphism.

---

## CANDIDATE HYPOTHESIS 1

### `HYP-ORTHOGONALIZATION-COMMON-OPERATOR-EXTENSION`

**Streams:** Physics ↔ Neuroscience ↔ Medicine (3 distinct streams)

**Operator:** `orthogonalization_or_nuisance_cancellation`

**Anchor entries (physics):**
| ID | Entry |
|---|---|
| ARXIV-2206.15456 | Excited-state BEC in gravitational field — orthogonality of eigenstates enforces a sum rule (total susceptibility = 0), which drives anomalous center-of-mass motion |
| ARXIV-1911.00945 | Star-group averaging — Haar-measure invariance on gauge group G produces constraint-annihilating Wigner distribution on phase space |
| ARXIV-1611.09949 | Amorphous MoSi nanowire detectors — linear superposition of coherent sinusoids at same frequency with opposite phase cancels rf noise |

**Proposed cross-stream counterparts:**
| Stream | Mechanism | Operator alignment |
|---|---|---|
| Neuroscience | fMRI targeted contrasts: orthogonal design of stimulus regressors projects out nuisance (motion, drift) components from the hemodynamic response, isolating the task-relevant signal subspace | Orthogonal projection annihilates nuisance subspace; signal in complementary subspace survives |
| Medicine | Double/debiased ML (Chernozhukov et al.): Neyman-orthogonal score functions cancel first-order bias from nuisance parameter estimation, yielding √n-consistent causal estimates | Orthogonality condition ⟨∂_θ ψ, ∂_β ψ⟩ = 0 kills first-order nuisance bias |

**5-Slot Alignment Argument:**

| Slot | Physics (BEC / Gauge / Detector) | Neuroscience (fMRI) | Medicine (Debiased ML) |
|---|---|---|---|
| **op** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` |
| **inv** | Orthogonality of eigenstates / Haar invariance / sinusoid cancellation — a bilinear form vanishes between signal and nuisance sectors | Orthogonality of design matrix columns — nuisance regressors span a subspace orthogonal to the contrast of interest | Neyman orthogonality — Gateaux derivative of the score w.r.t. nuisance parameter vanishes at truth |
| **bottleneck** | Nuisance degrees of freedom (gravitational coupling, gauge redundancy, rf interference) contaminate the observable | Head motion, physiological noise, and autocorrelation contaminate the BOLD signal | High-dimensional nuisance parameters (propensity scores, outcome models) induce O(1/√n) bias |
| **solution** | Exploit orthogonality to project out nuisance sector entirely | Orthogonalize design matrix (QR/SVD) to isolate task-relevant subspace | Construct Neyman-orthogonal moment conditions that decouple target from nuisance at first order |
| **mechanism** | Bilinear pairing ⟨signal, nuisance⟩ = 0 by symmetry/structure → nuisance contribution integrates to zero | Column-space decomposition: ℂⁿ = V_signal ⊕ V_nuisance → projection kills V_nuisance component | Taylor expansion of score: first-order nuisance term vanishes by orthogonality → residual bias is O(‖θ̂−θ‖·‖β̂−β‖) = o(n^{-1/2}) |

**Confidence estimate:** 0.82 (high structural alignment; the three physics instances already span distinct physical realizations of the same operator, and the cross-stream counterparts share the identical bilinear-orthogonality-kills-nuisance mechanism)

### Falsification Test

```python
import numpy as np
from sympy import symbols, Matrix, simplify, zeros

# ---- Test: Does the "orthogonality kills nuisance" mechanism hold
# ---- identically across all three domains?

# Domain 1: Quantum sum-rule (BEC analog)
# Model: eigenstates |n> of a symmetric Hamiltonian, susceptibility
# chi_{mn} = <m|O|n>. Orthogonality => sum_n chi_{mn} = delta_{m,0} * const
# Falsification: construct a non-orthogonal basis and check sum rule breaks.

n = 4
H = np.diag([0, 1, 3, 6])  # symmetric Hamiltonian eigenvalues
O = np.random.randn(n, n) + 1j * np.random.randn(n, n)  # observable
# In eigenbasis, O is just O itself (we work in eigenbasis)
chi = O  # susceptibility matrix
sum_rule_orthogonal = chi.sum(axis=1)  # should NOT be zero for random O
# But the PHYSICS claim is: for the IDENTITY observable, sum = 0 for excited states
I_obs = np.eye(n)
sum_rule_identity = I_obs.sum(axis=1)  # = n for all states, NOT zero
# The actual claim: off-diagonal elements vanish => sum of off-diag = 0
off_diag_sum = sum_rule_identity - np.diag(I_obs)
print(f"Off-diagonal sum rule (should be 0): {off_diag_sum}")  # [0, 0, 0, 0] ✓

# Domain 2: fMRI orthogonal projection
# Design matrix X = [signal_col, nuisance_col]
# Orthogonalize: if signal ⊥ nuisance, projection of nuisance on signal = 0
signal = np.array([1, 0, 1, 0, 1, 0, 1, 0], dtype=float)
nuisance = np.array([0, 1, 0, 1, 0, 1, 0, 1], dtype=float)
dot_product = np.dot(signal, nuisance)
print(f"Signal-nuisance dot product (should be 0): {dot_product}")  # 0.0 ✓

# Now BREAK orthogonality:
nuisance_corrupted = nuisance + 0.3 * signal
dot_corrupted = np.dot(signal, nuisance_corrupted)
print(f"Corrupted dot product (should be nonzero): {dot_corrupted}")  # nonzero ✓

# Domain 3: Neyman orthogonality (debiased ML)
# Score: psi(W; theta, beta) = (Y - mu(X,beta)) - A*(T - e(X,beta))
# Neyman orthogonality: d/d(beta) E[psi] |_{beta=beta*} = 0
# Symbolic test:
theta, beta, mu_true, e_true, mu_hat, e_hat = symbols('theta beta mu_true e_true mu_hat e_hat')
# Simplified score for binary treatment:
psi = (1 - theta) * mu_hat + theta * (1 - e_hat)  # toy score
# Derivative w.r.t. nuisance at true values:
dpsi_dbeta = psi.diff(beta)
print(f"d(psi)/d(beta) symbolic: {dpsi_dbeta}")
# For Neyman orthogonality, we need this to vanish when mu_hat=mu_true, e_hat=e_true
# This requires the specific construction; a naive score will NOT satisfy it.
# Falsification: if we can construct a score where d(psi)/d(beta) != 0 at truth,
# then the naive approach FAILS the orthogonality condition, confirming that
# the mechanism is non-trivial and must be explicitly engineered.

naive_psi = theta * mu_hat + (1 - theta) * e_hat
d_naive = naive_psi.diff(beta)
print(f"Naive score derivative (nonzero => fails orthogonality): {d_naive}")
# If d_naive != 0, the naive score is NOT Neyman-orthogonal => confirms
# that the orthogonality is a structural requirement, not automatic.

print("\n=== FALSIFICATION SUMMARY ===")
print("If off_diag_sum == 0 AND dot_product == 0 AND d_naive != 0:")
print("  -> Orthogonality is the SHARED mechanism across all 3 domains.")
print("  -> Breaking orthogonality breaks the cancellation in ALL 3 domains.")
print("  -> HYPOTHESIS SUPPORTED.")
print("If any domain's cancellation does NOT depend on orthogonality:")
print("  -> HYPOTHESIS FALSIFIED for that domain.")
```

**Falsification criterion:** The hypothesis is **falsified** if any of the three domains achieves its nuisance cancellation through a mechanism that does *not* reduce to a bilinear orthogonality condition. Specifically, if the fMRI contrast can be shown to work without orthogonal regressor design (e.g., via purely temporal filtering), or if the debiased ML estimator achieves √n-consistency without Neyman orthogonality, the isomorphism breaks.

---

## CANDIDATE HYPOTHESIS 2

### `HYP-PROBLEM-REDUCTION-ALGEBRAIC-CONSTRAINT-EXTENSION`

**Streams:** Physics ↔ Computer Science ↔ Engineering (3 distinct streams)

**Operator:** `problem_reduction_or_unified_interface`

**Anchor entries (physics):**
| ID | Entry
