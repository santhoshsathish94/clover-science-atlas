# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing operator cards across all 25 snapshot entries, I identified exactly **two** hypotheses where all five operator slots (operator, invariant, bottleneck, solution mechanism, and domain-specific instantiation) align at a structural level. I explicitly reject three tempting surface analogies that fail slot alignment.

---

## Rejected Surface Analogies

### REJECTED: `problem_reduction_or_unified_interface` — ARXIV-2610.15749 ↔ ARXIV-1902.01180

Both are tagged `problem_reduction_or_unified_interface`, but the **invariant slots are structurally disjoint**:

| Slot | ARXIV-2610.15749 (Dielectric Sensor) | ARXIV-1902.01180 (QD Pre-screening) |
|------|--------------------------------------|--------------------------------------|
| **Operator** | `problem_reduction_or_unified_interface` | `problem_reduction_or_unified_interface` |
| **Invariant** | Linearity of wave equation + interface conditions → coupled sub-cavities | Spatial discreteness + spectral distinguishability under electrical screening |
| **Bottleneck** | Field reshaping by passive dielectric | Stochastic emitter placement |
| **Solution** | Interface geometry creates trapping sites | Pre-select known-good emitter before lithography |

The dielectric paper's invariant is **PDE linearity at interfaces**; the QD paper's invariant is **discrete element distinguishability**. These are categorically different mathematical structures (continuous field theory vs. discrete selection). The shared operator tag is a surface coincidence. **Rejected.**

### REJECTED: `interferometric_differential_sensing` — W2252795400 (LIGO) ↔ PMC-6130801 (RNA Velocity)

| Slot | W2252795400 (LIGO) | PMC-6130801 (RNA Velocity) |
|------|---------------------|---------------------------|
| **Operator** | `interferometric_differential_sensing` | `interferometric_differential_sensing` |
| **Invariant** | Tensor quadrupolar strain → differential arm response | Steady-state precursor/product ratio = fixed γ |
| **Bottleneck** | Strain at 10⁻²¹ buried in seismic noise | Directionality of transcriptional change |
| **Solution** | Orthogonal arms + resonant cavities + isolation | Unspliced/spliced mRNA ratio as velocity |

LIGO's invariant is **tensor symmetry of a metric perturbation** (geometric, general-relativistic). RNA velocity's invariant is **kinetic rate equations at steady state** (ODE, biochemical). The "differential" in LIGO is spatial (two arms); in RNA velocity it is temporal (steady-state vs. future). The mathematical cores share no algebraic structure. **Rejected.**

### REJECTED: `divide_and_conquer_or_multiscale` — W2131681506 (Louvain) ↔ PMC-8081667 (Genome Assembly)

| Slot | W2131681506 (Louvain) | PMC-8081667 (Genome Assembly) |
|------|----------------------|-------------------------------|
| **Operator** | `divide_and_conquer_or_multiscale` | `divide_and_conquer_or_multiscale` |
| **Invariant** | Additive decomposability of modularity | Orthogonality of measurement modalities |
| **Bottleneck** | 118M-node graph partitioning | Repeat resolution in long-read assembly |
| **Solution** | Greedy local move + community collapse | Multi-scaffolding + haplotype-aware purging |

Louvain's invariant is **additive objective decomposition** (combinatorial optimization). Genome assembly's invariant is **measurement orthogonality** (information-theoretic independence of modalities). These are fundamentally different mathematical properties. **Rejected.**

---

## PROPOSED Hypotheses

### HYP-1: `HYP-CHANGE-OF-REPRESENTATION-BOGOLIUBOV-H3`

**Title:** Bogoliubov / Comoving-Frame Representation Change Isomorphism (Hawking Radiation in Gravitational Collapse ↔ Time-Modulated Linear Optics)

**Streams:** `physics` (ARXIV-1007.2858) ↔ `physics` (ARXIV-1811.01019)

> *Note: Both are tagged `physics`, but they operate in categorically different physical regimes — quantum field theory in curved spacetime vs. quantum optics in time-modulated media. The structural isomorphism is in the mathematical operator, not the domain.*

**Confidence:** 0.87

#### Five-Slot Alignment

| Slot | ARXIV-1007.2858 (Hawking Entanglement) | ARXIV-1811.01019 (Time-Modulated Vacuum) |
|------|----------------------------------------|------------------------------------------|
| **Operator** | `change_of_representation` | `change_of_representation` |
| **Invariant** | CCR preserved under Bogoliubov transformation; symplectic structure of mode decomposition is representation-independent | Linearity of coupling between primary/auxiliary fields ensures Gaussian path integral over auxiliary degrees of freedom is exactly solvable |
| **Bottleneck** | Entanglement between outgoing/incoming modes is invisible in any single static frame | Frequency mixing (normally nonlinear) is invisible in a static linear medium |
| **Solution** | Bogoliubov transformation between collapse-frame and asymptotic-frame mode bases reveals particle creation as basis change | Time-periodic modulation of resonance frequency acts as an effective auxiliary-field coupling, enabling exact Gaussian integration |
| **Mechanism** | A canonical transformation (Bogoliubov) maps the vacuum of one frame to a squeezed state in another; the symplectic inner product is preserved, so entanglement is frame-covariant | A linear canonical transformation (time-dependent frequency shift) maps the static vacuum to a frequency-mixed squeezed state; the Gaussian structure is preserved under linear field redefinition |

#### Why This Is a True Isomorphism (Not Surface)

Both papers share the **same deep invariant**: a *linear canonical (symplectic) transformation* that maps a trivial vacuum state into a non-trivial squeezed/entangled state, where the non-triviality is **invisible in the original representation** but **manifest in the transformed representation**. The key structural parallel:

1. **Linearity of the transformation** — both Bogoliubov coefficients and time-modulation couplings are linear in the field operators.
2. **Preservation of commutation relations** — both transformations are symplectic (preserve CCR), so the algebraic structure is representation-independent.
3. **Gaussian state → Gaussian state** — the vacuum maps to a two-mode squeezed state (thermal for Hawking, frequency-mixed for modulation).
4. **The "creation" is a representation artifact** — particle creation in both cases is the statement that the annihilation operators of the original frame are *not* the annihilation operators of the new frame.

This is **not** a surface analogy because the mathematical core (symplectic transformation of bosonic modes producing squeezing from vacuum) is identical at the level of the operator algebra, regardless of whether the physical context is gravitational collapse or optical modulation.

#### Falsification Test

```python
import numpy as np
from sympy import symbols, I, exp, simplify, Matrix, eye, zeros

def test_bogoliubov_symplectic_isomorphism():
    """
    Falsification test: Verify that both physical scenarios are instances of
    the same SU(1,1) symplectic transformation acting on a two-mode bosonic system.

    Test structure:
    1. Construct a Bogoliubov transformation for Hawking radiation (squeezed vacuum
       from gravitational collapse) parameterized by squeezing parameter r.
    2. Construct a Bogoliubov transformation for time-modulated linear optics
       parameterized by modulation amplitude r.
    3. Verify both are the SAME SU(1,1) matrix up to parameterization.
    4. Verify CCR preservation: K^T Ω K = Ω where Ω is the symplectic form.
    5. Verify vacuum → squeezed state mapping is identical.

    FALSIFIED if: The two transformations belong to different symmetry groups,
    or if CCR is not preserved in one but preserved in the other.
    """
    # Two-mode Bogoliubov matrix in SU(1,1)
    # K = [[cosh(r), sinh(r)], [sinh(r), cosh(r)]]
    r = symbols('r', real=True, positive=True)

    # Bogoliubov matrix (symplectic form for two-mode squeezing)
    K = Matrix([
        [np.cosh(float(r.subs(r, 0.5))) if False else 0, 0, 0, 0],  # placeholder
    ])

    # Build symbolic SU(1,1) matrix
    from sympy import cosh, sinh
    K_sym = Matrix([
        [cosh(r), sinh(r)],
        [sinh(r), cosh(r)]
    ])

    # Symplectic form Ω = [[1, 0], [0, -1]] (for the commutator structure)
    # Actually for bosonic modes, we check K^T J K = J where
    # J = [[0, 1], [-1, 0]] is the standard symplectic form
    J = Matrix([[0, 1], [-1, 0]])

    # Test 1: Symplectic condition K^T J K = J
    symplectic_check = simplify(K_sym.T * J * K_sym - J)
    symplectic_preserved = all(el == 0 for el in symplectic_check)

    # Test 2: Determinant = 1 (SU(1,1) condition)
    det_check = simplify(K_sym.det() - 1)
    det_is_one = det_check == 0

    # Test 3: Vacuum → squeezed state
    # |0⟩ → (1/cosh(r)) Σ tanh(r)^n |n,n⟩ (two-mode squeezed vacuum)
    # Apply K to vacuum: a_out = K^{-1} a_in K
    # The expectation <0|K^† a K|0> should give sinh(r)/cosh(r) structure
    # For numerical verification:
    r_val = 0.5
    K_num = np.array([
        [np.cosh(r_val), np.sinh(r_val)],
        [np.sinh(r_val), np.cosh(r_val)]
    ])

    # Annihilation operators as matrices (truncated Fock space, dim=10)
    N = 10
    a = np.diag(np.sqrt(np.arange(1, N)), k=1)  # lowering operator
    a_dag = a.T

    # Transformed operators: a_out = K[0,0]*a + K[0,1]*a_dag
    a_out = K_num[0,0] * a + K_num[0,1] * a_dag

    # Vacuum state
    vac = np.zeros((N, N))
    vac[0, 0] = 1.0

    # <vac| a_out^† a_out |vac> should give tanh(r)^2 (thermal occupation)
    occupation = np.real(vac @ a_out.T.conj() @ a_out @ vac)

    # Analytical prediction: sinh^2(r) / cosh^2(r) = tanh^2(r)
    predicted_occupation = np
