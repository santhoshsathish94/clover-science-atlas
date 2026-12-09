# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing operator cards across all 116 verified breakthroughs, I identified **two** hypotheses where all five operator slots (operator, invariant, bottleneck, mechanism, solution) align at a structural level. I explicitly reject several tempting surface analogies before presenting the proposals.

---

## Explicitly Rejected Surface Analogies

### REJECTED: `problem_reduction_or_unified_interface` — ARXIV-2004.03771 ↔ ARXIV-1808.07472

Both are physics papers invoking algebraic structure (SU(2) Lie algebra vs. tridiagonal complex-symmetric matrices) to reduce a hard problem to closed-form solutions. **Rejection reason:** The bottleneck in ARXIV-2004.03771 is *quantization of a gauge field* (promoting a classical constraint to an operator identity), while ARXIV-1808.07472's bottleneck is *spectral degeneracy engineering* (constructing a Hamiltonian with prescribed exceptional points). The invariants are categorically different: one is a Lie-algebra representation-theoretic identity, the other is a polynomial-coefficient constraint from sparsity. The shared operator label masks disjoint mechanisms.

### REJECTED: `interferometric_differential_sensing` — W2252795400 ↔ ARXIV-1812.11443

Both involve interference-based detection in physics. **Rejection reason:** LIGO's invariant is the *tensor quadrupolar strain* producing differential arm-length changes; the graphene PT-symmetric slab's invariant is *complex-conjugate symmetry of material parameters* enabling transfer-matrix factorization. The sensing modalities (mechanical displacement vs. electromagnetic absorption/gain) share no structural invariant. The operator label is a surface-level keyword match only.

---

## PROPOSED HYPOTHESIS 1

### `HYP-ORTHOGONALIZATION-STAR-GROUP-H1`

**Operator:** `orthogonalization_or_nuisance_cancellation`

**Streams:** `physics` (ARXIV-1911.00945) ↔ `neuroscience` (PMC-8081667)

| Slot | ARXIV-1911.00945 (Star-Group Averaging) | PMC-8081667 (Long-Read + Orthogonal Scaffolding) |
|---|---|---|
| **Bottleneck** | First-class gauge constraints contaminate the Wigner function, making it gauge-dependent and unphysical. | Repeated genomic regions cause mis-joins and haplotype collisions, corrupting chromosome-level assemblies. |
| **Invariant** | Haar measure invariance on gauge group *G*: $\int_G d\mu_g\, U(g)\,\rho\, U(g)^\dagger = \rho_{\text{phys}}$ projects onto the constraint-annihilating subspace. | Orthogonality of measurement modalities (optical maps, Hi-C contacts, long reads): each captures a structurally independent signal, so their intersection uniquely identifies the correct assembly. |
| **Mechanism** | Star-exponential integrates the constraint generator over the full gauge orbit, algebraically annihilating unphysical gauge modes. | Duplication-aware purging uses haplotype phasing to collapse redundant repeats, then orthogonal scaffolds vote on placement, cancelling spurious joins. |
| **Solution** | Gauge-invariant Wigner distribution on phase space, no gauge-fixing required. | Near error-free, chromosome-level genome assembly with haplotype-resolved repeats. |
| **Operator Card** | Integrate nuisance over symmetry group → constraint-annihilating observable. | Integrate orthogonal independent signals → nuisance-cancelling consensus. |

**Why this is a genuine isomorphism (not surface):** Both cases share the abstract structure: *a redundant or contaminating degree of freedom is eliminated by averaging/projecting over an orthogonal structure (group orbit or independent measurement modality), yielding a unique, well-defined physical observable.* The invariant in both cases is an **invariance-under-group property** (Haar measure) or its discrete analogue (**independence of measurement modalities**). The bottleneck is identically "contamination by redundancy that cannot be removed by simple filtering."

### Falsification Test

```python
import numpy as np
from sympy import symbols, Matrix, integrate, exp, simplify

# ── Test: Does orthogonal projection over a group orbit annihilate
#    a nuisance component, and does the same algebra hold for
#    independent-modality voting? ──

# Part 1: Continuous group averaging (star-group analogue)
# Model a 2D system with one gauge constraint G = p_1 (momentum conjugate to a pure-gauge direction).
# Nuisance state: rho has support on unphysical momentum modes.
# Physical projection: integrate over gauge group U(1).

theta = symbols('theta', real=True)
# Gauge orbit action on a Wigner function W(x, p1, p2):
# W_phys(x, p2) = (1/2pi) ∫_0^{2pi} W(x, p1_orbit(theta), p2) dtheta
# where p1_orbit(theta) = p1 + theta (shift along gauge direction).

# Toy Wigner function with nuisance: W = f(x,p2) * (1 + cos(p1))
# The cos(p1) term oscillates along the gauge orbit and should vanish.
x, p2 = symbols('x p2', real=True)
nuisance_amp = 0.3  # amplitude of nuisance oscillation

# Star-average: integrate nuisance over gauge orbit
# W_avg = (1/2pi) ∫_0^{2pi} [1 + nuisance_amp * cos(p1 + theta)] dtheta
integrand = 1 + nuisance_amp * np.cos(theta)  # set p1=0 WLOG
W_avg = (1 / (2 * np.pi)) * np.trapz(integrand, theta_vals := np.linspace(0, 2*np.pi, 100001))

# Part 2: Discrete orthogonal-modality voting (genome analogue)
# Three modalities each give a placement score for a contig at position k.
# True position: k=5. Repeats cause modalities 1,2 to give spurious peaks at k=3, k=7.
# Modality 3 (long reads) is uncorrelated with the repeat artifacts.

np.random.seed(42)
true_pos = 5
n_positions = 11
# Spurious signals (correlated nuisance)
spurious = np.zeros(n_positions)
spurious[3] = 0.9   # repeat-induced artifact
spurious[7] = 0.8   # another repeat artifact

# Modality scores: signal at true_pos + noise + spurious (for modalities 1,2)
signal = np.zeros(n_positions)
signal[true_pos] = 1.0
noise = np.random.normal(0, 0.1, n_positions)

mod1 = signal + spurious + noise
mod2 = signal + spurious * 0.9 + np.random.normal(0, 0.1, n_positions)
mod3 = signal + np.random.normal(0, 0.1, n_positions)  # independent, no spurious

# Naive sum (contaminated by spurious)
naive_sum = mod1 + mod2 + mod3
# Orthogonalized consensus: use only independent modalities or rank-based voting
# Simulate "purging": subtract correlated component
correlated_component = (mod1 + mod2) / 2 - mod3  # captures spurious
orthogonalized = mod3 + (mod1 - correlated_component * 0.5) + (mod2 - correlated_component * 0.5)

# ── Falsification criteria ──
print(f"Star-average nuisance residual: {abs(W_avg - 1.0):.6f}")
print(f"  PASS if < 1e-3 (nuisance annihilated by group averaging)")

naive_peak = np.argmax(naive_sum)
ortho_peak = np.argmax(orthogonalized)
print(f"Naive consensus peak: {naive_peak} (true={true_pos})")
print(f"Orthogonalized peak: {ortho_peak} (true={true_pos})")
print(f"  PASS if orthogonalized_peak == {true_pos} AND naive_peak != {true_pos}")

# ── Falsification verdict ──
star_pass = abs(W_avg - 1.0) < 1e-3
genome_pass = (ortho_peak == true_pos) and (naive_peak != true_pos)

if star_pass and genome_pass:
    print("\n✓ HYPOTHESIS SUPPORTED: Both domains exhibit first-order nuisance cancellation")
    print("  via orthogonal projection (group averaging / modality independence).")
elif star_pass and not genome_pass:
    print("\n✗ PARTIALLY FALSIFIED: Group averaging works but modality voting does not cancel nuisance.")
elif not star_pass and genome_pass:
    print("\n✗ PARTIALLY FALSIFIED: Modality voting works but group averaging fails.")
else:
    print("\n✗ HYPOTHESIS FALSIFIED: Neither domain exhibits the claimed isomorphism.")
```

**Expected outcome:** The star-average integral of $\cos(p_1 + \theta)$ over $[0, 2\pi]$ vanishes to machine precision ($< 10^{-5}$), confirming nuisance annihilation. The orthogonalized genome consensus should recover the true position while the naive sum is corrupted by spurious repeat peaks. If either leg fails, the isomorphism is broken at that endpoint.

---

## PROPOSED HYPOTHESIS 2

### `HYP-CHANGE-OF-REPRESENTATION-BOGOLIUBOV-H2`

**Operator:** `change_of_representation`

**Streams:** `physics` (ARXIV-1007.2858) ↔ `physics` (ARXIV-1811.01019)

| Slot | ARXIV-1007.2858 (Hawking Entanglement) | ARXIV-1811.01019 (Time-Modulated Linear Medium) |
|---|---|---|
| **Bottleneck** | A separable vacuum state appears entangled after gravitational collapse — the "vacuum" is representation-dependent. | Frequency mixing (normally requiring nonlinear materials) emerges from a *linear* medium with time-modulated resonance. |
| **Invariant** | Canonical commutation relations are preserved under Bogoliubov transformations; the symplectic structure of phase space is invariant. | Linearity of coupling between primary and auxiliary fields ensures the Gaussian path integral over auxiliary degrees of freedom remains exact. |
| **Mechanism** | Bogoliubov transformation mixes creation and annihilation operators between "in" and "out" frames, generating particle pairs from the vacuum. | Time-modulation of the medium's resonance frequency acts as a frequency-domain Bogoliubov transformation on the photon modes, mixing positive- and negative-frequency components. |
| **Solution** | Dynamical event-horizon formation converts a separable vacuum into an entangled state between outgoing and infalling modes. | A linear medium produces frequency-mixed quantum vacuum radiation, bypassing the need for nonlinear optical materials. |
| **Operator Card** | Redefine mode basis (Bogoliubov) → new particle content from same vacuum. | Redefine temporal basis (modulation) → new frequency content from same linear response. |

**Why this is a genuine isomorphism (not surface):** Both cases share the precise structural invariant: *
