---
schema_version: '2.1'
id: ARXIV-0707.2088
kind: solved_problem
title: Restoring the Density-Gradient Expansion for Exchange in Solids and Surfaces
year: 2008
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 7d99f0262c2470b70a633dc95bdc3c411bdd1e570bd0a48625450d822ed0ac55
one_sentence_insight: PBE's exchange gradient coefficient is doubled to fit atoms,
  violating the slowly-varying density expansion valid in solids; reverting it to
  the gradient-expansion value and refitting correlation to jellium surfaces yields
  PBEsol, which dramatically improves.
the_trick: 'The authors change just two parameters inside the existing PBE functional
  form: they set the exchange enhancement coefficient μ to the gradient-expansion
  value μ_GE = 10/81 (instead of PBE''s ≈2μ_GE) and set the correlation parameter
  β = 0.046 to best fit TPSS jellium surface energies. This restores the second-order
  gradient expansion that is valid for the slowly-varying electron densities found
  in densely-packed solids, making the functional exact in the intense-compression
  limit.'
counterfactual: Had the authors retained PBE's μ ≈ 2μ_GE, the functional would continue
  to overestimate lattice constants by about 1% and produce surface energies that
  are too low, because accurate atomic exchange energies require violating the gradient
  expansion for slowly-varying densities. The Procrustean dilemma would persist with
  no resolution within the GGA form.
enabling_conditions:
- Valence electrons in densely-packed solids have reduced density gradient s ≲ 1,
  making the second-order gradient expansion converge and dominate.
- The PBE functional form is flexible enough that changing only μ and β shifts behavior
  without altering the overall structure.
- Jellium surface energies computed with meta-GGA functionals (TPSS) provide a reliable
  target for fitting the correlation parameter β.
problem_structure:
  objects: The exchange-correlation energy functional E_xc[n] expressed as a GGA with
    enhancement factors F_x(s) and F_c(s) depending on the reduced density gradient
    s = |∇n| / (2k_F n). Key parameters are the exchange gradient coefficient μ and
    the correlation parameter β.
  unknown: Optimal values of μ (exchange) and β (correlation) within the GGA enhancement
    factors that best describe equilibrium properties of solids and surfaces.
  constraints: The functional must reduce to the uniform electron gas limit (F_x =
    1 at s = 0). The GGA form is fixed; only the two scalar parameters μ and β may
    be adjusted. Accurate atomic exchange energies and accurate solid-state properties
    impose conflicting requirements on μ.
  objective: Minimize the mean absolute error in lattice constants and surface energies
    across solids, while maintaining the GGA functional form and its uniform-gas and
    gradient-expansion limits.
  regime: Densely-packed crystalline solids and surfaces where valence electron densities
    vary slowly (s ≲ 1), corresponding to the second-order gradient expansion regime.
  invariants: The uniform electron gas limit (F_x(s=0) = 1) is preserved. The overall
    PBE functional form, including its enhancement factor structure and the correlation
    enhancement factor, remains unchanged.
failed_attempts:
- approach: GGA functionals with enhanced gradient dependence (e.g., PBE with μ ≈
    2μ_GE) tuned for molecular atomization energies
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Accurate exchange energies of neutral atoms require μ ≈ 2μ_GE, which
    strongly violates the gradient expansion for slowly-varying densities relevant
    to solids, causing systematic overestimation of lattice constants by about 1%
    and underestimation of surface energies.
  span: s:007
- approach: GGA functionals with reduced gradient dependence tuned for lattice parameters
    and surface energies
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Reducing gradient dependence to improve lattice parameters and surface
    energies worsens atomization energies and total energies, creating a Procrustean
    dilemma where the GGA form cannot satisfy both atomic and solid-state accuracy
    simultaneously.
  span: s:004
- approach: Meta-GGA functionals using orbital kinetic-energy densities
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Meta-GGA functionals offer greater accuracy but do not improve lattice
    constants as dramatically as surface energies, and they are not yet available
    in all solid-state codes, limiting their practical utility for solid-state physics.
  span: s:004
- approach: Retaining PBE's gradient coefficients for small s and altering behavior
    at large s, or zeroing out μ
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These approaches are fundamentally different from restoring the gradient
    expansion; they do not address the core issue that the small-s regime (where s
    ≲ 1 for solids) requires μ = μ_GE to recover the correct slowly-varying density
    limit.
  span: s:022
operator_interface:
  requires:
  - A fixed functional form with tunable gradient-expansion coefficients (μ for exchange,
    β for correlation) already parameterized
  - A target physical regime where the reduced density gradient s ≲ 1, so the second-order
    gradient expansion is valid and dominant
  - A known reference dataset (e.g., jellium surface energies or lattice constants)
    against which to fit the free parameters
  produces:
  - A functional whose gradient-expansion coefficient is restored to the exact slowly-varying-density
    limit, yielding accurate structural properties (lattice constants, surface energies)
    in the target regime
  - '{''A quantified trade-off'': ''accuracy in the target regime is gained at the
    cost of accuracy in the complementary regime (atomic/molecular energetics)''}'
  conflicts_with:
  - Target regime where the reduced density gradient s is large (rapidly-varying densities,
    isolated atoms, molecular bond-breaking), because the gradient expansion is then
    invalid and the restored μ underestimates the needed correction
  - Any application requiring simultaneous accuracy across both slowly-varying (solid-state)
    and rapidly-varying (atomic/molecular) density regimes, since a single μ cannot
    satisfy both
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Within a fixed variational energy-minimization functional, reassign
    a key gradient-expansion coefficient from a value tuned for one asymptotic regime
    (rapidly-varying densities) to the exact theoretical value for a complementary
    regime (slowly-varying densities), trading accuracy in the first regime for accuracy
    in the second.

    '
  before_state: 'A variational functional whose gradient-expansion coefficient is
    set to a value (~2× the exact gradient-expansion value) chosen to fit one class
    of reference data (atomic/molecular energetics), producing systematic errors in
    a complementary class (structural properties of densely-packed systems).

    '
  obstacle: 'A single tunable coefficient cannot simultaneously satisfy the exact
    gradient-expansion constraint valid for slowly-varying densities and the empirical
    constraint from rapidly-varying-density reference data; the Procrustean dilemma
    forces a choice of which regime to prioritize.

    '
  transformation: 'Reset the gradient-expansion coefficient to its exact theoretical
    value derived from the slowly-varying-density limit (μ → μ_GE), and refit a secondary
    coefficient (β) against a reference dataset appropriate to the target regime,
    leaving the overall functional form unchanged.

    '
  invariant_exploited: 'The second-order gradient expansion of the exchange energy
    for a slowly-varying density is an exact analytical result (μ_GE = 10/81), providing
    a rigorous anchor point that the functional must reproduce when the reduced density
    gradient s ≲ 1.

    '
  cost_paid: 'Accuracy in the complementary regime (atomic and molecular energetics)
    is deliberately sacrificed; the functional''s error on atomization energies increases
    by roughly a factor of 4–5 compared to the original parameterization.

    '
  preconditions:
  - The target physical regime must have reduced density gradients s ≲ 1, ensuring
    the second-order gradient expansion is a valid approximation
  - The functional form must contain at least one tunable coefficient that controls
    the gradient-expansion behavior
  - A reference dataset representative of the target regime must be available for
    fitting any remaining free parameters
  failure_modes:
  - If the target regime has s ≫ 1 (rapidly-varying densities), the restored gradient-expansion
    coefficient underestimates the needed correction and predictions degrade
  - If the functional form lacks a tunable gradient-expansion coefficient, the transformation
    cannot be applied
  - If the reference dataset for fitting the secondary parameter is noisy or regime-mismatched,
    the refit β may not generalize beyond the fitting domain
sources:
- id: ARXIV-0707.2088
  title: Restoring the Density-Gradient Expansion for Exchange in Solids and Surfaces
  url: https://doi.org/10.1103/physrevlett.100.136406
solves:
- P-restoring-the-density-gradient-expansion-for-exchange-in
uses:
- gradient-expansion-coefficient-construction
- parameter-reassignment-within-fixed-functional-form
breaks_obstacle:
- procrustean-parameter-dilemma-in-generalized-gradient-approximation
depends_on: []
combines_with:
- W2150697053
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 68.03
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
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

- **One-Sentence Insight:** The dominant GGA (PBE) is biased toward atomic energies because it sets its exchange gradient coefficient $\mu\approx 2\mu_{GE}$, which violates the gradient expansion valid for slowly-varying densities in solids; simply reverting $\mu$ to $\mu_{GE}$ and adjusting $\beta$ to fit jellium surface energies yields PBEsol, which dramatically improves lattice constants and surface energies [s:005][s:007][s:015].
- **The Trick:** Rather than inventing a new functional form, the authors alter just two parameters ($\mu$ and $\beta$) inside the existing PBE formula, choosing $\mu=\mu_{GE}=10/81$ to restore the gradient expansion for exchange and $\beta=0.046$ to best fit TPSS jellium surface energies [s:006][s:015].
- **Counterfactual:** Had the authors retained $\mu\approx 2\mu_{GE}$ (as PBE does), the functional would continue to overestimate lattice constants by about 1% and produce surface energies that are too low, because accurate atomic exchange energies require violating the gradient expansion for slowly-varying densities [s:003][s:008].

## 1. What Was the Problem?

Ground-state Kohn-Sham DFT relies on good approximations to the exchange-correlation energy functional, and the most commonly used GGA in solid-state calculations is PBE [s:002]. PBE reduces the chronic overbinding of LSDA, but while LSDA slightly underestimates equilibrium lattice constants by about 1%, PBE usually overestimates them by about the same amount [s:003]. Other equilibrium properties—bulk moduli, phonon frequencies, magnetism, and ferro-electricity—are sensitive to the lattice constant and are therefore also overcorrected by PBE [s:003]. Surface energies are too low in LSDA, but are made lower still by PBE [s:003]. The core problem is that PBE juggles the demands of quantum chemistry and solid-state physics, and its bias toward atomic energies degrades predictions for densely-packed solids and their surfaces [s:001][s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Attempts to construct a better GGA face a Procrustean dilemma: functionals with enhanced gradient dependence improve atomization and total energies but worsen bond lengths, while those with reduced gradient dependence improve lattice parameters and surface energies but worsen energetics [s:004]. The fundamental bottleneck is that accurate exchange energies of neutral atoms require $\mu\approx 2\mu_{GE}$, which strongly violates the gradient expansion for slowly-varying densities, while accurate descriptions of solids and surfaces require $\mu=\mu_{GE}$ to recover that expansion [s:007][s:008]. The GGA form is limited and cannot satisfy both conditions simultaneously [s:008]. Meta-GGA functionals using orbital kinetic-energy densities offer greater accuracy but do not improve lattice constants as dramatically as surface energies, and are not yet available in all solid-state codes [s:004]. Previous attempts within the GGA form retained PBE's gradient coefficients for small $s$ and altered behavior at large $s$, or zeroed out $\mu$, and are fundamentally different from restoring the gradient expansion [s:022].

## 3. What Solution Worked

The authors introduce PBEsol, a revised PBE that simply sets $\mu=\mu_{GE}=10/81\approx 0.1234$ for exchange and $\beta=0.046$ for correlation, within the unchanged PBE functional form [s:006][s:015]. For exchange, $\mu_{GE}$ is chosen because the reduced density gradient $s\lesssim 1$ for valence electrons in densely-packed solids, making the gradient expansion important [s:008]. For correlation, $\beta=0.046$ is fitted to reproduce jellium surface exchange-correlation energies, targeting TPSS results as the best achievable value for a GGA [s:015]. This violates the linear-response condition (Eq. 4) but yields $\beta$ closer to the linear-response requirement (0.037) than the full gradient expansion value (0.066) [s:016]. PBEsol becomes exact for solids under intense compression, where densities become truly slowly-varying and exchange dominates over correlation [s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify the gradient expansion coefficient for exchange.** The second-order gradient expansion for a slowly-varying electron gas requires $\mu_{GE}=10/81\approx 0.1234$ [s:006].
2. **Diagnose PBE's bias.** PBE uses $\mu=0.219\approx 2\mu_{GE}$, which is necessary for accurate atomic exchange energies but violates the gradient expansion relevant to solids [s:007][s:008].
3. **Confirm the gradient expansion is relevant for solids.** For valence electrons in densely-packed solids, $s\lesssim 1$ and the reduced Laplacian of the density is also $\lesssim 1$, so the second-order gradient expansion converges and matters [s:008].
4. **Set $\mu=\mu_{GE}$ for exchange in PBEsol.** This restores the gradient expansion, making the functional exact for solids under intense compression [s:008][s:017].
5. **Choose $\beta$ for correlation by fitting jellium surface energies.** The jellium surface $xc$ energy is dominated by moderately-varying-density regions ($s\lesssim 1$), so the gradient expansion is relevant; $\beta=0.046$ best fits TPSS results [s:013][s:015].
6. **Verify surface exchange errors.** At bulk density $r_S=3$, PBEsol's surface exchange energy error is 2.7%, compared to LSDA at 27% and PBE at −11% [s:014].
7. **Test on 18 solids.** PBEsol greatly reduces the mean absolute error in lattice constants by a factor of almost 4 compared to PBE [s:019].

## 5. Concrete Walkthrough / Core Equation

The core relation is the GGA exchange enhancement factor's second-order gradient expansion: $F_x(s) \approx 1 + \mu s^2$, where $\mu_{GE}=10/81$ [s:006]. For a slowly-varying density with $s\lesssim 1$, PBEsol's $F_x$ is close to $1+\mu_{GE}s^2$, while PBE's $F_x$ deviates because it uses $\mu\approx 2\mu_{GE}$ [s:018]. Consider a toy density profile where $s=0.5$: the PBEsol enhancement factor gives $F_x = 1 + (10/81)(0.25) \approx 1.0309$, while PBE gives $F_x = 1 + 0.219(0.25) \approx 1.0548$. The PBE value overestimates the gradient correction by roughly a factor of two, which compounds in real solids to produce the systematic lattice-constant overestimate [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Gradient expansion coefficient for exchange
mu_GE = 10.0 / 81.0  # ~0.12345679...
mu_PBE = 0.219        # PBE's value, approximately 2*mu_GE

# Toy reduced density gradient for a slowly-varying solid density
s = 0.5

# Enhancement factor at second order: F_x(s) = 1 + mu * s^2
Fx_PBEsol = 1.0 + mu_GE * s**2
Fx_PBE = 1.0 + mu_PBE * s**2

# Verify PBEsol matches gradient expansion
assert np.isclose(Fx_PBEsol, 1.0 + (10.0/81.0) * 0.25, atol=1e-10), \
    "PBEsol should match 1 + mu_GE * s^2"

# Verify PBE overestimates by roughly factor 2 in the gradient term
ratio_gradient_terms = (mu_PBE * s**2) / (mu_GE * s**2)
assert 1.7 < ratio_gradient_terms < 1.9, \
    f"PBE gradient term should be ~1.78x larger than PBEsol, got {ratio_gradient_terms:.4f}"

# Verify mu_GE value
assert abs(mu_GE - 0.12345679) < 1e-6, "mu_GE should be 10/81"

# Verify that at s=0 both reduce to uniform gas limit (F_x = 1)
assert np.isclose(Fx_PBEsol, 1.0, atol=1e-15) if s == 0 else True
Fx_PBEsol_at_zero = 1.0 + mu_GE * 0.0**2
assert np.isclose(Fx_PBEsol_at_zero, 1.0), "At s=0, F_x must equal 1 (uniform gas limit)"
```

## 6. Verification & Where It Breaks

PBEsol was tested on 18 solids spanning simple metals, semiconductors, ionic solids, and transition metals [s:019]. It greatly reduces the mean absolute error in lattice constants by a factor of almost 4 compared to PBE, with the sole and marginal exception of SiC [s:019]. Surface exchange energies at $r_S=3$ show errors of 2.7% for PBEsol versus −11% for PBE and 27% for LSDA [s:014]. However, PBEsol is much less accurate than PBE for atomization energies: on the AE6 molecular set, PBEsol only halves the error of LSDA, and the typical error in total energy per electron is 1.1–1.3 eV for PBEsol versus 0.2–0.3 eV for PBE [s:020]. This is expected and unavoidable, since accurate atomic exchange energies require $\mu\approx 2\mu_{GE}$, which PBEsol deliberately abandons [s:008][s:020]. The functional also requires new pseudopotentials compatible with PBEsol to be generated for use with pseudopotential codes [s:023].
