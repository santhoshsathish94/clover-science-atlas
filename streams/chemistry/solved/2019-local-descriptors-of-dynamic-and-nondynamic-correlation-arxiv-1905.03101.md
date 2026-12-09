---
schema_version: '2.1'
id: ARXIV-1905.03101
kind: solved_problem
title: Local descriptors of dynamic and nondynamic correlation
year: 2019
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 8a59a9c3f26325aa40ab16b27fffc7b13ff429eb8fcb2efba42f8a58169145f7
one_sentence_insight: Multiplying each natural-orbital contribution to global correlation
  indices by its squared amplitude produces real-space local functions that pinpoint
  where dynamic versus nondynamic correlation dominates.
the_trick: The global dynamic and nondynamic correlation indices are sums over spin-natural
  orbitals, each term weighted by a function of the occupation number. By multiplying
  every per-orbital term by the squared amplitude of its parent natural orbital, the
  sum becomes a spatially resolved function of position r. Integrating these local
  functions over all space recovers the original global scalars exactly, preserving
  both the DC/NDC separation and per-orbital decomposability.
counterfactual: Without the localization step, one is left with single global scalars
  that cannot distinguish whether nondynamic correlation concentrates at a bond-breaking
  site or dynamic correlation spreads along a pi-system. Prior global indices and
  Grimme's finite-temperature DFT measure both lack the mechanism to project orbital-sum
  expressions into real space while retaining the DC/NDC split.
enabling_conditions:
- Access to natural orbitals and their occupation numbers from a correlated wavefunction
  method (FCI, CASSCF, UHF/UNO, DMFT, or fractional-occupancy DFT)
- Occupation numbers must be fractional (non-idempotent density matrix); closed-shell
  HF with integer occupations yields trivially zero indices
- The global indices must be expressible as sums of per-orbital terms so that each
  term can be independently weighted by a spatial density
problem_structure:
  objects: Spin-natural orbitals and their occupation numbers from a correlated electronic
    wavefunction; the two-particle reduced density matrix (2-RDM) decomposed into
    dynamic and nondynamic parts; real-space scalar fields over Cartesian coordinates.
  unknown: Real-space scalar functions I_D(r) and I_ND(r) that spatially resolve the
    dynamic and nondynamic contributions to electron correlation, recovering the global
    indices upon integration.
  constraints: Integration over all space must exactly reproduce the global scalars
    I_D and I_ND. The decomposition must preserve the separation between dynamic and
    nondynamic correlation. The descriptors must be decomposable into individual orbital
    contributions. Only orbitals and occupation numbers are required as input.
  objective: Construct spatially resolved, orbitally decomposable local descriptors
    of dynamic and nondynamic electron correlation that are method-agnostic and integrate
    back to known global indices.
  regime: Electronic structure of molecular systems described by correlated wavefunctions
    with fractional natural-orbital occupations; applicable across FCI, CASSCF, UHF/UNO,
    and density-matrix-based methods.
  invariants: The integral of I_D(r) over all space equals the global I_D; the integral
    of I_ND(r) over all space equals the global I_ND. Fully occupied or empty orbitals
    (n=0 or n=1) contribute zero to both indices, ensuring idempotent densities yield
    vanishing correlation measures.
failed_attempts:
- approach: Global scalar correlation indices (I_T, I_D, I_ND) from 2-RDM decomposition
    by Ramos-Córdoba et al.
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These indices yield a single number for the entire system and cannot
    identify which regions of Cartesian space are dominated by dynamic versus nondynamic
    correlation, making them useless for guiding spatially resolved method selection.
  span: s:006
- approach: Grimme's local NDC measure in finite-temperature DFT using fractional
    occupancies
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Grimme's measure uses fractional occupancies to detect nondynamic
    correlation locally but does not separate dynamic from nondynamic correlation,
    so it cannot distinguish the two regimes in different spatial regions.
  span: s:006
operator_interface:
  requires:
  - A set of orthonormal orbitals with associated occupation numbers in [0, 1] (fractional
    occupations required; idempotent densities yield trivial zero)
  - Each orbital must have a well-defined spatial amplitude function whose squared
    modulus is integrable over the domain
  produces:
  - A pair of non-negative real-space scalar fields whose spatial integrals exactly
    recover the global scalar indices
  - Per-orbital decomposition of each field, enabling attribution of local contributions
    to individual orbitals
  conflicts_with:
  - Closed-shell Hartree-Fock or any idempotent density where all occupations are
    0 or 1 (both indices vanish identically)
  - Systems where the underlying wavefunction quality is insufficient to yield meaningful
    fractional occupation numbers
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'Distribute a sum-of-terms scalar functional into a spatially resolved
    field by weighting each term''s scalar coefficient with its parent basis function''s
    probability density, then recover the original scalar by integrating the field
    over the domain.

    '
  before_state: 'A global scalar index expressed as a sum over discrete modes, where
    each mode carries a scalar weight determined by a function of its occupation parameter
    and a spatial basis function.

    '
  obstacle: 'The scalar index provides a single aggregate number with no spatial resolution;
    there is no mechanism to project a mode-sum expression into a real-space field
    while preserving per-mode attribution and the algebraic decomposition of the original
    sum.

    '
  transformation: 'Multiply each mode''s scalar weight (a function of its occupation
    number) by the squared modulus of its spatial basis function to produce a per-mode
    spatial density; sum these densities to form the local field. Integration of the
    field over the full domain recovers the original global scalar by orthonormality
    of the basis.

    '
  invariant_exploited: 'Orthonormality of the underlying basis functions ensures that
    integrating the squared amplitude of each mode over the domain yields unity, so
    the integral of the constructed field exactly equals the sum of scalar weights,
    preserving the global value.

    '
  cost_paid: 'Requires access to both occupation numbers and spatial orbital amplitudes;
    the resulting fields are basis-set dependent and inherit any approximation error
    in the underlying orbitals.

    '
  preconditions:
  - Occupation numbers must be fractional (strictly in (0,1) for nonzero contribution)
  - Basis functions must be orthonormal and normalizable so that their squared amplitudes
    integrate to unity
  - The global scalar must be expressible as a sum of per-mode terms each depending
    only on that mode's occupation number
  failure_modes:
  - Idempotent densities (all occupations 0 or 1) cause all weights to vanish, yielding
    identically zero fields
  - Non-orthonormal or non-normalized basis functions break the integration-recovery
    identity
  - Poor-quality approximate orbitals produce misleading spatial distributions even
    if the global scalar is approximately correct
sources:
- id: ARXIV-1905.03101
  title: Local descriptors of dynamic and nondynamic correlation
  url: https://arxiv.org/abs/1905.03101
solves:
- P-local-descriptors-of-dynamic-and-nondynamic-correlation
uses:
- spectral-decomposition-of-second-order-reduced-density-matrix
- natural-orbital-occupation-weighted-localization
breaks_obstacle:
- global-scalar-correlation-measures-lack-spatial-resolution
- inability-to-separate-dynamic-from-nondynamic-correlation-in-real-space
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 64.12
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Existing scalar measures of electron correlation cannot tell you *where* in a molecule dynamic versus nondynamic correlation dominates; these authors construct real-space local functions $I_{\text{D}}(\mathbf{r})$ and $I_{\text{ND}}(\mathbf{r})$ from natural-orbital occupation numbers that, when integrated over Cartesian space, recover the global indices $I_D$ and $I_{\text{ND}}$ [s:001][s:006].
- **The Trick:** Multiply each global natural-orbital contribution to $I_D$ or $I_{\text{ND}}$ by the squared amplitude $|\phi^\sigma_i(\mathbf{r})|^2$ of its parent natural orbital, turning a sum over orbitals into a spatially resolved function that admits orbital decomposition [s:009].
- **Counterfactual:** Without this localization step, one would still rely on global scalars or on Grimme's finite-temperature DFT-based NDC measure, neither of which separates dynamic from nondynamic correlation in real space or decomposes into individual orbital contributions [s:006].

## 1. What Was the Problem?
Accurate electronic structure calculations require a proper description of electron correlation, and the choice of method depends on the relative importance of dynamic correlation (DC) and nondynamic correlation (NDC) [s:001]. DC arises from the Hartree-Fock wavefunction's inability to model interelectronic cusps and dispersion interactions, while NDC stems from near-degeneracy of occupied and virtual HF orbitals [s:004]. DC produces only small local changes in the electron density, whereas NDC induces large global changes [s:004][s:005]. Many methods handle one regime well but few treat both simultaneously in a cost-efficient manner [s:004]. Crucially, existing scalar measures of electron correlation do not identify *which regions* of Cartesian space are dominated by DC versus NDC [s:001]. This spatial blindness is a practical problem: local correlation methods need to know where to apply expensive treatments, and hybrid methods need to know where to switch between DC- and NDC-capable approaches [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Many quantities have been constructed to analyze and quantify electron correlation globally, but very few provide a local account [s:006]. The closest prior effort was Grimme's local NDC measure in finite-temperature DFT, which uses fractional occupancies but does not separate DC from NDC [s:006]. The global indices $I_T = I_D + I_{\text{ND}}$ introduced by Ramos-Córdoba et al. were built from a decomposition of the 2-RDM into dynamic and nondynamic parts, yielding scalar descriptors in terms of natural orbital occupancies [s:005][s:007]. However, these global indices give a single number for the entire system—they cannot tell you that NDC is concentrated at a bond-breaking site while DC is spread along a $\pi$-system, for example [s:001][s:003]. The bottleneck was the lack of a mechanism to project these global orbital-sum expressions into real space while preserving the DC/NDC separation and the ability to decompose by individual orbitals [s:006][s:009].

## 3. What Solution Worked
The authors construct local real-space functions by taking each natural-orbital contribution to the global indices and multiplying it by the squared amplitude $|\phi^\sigma_i(\mathbf{r})|^2$ of that orbital [s:009]. The global dynamic index is $I_D = \frac{1}{4}\sum_{i,\sigma}\left[\sqrt{n^\sigma_i(1-n^\sigma_i)} - 2n^\sigma_i(1-n^\sigma_i)\right]$ and the global nondynamic index is $I_{\text{ND}} = \frac{1}{2}\sum_{i,\sigma} n^\sigma_i(1-n^\sigma_i)$ [s:008]. The local versions are obtained by replacing the sum over orbitals with a sum of per-orbital spatial densities weighted by the same occupation-number factors [s:009]. Integration of these local functions over all space recovers the global scalars exactly [s:006][s:022]. The expressions require only orbitals and occupation numbers, making them applicable to FCI, CASSCF, UHF/UNO, density matrix functional theory, and fractional-occupancy DFT [s:001][s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Start from the global decomposition of the 2-RDM into DC and NDC parts, which yields the scalar indices $I_T$, $I_D$, and $I_{\text{ND}}$ as sums over spin-natural orbitals weighted by functions of occupation numbers $n^\sigma_i$ [s:007][s:008].
2. Note that $I_{\text{ND}}$ is a measure of deviation from idempotency of the density matrix—fully occupied or empty orbitals ($n=0$ or $n=1$) contribute zero, while fractionally occupied orbitals contribute maximally [s:009].
3. Multiply each orbital's contribution by $|\phi^\sigma_i(\mathbf{r})|^2$ to distribute it into real space, producing $I_{\text{D}}(\mathbf{r})$ and $I_{\text{ND}}(\mathbf{r})$ [s:009].
4. Verify that $\int I_{\text{D}}(\mathbf{r})\,d\mathbf{r} = I_D$ and $\int I_{\text{ND}}(\mathbf{r})\,d\mathbf{r} = I_{\text{ND}}$, recovering the global values upon integration [s:006][s:022].
5. Apply to test systems: He and Be isoelectronic series at FCI level show DC peaking near nuclei and NDC growing with $Z$ for Be due to $2s$–$2p$ pseudo-degeneracy [s:010][s:011].
6. Bond-breaking in LiH and BH shows NDC peaks migrating to the dissociating H atom while DC peaks vanish there, reflecting quantum entanglement between opposite-spin electrons [s:013].
7. H$_4$ D$_{2h}$/D$_{4h}$ PES shows NDC overtaking DC as $\theta \to 90°$ due to b$_{3u}$/b$_{2u}$ orbital degeneracy [s:015].
8. Benzine diradicals show $I_{\text{ND}}(\mathbf{r})$ localized at radical centers and $I_{\text{D}}(\mathbf{r})$ delocalized along $\pi$-orbitals [s:017].
9. UHF/UNO occupancies reproduce qualitatively equivalent $I_{\text{ND}}(\mathbf{r})$ isosurfaces compared to CASSCF natural orbitals for para-benzine, confirming method-independence [s:019][s:020].

## 5. Concrete Walkthrough / Core Equation
Consider a minimal two-orbital, single-spin toy system with occupation numbers $n_1 = 0.9$ and $n_2 = 0.1$, representing a system with mild nondynamic correlation (one orbital nearly doubly occupied, one nearly empty) [d:toy_check]. The global indices are computed as:

$$I_D = \frac{1}{4}\sum_i \left[\sqrt{n_i(1-n_i)} - 2n_i(1-n_i)\right]$$
$$I_{\text{ND}} = \frac{1}{2}\sum_i n_i(1-n_i)$$

For $n_1 = 0.9$: $n(1-n) = 0.09$, $\sqrt{n(1-n)} = 0.3$. For $n_2 = 0.1$: $n(1-n) = 0.09$, $\sqrt{n(1-n)} = 0.3$ [d:toy_check].

So $I_{\text{ND}} = \frac{1}{2}(0.09 + 0.09) = 0.09$ and $I_D = \frac{1}{4}[(0.3 - 0.18) + (0.3 - 0.18)] = \frac{1}{4}(0.24) = 0.06$ [d:toy_check].

Now assign spatial densities: suppose orbital 1 is localized near $\mathbf{r}_1$ and orbital 2 near $\mathbf{r}_2$, each as a normalized Gaussian. The local function at $\mathbf{r}_1$ picks up the orbital-1 contribution weighted by $|\phi_1(\mathbf{r}_1)|^2$, and similarly for $\mathbf{r}_2$ [d:toy_check]. Integration recovers the global values.

```python
# [d:toy_check]
import numpy as np

# Occupation numbers for two spin-orbitals
n = np.array([0.9, 0.1])

# Global indices from Eqs. 2 and 3 of [s:008]
n1m = n * (1.0 - n)
sqrt_term = np.sqrt(n1m)
I_D = 0.25 * np.sum(sqrt_term - 2.0 * n1m)
I_ND = 0.5 * np.sum(n1m)

# Verify global values
assert np.isclose(I_D, 0.06, atol=1e-12), f"I_D={I_D}"
assert np.isclose(I_ND, 0.09, atol=1e-12), f"I_ND={I_ND}"

# Local decomposition: assign normalized Gaussian densities on a grid
x = np.linspace(-5, 5, 2001)
sigma = 1.0
phi1_sq = np.exp(-(x - (-1.0))**2 / (2 * sigma**2))
phi2_sq = np.exp(-(x - (1.0))**2 / (2 * sigma**2))
# Normalize so that integral of each density = 1
dx = x[1] - x[0]
phi1_sq /= np.sum(phi1_sq) * dx
phi2_sq /= np.sum(phi2_sq) * dx

# Per-orbital contributions to local functions
local_D = np.zeros_like(x)
local_ND = np.zeros_like(x)
for i in range(2):
    contrib_D = 0.25 * (sqrt_term[i] - 2.0 * n1m[i])
    contrib_ND = 0.5 * n1m[i]
    density = phi1_sq if i == 0 else phi2_sq
    local_D += contrib_D * density
    local_ND += contrib_ND * density

# Integration recovers global values (use np.sum * dx instead of np.trapz)
I_D_local = np.sum(local_D) * dx
I_ND_local = np.sum(local_ND) * dx
assert np.isclose(I_D_local, I_D, atol=1e-10), f"I_D_local={I_D_local}"
assert np.isclose(I_ND_local, I_ND, atol=1e-10), f"I_ND_local={I_ND_local}"
```

## 6. Verification & Where It Breaks
The local descriptors were validated across diverse systems: He/Be isoelectronic series at FCI, LiH and BH bond dissociation at FCI, H$_4$ D$_{2h}$/D$_{4h}$ PES at FCI, and ortho/meta/para-benzine diradicals at CASSCF(8,8)/cc-pVTZ [s:010][s:013][s:015][s:017]. In every case, $I_{\text{ND}}(\mathbf{r})$ correctly localizes at regions of near-degeneracy (radical centers, bond-breaking sites, degenerate orbital crossings) while $I_{\text{D}}(\mathbf{r})$ spreads along bonding regions [s:013][s:017]. The method also works with UHF/UNO occupancies, producing qualitatively equivalent NDC isosurfaces to CASSCF for para-benzine [s:019][s:020]. However, the authors note that UNOs are natural orbitals of the spin-projected UHF wavefunction and should only be used qualitatively for NDC; the $I_D$ value of 0.60 for para-benzine at UHF is artificially high because UHF does not truly contain dynamic correlation [s:021]. The descriptors require fractional occupation numbers, so they are inapplicable to standard closed-shell HF (where all occupations are 0 or 2, making both indices vanish trivially) [s:008][s:009]. The approach also depends on the quality of the underlying wavefunction—FCI gives exact results, but approximate methods may misrepresent the occupation numbers and thus the local correlation landscape [s:010][s:019].
