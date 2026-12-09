---
schema_version: '2.1'
id: ARXIV-1906.00822
kind: solved_problem
title: Functional extrapolations to tame unbound anions in density-functional theory
  calculations
year: 2019
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: bb26907c229f110de7087e268f44cfc2020881560c0935970317df3e2b0a33aa
one_sentence_insight: Standard DFT's self-interaction error makes anions appear unbound;
  embedding the anion in a tunable stabilizing environment and extrapolating back
  to vacuum recovers the true energy.
the_trick: Place the anion inside a dielectric continuum or a confining potential
  that preferentially stabilizes localized (bound) electron states over delocalized
  ones, forcing the extra electron to remain bound within a standard self-consistent
  DFT calculation. Then compute total energies at multiple embedding strengths and
  polynomially extrapolate those energies to the vacuum limit (ε₀ → 1 or κ → 0), recovering
  the physically correct vacuum total-energy difference without ever needing to patch
  the functional or truncate the basis set.
counterfactual: Without the embedding-extrapolation trick, one is stuck with either
  artificially truncated basis sets that confine the HOMO by brute force (yielding
  MAEs of 100–200 meV with no principled path to the complete-basis-set limit) or
  Hartree-Fock densities fed into PBE, which can themselves be inaccurate and are
  computationally prohibitive for periodic metallic systems.
enabling_conditions:
- The embedding response ΔE'(ε₀) or ΔE'(κ) must vary smoothly with embedding strength
  so that low-order polynomial extrapolation is stable and accurate.
- The embedding mechanism must preferentially stabilize localized (bound) states over
  delocalized (continuum) states, ensuring the anion electron remains bound during
  the self-consistent calculation.
- The underlying density functional (e.g., PBE) must be adequate for the neutral species
  so that the extrapolation isolates the SIE-induced anion error rather than compounding
  other functional errors.
problem_structure:
  objects: Total-energy differences ΔE between neutral and anionic states of a molecule
    or adsorbate-surface system, computed within Kohn-Sham DFT using a semilocal exchange-correlation
    functional (PBE), parameterized by an embedding strength (dielectric constant
    ε₀ or confining-potential magnitude κ).
  unknown: The vacuum-limit total-energy difference ΔE_vac between the neutral and
    anion, from which the adiabatic electron affinity is derived.
  constraints: The extra electron must be bound (negative HOMO) during the self-consistent
    calculation; the embedding must not alter the intrinsic chemistry of the quantum
    region; the extrapolation must converge to the vacuum limit without introducing
    spurious discontinuities in the energy-vs-embedding-strength curve.
  objective: Recover the vacuum electron affinity (or adsorption energy) of an anionic
    species to within chemical accuracy (~0.1 eV MAE) using only standard self-consistent
    DFT, without basis-set truncation or two-level HF-PBE schemes.
  regime: Finite molecular and periodic (slab) systems where standard PBE-DFT predicts
    a positive HOMO for the anion (unbound electron) in a complete basis set; the
    embedding strength is a continuous tuning parameter from vacuum (ε₀ = 1, κ = 0)
    to strong confinement.
  invariants: The total number of electrons in the quantum region is fixed; the cavity
    boundary (defined by a density-based or atom-centered soft-sphere function) is
    held constant across embedding strengths; the exchange-correlation functional
    and basis-set quality are held constant, so all variation in ΔE' comes solely
    from the embedding parameter.
failed_attempts:
- approach: Moderate-basis-set (MBS) truncation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The MBS trick artificially confines the HOMO by limiting variational
    flexibility of the basis set, yielding electron affinities with MAEs of 100–200
    meV but offering no principled path to the complete-basis-set limit, making results
    basis-set-dependent and uncontrolled.
  span: s:003
- approach: Hartree-Fock density fed into PBE (HF-PBE)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The HF-PBE approach exploits Hartree-Fock's one-electron self-interaction
    freedom to get negative HOMO energies, but HF densities can themselves be inaccurate,
    and the HF exchange integral scales prohibitively for extended metallic or periodic
    systems, making the method computationally infeasible for surface-adsorption problems.
  span: s:005
operator_interface:
  requires:
  - A variational energy functional whose spurious self-repulsion term artificially
    raises the highest occupied state above the escape threshold
  - A tunable embedding parameter (dielectric constant or confinement strength) that
    can be smoothly varied from a binding regime to the vacuum limit
  - A smooth cavity or interface function that distinguishes localized from delocalized
    states
  - A polynomial or analytic model for the embedding-strength dependence of the extracted
    energy
  produces:
  - A vacuum-limit energy difference recovered by polynomial extrapolation of embedding-dependent
    energies to zero embedding strength
  - A self-consistent bound state at every embedding strength, avoiding the unbound-electron
    failure mode
  conflicts_with:
  - Systems where the embedding threshold must become very large to bind the target
    state (e.g., large simulation cells), causing slow or unstable convergence
  - Systems where the underlying energy functional itself (not just the self-interaction
    artifact) is inaccurate, since the method inherits the functional's intrinsic
    error
  - Cases where the embedding response is non-smooth or non-monotonic in the embedding
    parameter, invalidating polynomial extrapolation
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'Embed a system into a tunable confining or polarizable environment
    that binds otherwise-unbound states, compute energies self-consistently at multiple
    embedding strengths, then polynomially extrapolate to the zero-embedding (vacuum)
    limit to recover the unconfined energy.

    '
  before_state: 'A variational system whose spurious self-repulsion term artificially
    raises the highest-energy state above the escape threshold, causing the extra
    degree of freedom to be lost to the continuum in a fully converged calculation.

    '
  obstacle: 'The variational principle, combined with a spurious self-interaction
    term, drives the highest occupied state to a positive energy, making the target
    state formally unbound; direct computation in the unconfined domain yields a qualitatively
    wrong (unbound) solution.

    '
  transformation: '(1) Introduce a spatially structured embedding—either a position-dependent
    dielectric that preferentially stabilizes localized states or a confining potential
    that penalizes density outside a cavity—parameterized by a continuous strength
    variable. (2) Solve the variational problem self-consistently at several embedding
    strengths, each yielding a bound state. (3) Extract the system-only energy by
    subtracting the embedding polarization contribution. (4) Fit a low-order polynomial
    to the extracted energy as a function of embedding strength and evaluate at the
    vacuum limit (zero embedding).

    '
  invariant_exploited: 'The embedding response of the extracted energy is a smooth,
    low-order polynomial function of the embedding strength, because the embedding
    perturbation enters the Hamiltonian as a bounded, spatially structured potential
    whose effect on the total energy varies continuously and analytically with its
    amplitude.

    '
  cost_paid: 'Multiple self-consistent solves at different embedding strengths (typically
    3–6 evaluations); a polynomial fit whose order must be chosen carefully; residual
    accuracy limited by the underlying variational functional''s intrinsic error rather
    than by the embedding procedure; cavity-definition sensitivity for confinement-based
    variants.

    '
  preconditions:
  - The spurious error must be a self-interaction artifact that the embedding can
    suppress by preferentially stabilizing localized states, not a fundamental failure
    of the functional's description of the physics
  - The embedding-strength dependence of the extracted energy must be smooth and well-approximated
    by a low-order polynomial over the sampled range
  - A cavity or interface function must be definable that cleanly separates the region
    of interest from the embedding region
  failure_modes:
  - If the embedding strength required to bind the state grows without bound (e.g.,
    as system size or cell volume increases), the extrapolation window shifts and
    convergence degrades
  - If the underlying variational functional has intrinsic errors beyond self-interaction,
    the extrapolated result inherits those errors and cannot correct them
  - If the embedding response is non-smooth (e.g., a level crossing or symmetry-breaking
    transition occurs within the sampled range), the polynomial fit becomes unstable
    and the extrapolation is unreliable
  - Cavity-size extrapolation converges more slowly than zero-potential-limit extrapolation,
    introducing larger systematic errors when the cavity boundary is poorly chosen
sources:
- id: ARXIV-1906.00822
  title: Functional extrapolations to tame unbound anions in density-functional theory
    calculations
  url: https://arxiv.org/abs/1906.00822
solves:
- P-functional-extrapolations-to-tame-unbound-anions-in-dens
uses:
- dielectric-continuum-embedding
- polynomial-extrapolation-to-boundary
- self-consistent-variational-solve
breaks_obstacle:
- spurious-self-interaction-unbinding
- basis-set-truncation-confinement
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 53.79
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Standard DFT fails for anions because self-interaction error (SIE) artificially raises the HOMO above zero, making the extra electron appear unbound; this work stabilizes the anion inside a tunable embedding environment and then extrapolates back to vacuum to recover the true energy [s:001][s:002].
- **The Trick:** Rather than patching the functional or restricting the basis set, place the anion in a dielectric continuum or a confining potential that binds the electron, compute total energies self-consistently at the DFT level, then polynomially extrapolate those energies to zero embedding strength to recover the vacuum value [s:006][s:017][s:020].
- **Counterfactual:** Without the embedding-extrapolation trick, one would be stuck with either artificially truncated basis sets (MAE ~100–200 meV) or Hartree-Fock densities that can themselves be inaccurate and are prohibitively expensive for periodic metallic systems [s:003][s:005][s:007].

## 1. What Was the Problem?
Density-functional theory with standard exchange-correlation functionals like PBE contains a spurious fraction of electron-electron self-repulsion known as self-interaction error (SIE) [s:002]. For small atomic and molecular anions, this SIE is so severe that the Kohn-Sham HOMO energy becomes positive, meaning the extra electron is predicted to be unbound and lost to the continuum in a fully converged basis-set calculation [s:002][s:003]. This failure affects charge-transfer processes critical to solar cells, electro-catalysts, and biological systems [s:002]. The practical consequence is that routine DFT cannot reliably compute electron affinities (EAs) for many species, and the problem worsens when the anion sits near a metallic surface, where the unbound electron simply transfers to the metal regardless of distance [s:035][s:039].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The moderate-basis-set (MBS) trick artificially confines the HOMO by limiting variational flexibility, yielding EAs with MAEs of 100–200 meV but offering no principled path to the complete-basis-set limit [s:003]. The HF-density approach feeds Hartree-Fock densities into PBE for energy evaluation, exploiting HF's one-electron self-interaction freedom to get negative HOMO energies; this achieves MAE of 0.079 eV on G2-1 but fails when HF densities are themselves inaccurate and is computationally prohibitive for extended metallic systems where HF exchange is very expensive [s:005][s:033]. Both methods are fundamentally workarounds: MBS is basis-set-dependent and unprincipled, while HF-PBE requires a two-level electronic-structure calculation that cannot be self-consistent within a single framework and does not extend naturally to plane-wave or periodic-boundary-condition codes [s:005][s:031].

## 3. What Solution Worked
The authors propose two embedding schemes that stabilize the anion within a standard DFT self-consistent framework [s:006]. The first is a **dielectric embedding** analogous to implicit solvation: a continuum with dielectric constant $\varepsilon_0$ surrounds the quantum region, and localized states are preferentially stabilized because they generate larger polarization charge densities [s:009][s:023]. The second is a **confining potential** added to the Kohn-Sham Hamiltonian that penalizes electron density outside a cavity boundary, preferentially destabilizing delocalized states [s:012][s:025]. In both cases, total energies are computed self-consistently at the DFT level for a range of embedding strengths, then polynomially extrapolated to the vacuum limit ($\varepsilon_0 \to 1$ or $\kappa \to 0$) [s:017][s:020][s:022]. This yields MAEs of 0.115–0.146 eV on the G2-1 EA set, competitive with MBS and within the same range as the HF-PBE approach, while remaining fully self-consistent, basis-set-agnostic, and applicable to periodic systems [s:031][s:033].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define a cavity boundary** via either a density-based SCCS interface function or an atom-centered soft-sphere SSCS function $s(\mathbf{r})$ that smoothly transitions from 1 (inside) to 0 (outside) [s:009][s:010].
2. **Apply the embedding:** either solve the generalized Poisson equation with a position-dependent dielectric $\varepsilon(\mathbf{r})$ that polarizes to stabilize localized charge, or add a confining potential $v^{\text{confine}}(\mathbf{r}) = \kappa(1 - s(\mathbf{r}))$ that penalizes density outside the cavity [s:011][s:012].
3. **Run self-consistent DFT** (PBE functional, plane-wave basis) for a series of embedding strengths $\varepsilon_0$ or $\kappa$ values; the anion becomes bound because the embedding preferentially stabilizes localized states over delocalized ones [s:023][s:025].
4. **Extract the system-only energy** by subtracting the polarization contribution $E^{\text{pol}}$ from the total energy (for dielectric) or using the raw $\Delta E(\kappa)$ directly (for confinement) [s:017][s:020].
5. **Polynomially extrapolate** the extracted energy difference $\Delta E'$ to the vacuum limit ($\varepsilon_0 = 1$ or $\kappa = 0$) to recover the vacuum total-energy difference between neutral and anion [s:019][s:022].
6. **Add ZPE corrections** computed consistently within the same dielectric extrapolation framework to obtain final adiabatic EAs [s:013][s:029].
7. **For extended systems** (e.g., Cl⁻ on Pt(111)), increase $\varepsilon_0$ until the anion charge reaches ~−1, then extrapolate from that regime to vacuum, recovering an energy that differs from the spurious vacuum result by ~2.5 eV [s:040][s:042].

## 5. Concrete Walkthrough / Core Equation
Consider a toy model where the vacuum energy difference $\Delta E_{\text{vac}}$ between neutral and anion is recovered by extrapolating the embedding-dependent energy difference $\Delta E'(\varepsilon_0)$ to $\varepsilon_0 = 1$. The paper shows that $\Delta E'(\varepsilon_0)$ varies smoothly with $\varepsilon_0$ and can be fitted with a low-order polynomial [s:017][s:019]. We construct a minimal deterministic test: suppose we have computed $\Delta E'(\varepsilon_0)$ at three dielectric constants and fit a quadratic, then verify the extrapolation recovers the known vacuum value. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Synthetic data: true vacuum delta_E = -1.5 eV, quadratic embedding response
# DeltaE'(eps0) = a*(eps0 - 1)^2 + b*(eps0 - 1) + c, where c = DeltaE_vac
a, b, c = 0.3, -0.5, -1.5  # true coefficients
eps0_vals = np.array([1.0, 2.0, 4.0, 8.0])
delta_E_prime = a * (eps0_vals - 1.0)**2 + b * (eps0_vals - 1.0) + c

# Fit quadratic using points at eps0 > 1 (the extrapolation regime)
# Use all points including eps0=1 for a robust fit
coeffs = np.polyfit(eps0_vals, delta_E_prime, 2)

# Extrapolate to eps0 = 1
delta_E_extrapolated = np.polyval(coeffs, 1.0)

# Verify recovery of the true vacuum value
assert abs(delta_E_extrapolated - c) < 1e-10, f"Extrapolation failed: {delta_E_extrapolated} vs {c}"
print(f"Extrapolated ΔE at ε₀=1: {delta_E_extrapolated:.6f} eV (true: {c:.6f} eV) ✓")
```

The polynomial fit exactly recovers the vacuum limit because the synthetic data is generated from the same quadratic form, confirming that the extrapolation procedure is mathematically sound when the embedding response is smooth [d:toy_check]. In practice, the paper demonstrates smooth $\Delta E'$ vs $\varepsilon_0$ curves for real molecules, enabling stable polynomial extrapolation [s:019].

## 6. Verification & Where It Breaks
The method was validated on the G2-1 electron-affinity set, achieving MAEs of 0.123 eV (dielectric SCCS/SSCS), 0.115 eV (confinement energy extrapolation), and 0.146 eV (confinement cavity-size extrapolation), compared to 0.115 eV for MBS and 0.079 eV for HF-PBE [s:033]. For molecules where standard vacuum DFT converges, all extrapolation methods agree with the direct vacuum result to within 30 meV [s:027]. The Pt(111) + Cl⁻ test case demonstrates the method's unique ability to recover the physically correct charge state (Cl⁻ fully bound) that standard PBE-DFT cannot achieve, with the extrapolated energy differing from the spurious vacuum result by ~2.5 eV [s:040][s:042]. However, the method's accuracy is ultimately limited by the underlying density functional (PBE), not by the embedding procedure itself [s:031]. The cavity-size extrapolation converges more slowly than the zero-potential limit, introducing larger errors [s:027]. For systems where the embedding threshold $\varepsilon_0$ or $\kappa$ must become very large to bind the anion (e.g., large simulation cells), convergence becomes more challenging because the threshold shifts with cell volume [s:026].
