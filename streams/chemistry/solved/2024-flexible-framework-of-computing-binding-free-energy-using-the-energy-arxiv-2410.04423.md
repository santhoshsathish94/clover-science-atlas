---
schema_version: '2.1'
id: ARXIV-2410.04423
kind: solved_problem
title: Flexible framework of computing binding free energy using the energy representation
  theory of solution
year: 2024
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 6b06a425f193dfb1331caf9a88c924d8b95ba85d577cf25c8b7d4bf405236686
one_sentence_insight: Binding free energy can be computed from endpoint-state simulations
  alone by decomposing it into solvation free energies via a thermodynamic cycle,
  with an overlapped-reference filter fixing non-overlapping energy distributions.
the_trick: When the host changes conformation upon binding, the solute–solvent interaction-energy
  distributions from the solution and reference systems fail to overlap, causing the
  ER free-energy functional's logarithmic integrand to diverge. The authors introduce
  an "overlapped reference" (OR) state filtered by a Heaviside-step characteristic
  function that restricts sampling to configurations where the reference distribution
  is nonzero, thereby eliminating the problematic energy region and restoring a finite,
  well-defined free-energy integral.
counterfactual: Without the OR-state filter, the ER functional encounters energy bins
  where the solution distribution is nonzero but the reference distribution is zero,
  making the logarithmic integrand diverge to negative infinity and rendering the
  computed binding free energy meaningless.
enabling_conditions:
- The binding free energy must be decomposable into solvation free energies of the
  guest in bound and dissociated states via a thermodynamic cycle.
- Solute–solvent pair interaction energy must serve as a valid one-dimensional reaction
  coordinate for the ER theory of solution.
- Endpoint-state MD simulations (solution and reference systems) must adequately sample
  the relevant interaction-energy distributions.
- The bound-complex criterion Theta_B must be well-defined to separate bound from
  dissociated configurations.
problem_structure:
  objects: Host molecule H, guest molecule G, bound complex B, solvent species alpha,
    solute–solvent pair interaction energies epsilon, energy-distribution functions
    rho_sol and rho_ref, Heaviside-step characteristic functions Theta_B and Theta_OR,
    standard-state correction term.
  unknown: The standard binding free energy Delta G° for the equilibrium H + G ⇌ B,
    computed as the difference of solvation free energies plus a standard-state correction.
  constraints: The ER free-energy functional requires overlapping support between
    solution and reference energy distributions; non-overlap causes logarithmic divergence.
    The host may undergo conformational change (apo vs. holo), breaking distribution
    overlap. Energy bin width must be fine enough to resolve distribution features
    (0.05 kcal/mol used in practice).
  objective: Compute an accurate and precise binding free energy Delta G° from endpoint-state
    MD simulations without alchemical intermediate pathways, while maintaining finite
    and well-defined ER integrals.
  regime: Condensed-phase molecular solvation at finite temperature; applies to dilute
    host–guest systems in explicit solvent where solute–solvent interaction energies
    can be histogrammed into distributions.
  invariants: The thermodynamic cycle decomposition Delta G° = Delta mu_G^B - Delta
    mu_G^D + Delta G_corr° is exact regardless of the method used to compute each
    solvation free energy. The total number of solvent species and the pair-decomposable
    form of solute–solvent interaction energy are preserved across states.
failed_attempts:
- approach: Thermodynamic integration (TI), free-energy perturbation (FEP), and Bennett
    acceptance ratio (BAR) via double-annihilation scheme
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: These exact methods require extensive MD sampling along an alchemical
    pathway of many intermediate lambda-states connecting the two endpoint states;
    for the CD–aspirin system, BAR/H-REMD with 24 intermediate states demanded 2400
    ns for the dissociated state and 85500 ns for the bound state, making the approach
    computationally prohibitive.
  span: s:005
- approach: Standard ER theory of solution applied directly to host–guest binding
    with conformational change
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: When the host undergoes a structural change upon binding, the solute–solvent
    interaction-energy distributions from the solution and reference systems fail
    to overlap, creating a domain where the ER free-energy functional's logarithmic
    integrand is undefined because rho_ref equals zero where rho_sol is nonzero.
  span: s:015
operator_interface:
  requires:
  - Endpoint-state MD trajectories for both solution and reference systems (no alchemical
    intermediates needed)
  - A one-dimensional scalar reaction coordinate (e.g., pair interaction energy) onto
    which solute-solvent configurations can be projected
  - Ability to define a binary bound/unbound criterion function Theta_B to partition
    configurations
  - Sufficient sampling density in the energy-distribution bins to resolve distribution
    features at the chosen bin width
  produces:
  - A finite binding free energy Delta G decomposed into solvation free-energy differences
    plus a standard-state correction
  - Guaranteed finiteness of the logarithmic integrand via the OR-state support filter,
    even when raw distributions do not overlap
  - Endpoint-only computational cost scaling (no lambda-window proliferation)
  conflicts_with:
  - When the OR-state filter removes too many solution-state configurations, degrading
    statistics in the filtered energy distribution below usable sampling density
  - When the bound-complex criterion Theta_B is ambiguous or ill-defined for the given
    system geometry
  - When the scalar projection onto the one-dimensional reaction coordinate loses
    critical multi-dimensional correlations, making the ER functional inaccurate regardless
    of overlap
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A binding free energy between two states is reduced to a difference
    of solvation free energies—each computed from endpoint-state distributions via
    a logarithmic ratio functional—by constructing a thermodynamic cycle that eliminates
    the need for any intermediate coupling pathway, with a Heaviside-step support
    filter applied to the reference distribution to guarantee integrand finiteness
    when the two distributions have non-overlapping support.

    '
  before_state: 'Two endpoint states (bound complex and dissociated components) each
    sampled by MD, yielding solute-solvent interaction-energy distributions rho_sol(epsilon)
    and rho_ref(epsilon) that may have non-overlapping support due to structural rearrangement
    of one component upon binding.

    '
  obstacle: '(1) Standard exact free-energy methods require extensive sampling along
    an alchemical coupling pathway of intermediate states, which is computationally
    prohibitive. (2) The endpoint-only ER functional''s logarithmic integrand diverges
    wherever rho_sol > 0 but rho_ref = 0, a condition triggered when one component
    undergoes conformational change upon binding.

    '
  transformation: '(a) Decompose the binding free energy via a thermodynamic cycle
    into solvation free energies of one component in the bound and dissociated environments
    plus a standard-state correction. (b) Evaluate each solvation free energy using
    the ER functional Delta_mu = integral rho_sol(epsilon) log[rho_sol(epsilon)/rho_ref(epsilon)]
    d epsilon from endpoint-state MD alone. (c) Introduce an overlapped-reference
    (OR) state by applying a Heaviside-step characteristic function Theta_OR that
    restricts solution-state sampling to configurations where rho_ref(epsilon) > 0,
    eliminating the divergent domain.

    '
  invariant_exploited: 'Thermodynamic state-function path independence: the binding
    free energy is a state function, so it can be computed from any thermodynamic
    cycle connecting the same endpoints, not just the alchemical one. The logarithmic
    ratio structure of the ER functional is well-defined wherever both distributions
    have overlapping support.

    '
  cost_paid: '(1) The OR-state filter discards configurations from the solution-state
    ensemble, reducing effective sample size and degrading distribution statistics.
    (2) The standard-state correction Delta G_corr requires test-particle insertion,
    adding a separate computation. (3) The one-dimensional energy projection may lose
    multi-dimensional correlation information, introducing an approximation relative
    to full-dimensional methods.

    '
  preconditions:
  - Endpoint-state MD simulations must adequately sample both solution and reference
    systems to produce converged energy distributions
  - A one-dimensional scalar reaction coordinate must capture the dominant solute-solvent
    interaction physics
  - The bound-complex criterion Theta_B must be unambiguously definable for the system
    geometry
  - Energy bin width must be fine enough to resolve distribution features (convergence
    with respect to bin width must be verified)
  failure_modes:
  - The OR-state filter removes too many configurations, leaving insufficient statistics
    in the filtered rho_sol distribution for a reliable free-energy estimate
  - The bound-complex criterion Theta_B is ambiguous (e.g., for weakly bound or highly
    flexible complexes), making Delta G_corr ill-defined
  - The one-dimensional energy projection is insufficient to capture solvation physics,
    causing systematic error in the ER functional regardless of overlap quality
  - The thermodynamic cycle decomposition assumes ideal-solution behavior for the
    standard-state correction; deviations at high concentration or strong cooperativity
    break this assumption
sources:
- id: ARXIV-2410.04423
  title: Flexible framework of computing binding free energy using the energy representation
    theory of solution
  url: https://arxiv.org/abs/2410.04423
solves:
- P-flexible-framework-of-computing-binding-free-energy-usin
uses:
- thermodynamic-cycle-decomposition
- energy-distribution-ratio-functional
- heaviside-support-filter
breaks_obstacle:
- non-overlapping-distributions-in-free-energy-functional
- alchemical-pathway-sampling-cost
depends_on: []
combines_with:
- ARXIV-2012.13202
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 53.87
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
    exec_on: eng-02
    box: BoxA
    score: 9
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The binding free energy can be computed from endpoint-state MD simulations alone—without any alchemical intermediate pathway—by decomposing it into solvation free energies of the bound and dissociated states via a thermodynamic cycle rooted in the energy representation (ER) theory of solution [s:003][s:012].
- **The Trick:** When the host undergoes a structural change upon binding (holo vs. apo), the solute–solvent interaction-energy distributions from the solution and reference systems fail to overlap; the authors introduce an "overlapped reference" (OR) state filtered by a Heaviside-step characteristic function $\Theta_{\mathrm{OR}}$ that restricts sampling to configurations where the reference distribution is nonzero, thereby eliminating the problematic non-overlapping energy region [s:015][s:017].
- **Counterfactual:** Without the OR-state filter, the ER free-energy functional would encounter regions where $\rho_{\mathrm{sol},\alpha}^{\mathrm{B}}(\varepsilon) \neq 0$ but $\rho_{\mathrm{ref},\alpha}^{\mathrm{B}}(\varepsilon) = 0$, making the logarithmic integrand diverge and the computed binding free energy unreliable [s:015].

## 1. What Was the Problem?
Host–guest binding free energy, $\Delta G^{\circ}$, quantifies the thermodynamic driving force for processes like substrate–protein recognition and drug–target association [s:004]. Computing $\Delta G^{\circ}$ accurately from molecular dynamics (MD) simulations is a central challenge in computational chemistry and drug design [s:004]. The binding free energy is defined through the equilibrium constant of $\mathrm{H} + \mathrm{G} \rightleftharpoons \mathrm{B}$, where H is the host, G is the guest, and B is the bound complex [s:010]. The key difficulty arises when the host molecule changes its conformation upon binding—its apo-form structure (unbound) differs from its holo-form structure (bound)—because standard free-energy methods that rely on sampling overlap between solution and reference states break down [s:015]. The authors target two specific systems: self-association of *N*-methylacetamide (NMA) in three solvents and binding of aspirin to $\beta$-cyclodextrin (CD) in water, where CD exhibits distinct structural populations between apo- and holo-forms [s:009][s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The standard exact methods—thermodynamic integration (TI), free-energy perturbation (FEP), and Bennett acceptance ratio (BAR)—require MD simulations along an alchemical pathway of intermediate states connecting the two endpoint states [s:005]. For binding free energy, the double-annihilation scheme (DAS) gradually vanishes the guest in both the dissociated and bound states, demanding extensive sampling across many $\lambda$-windows [s:005][s:030]. In the CD–aspirin system, the authors ran BAR/H-REMD with 24 intermediate states, requiring 2400 ns total for the dissociated state and 85500 ns total for the bound state [s:028]. This is computationally expensive. The ER theory avoids alchemical pathways entirely by using solute–solvent pair interaction energy as a one-dimensional reaction coordinate [s:007]. However, when the host undergoes a conformational change upon binding, the energy distributions $\rho_{\mathrm{sol},\alpha}^{\mathrm{B}}(\varepsilon)$ and $\rho_{\mathrm{ref},\alpha}^{\mathrm{B}}(\varepsilon)$ may not overlap, creating a domain where the ER free-energy functional's logarithmic integrand is undefined [s:015]. This non-overlap is the real bottleneck that prevented straightforward application of ER theory to host–guest binding with structural rearrangement.

## 3. What Solution Worked
The authors construct a thermodynamic cycle that expresses $\Delta G^{\circ}$ as $\Delta G^{\circ} = \Delta\mu_{\mathrm{G}}^{\mathrm{B}} - \Delta\mu_{\mathrm{G}}^{\mathrm{D}} + \Delta G_{\mathrm{corr}}^{\circ}$, where $\Delta\mu_{\mathrm{G}}^{\mathrm{B}}$ and $\Delta\mu_{\mathrm{G}}^{\mathrm{D}}$ are solvation free energies of the guest in the bound and dissociated states, respectively, and $\Delta G_{\mathrm{corr}}^{\circ}$ is a standard-state correction [s:012]. Each solvation free energy is computed via the ER theory of solution, which requires only endpoint-state MD simulations—no alchemical intermediates [s:007]. To handle the non-overlap problem when the host changes conformation, they introduce an "overlapped reference" (OR) state defined by the characteristic function $\Theta_{\mathrm{OR}}(\mathbf{x}_{\mathrm{HG}}, \mathbf{X}_{\mathrm{V}}) = \Theta_{\mathrm{B}}(\mathbf{x}_{\mathrm{HG}}) \prod_{\alpha}\prod_{i\in\alpha}\theta(\rho_{\mathrm{ref},\alpha}^{\mathrm{B}}(u_{\alpha}(\mathbf{x}_{\mathrm{H}}, \mathbf{x}_{\alpha,i})))$, which filters out configurations where the reference energy distribution is zero [s:017]. This intermediate state was previously proposed for water dissolution in polymer membranes [s:008]. The method was validated on NMA self-association (where brute-force MD gives accurate reference values) and on CD–aspirin binding (where apo/holo structural differences are significant) [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the thermodynamic cycle.** Express $\Delta G^{\circ}$ as the difference between solvation free energies of the guest in the bound and dissociated states plus a standard-state correction: $\Delta G^{\circ} = \Delta\mu_{\mathrm{G}}^{\mathrm{B}} - \Delta\mu_{\mathrm{G}}^{\mathrm{D}} + \Delta G_{\mathrm{corr}}^{\circ}$ [s:012].
2. **Compute solvation free energies via ER theory.** For each state (D and B), run MD simulations in both the solution system (guest + host + solvent) and the reference system (guest + solvent only, or host + solvent only), then compute solute–solvent pair interaction-energy distributions $\rho_{\mathrm{sol},\alpha}(\varepsilon)$ and $\rho_{\mathrm{ref},\alpha}(\varepsilon)$ [s:007][s:014].
3. **Detect non-overlap.** Check whether $\rho_{\mathrm{sol},\alpha}^{\mathrm{B}}(\varepsilon)$ has support in regions where $\rho_{\mathrm{ref},\alpha}^{\mathrm{B}}(\varepsilon) = 0$; this occurs when the host's holo-form structure differs from its apo-form [s:015].
4. **Introduce the OR state.** Apply the Heaviside-step filter $\Theta_{\mathrm{OR}}$ to restrict the solution-state sampling to configurations where the reference distribution is nonzero, eliminating the problematic energy domain [s:017].
5. **Compute $\Delta G_{\mathrm{corr}}^{\circ}$.** Evaluate the standard-state correction using test-particle insertion of the isolated guest into the reference system, filtered by the bound-complex criterion $\Theta_{\mathrm{B}}$ [s:012][s:026].
6. **Assemble and validate.** Sum the three terms to obtain $\Delta G^{\circ}$; validate against brute-force PMF-based methods (for NMA) and BAR/DAS (for CD–aspirin) [s:023][s:030].

## 5. Concrete Walkthrough / Core Equation
Consider a toy system where the binding free energy decomposes as $\Delta G^{\circ} = \Delta\mu_{\mathrm{G}}^{\mathrm{B}} - \Delta\mu_{\mathrm{G}}^{\mathrm{D}} + \Delta G_{\mathrm{corr}}^{\circ}$ [s:012]. The ER solvation free energy for a single solvent species is computed from the energy distributions via the functional $\Delta\mu = \int d\varepsilon\, \rho_{\mathrm{sol}}(\varepsilon) \log\frac{\rho_{\mathrm{sol}}(\varepsilon)}{\rho_{\mathrm{ref}}(\varepsilon)}$ (up to a self-correlation term) [s:014][s:015]. We construct a toy example with two discrete energy bins to verify that (a) the ER functional correctly recovers a known free-energy difference when distributions overlap, and (b) the OR-state filter removes bins where $\rho_{\mathrm{ref}} = 0$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy: two energy bins, solvation free energy via ER functional
# Δμ = Σ ρ_sol(ε) * ln(ρ_sol(ε) / ρ_ref(ε)) * Δε
# (discretized version of the ER free-energy functional)

eps = np.array([0.0, 1.0])  # two energy bins
delta_eps = 0.5              # bin width

# Case 1: full overlap — ER should give a finite, correct result
rho_sol = np.array([0.6, 0.4])
rho_ref = np.array([0.5, 0.5])

# Compute ER solvation free energy (unnormalized distributions)
er_free_energy = np.sum(rho_sol * np.log(rho_sol / rho_ref)) * delta_eps

# Verify it's finite and matches manual calculation
manual = (0.6 * np.log(0.6 / 0.5) + 0.4 * np.log(0.4 / 0.5)) * 0.5
assert np.isclose(er_free_energy, manual, atol=1e-12), "ER functional mismatch"

# Case 2: non-overlap — rho_ref has a zero where rho_sol is nonzero
rho_sol_bad = np.array([0.6, 0.4])
rho_ref_bad = np.array([0.0, 0.5])  # zero in first bin

# Without OR filter, log(0.6/0.0) diverges
with np.errstate(divide='ignore'):
    er_bad = np.sum(rho_sol_bad * np.log(rho_sol_bad / rho_ref_bad)) * delta_eps
assert np.isinf(er_bad) or np.isnan(er_bad), "Expected divergence without OR filter"

# With OR filter: mask out bins where rho_ref == 0
mask = rho_ref_bad > 0
er_filtered = np.sum(rho_sol_bad[mask] * np.log(rho_sol_bad[mask] / rho_ref_bad[mask])) * delta_eps
assert np.isfinite(er_filtered), "OR filter should restore finiteness"

# Case 3: verify decomposition ΔG° = Δμ_B - Δμ_D + ΔG_corr
dmu_B = 0.15   # solvation free energy in bound state (toy value)
dmu_D = -0.30  # solvation free energy in dissociated state (toy value)
dG_corr = 0.79  # standard-state correction (toy value)
dG_B = dmu_B - dmu_D + dG_corr
assert np.isclose(dG_B, 1.24, atol=1e-12), "Thermodynamic cycle decomposition failed"

print("All assertions passed.")
```

## 6. Verification & Where It Breaks
The ER-based method was validated on two systems of increasing complexity. For NMA self-association in acetone, 1,4-dioxane, and chloroform, the ER results were compared against a PMF-based exact method that uses 100 ns NVT simulations with a half-flat-bottom restraining potential ($d_0 = 7$ Å, $k = 10$ kcal mol$^{-1}$ Å$^{-2}$) [s:021][s:023]. For CD–aspirin binding in water, the ER method was compared against BAR/H-REMD with 24 intermediate $\lambda$-states, requiring 2400 ns for the dissociated state and 85500 ns for the bound state [s:028][s:030]. The ER method used only 20 ns per trajectory for the solution system and 10 ns for the reference system, demonstrating a dramatic reduction in computational cost [s:028]. The method breaks down or requires careful attention when: (1) the bound-complex criterion $\Theta_{\mathrm{B}}$ is ambiguous—for simple host–guest pairs like monoatomic molecules it is straightforward, but for complex hosts the choice of $\Theta_{\mathrm{B}}$ affects $\Delta G_{\mathrm{corr}}^{\circ}$ [s:013]; (2) the OR-state filter removes too many configurations, degrading statistics in $\rho_{\mathrm{sol},\alpha}^{\mathrm{B}}(\varepsilon)$ [s:017]; and (3) the energy bin width for discretizing $\varepsilon$ must be fine enough (0.05 kcal mol$^{-1}$ was used for CD–aspirin) to resolve the distribution features [s:040].
