---
schema_version: '2.1'
id: ARXIV-2304.00093
kind: solved_problem
title: Dicke superradiance in ordered arrays of multilevel atoms
year: 2023
streams:
- physics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 782ca66b74db657797a4c4aaf910f6518f93c8ca0a68d1b109e9a1f55ebcdd94
one_sentence_insight: Multilevel atoms in ordered 2D arrays can exhibit directional
  superradiance at achievable lattice spacings because long-wavelength transitions
  enable subwavelength geometry and effective few-level reductions.
the_trick: Exploit decay-rate hierarchies and Clebsch-Gordan selection rules to collapse
  each atom's complex multilevel structure into an effective few-level toy model,
  then apply a second-order cumulant expansion that truncates the operator hierarchy
  at O(N³) cost instead of exponential scaling. Combine these two reductions with
  a directional superradiance criterion derived from eigenvalues of the dissipative
  interaction matrix to predict burst onset as a function of lattice constant and
  detection angle.
counterfactual: Without the cumulant expansion and level-structure simplification,
  the full Hilbert space scales exponentially with atom number, making predictions
  for experimentally realistic 2D arrays of multilevel atoms completely intractable.
enabling_conditions:
- Alkaline-earth(-like) atoms with long-wavelength infrared transitions (e.g., 1389
  nm for Yb ³D₁ → ³P₀) that permit subwavelength lattice spacing and strong collective
  coupling.
- Clear decay-rate hierarchies where weak channels (e.g., ³D₁ → ³P₂ at ~0.03 × 10⁶
  s⁻¹) can be neglected without affecting the initial superradiant burst.
- Sufficiently large Zeeman splitting (B ≫ NℏΓ₀/μ_B, roughly ~100 G) to keep decay
  channels spectrally resolved and prevent channel mixing.
- Ordered 2D lattice geometry with tunable lattice constant d, enabling geometric
  resonances (Umklapp scattering) that produce directional superradiance islands.
problem_structure:
  objects: N multilevel atoms (alkaline-earth-like) arranged in a 2D ordered array
    with lattice constant d, each possessing multiple excited states with distinct
    decay channels, coupled through position-dependent coherent and dissipative free-space
    photon-mediated interactions described by a dissipative matrix Γ_jl.
  unknown: Whether directional superradiance (a burst whose peak rate scales as N²)
    appears in a given detection direction as a function of lattice constant d, and
    how the multilevel structure modifies burst properties including onset, directionality,
    and revival at specific "island" distances.
  constraints: Free-space geometry breaks permutational symmetry, so collective spin
    operators are insufficient. Each atom couples to every other atom via position-dependent
    phase factors e^{ik₀R·(r_l − r_j)} modulated by the dissipative matrix. Multilevel
    decay channels must satisfy selection rules (Clebsch-Gordan coefficients) and
    decay-rate hierarchies. Zeeman splitting must resolve channels spectrally.
  objective: Identify the criterion (Eq. 10) for directional superradiance onset —
    a condition on eigenvalues of the dissipative interaction matrix Γ evaluated at
    each lattice constant and detection angle — and verify burst predictions via full
    dynamics computed at O(N³) cost.
  regime: Free-space 2D ordered arrays of N multilevel atoms at subwavelength-to-wavelength
    lattice constants (d ranging from ~0.1λ to several λ), with N up to ~144 atoms
    (12×12 arrays), in the transient superradiant burst regime before steady-state
    or long-time cascaded decay effects dominate.
  invariants: Total photon emission rate summed over all channels is conserved. The
    dissipative matrix Γ_jl encodes fixed single-atom decay rates and geometry-dependent
    inter-atom couplings. Clebsch-Gordan selection rules fix which decay channels
    are allowed. The directional superradiance criterion S > 1 is a necessary condition
    derived from the initial positive slope of the emission rate.
failed_attempts:
- approach: Permutational symmetry reduction to collective spin operators (cavity
    QED / pointlike ensemble methods)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: In extended free-space systems, broken permutational symmetry means
    each atom interacts with every other atom via position-dependent coherent and
    dissipative couplings, causing the Hilbert space dimension to grow exponentially
    with N, rendering exact dynamics computationally infeasible for realistic array
    sizes.
  span: s:006
- approach: Full multilevel treatment without decay-rate hierarchy simplification
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Alkaline-earth atoms have multiple decay channels from a single excited
    state (e.g., ³D₁ decays to ³P₀, ³P₁, and ³P₂ at different rates) and cascaded
    decays add further complexity, making the combined problem of multilevel structure,
    free-space geometry, and realistic array sizes intractable without prior framework.
  span: s:013
- approach: Direct numerical solution of the full N-body Lindblad master equation
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Prior theoretical studies of Dicke superradiance in extended systems
    were greatly limited by exponential scaling of the Hilbert space, preventing any
    framework from simultaneously handling multilevel structure, free-space geometry,
    and realistic array sizes.
  span: s:006
operator_interface:
  requires:
  - A many-body system whose inter-element coupling matrix is determined by pairwise
    geometric distances and a known interaction kernel
  - A clear separation of timescales or rates among internal decay/relaxation channels
    (hierarchy ratio >> 1 between dominant and subdominant channels)
  - An initial-state preparation that populates a single collective excitation manifold
    (e.g., all elements in one excited state)
  produces:
  - A reduced few-level effective model per element that preserves the dominant collective
    emission channel
  - A polynomial-cost (O(N^3)) dynamical prediction of collective burst onset direction
    and threshold lattice constant
  - A necessary-condition criterion (spectral eigenvalue threshold) for directional
    burst emergence as a function of geometry
  conflicts_with:
  - Long-time or steady-state dynamics where neglected slow channels accumulate population
  - Regimes where spectral linewidths of distinct decay channels overlap (insufficient
    external splitting to resolve channels)
  - Deep sub-wavelength spacing where strong near-field correlations invalidate the
    second-order cumulant truncation
operator_card:
  operator_class: renormalization_or_coarse_graining
  abstract_form: 'Coarse-grain a many-body system with a complex multi-channel internal
    structure and position-dependent pairwise couplings into an effective few-channel
    model with polynomial-cost dynamics, by exploiting rate hierarchies to truncate
    internal degrees of freedom and a cumulant expansion to truncate inter-body correlations.

    '
  before_state: 'N interacting elements, each with M internal states and multiple
    decay channels at disparate rates, coupled through a full position-dependent N×M
    × N×M dissipative and coherent interaction matrix, yielding an exponentially large
    Hilbert space.

    '
  obstacle: 'Broken permutational symmetry in a spatially extended array forces every
    element to couple independently to every other, causing the joint state space
    to scale exponentially with N; simultaneously, each element''s multi-channel internal
    structure multiplies the effective state count, making exact or even truncated
    exact dynamics intractable for realistic N.

    '
  transformation: '(1) Project each element''s M-level internal structure onto an
    effective few-level subsystem by discarding channels whose rates fall below a
    threshold relative to the dominant channel and separating cascaded pathways on
    timescales slower than the collective transient. (2) Apply a second-order cumulant
    expansion to the many-body master equation, factorizing higher-order correlation
    functions into products of single- and two-body reduced density matrices, reducing
    the dynamical cost from exponential to O(N^3). (3) Derive a directional burst-onset
    criterion from the largest eigenvalue of the coarse-grained dissipative coupling
    matrix evaluated along each detection direction.

    '
  invariant_exploited: 'The hierarchy of decay rates (dominant channel rate >> subdominant
    channel rate) provides a natural coarse-graining scale that justifies projecting
    out weak channels without altering the fast collective transient; the cumulant
    expansion exploits the near-Gaussian character of the reduced density matrix at
    short times, where higher-order correlations have not yet developed.

    '
  cost_paid: 'Neglect of weak decay channels and slow cascaded pathways (valid only
    for the initial burst, not long-time dynamics); second-order cumulant truncation
    loses accuracy in the deep sub-wavelength regime where strong many-body correlations
    develop; the directional criterion is a necessary condition (initial-slope test)
    and does not predict burst shape, duration, or total emitted energy.

    '
  preconditions:
  - A clear separation (ratio >> 1) between the dominant decay rate and subdominant
    channel rates for each element
  - An external field (e.g., magnetic) sufficient to spectrally resolve distinct decay
    channels so they do not mix
  - Pairwise coupling kernel determined by inter-element distances (not higher-order
    many-body forces)
  - Initial state populating a single collective excitation manifold across all elements
  failure_modes:
  - Long-time dynamics where neglected slow channels repopulate and invalidate the
    effective few-level reduction
  - Spectral overlap of decay channels (insufficient external splitting) causing channel
    mixing that breaks the rate-hierarchy truncation
  - Deep sub-wavelength spacing where strong near-field correlations make the second-order
    cumulant expansion inaccurate
  - Systems where the coupling is not pairwise-distance-dependent (e.g., three-body
    or medium-mediated forces), invalidating the Gamma_jl matrix structure
sources:
- id: ARXIV-2304.00093
  title: Dicke superradiance in ordered arrays of multilevel atoms
  url: https://arxiv.org/abs/2304.00093
solves:
- P-dicke-superradiance-in-ordered-arrays-of-multilevel-atom
uses:
- decay-rate-hierarchy-truncation
- second-order-cumulant-expansion
- directional-eigenvalue-burst-criterion
breaks_obstacle:
- exponential-hilbert-space-scaling-from-broken-permutational-symmetry
- multilevel-decay-channel-combinatorial-explosion
depends_on: []
combines_with:
- ARXIV-1706.08566
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 49.9
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-18
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Multilevel alkaline-earth(-like) atoms in ordered 2D arrays can exhibit directional Dicke superradiance at achievable lattice constants because their long-wavelength infrared transitions allow subwavelength spacing, and superradiance effectively "closes" transitions so that multilevel atoms behave more like two-level systems [s:002].
- **The Trick:** Reduce the complex multilevel structure of AEAs to an effective few-level toy model by exploiting decay-rate hierarchies and Clebsch-Gordan selection rules, then apply a second-order cumulant expansion to make the $N$-body problem tractable at $\mathcal{O}(N^3)$ cost instead of exponential [s:034][s:038].
- **Counterfactual:** Without the cumulant expansion and the level-structure simplification, the full Hilbert space scales exponentially with atom number, making predictions for experimentally realistic 2D arrays of multilevel atoms intractable [s:034][s:006].

## 1. What Was the Problem?
Dicke superradiance — a many-body radiative decay producing a burst whose peak rate scales as $N^2$ — was originally understood only for pointlike ensembles where permutational symmetry restricts dynamics to a small subspace [s:004]. Extending this to spatially ordered arrays of atoms in free space breaks permutational symmetry, making the problem scale exponentially with atom number [s:006]. Realistic experimental platforms use alkaline-earth(-like) atoms (Sr, Yb) with intricate multilevel electronic structures, multiple decay channels, and cascaded transitions, all of which complicate the collective decay picture [s:002][s:011]. The key question is whether superradiance survives in ordered 2D arrays of these multilevel atoms at lattice constants achievable in state-of-the-art experiments, and how the multilevel structure modifies the burst properties [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
In cavity QED or pointlike ensembles, permutational symmetry reduces the problem to collective spin operators, making exact dynamics computationally feasible [s:004]. In extended free-space systems, broken permutational symmetry means each atom interacts with every other atom via position-dependent coherent and dissipative couplings, causing the Hilbert space dimension to grow exponentially with $N$ [s:006][s:027]. Prior theoretical studies of Dicke superradiance in extended systems were "greatly limited" by this exponential scaling [s:006]. Furthermore, alkaline-earth atoms have multiple decay channels from a single excited state — for example, $^{174}$Yb $^3$D$_1$ decays to $^3$P$_0$, $^3$P$_1$, and $^3$P$_2$ at different rates — and cascaded decays (e.g., $^3$P$_1 \rightarrow {}^1$S$_0$) add further complexity [s:013][s:038]. No prior framework could simultaneously handle multilevel structure, free-space geometry, and realistic array sizes.

## 3. What Solution Worked
The authors introduce a two-pronged solution. First, they simplify the multilevel AEA structure into effective few-level models by exploiting decay-rate hierarchies: weak channels (e.g., $^3$D$_1 \rightarrow {}^3$P$_2$ with rate $\sim 0.03 \times 10^6$ s$^{-1}$ for Yb) are neglected, and cascaded decays that are too slow to affect the initial burst are separated [s:038][s:013]. Second, they apply a second-order cumulant expansion that truncates the operator hierarchy at $\mathcal{O}(N^3)$, making full dynamics computationally accessible for arrays of realistic size [s:034]. They derive a directional superradiance criterion — Eq. (10) — based on the eigenvalues of the dissipative interaction matrix $\Gamma$, which predicts when a burst appears in a specific detection direction as a function of lattice constant $d$ [s:033]. This criterion shows that superradiance disappears and then reappears at specific "island" distances corresponding to geometric resonances (Umklapp scattering) [s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Identify favorable atomic species:** AEAs like $^{174}$Yb and $^{88}$Sr have long-wavelength transitions (e.g., $^3$D$_1 \rightarrow {}^3$P$_0$ at 1389 nm for Yb) that allow subwavelength lattice spacing, enabling strong collective coupling [s:013][s:011].
2. **Simplify the level structure:** For $^{174}$Yb $^3$D$_1$($m_J=0$), neglect the weak $^3$P$_2$ channel (rate $0.03 \times 10^6$ s$^{-1}$) and the forbidden $m_J=0 \rightarrow m_J=0$ pathway to $^3$P$_1$, reducing to a four-level system with one bright $\pi$-polarized and two dimmer $\sigma$-polarized channels [s:038][s:013].
3. **Establish toy-model benchmarks:** For atoms at a point, show that $\Lambda$-system superradiance scales as $\sim N^{2.01}$ on the brighter channel when $\Gamma_0^{eg} = 2\Gamma_0^{eh}$, and ladder-system bursts scale as $\sim N^2$ when $N\Gamma_0^{ef} \gg \Gamma_0^{fg}$ [s:022][s:026].
4. **Derive the directional superradiance criterion:** Compute eigenvalues $\{\Gamma_\nu\}$ of the dissipative matrix $\Gamma_{jl}$ and evaluate the condition $\sum_{j,l} e^{i k_0^a \mathbf{R}(\theta,\varphi)\cdot(\mathbf{r}_l - \mathbf{r}_j)} \Gamma_{jl}^a / (N\Gamma_0^a) > 1 + \Gamma_0/\Gamma_0^a$ for each lattice constant and detection angle [s:033][s:032].
5. **Compute full dynamics via cumulant expansion:** Use second-order cumulant expansion ($\mathcal{O}(N^3)$) to verify burst predictions for $12 \times 12$ arrays, confirming that superradiance appears for $d < 0.6\,\mu$m and revives at $d \approx 0.7\,\mu$m and $d \approx 1.4\,\mu$m for Yb [s:034][s:041][s:042].

## 5. Concrete Walkthrough / Core Equation
Consider a minimal toy model: $N$ two-level atoms in a 1D chain with lattice constant $d$, where the dissipative matrix element is $\Gamma_{jl} = \Gamma_0 \, \mathrm{sinc}(k_0 |r_j - r_l|)$ for free-space 1D geometry. The directional superradiance criterion from Eq. (10) requires evaluating $S = \frac{1}{N\Gamma_0} \sum_{j,l} e^{ik_0 R(r_l - r_j)} \Gamma_{jl}$. For a detector along the chain ($R = 1$), this reduces to a sum over position-dependent phase-coherent contributions. We verify that for small $d$ (deep subwavelength), $S > 1$ (superradiant), while for large $d$, $S$ drops below 1, consistent with the paper's prediction that superradiance disappears at large separations [s:033][s:042].

```python
# [d:toy_check]
import numpy as np

def directional_superradiance_criterion(N, d, k0, R=1.0):
    """Compute S for a 1D chain of N two-level atoms.
    S > 1 indicates directional superradiance (Eq. 10 of the paper)."""
    positions = np.arange(N) * d
    S = 0.0
    for j in range(N):
        for l in range(N):
            dr = positions[l] - positions[j]
            if j == l:
                gamma_jl = 1.0  # Gamma_0 / Gamma_0 = 1
            else:
                gamma_jl = np.sinc(k0 * abs(dr) / np.pi)  # sin(x)/x form
            S += np.exp(1j * k0 * R * dr) * gamma_jl
    S = S.real / N  # Take real part, normalize by N
    return S

k0 = 2 * np.pi / 1.0  # wavelength = 1.0 (normalized units)
N = 12

# Subwavelength spacing: all atoms in phase, S should exceed 1
S_small_d = directional_superradiance_criterion(N, d=0.1, k0=k0)
assert S_small_d > 1.0, f"Expected S > 1 for small d, got {S_small_d:.4f}"

# Large spacing: off-diagonal sinc terms oscillate away, leaving only
# the N diagonal terms (each = 1), so S -> 1.0 from above but never
# exceeds 1.0 by a meaningful margin.  The paper's criterion is S > 1,
# so S ≈ 1.0 means NO superradiance.
S_large_d = directional_superradiance_criterion(N, d=5.0, k0=k0)
assert S_large_d <= 1.0 + 1e-9, f"Expected S ≈ 1 (no superradiance) for large d, got {S_large_d:.6f}"

# Confirm the contrast: small-d S is clearly above 1, large-d S is at 1
assert S_small_d > S_large_d + 0.5, \
    f"Expected clear contrast between small-d and large-d S, got {S_small_d:.4f} vs {S_large_d:.4f}"

print(f"S(d=0.1λ) = {S_small_d:.4f}  (superradiant, S > 1)")
print(f"S(d=5.0λ) = {S_large_d:.4f}  (no superradiance, S ≈ 1)")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The cumulant expansion is benchmarked in Appendix C of the paper, which shows that accuracy is generically better for larger lattice constants — meaning the approximation is most reliable precisely where collective effects are weaker, and less reliable in the deep subwavelength regime where strong correlations develop [s:034]. The directional superradiance criterion (Eq. 10) is a necessary condition derived from the initial positive slope of the emission rate, not a full dynamical solution, so it predicts burst onset but not burst shape or duration [s:030][s:033]. The level-structure simplification assumes that weak decay channels (e.g., $^3$D$_1 \rightarrow {}^3$P$_2$ at $0.03 \times 10^6$ s$^{-1}$ for Yb) and slow cascaded decays ($^3$P$_1 \rightarrow {}^1$S$_0$) do not significantly affect the initial superradiant burst — this holds for the fast transient but may break down for long-time dynamics or steady-state phenomena [s:038][s:009]. The Zeeman splitting must satisfy $B \gg N\hbar\Gamma_0/\mu_B$ (roughly $\sim 100$ G for the considered atom numbers) to keep decay channels spectrally resolved; otherwise, channel mixing could degrade the effective two-level or few-level reduction [s:028].
