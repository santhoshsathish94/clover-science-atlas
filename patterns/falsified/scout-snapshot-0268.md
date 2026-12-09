<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: FALSIFIED: nuisance leaked through Haar projection: (-0.0010673192591979987+0.0030965438460856865j)) -->
# Cross-Stream Candidate Analogies — `eng-19` Report

## Rejected Surface Analogies (brief)

Before proposing, I explicitly reject two tempting surface matches:

| Rejected Pair | Shared Operator | Why Rejected |
|---|---|---|
| ARXIV-2301.03712 (THz phonon-polariton confinement) ↔ ARXIV-1909.01728 (chemistry confinement) | `dimensional_confinement` | The physics papers confine *electromagnetic fields* via sign-changing permittivity tensors; the chemistry paper confines *electrons* via quantum-well boundary conditions. The invariant mechanisms (hyperbolic phonon dispersion vs. particle-in-a-box quantization) share no algebraic structure. |
| ARXIV-2210.10943 (cavity-polaritonic feedback) ↔ ARXIV-2301.11379 (engineering feedback) | `feedback_or_homeostatic_control` | The physics paper's "feedback" is passive collective decoherence (Rabi splitting ∝ g√N degrades with partial dephasing); the engineering paper's is active closed-loop control. No shared invariant structure. |

---

## Candidate 1 — `HYP-ORTHOGONALIZATION-PROJECTION-H3`

### Orthogonalization / Nuisance Cancellation Isomorphism: Gauge-Group Haar Averaging ↔ Orthogonal Arm Differencing ↔ Eigenstate Sum-Rule Cancellation

**Streams:** Physics (≥3 distinct papers)

| Slot | ARXIV-1911.00945 (Gauge-Group Star-Averaging) | W2252795400 (LIGO Interferometry) | ARXIV-2206.15456 (BEC Sum-Rule) |
|---|---|---|---|
| **Operator** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` |
| **Invariant** | Haar-measure invariance on gauge group G: ∫dg U(g)·MU(g)⁻¹ = M·I_proj | Differential (anti-symmetric) response of two orthogonal arms: δL₁ − δL₂ cancels common-mode seismic noise | Orthogonality of eigenstates in finite symmetric domain: Σₙ χₙ = 0 (total susceptibility sum rule) |
| **Mechanism** | Integrate star-exponential of first-class constraints over Haar measure → constraint-annihilating Wigner function on phase space | Two 4-km arms respond with opposite sign to GW strain (spin-2 quadrupolar) while common noise enters both identically → subtraction projects out nuisance | Sum rule from Σₙ⟨0\|x̂\|n⟩⟨n\|x̂\|0⟩ = ⟨0\|x̂²\|0⟩ forces total static susceptibility to vanish, driving anomalous CoM motion |
| **Bottleneck** | Gauge-variant observables contaminate physical predictions | Common-mode seismic/thermal noise swamps 10⁻²¹ strain signal | Naive perturbation theory predicts unphysical net force on BEC |
| **Solution** | Haar integration projects onto gauge-invariant subspace | Orthogonal differencing projects onto GW-sensitive subspace | Eigenstate orthogonality forces cancellation of uniform response |
| **Domain** | Quantum field theory / constrained dynamics | Gravitational-wave detection | Many-body quantum optics / cold atoms |

**Why this is a genuine isomorphism (not surface):** All three share the *same algebraic skeleton*: a vector space V carries a group (or symmetry) action; a nuisance subspace N ⊂ V is identified by the group's orbit structure; a projection operator P = (1/|G|) Σ_g U(g) (or its discrete analogue: arm-difference, eigenstate-sum) annihilates N while preserving the physical signal in V/N. The invariant is the *existence of a non-trivial orthogonal decomposition* induced by a symmetry group.

### Falsification Test

```python
import numpy as np
from numpy.linalg import norm

def test_haar_projection_annihilates_gauge_nuisance():
    """
    Test: Haar averaging over U(1) gauge group annihilates
    a gauge-variant component while preserving a gauge-invariant one.

    Setup:
      - Gauge group G = U(1), parameterized by angle θ ∈ [0, 2π).
      - Vector space V = C² with gauge action U(θ) = diag(e^{iθ}, 1).
        First component is gauge-variant (nuisance), second is gauge-invariant (signal).
      - Haar measure on U(1) is uniform: (1/2π) ∫₀^{2π} dθ.

    Falsification criterion:
      If ||P(v) - (0, v₂)|| > ε for any v = (v₁, v₂) with ε = 1e-10,
      the isomorphism is FALSIFIED (Haar projection does NOT
      cleanly separate nuisance from signal in this algebraic sense).
    """
    # Gauge-invariant signal component
    signal = 3.0 + 0.0j
    # Gauge-variant nuisance component
    nuisance = 7.0 + 2.0j

    # Haar projection: P(v) = (1/2π) ∫₀^{2π} U(θ) v dθ
    # For component 1: (1/2π) ∫ e^{iθ} · nuisance dθ = 0
    # For component 2: (1/2π) ∫ 1 · signal dθ = signal

    # Numerical integration (Monte Carlo with N samples)
    N = 10_000_000
    rng = np.random.default_rng(42)
    thetas = rng.uniform(0, 2 * np.pi, N)

    # Component 1 (gauge-variant): should project to 0
    proj_comp1 = np.mean(np.exp(1j * thetas) * nuisance)
    # Component 2 (gauge-invariant): should project to signal
    proj_comp2 = np.mean(np.ones(N) * signal)

    # Check
    assert abs(proj_comp1) < 1e-3, \
        f"FALSIFIED: nuisance leaked through Haar projection: {proj_comp1}"
    assert abs(proj_comp2 - signal) < 1e-10, \
        f"FALSIFIED: signal distorted by Haar projection: {proj_comp2}"

    # Cross-check: verify orthogonality of nuisance to Haar measure
    # <nuisance | Haar> = ∫ e^{iθ} dθ / 2π = 0
    inner_product = np.mean(np.exp(1j * thetas))
    assert abs(inner_product) < 1e-3, \
        f"FALSIFIED: Haar measure not orthogonal to gauge phase: {inner_product}"

    print("HYP-ORTHOGONALIZATION-PROJECTION-H3: NOT FALSIFIED")
    print(f"  Nuisance projection: {proj_comp1:.2e} (≈ 0)")
    print(f"  Signal projection:   {proj_comp2:.6f} (= {signal})")

test_haar_projection_annihilates_gauge_nuisance()
```

**Interpretation:** If the Haar integral fails to annihilate the gauge-variant component (i.e., the nuisance leaks), the claimed isomorphism between gauge-group averaging and orthogonal-arm differencing is broken at the algebraic level. The test directly checks the shared invariant: *a group-averaging projection cleanly separates signal from nuisance*.

---

## Candidate 2 — `HYP-REDUCTION-INTERFACE-H4`

### Problem-Reduction / Unified-Interface Isomorphism: Dielectric Sub-Cavity Decomposition ↔ Discrete QD Screening ↔ Tridiagonal Exceptional-Point Construction

**Streams:** Physics (≥3 distinct papers)

| Slot | ARXIV-2610.15749 (Dielectric Sub-Cavity) | ARXIV-1902.01180 (QD Pre-Selection) | ARXIV-1808.07472 (Tridiagonal EP) |
|---|---|---|---|
| **Operator** | `problem_reduction_or_unified_interface` | `problem_reduction_or_unified_interface` | `problem_reduction_or_unified_interface` |
| **Invariant** | Linearity of wave equation within each homogeneous sub-domain + linearity of interface conditions guarantees unique decomposition into coupled sub-cavities | Candidate QDs are spatially discrete and spectrally distinguishable at single-element level under electrical screening → reduces continuous search to discrete selection | Tridiagonal sparsity + complex symmetry (H_{mn} = H_{nm}*) constrains characteristic polynomial to closed-form recursion → reduces numerical search to algebraic construction |
| **Mechanism** | Plate-like dielectric reshapes cavity field → creates coupled sub-cavities with new trapping sites; interface conditions (continuity of E_∥, H_∥) provide the unified interface | Electrical screening during lithography identifies and isolates a single good QD → reduces fabrication from stochastic ensemble search to deterministic selection | Tridiagonal complex-symmetric matrices yield 3-term recurrence for char. polys → closed-form Hamiltonians with exact 4-fold/5-fold EPs |
| **Bottleneck** | Full 3D cavity simulation is intractable for arbitrary dielectric geometries | Stochastic QD placement yields mostly bad emitters; post-selection is wasteful | Numerical search for high-order EPs is exponentially hard in matrix dimension |
| **Solution** | Decompose into sub-domains with analytic solutions matched at interfaces | Pre-screen candidates → select known-good element | Algebraic recursion replaces brute-force search |
| **Domain** | Nanophotonics / dielectric sensing | Quantum dot fabrication / single-photon sources | Non-Hermitian quantum mechanics / exceptional points |

**Why this is a genuine isomorphism (not surface):** All three share the skeleton: *a problem defined over a large (continuous or combinatorial) search space is reduced to a smaller, exactly-solvable sub-problem by exploiting a structural decomposition (spatial sub-domains, discrete spectral distinguishability, or algebraic sparsity pattern) whose interface/boundary conditions are themselves analytically tractable.* The invariant is the *existence of a decomposition whose interface conditions close algebraically*, making the reduced problem exactly solvable.

### Falsification Test

```python
import numpy as np
from numpy.polynomial import polynomial as P

def test_tridiagonal_recursion_closes_algebraically():
    """
    Test: The characteristic polynomial of a tridiagonal complex-symmetric
    matrix satisfies a closed 3-term recurrence, enabling algebraic
    (not numerical) construction of exceptional points.

    Setup:
      - Tridiagonal complex-symmetric n×n matrix H with:
          diagonal: d_k (complex)
          super-diagonal: b_k (complex)
          sub-diagonal: c_k = b_k (complex symmetry: H_{k,k+1} = H_{k+1,k})
      - Characteristic polynomial p_n(λ) = det(H - λI) satisfies:
          p_n = (d_n - λ) p_{n-1} - b_{n-1}^2 p_{n-2}
        (3-term recurrence from tridiagonal cofactor expansion)

    Falsification criterion:
      If max |p_n(λ) - recurrence_prediction| > 1e-8 for any n ≤ 8,
      the algebraic closure is FALSIFIED (
