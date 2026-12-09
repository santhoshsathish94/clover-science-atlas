---
schema_version: '2.1'
id: ARXIV-1504.03028
kind: solved_problem
title: Strongly Constrained and Appropriately Normed Semilocal Density Functional
year: 2015
streams:
- physics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: c0f57f147e9b562d8532e0684fca28ceee54b2af162635fe12b1b8f2a95c8c3b
one_sentence_insight: SCAN is the first meta-GGA that satisfies all 17 known exact
  constraints while being exact for rare-gas atoms and nonbonded interactions, using
  a dimensionless kinetic-energy ratio to distinguish bonding regimes.
the_trick: The key variable α = (τ − τ_W)/τ_unif cleanly separates covalent (α = 0),
  metallic (α ≈ 1), and weak (α ≫ 1) bonding regimes, allowing the exchange enhancement
  factor to interpolate and extrapolate across all three without abandoning any exact
  constraint. A strongly tightened bound F_x ≤ 1.174 at α = 0 — violated by PBE, TPSS,
  and revTPSS — anchors the functional in the regime where semilocal approximations
  can be exact.
counterfactual: Without α as the organizing variable, earlier meta-GGAs like TPSS
  and revTPSS suffered a spurious order-of-limits problem and were less accurate than
  the simpler PBE GGA for critical pressures of structural phase transitions. Any
  interpolation between bonding regimes that abandons exact constraints — for example
  using a GGA correlation not free of one-electron self-interaction — reintroduces
  systematic errors.
enabling_conditions:
- All 17 known exact constraints on the exchange-correlation energy functional must
  be simultaneously satisfiable by a semilocal form.
- The kinetic energy density τ must be available as an additional ingredient beyond
  density and its gradient.
- The dimensionless ratio α must cleanly separate covalent, metallic, and weak bonding
  regimes so that interpolation does not violate constraints.
- Appropriate norms (rare-gas atoms, compressed Ar₂, jellium surface energies) must
  be chosen as calibration targets rather than real bonded systems.
problem_structure:
  objects: The exchange-correlation energy functional E_xc[n], parameterized by electron
    density n, its gradient ∇n, and the kinetic energy density τ, evaluated as a semilocal
    integral over space.
  unknown: The exchange enhancement factor F_x(s, α) and the correlation enhancement
    factor F_c(s, α) as functions of the reduced density gradient s and the kinetic-energy
    ratio α.
  constraints: Seventeen known exact constraints on E_xc must hold simultaneously,
    including the uniform-gas limit, correct scaling under coordinate rescaling, one-electron
    self-correlation freedom, and the strongly tightened bound F_x ≤ 1.174 at α =
    0.
  objective: Construct a nonempirical semilocal functional that satisfies all exact
    constraints by construction and is exact or nearly exact for systems where semilocal
    functionals can be exact (rare-gas atoms, nonbonded interactions).
  regime: Semilocal density-functional regime spanning slowly-varying densities (gradient
    expansion), strongly localized one-electron densities, and intermediate bonding
    regimes from covalent to metallic to weak.
  invariants: The uniform electron gas limit (F_x = F_c = 1 for α = 1, s = 0), the
    one-electron limit (correlation vanishes for any fully spin-polarized one-electron
    density at α = 0), and the fourth-order gradient expansion recovery for α ≈ 1.
failed_attempts:
- approach: Local Spin-Density Approximation (LSDA)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: LSDA was exact only for the uniform electron gas and, while surprisingly
    useful for surfaces and atoms, could not incorporate density-gradient information
    needed to satisfy all known exact constraints for real inhomogeneous systems.
  span: s:004
- approach: Generalized Gradient Approximation (GGA, e.g., PBE)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: GGAs added spin-density gradients but still could not satisfy all
    known exact constraints simultaneously, and PBE violated the strongly tightened
    bound F_x ≤ 1.174 at α = 0.
  span: s:004
- approach: Early meta-GGAs (TPSS, revTPSS) using kinetic energy density τ directly
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: TPSS and revTPSS used τ directly but suffered a spurious order-of-limits
    problem, making them less accurate than the simpler PBE GGA for critical pressures
    of structural phase transitions, and their interpolations between bonding regimes
    abandoned some exact constraints such as one-electron self-correlation freedom.
  span: s:005
operator_interface:
  requires:
  - A scalar field whose local invariants (density, gradient, kinetic-energy density)
    are computable pointwise
  - A known dimensionless ratio that cleanly separates distinct physical regimes (e.g.,
    α distinguishing covalent, metallic, and weak bonding)
  - A set of exact constraints (boundary conditions, sum rules, known limits) that
    the functional must satisfy by construction
  produces:
  - A semilocal energy functional satisfying all known exact constraints simultaneously
  - A smooth interpolation/extrapolation across regime boundaries without constraint
    violation
  - Exact recovery of known limits (uniform-density, slowly-varying, single-orbital)
    at regime endpoints
  conflicts_with:
  - Systems where the relevant physical quantity is delocalized over multiple centers
    (non-localized regime), breaking the locality assumption
  - Regimes requiring long-range correlations beyond the semilocal approximation horizon
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: constraint_saturating_regime_interpolation
  abstract_form: 'Construct a semilocal approximation by identifying a dimensionless
    regime-indicator variable, imposing all known exact constraints at regime endpoints
    by construction, and smoothly interpolating/extrapolating between endpoints via
    a parameterized switching function, thereby achieving constraint satisfaction
    and regime coverage simultaneously without empirical fitting to intermediate-regime
    data.

    '
  before_state: 'A semilocal approximation framework where known exact constraints
    exist but cannot be simultaneously satisfied by any single functional; prior functionals
    either violate constraints when interpolating between regimes or abandon exactness
    at regime boundaries.

    '
  obstacle: 'The structural obstruction is that satisfying all exact constraints simultaneously
    is incompatible with accurate interpolation across distinct physical regimes:
    prior approaches that interpolate between regimes abandon some constraints (e.g.,
    self-interaction error), while those that satisfy constraints fail to capture
    regime-specific physics (e.g., order-of-limits pathology at phase-transition pressures).

    '
  transformation: '(1) Define a dimensionless regime-indicator α from local invariants
    that cleanly separates distinct regimes (α = 0, α ≈ 1, α → ∞). (2) At each regime
    endpoint, construct the functional to satisfy all exact constraints by design
    (e.g., tightened bound at α = 0, gradient-expansion recovery at α ≈ 1). (3) Build
    a smooth interpolation/extrapolation between endpoints using a parameterized switching
    function f(α) with step-function control, where parameters are determined solely
    by endpoint norms (not intermediate-regime data). (4) Apply the same architecture
    to both exchange and correlation components with regime-appropriate constraint
    sets.

    '
  invariant_exploited: 'The dimensionless regime-indicator α is invariant under uniform
    density scaling and cleanly partitions the physical domain into regimes where
    different exact constraints are active; the constraint set at each endpoint is
    closed under the interpolation, meaning the switching function never violates
    a constraint that holds at either endpoint.

    '
  cost_paid: 'Three to four additional parameters determined by endpoint norms (rare-gas
    atoms, compressed dimer, jellium surface) rather than fitted to real bonded systems;
    the functional remains semilocal and cannot capture long-range (van der Waals)
    correlations; the interpolation introduces a small regime-boundary sensitivity
    that is mitigated but not eliminated by the switching function design.

    '
  preconditions:
  - A dimensionless regime-indicator variable exists that cleanly separates physically
    distinct regimes via local invariants
  - All relevant exact constraints are known and can be imposed at regime endpoints
    by construction
  - The regime endpoints are physically realizable and computable (e.g., uniform-density
    limit, single-orbital limit)
  - The interpolation between endpoints does not require knowledge of intermediate-regime
    physics to determine parameters
  failure_modes:
  - When the physical quantity of interest is inherently non-local (e.g., long-range
    dispersion), the semilocal approximation cannot capture it regardless of constraint
    satisfaction
  - When the regime-indicator α does not cleanly separate regimes (e.g., intermediate
    bonding with mixed character), the interpolation may be inaccurate
  - When new exact constraints are discovered that are incompatible with the endpoint
    constructions, the functional must be rebuilt rather than patched
sources:
- id: ARXIV-1504.03028
  title: Strongly Constrained and Appropriately Normed Semilocal Density Functional
  url: https://doi.org/10.1103/physrevlett.115.036402
solves:
- P-strongly-constrained-and-appropriately-normed-semilocal-
uses:
- dimensionless-regime-indicator-construction
- exact-constraint-satisfaction-by-construction
- regime-interpolation-via-switching-function
breaks_obstacle:
- semilocal-functional-constraint-violation
- bonding-regime-order-of-limits-pathology
- one-electron-self-interaction-error
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 67950a874830
  domain_engineer:
    role: eng-04
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 67.4
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** SCAN is the first meta-GGA that simultaneously obeys all 17 known exact constraints a meta-GGA can satisfy and is exact or nearly exact for "appropriate norms" — rare-gas atoms and nonbonded interactions — achieving remarkable accuracy for systems where the exact exchange-correlation hole is localized near its electron [s:002].
- **The Trick:** The key variable is the dimensionless ratio α = (τ − τ_W)/τ_unif, which recognizes covalent single bonds (α = 0), metallic bonds (α ≈ 1), and weak bonds (α ≫ 1), allowing the functional to interpolate and extrapolate across bonding regimes without abandoning exact constraints [s:005].
- **Counterfactual:** Without α as the organizing variable, earlier meta-GGAs like TPSS and revTPSS suffered a spurious order-of-limits problem and were less accurate than the simpler PBE GGA for critical pressures of structural phase transitions [s:005].

## 1. What Was the Problem?

Kohn-Sham density functional theory (KS-DFT) is an *ab initio* pillar of condensed matter physics, but its accuracy is limited by the exchange-correlation energy functional E_xc[n], which is formally uncomputable and must be approximated [s:003]. Semilocal functionals approximate E_xc with a single integral, making them size-extensive and computationally efficient for large unit cells, high-throughput materials searches, and *ab initio* molecular dynamics [s:003]. The challenge is that many exact constraints on E_xc are known, but constructing a semilocal functional that satisfies all of them simultaneously — while also being accurate for physically important systems — has proven extremely difficult [s:002]. The goal is a nonempirical functional, not fitted to real bonded systems, that can be reliably applied across a wide range of problems [s:015].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The LSDA was exact only for the uniform electron gas and surprisingly useful even for surfaces and atoms [s:004]. GGAs added spin-density gradients but still could not satisfy all known constraints simultaneously [s:004]. Early meta-GGAs like TPSS and revTPSS added the kinetic energy density τ, but they were less accurate than PBE for critical pressures of structural phase transitions due to a spurious order-of-limits problem [s:005]. When τ was used directly, the functional could not simultaneously satisfy all exact constraints. Furthermore, earlier interpolations between bonding regimes abandoned some exact constraints — for example, using a GGA correlation that was not one-electron self-correlation free [s:005]. The fundamental bottleneck was that no prior semilocal functional could satisfy all 17 known exact constraints while also being normed on systems where semilocal functionals can be exact or extremely accurate [s:002].

## 3. What Solution Worked

SCAN satisfies all 17 known exact constraints by construction [s:002]. The exchange enhancement factor F_x(s, α) is built from a PBE-like resummation of the fourth-order gradient expansion (GE4) valid for α ≈ 1, with a strongly tightened bound F_x ≤ 1.174 imposed at α = 0 [s:007][s:008]. The interpolation between α = 0 and α ≈ 1, and extrapolation to α → ∞, uses only three parameters (c₁ₓ = 0.667, c₂ₓ = 0.8, dₓ = 1.24) plus one (k₁ = 0.065) in the resummed gradient expansion, all determined by the appropriate norms [s:008]. The correlation energy is similarly constructed as an interpolation between α = 0 and α ≈ 1, with the α = 0 limit making correlation vanish for any fully spin-polarized one-electron density [s:009]. Crucially, no fitting to real bonded systems was performed — only to rare-gas atoms, compressed Ar₂, and jellium surface energies [s:011][s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the key variable α = (τ − τ_W)/τ_unif**, where τ_W = |∇n|²/8n is the single-orbital (von Weizsäcker) limit and τ_unif = (3/10)(3π²)^(2/3)n^(5/3) is the uniform-density limit [s:005]. This dimensionless ratio cleanly separates covalent (α = 0), metallic (α ≈ 1), and weak (α ≫ 1) bonding regimes [s:005].

2. **Construct F_x(s, α) for α ≈ 1** by resumming the fourth-order gradient expansion: F_x^{GE4}(s,α) = 1 + (10/81)s² − (1606/18225)s⁴ + (511/13500)s²(1−α) + (5913/405000)(1−α)² [s:007]. This recovers GE4 for slowly-varying densities [s:010].

3. **Impose the strongly tightened bound F_x ≤ 1.174 at α = 0**, which is satisfied by LDA (F_x = 1) but violated by PBE, TPSS, and revTPSS [s:008]. The α = 0 form is F_x(s, α=0) = hₓ⁰ gₓ(s) with hₓ⁰ = 1.174 and gₓ(s) = 1 − exp[−a₁s^(−1/2)], where a₁ = 4.9479 is fit to the exact exchange energy of the hydrogen atom [s:008].

4. **Interpolate and extrapolate** between α = 0 and α ≈ 1, and to α → ∞, using F_x(s,α) = {hₓ₁(s,α) + fₓ(α)[hₓ⁰ − hₓ₁(s,α)]}gₓ(s), where fₓ(α) switches between interpolation (α < 1) and extrapolation (α > 1) via step functions [s:008].

5. **Construct correlation** as an interpolation between α = 0 and α ≈ 1, recovering the second-order gradient expansion for correlation in the slowly-varying limit, and making correlation vanish for one-electron densities at α = 0 [s:009].

6. **Verify against appropriate norms:** rare-gas atom energies (E_x errors < 0.5%, E_xc errors < 0.1%), compressed Ar₂ binding (E_x error 0.26%), and jellium surface energies within the "range of the possible" from QMC calculations [s:011][s:012].

## 5. Concrete Walkthrough / Core Equation

Let us verify the exchange enhancement factor at α = 0 for a specific density gradient s. The formula is F_x(s, α=0) = hₓ⁰ · gₓ(s) = 1.174 · (1 − exp[−a₁ s^(−1/2)]) with a₁ = 4.9479 [s:008]. We check that this satisfies the strongly tightened bound F_x ≤ 1.174 and recovers F_x → 1.174 as s → ∞, while approaching 0 as s → 0. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Constants from SCAN exchange at alpha=0 [s:008]
h_x0 = 1.174
a1 = 4.9479

def F_x_alpha0(s):
    """SCAN exchange enhancement factor at alpha=0."""
    return h_x0 * (1.0 - np.exp(-a1 * s**(-0.5)))

# Test: F_x must satisfy the bound F_x <= 1.174 for all s > 0
s_vals = np.array([0.01, 0.1, 0.5, 1.0, 2.0, 5.0, 10.0, 50.0, 100.0])
F_vals = F_x_alpha0(s_vals)

# Verify bound is never violated
assert np.all(F_vals <= h_x0 + 1e-12), "Bound F_x <= 1.174 violated!"

# Verify F_x -> h_x0 as s -> 0+ (since exp(-a1/sqrt(s)) -> 0 for very small s)
assert abs(F_x_alpha0(1e-8) - h_x0) < 1e-10, "F_x should approach h_x0 for very small s"

# Verify F_x -> 0 as s -> infinity (since exp(-a1/sqrt(s)) -> 1 for large s)
assert F_x_alpha0(1e6) < 0.01, "F_x should approach 0 for large s"

# Verify monotonic DECREASE (F_x decreases from h_x0 toward 0 as s increases)
assert np.all(np.diff(F_vals) < 0), "F_x should be monotonically decreasing in s"

# Verify specific values: F_x(s) = h_x0*(1 - exp(-a1/sqrt(s)))
s_test = 1.0
F_expected = h_x0 * (1.0 - np.exp(-a1 / np.sqrt(s_test)))
assert abs(F_x_alpha0(s_test) - F_expected) < 1e-15, "F_x formula mismatch"

print("All SCAN alpha=0 exchange enhancement checks passed.")
```

## 6. Verification & Where It Breaks

SCAN achieves errors in E_x for rare-gas atoms of less than 0.5%, with error cancellation leading to E_xc errors less than 0.1% [s:012]. For the G3 set of 223 molecules, SCAN is much better than PBE or TPSS [s:012]. For the S22 set of 22 weak interaction energies, SCAN is much better than other functionals and competes with M06L (which was partly fitted to weak interactions) [s:014]. For barrier heights (BH76 set), SCAN gives better results than any functional except M06L [s:014]. SCAN is much better than TPSS or PBE for energy differences between diamond and other phases [s:013]. However, SCAN — like all semilocal functionals — cannot capture the long-range part of the van der Waals interaction, though it captures much of the intermediate-range part [s:014]. The functional also breaks down for stretched H₂⁺ where electrons are shared over stretched bonds, because the exact exchange-correlation hole is no longer localized near its reference electron [s:006]. Fully nonlocal functionals, including global and local hybrids with exact exchange, are needed for such cases at increased computational cost [s:006].
