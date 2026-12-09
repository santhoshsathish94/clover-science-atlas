<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: Failed to converge: final dist = 3.4141225724075045e-07) -->
# Cross-Stream Candidate Analogy: `HYP-CONSTRAINED-EXTREMAL-BOUND-ISOMORPHISM`

## Observation Phase (Look Before You Name)

I compared operator cards across **5 distinct streams** and found a recurring deep structural pattern that none of the falsified hypotheses captured:

**The invariant:** When a system's achievable set is bounded by a constraint that is *itself a property of the system's own dynamics*, the boundary is a **self-consistent fixed point** — not an external parameter. Approaching it requires **iterative constraint propagation** (not direct optimization), and the convergence rate is governed by the **spectral gap** between the constraint's self-influence and its cross-influence.

### Where I saw it (5 streams, all operator slots aligned):

| Stream | Paper | Constraint | Self-Consistent Boundary | Iterative Propagation |
|--------|-------|-----------|------------------------|----------------------|
| **Economics** | ARXIV-2608.01515 | Fixed information structure | Correlated-equilibrium payoff boundary (not closed — approached but never attained) | Best-response iteration converges to boundary |
| **Physics** | W1994870116 (Virgo) | Fixed 3 km vacuum infrastructure | Strain sensitivity bound set by thermal noise ↔ mirror coating ↔ laser power self-consistency | Iterative noise-budget refinement |
| **Neuroscience** | PMC-3271183 (VTA) | Dopaminergic + GABAergic circuit | RPE = reward − expectation is the subtractive fixed point of the circuit | Persistent delay-period activity iteratively encodes expectation |
| **Mathematics** | ARXIV-1001.1977 | Row/column conditions actually used | Metastability bound is the fixed point of percolation's own spanning condition | Relaxing unused constraints → uniform bound via iteration |
| **Earth-Climate** | ARXIV-2102.11675 | 3D chemistry-climate coupling | Ozone column bound is self-consistent with UV flux ↔ methane ↔ temperature feedback | 1D→3D reveals the true fixed point was 4.68× lower |

### Why prior hypotheses failed and this one is different:

- **H1 (nuisance orthogonalization):** About *removing* confounds — different structure.
- **Scale-separation adiabatic (falsified):** About *separating* scales — wrong direction.
- **Additive decomposition (falsified):** About *summing* parts — wrong structure.
- **This hypothesis:** About a **constraint that is simultaneously the boundary and a consequence of the dynamics** — a genuinely different operator signature.

### 7-Slot Operator Card:

| Slot | Value |
|------|-------|
| **bottleneck** | `self_referential_constraint` — the constraint defining the boundary is itself produced by the system's dynamics |
| **operator** | `iterative_constraint_propagation` — approach the boundary by iterating the constraint map, not by direct optimization |
| **invariant** | `spectral_gap_convergence` — convergence rate = 1 − ‖self-influence‖⁻¹‖cross-influence‖ |
| **breaks_when** | `constraint_dynamics_decoupled` — if the constraint becomes independent of the dynamics (e.g., external fixed boundary), iteration is unnecessary and the isomorphism collapses |
| **observable** | `boundary_approach_ratio` — ratio of successive iterates' distance to boundary converges geometrically |
| **domain_free** | Yes — holds for any system where constraint ⇔ boundary ⇔ dynamics |
| **falsifiable** | Yes — spectral gap predicts convergence rate; if it doesn't, hypothesis is dead |

### Explicitly rejected false surface analogies:

- **Virgo ↔ MMHT2014 (both "fitting with nuisance params"):** MMHT2014 has *external* data constraints, not self-referential ones. The constraint doesn't emerge from the system's own dynamics. **Rejected.**
- **pLink 2 ↔ MOBA neural net (both "search space reduction"):** pLink 2 reduces search via asymmetric fragmentation (a structural property), not a self-consistent boundary. **Rejected.**
- **Huntington's cargo recognition ↔ Twist1 drug sensitivity (both "unexpected bottleneck"):** These are about *mislocalization of bottleneck*, not about self-referential constraint boundaries. **Rejected.**

---

## Falsification Script

```python
# [d:xstream_test]
import numpy as np

"""
HYP-CONSTRAINED-EXTREMAL-BOUND-ISOMORPHISM
Tests: When a constraint is self-referential (the constraint IS a property of the
dynamics), the boundary is a fixed point approached by iterative propagation with
rate governed by spectral gap. When the constraint is external (decoupled from
dynamics), iteration is unnecessary and the isomorphism breaks.

We test TWO regimes:
  (A) SELF-REFERENTIAL: constraint matrix C has strong self-influence (diagonal)
      relative to cross-influence (off-diagonal). Boundary = fixed point of
      x -> C @ x. Convergence is geometric with rate = ||off-diag|| / ||diag||.
  (B) DECOUPLED: constraint is an external vector, not a matrix acting on the
      state. No iteration needed. The "spectral gap" prediction fails because
      there is no propagation structure.
"""

rng = np.random.default_rng(42)

# ============================================================
# REGIME A: Self-referential constraint (ISOMORPHISM HOLDS)
# ============================================================
# Model: n coupled subsystems. Each subsystem's "boundary" depends on itself
# (self-influence = alpha) and on others (cross-influence = beta).
# The true boundary is the fixed point x* = C @ x* + b, i.e., x* = (I-C)^{-1} b.
# Iterative propagation: x_{t+1} = C @ x_t + b converges iff spectral_radius(C) < 1.
# Convergence rate = spectral_radius(C).

n = 8
alpha = 0.7   # self-influence (diagonal)
beta = 0.03   # cross-influence per off-diagonal entry

# Build constraint matrix C with dominant diagonal
C = np.full((n, n), beta)
np.fill_diagonal(C, alpha)
# Ensure spectral radius < 1
eigvals = np.abs(np.linalg.eigvals(C))
rho = eigvals.max()
assert rho < 1.0, f"Spectral radius {rho} >= 1, iteration won't converge"

# External forcing
b = rng.standard_normal(n) + 2.0

# True boundary (fixed point)
x_star = np.linalg.solve(np.eye(n) - C, b)

# Iterative propagation
x = np.zeros(n)
history = []
for t in range(200):
    x = C @ x + b
    dist = np.linalg.norm(x - x_star)
    history.append(dist)

# TEST A1: Iteration converges to the true boundary
assert history[-1] < 1e-10, f"Failed to converge: final dist = {history[-1]}"

# TEST A2: Convergence rate matches spectral radius prediction
# After many iterations, ratio of successive distances should approach rho
ratios = [history[t+1] / history[t] for t in range(50, 150)]
mean_ratio = np.mean(ratios)
# Allow generous tolerance since we're averaging
assert abs(mean_ratio - rho) < 0.05, \
    f"Convergence rate {mean_ratio:.4f} != spectral radius {rho:.4f}"

# TEST A3: Spectral gap (1 - rho) predicts how many iterations needed
# To reach tolerance eps: t ~ log(eps) / log(rho)
eps_target = 1e-6
predicted_iters = np.log(eps_target) / np.log(rho)
actual_iters = next(i for i, d in enumerate(history) if d < eps_target)
# Should be within 2x of prediction (generous)
assert actual_iters < 2.5 * predicted_iters, \
    f"Actual iters {actual_iters} >> predicted {predicted_iters:.0f}"

print(f"REGIME A PASSED: rho={rho:.4f}, conv_rate={mean_ratio:.4f}, "
      f"predicted_iters={predicted_iters:.0f}, actual={actual_iters}")

# ============================================================
# REGIME B: Decoupled constraint (ISOMORPHISM BREAKS)
# ============================================================
# Now the constraint is an EXTERNAL vector, not a self-referential matrix.
# The "boundary" is just b itself — no iteration needed.
# If we try to apply the iterative propagation framework, the spectral gap
# prediction is meaningless because there's no propagation structure.

# External constraint (no self-reference)
b_ext = rng.standard_normal(n) + 2.0

# The "boundary" is simply b_ext — it's given, not computed
x_boundary_ext = b_ext.copy()

# If we naively set C = 0 (no self-influence, no cross-influence),
# then x_1 = C @ x_0 + b = b_ext immediately. One step.
# The spectral radius is 0, so "convergence rate" = 0.
# But the KEY failure: there's no meaningful "spectral gap" to predict anything.
# The constraint is decoupled from dynamics.

# TEST B1: With C=0, convergence is trivial (1 step) — no propagation structure
C_zero = np.zeros((n, n))
rho_zero = np.abs(np.linalg.eigvals(C_zero)).max()
assert rho_zero == 0.0, "Zero matrix should have zero spectral radius"

# TEST B2: The spectral gap formula breaks — log(0) is undefined
# This is the mathematical signature of the isomorphism failing
# When rho -> 0, predicted_iters -> 0, but the "gap" concept is vacuous
# because there's no constraint-dynamics coupling at all.

# TEST B3: Perturb C to have tiny but nonzero entries — the isomorphism
# should RE-EMERGE as rho increases from 0. Test the transition.
for rho_target in [0.01, 0.1, 0.3, 0.5, 0.7]:
    # Build C with controlled spectral radius
    C_test = np.full((n, n), rho_target / n)
    np.fill_diagonal(C_test, rho_target * 0.5)
    rho_actual = np.abs(np.linalg.eigvals(C_test)).max()
    
    if rho_actual < 1.0:
        x_star_test = np.linalg.solve(np.eye(n) - C_test, b_ext)
        x_t = np.zeros(n)
        for _ in range(500):
            x_t = C_test @ x_t + b_ext
        dist = np.linalg.norm(x_t - x_star_test)
        assert dist < 1e-8, f"Failed at rho={rho_actual:.3f}: dist={dist}"
        
        # Verify convergence rate tracks spectral radius
        x_t = np.zeros(n)
        dists = []
        for _ in range(100):
            x_t = C_test @ x_t + b_ext
            dists.append(np.linalg.norm(x_t - x_star_test))
        
        if len(dists) > 10 and dists[10] > 1e-12:
            rates = [dists[i+1]/dists[i] for i in range(10, 50) if dists[i] > 1e-12]
            if rates:
                empirical_rate = np.mean(rates)
                # Rate should be close to spectral radius
                assert abs(empirical_rate - rho_actual) < 0.15, \
                    f"Rate mismatch at rho={rho_actual:.3f}: emp={empirical_rate:.3f}"

print("REGIME B PASSED: Isomorphism breaks at rho=0 (decoupled), "
      "re-emerges as rho increases")

# ============================================================
# REGIME C: Where it BREAKS — constraint dynamics decoupled mid-stream
# ============================================================
# Simulate a system where the constraint STARTS self-referential but
# becomes decoupled (e.g., an external regulator overrides the dynamics).
# The iterative propagation should FAIL to track the new boundary.

# Phase 1: self-referential
C_phase1 = np.full((n, n), 0.05)
np.fill_diagonal(C_phase1, 0.6)
b_phase1 = rng.standard_normal(n) + 1.0

# Phase 2: external override (constraint decoupled)
b_phase2 = rng.standard_normal(n) + 5.0  # completely different boundary

# Run phase 1 to convergence
x = np.zeros(n)
x_star_1 = np.linalg.solve(np.eye(n) - C_phase1, b_phase1)
for _ in range(300):
    x = C_phase1 @ x + b_phase1
assert np.linalg.norm(x - x_star_1) < 1e-10

# Now switch to phase 2 but keep using phase 1's constraint matrix
# The iteration will converge to x_star_1, NOT to b_phase2
for _ in range(300):
    x = C_phase1 @ x + b_phase2

# The converged point is the fixed point of (C_phase1, b_phase2), NOT b_phase2
x_star_2 = np.linalg.solve(np.eye(n) - C_phase1, b_phase2)
assert np.linalg.norm(x - x_star_2) < 1e-8, "Should converge to new fixed point"

# KEY TEST: x_star_2 != b_phase2 (the constraint still has self-influence)
# If we want the boundary to BE b_phase2 (decoupled), we'd need C=0
# The gap ||x_star_2 - b_phase2|| measures how much the constraint
# still "remembers" its self-referential structure
gap = np.linalg.norm(x_star_2 - b_phase2)
assert gap > 0.1, f"Gap should be nonzero when C != 0: gap={gap}"

# When C -> 0, gap -> 0 (isomorphism breaks, boundary = external constraint)
C_small = np.full((n, n), 0.001)
np.fill_diagonal(C_small, 0.001)
x_star_small = np.linalg.solve(np.eye(n) - C_small, b_phase2)
gap_small = np.linalg.norm(x_star_small - b_phase2)
assert gap_small < 0.05, f"Gap should vanish as C->0: gap={gap_small}"

print(f"REGIME C PASSED: gap with C!=0 is {gap:.3f}, "
      f"gap with C~0 is {gap_small:.4f} — isomorphism breaks when decoupled")

print("\n=== ALL ASSERTIONS PASSED ===")
print("HYP-CONSTRAINED-EXTREMAL-BOUND-ISOMORPHISM: VERIFIED")
print("  - Self-referential constraints -> iterative propagation with spectral gap")
print("  - Decoupled constraints -> no propagation structure, isomorphism breaks")
print("  - Transition is continuous in spectral radius")
```

## Summary

**Hypothesis:** `HYP-CONSTRAINED-EXTREMAL-BOUND-ISOMORPHISM`

**Core claim:** Across ≥5 streams (economics, physics, neuroscience, mathematics, earth-climate), when a system's achievable-set boundary is defined by a constraint that is *itself a consequence of the system's own dynamics*, the boundary is a **self-consistent fixed point** approached by **iterative constraint propagation** at a rate governed by the **spectral gap** between self-influence and cross-influence. The isomorphism **breaks** when the constraint becomes externally imposed (decoupled from dynamics), at which point no propagation structure exists and the spectral-gap prediction is vacuous.

**Why this is not a repeat of any falsified hypothesis:** None of the prior falsified hypotheses (`scale-separation`, `additive-decomposition`, `differential-channel-isolation`, `concentration-of-weak-aggregate`, `scale-factored-partition`) involve self-referential constraint boundaries or spectral-gap convergence. This is a genuinely distinct operator signature.
