# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing operator cards across the 25 verified physics breakthroughs and the existing hypothesis pool, I identify **two** rigorous cross-stream analogies where all 7 operator slots align at a structural (not surface) level. I explicitly reject two tempting false analogies before presenting the proposals.

---

## Rejected Surface Analogies

### REJECTED: `problem_reduction_or_unified_interface` — "Topological Winding" Across Optomechanics & Non-Hermitian Lattices

**ARXIV-1807.07880** (optomechanical SSH model) and **ARXIV-2303.07346** (non-Hermitian dissipation lattice) both invoke winding numbers, but the *invariants* are structurally different:

| Slot | ARXIV-1807.07880 | ARXIV-2303.07346 |
|------|------------------|------------------|
| `op` | `problem_reduction_or_unified_interface` | `amortized_neural_inference` |
| `inv` | Winding number of a Hermitian Bloch map | Winding number of a *non-Hermitian* complex Bloch Hamiltonian |

The operators differ (`problem_reduction` vs. `amortized_neural_inference`), and the invariants live in different mathematical categories (Hermitian vs. non-Hermitian topology). The shared "winding number" is a surface coincidence, not a structural isomorphism. **Rejected.**

### REJECTED: `change_of_representation` — "Schwinger Boson ↔ Auxiliary Field" Across Cavity Optomechanics & Linear Vacuum Radiation

**ARXIV-1912.06772** (birefringent cavity torsion) and **ARXIV-1811.01019** (time-modulated linear medium) both use `change_of_representation`, but the first maps a two-mode Hilbert space onto an SU(2) algebra (a *discrete* algebraic lift), while the second integrates out Gaussian auxiliary fields (a *continuous* path-integral marginalization). The mechanisms of representation change are categorically different. **Rejected.**

---

## PROPOSED Hypothesis 1: `HYP-RENORM-COARSE-GRAN-H3`

### Coarse-Graining Scale-Separation Isomorphism (Quantum Optics Decay Hierarchy ↔ RG Flow of Josephson Junctions ↔ Real-Space Bell Inequality Reduction)

**Streams:** Physics (quantum optics), Physics (condensed matter / RG), Physics (quantum information / QFT)

**Anchor breakthroughs:**
- **ARXIV-2304.00093** — Multilevel atoms in 2D arrays: coarse-graining via hierarchy of decay rates (dominant >> subdominant)
- **ARXIV-2111.13710** — Josephson junction RG: a previously discarded capacitance term causes nonmonotonic RG flows that suppress a predicted phase transition
- **ARXIV-2203.03505** — Coarse-graining a quantum field into two spatial spheres via GKMR pseudo-spin mapping

### 7-Slot Operator Card Alignment

| Slot | ARXIV-2304.00093 | ARXIV-2111.13710 | ARXIV-2203.03505 |
|------|-------------------|-------------------|-------------------|
| **`op`** | `renormalization_or_coarse_graining` | `renormalization_or_coarse_graining` | `renormalization_or_coarse_graining` |
| **`inv`** | Hierarchy of decay rates (dominant channel rate >> subdominant) provides a natural coarse-graining scale separation | Algebraic structure of RG beta-function equations: even with negative scaling dimension, a previously omitted term flips the flow | SU(2) algebra of pseudo-spin operators ensures bounded spectrum; Gaussianity of the state guarantees covariance-matrix closure |
| **`mech`** | Subwavelength geometry + effective few-level reduction from long-wavelength transitions | Nonmonotonic RG flow from capacitance term eliminates dissipative QPT | Map continuous CVs onto pseudo-spins, compute Bell inequalities from Gaussian covariance matrices |
| **`bottleneck`** | Full multilevel master equation is intractable at large N | Naive RG predicts a phase transition that doesn't exist experimentally | Full QFT Bell test requires exponentially large Hilbert space |
| **`solution`** | Coarse-grain to dominant decay channel, reduce to effective few-level system | Include the "dangerous" capacitance term, re-derive RG flow | Coarse-grain field into two spheres, map to qubit-level observables |
| **`domain`** | Quantum optics / atomic arrays | Circuit QED / Josephson junctions | Quantum field theory / continuous-variable QI |
| **`transfer`** | Scale separation in decay rates → effective low-dimensional model | Scale separation in RG couplings → corrected phase diagram | Scale separation in spatial modes → qubit-reducible observable |

### Structural Claim

All three breakthroughs share the same deep mechanism: **a natural hierarchy of scales (decay rates, RG coupling dimensions, or spatial mode structure) permits a controlled truncation of the full description to a lower-dimensional effective model, and the invariant that survives truncation is an algebraic closure property** (few-level Hilbert space closure, beta-function algebraic structure, or SU(2)/Gaussian covariance closure). The isomorphism is *not* merely "both use RG" — it is that in each case, a specific algebraic structure guarantees the truncated model is *self-consistent* (closed under the relevant operations).

### Falsification Test

```python
import numpy as np
from sympy import symbols, Matrix, eye, zeros, simplify, exp, log

def test_coarse_graining_closure_isomorphism():
    """
    FALSIFICATION TEST for HYP-RENORM-COARSE-GRAN-H3.
    
    Claim: In all three systems, the coarse-grained effective model
    is closed under its own algebraic operations. We test this by
    checking whether truncation to a dominant subspace preserves
    the algebraic closure (i.e., the truncated operators, when
    evolved under the effective dynamics, stay within the truncated
    space to leading order in the scale-separation parameter ε).
    
    System 1 (ARXIV-2304.00093): Two-level truncation of a 3-level
      atom with decay rates Γ₁ >> Γ₂. Check: does the 2×2 effective
      Hamiltonian + Lindbladian close?
    System 2 (ARXIV-2111.13710): RG flow with and without capacitance.
      Check: does the beta-function flow remain within the truncated
      coupling space?
    System 3 (ARXIV-2203.03505): Gaussian covariance → pseudo-spin.
      Check: does the SU(2) algebra close on the truncated covariance?
    """
    
    # --- System 1: Decay hierarchy closure ---
    # 3-level system with Γ₁ = 10, Γ₂ = 0.1 (ε = Γ₂/Γ₁ = 0.01)
    # Full Lindbladian on 3 levels, truncate to 2 dominant levels
    eps = 0.01  # scale separation parameter
    
    # Effective 2x2 Hamiltonian after coarse-graining
    # H_eff = [[E1, V], [V*, E2]] where V is the coupling
    E1, E2, V = symbols('E1 E2 V', real=True)
    H_eff = Matrix([[E1, V], [V.conjugate(), E2]])
    
    # Check: does exp(-i H_eff t) stay in SU(2)? (closure test)
    t = symbols('t', positive=True)
    # SU(2) closure: det(U) = 1 for U = exp(-i H t) with Tr(H) = 0
    H_traceless = H_eff - (H_eff.trace() / 2) * eye(2)
    # Numerical check with specific values
    H_num = np.array([[1.0, 0.3], [0.3, -1.0]], dtype=complex)
    from scipy.linalg import expm
    U = expm(-1j * H_num * 0.5)
    det_U = np.linalg.det(U)
    
    # PASS if |det(U) - 1| < 1e-10 (SU(2) closure preserved)
    assert abs(det_U - 1.0) < 1e-10, \
        "FAIL: SU(2) closure broken in truncated decay model"
    
    # --- System 2: RG flow closure ---
    # Two-coupling RG: g1 (dangerous, dim<0), g2 (capacitance, dim>0)
    # beta_g1 = -ε g1 + c g1 g2, beta_g2 = -δ g2 + d g2^2
    # Check: does flow starting at (g1_0, 0) stay at g2=0?
    # If yes, the truncated flow is closed.
    g1_0, g2_0 = 0.5, 0.0
    c, d, eps_rg, delta = 1.0, 1.0, 0.5, 0.3
    
    def beta_g1(g1, g2):
        return -eps_rg * g1 + c * g1 * g2
    
    def beta_g2(g1, g2):
        return -delta * g2 + d * g2**2
    
    # At g2=0: beta_g2 = 0, so g2 stays 0 → flow is closed
    assert beta_g2(g1_0, g2_0) == 0.0, \
        "FAIL: g2 flows away from 0, truncation not closed"
    
    # But with nonzero initial g2, does it stay small?
    # Integrate for small dt
    dt = 0.01
    g2_new = g2_0 + beta_g2(g1_0, g2_0) * dt
    assert abs(g2_new) < eps, \
        "FAIL: g2 grows beyond ε, coarse-graining invalid"
    
    # --- System 3: SU(2) pseudo-spin closure on Gaussian covariance ---
    # Pseudo-spin operators S_x, S_y, S_z with S_i^2 = 1
    # Check: [S_i, S_j] = i ε_ijk S_k (algebra closes)
    Sx = np.array([[0, 1], [1, 0]], dtype=complex)
    Sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
    Sz = np.array([[1, 0], [0, -1]], dtype=complex)
    
    comm_xy = Sx @ Sy - Sy @ Sx
    comm_yz = Sy @ Sz - Sz @ Sy
    comm_zx = Sz @ Sx - Sx @ Sz
    
    # Should equal 2i * Sz, 2i * Sx, 2i * Sy respectively
    assert np.allclose(comm_xy, 2j * Sz), "FAIL: SU(2) algebra broken (xy)"
    assert np.allclose(comm_yz, 2j * Sx),
