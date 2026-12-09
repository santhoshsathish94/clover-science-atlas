---
schema_version: '2.1'
id: W1889142700
kind: solved_problem
title: Anti de Sitter space and holography
year: 1998
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 70eb788f6a2db803663b0b127374558063d9d19b82cede28ee7014639b1f8a7a
one_sentence_insight: Correlation functions in a boundary conformal field theory are
  computed by extending boundary data into the anti-de Sitter bulk, solving supergravity
  equations, and reading observables from the on-shell action.
the_trick: Instead of quantizing the strongly-coupled boundary CFT directly, one extends
  each boundary field configuration into the bulk as a classical supergravity solution,
  evaluates the on-shell action as a functional of boundary sources, and identifies
  that action with the CFT generating functional. Operator dimensions in the CFT are
  then fixed by bulk masses through the algebraic relation Δ(Δ − d) = m², turning
  spectral data into a simple quadratic solve.
counterfactual: Without the bulk-boundary dictionary, Maldacena's conjecture that
  large-N gauge theories are governed by supergravity on AdS would remain a structural
  hint with no practical recipe for computing observables. Quantitative tests against
  field-theory calculations would be impossible.
enabling_conditions:
- AdS space has a well-defined conformal boundary at infinity whose isometry group
  SO(1,d+1) matches the conformal group of the d-dimensional boundary theory.
- No nonzero square-integrable solutions of the Laplace equation exist on AdS, guaranteeing
  unique extension of boundary data into the bulk for massless fields.
- The 't Hooft large-N limit suppresses quantum and stringy corrections, making classical
  supergravity an accurate bulk approximation.
- The bulk volume divergence of AdS can be systematically regularized via holographic
  renormalization, with divergent terms mapping to CFT anomalies.
problem_structure:
  objects: Classical supergravity fields on (d+1)-dimensional anti-de Sitter space,
    boundary field configurations (sources φ₀) on the d-dimensional conformal boundary,
    and the on-shell gravitational action evaluated as a functional of those boundary
    data.
  unknown: A concrete map from bulk supergravity observables to boundary CFT observables—specifically,
    how to compute CFT correlation functions and operator dimensions from the bulk
    theory.
  constraints: The boundary of AdS carries only a conformal structure preserved by
    SO(1,d+1). Bulk fields generically diverge or behave non-trivially near the boundary,
    requiring careful regularization. The on-shell action is formally divergent because
    the bulk volume of AdS is infinite.
  objective: Establish a practical dictionary that expresses CFT partition functions
    and correlation functions as the classical supergravity on-shell action evaluated
    on solutions with prescribed boundary values.
  regime: Large-N 't Hooft limit of gauge theories (N → ∞ with 't Hooft coupling fixed),
    where classical supergravity on AdS is the dominant bulk approximation and quantum/stringy
    corrections are suppressed by powers of 1/N².
  invariants: The conformal symmetry group SO(1,d+1) of AdS is isomorphic to the conformal
    group of the d-dimensional boundary. The 't Hooft large-N scaling (bulk action
    ∝ N²) matches the CFT partition function scaling. The mass-dimension relation
    Δ(Δ − d) = m² is an invariant of the bulk-boundary correspondence.
failed_attempts:
- approach: Direct quantization of the boundary conformal field theory at strong coupling
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Maldacena's original proposal identified the duality but supplied
    no precise recipe for computing CFT observables from the bulk, leaving the conjecture
    untestable against field-theory calculations.
  span: s:003
- approach: Naive extension of bulk fields to the AdS boundary without regularization
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Massive fields in the bulk generically diverge or behave non-trivially
    near the AdS boundary, with two indicial roots giving one growing and one decaying
    mode, so the boundary value is not simply the field's value at infinity and requires
    careful regularization.
  span: s:020
- approach: Direct evaluation of the classical supergravity on-shell action without
    renormalization
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The classical supergravity action evaluated on-shell is divergent
    because the bulk volume of AdS is infinite, and no one had previously connected
    these bulk divergences to CFT anomalies and renormalizations in a systematic way.
  span: s:018
operator_interface:
  requires:
  - A (d+1)-dimensional space with a conformal boundary of dimension d and a symmetry
    group acting transitively on that boundary
  - A classical field theory on the bulk whose equations of motion admit unique solutions
    given boundary data (no nonzero square-integrable zero modes)
  - A known mass-dimension relation mapping bulk parameters to boundary scaling exponents
  produces:
  - A generating functional for boundary correlation functions expressed as the on-shell
    bulk action evaluated at prescribed boundary sources
  - A dictionary mapping each bulk field to a boundary operator with a definite scaling
    dimension determined by the bulk mass
  - Anomaly structures in boundary observables read off from logarithmically divergent
    terms in the regularized on-shell action
  conflicts_with:
  - Regimes where the boundary partition function develops nonanalyticity in the large-N
    limit (phase transitions), causing the bulk extension to become non-unique or
    singular
  - Finite-coupling regimes where quantum or stringy corrections beyond the classical
    approximation modify the bulk-boundary map
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace direct computation of observables in a strongly coupled
    boundary theory by evaluating a classical action in a higher-dimensional bulk,
    where boundary data serves as sources and the on-shell action becomes the generating
    functional of boundary correlation functions.

    '
  before_state: 'A strongly coupled field theory on a d-dimensional boundary with
    a conjectured dual description in (d+1) dimensions, but no concrete recipe for
    extracting observables (correlation functions, operator dimensions, anomalies)
    from the higher-dimensional description.

    '
  obstacle: 'The higher-dimensional space has an infinite-volume boundary region where
    fields generically diverge or exhibit two competing asymptotic modes, making the
    boundary value of a massive field ambiguous and the classical action divergent;
    no systematic procedure existed to connect these bulk divergences to boundary
    anomalies and renormalization.

    '
  transformation: '(1) Extend each prescribed boundary source into the bulk by solving
    the classical equations of motion uniquely (exploiting absence of square-integrable
    zero modes). (2) Evaluate the classical on-shell action as a functional of boundary
    data, yielding the generating functional. (3) Extract boundary observables—two-point
    functions, operator dimensions, anomalies—from the near-boundary asymptotics and
    regularized action.

    '
  invariant_exploited: 'The conformal symmetry group of the boundary acts transitively
    on it, fixing the functional form of two-point functions; the mass-dimension relation
    Δ(Δ−d)=m² is an algebraic identity arising from the indicial equation of the field
    equation near the conformal boundary, uniquely selecting the growing root as the
    source and the decaying root as the response.

    '
  cost_paid: 'A holographic renormalization (boundary counterterm subtraction) is
    required to render the on-shell action finite; the procedure is restricted to
    the classical (tree-level) approximation, so loop and stringy corrections are
    neglected; uniqueness of bulk extension can fail at nonanalytic points in the
    large-N limit.

    '
  preconditions:
  - A (d+1)-dimensional geometry with a conformal boundary of dimension d and a symmetry
    group acting on the boundary
  - A classical field theory on the bulk with a well-posed boundary value problem
    (no nonzero square-integrable solutions of the homogeneous equation)
  - A known algebraic relation mapping bulk field parameters (e.g., mass) to boundary
    scaling dimensions
  failure_modes:
  - Nonanalyticity of the boundary partition function at large N (phase transitions)
    causes the bulk extension to become non-unique or singular
  - At finite coupling, quantum or stringy corrections beyond the classical saddle-point
    approximation modify or invalidate the boundary dictionary
  - For bulk masses in the window m²_min < m² < m²_min + 1 (where m²_min = −d²/4),
    both quantization choices for the boundary condition are admissible, introducing
    an ambiguity in the dual operator dimension
sources:
- id: W1889142700
  title: Anti de Sitter space and holography
  url: https://doi.org/10.4310/atmp.1998.v2.n2.a2
solves:
- P-anti-de-sitter-space-and-holography
uses:
- boundary_data_extension_via_bulk_equations_of_motion
- on_shell_action_as_generating_functional
- near_boundary_asymptotics_determine_dual_dimension
- holographic_renormalization_of_divergent_bulk_action
breaks_obstacle:
- infinite_bulk_volume_makes_on_shell_action_divergent
- massive_field_boundary_value_ambiguous_without_regulator
- no_practical_recipe_to_compute_observables_from_bulk
depends_on: []
combines_with:
- W2166248051
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 55.95
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Correlation functions in a conformal field theory on the boundary of AdS space are given by the dependence of the supergravity action on the asymptotic behavior at infinity, so that operator dimensions in the CFT are determined by masses of particles in supergravity [s:003].
- **The Trick:** Rather than trying to quantize the boundary CFT directly, one extends boundary field configurations into the bulk as solutions of the supergravity equations of motion, evaluates the classical on-shell action, and reads off CFT observables from that action's dependence on boundary data [s:010].
- **Counterfactual:** Without this bulk-boundary dictionary, Maldacena's conjecture that large-N conformal field theories are governed by supergravity on AdS space would have remained a structural hint with no practical recipe for computing observables [s:003].

## 1. What Was the Problem?
Maldacena had proposed that the large-N limit of certain conformally invariant gauge theories in d dimensions—most notably N=4 super Yang-Mills theory in four dimensions with gauge group SU(N)—is governed by supergravity and string theory on (d+1)-dimensional AdS space times a compact manifold [s:002]. However, Maldacena's original proposal did not supply a precise recipe for computing observables of the conformal field theory in terms of supergravity on AdS [s:003]. The key missing ingredient was a concrete map: given a CFT observable such as a correlation function or an operator dimension, how does one extract it from the bulk gravitational theory? Without such a dictionary, the conjecture could not be tested quantitatively against field-theory calculations [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was that AdS space has a boundary at infinity, and fields in the bulk generically diverge or behave non-trivially near that boundary [s:020]. For massive fields, one cannot find a solution of the equation of motion that simply approaches a constant at infinity—the two roots of the indicial equation give one mode growing as exp(λ₊y) and one decaying as exp(λ₋y), with λ₊ > −d/2 and λ₋ < −d/2 [s:020]. This means the boundary value of a massive field is not simply the field's value at infinity but requires careful regularization. Furthermore, the classical supergravity action evaluated on-shell is divergent because the bulk volume of AdS is infinite, requiring a holographic renormalization procedure analogous to CFT renormalization [s:018][s:019]. No one had previously connected these bulk divergences to CFT anomalies and renormalizations in a systematic way.

## 3. What Solution Worked
Witten proposed that the CFT partition function with a source φ₀ coupled to an operator O equals the supergravity partition function evaluated on the classical solution with boundary value φ₀: exp(∫_{S^d} φ₀ O) = Z_S[φ₀] [s:010]. For massless fields, any boundary data φ₀ on S^d extends uniquely into the bulk by solving the field equations, because there are no nonzero square-integrable solutions of the Laplace equation on AdS [s:007]. For massive fields, the boundary data φ₀ is a "function" whose conformal dimension Δ = λ₊ + d is determined by the bulk mass via the relation Δ(Δ − d) = m² [s:021][s:022]. The on-shell supergravity action, evaluated as a functional of boundary sources, becomes the generating functional of CFT correlation functions [s:010]. This gives a practical recipe: compute classical supergravity tree diagrams in the bulk to obtain large-N CFT correlation functions [s:003].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Identify the boundary of AdS_{d+1} with the d-dimensional conformal compactification of R^d, where the boundary metric has only a conformal structure preserved by SO(1, d+1) [s:006].
2. For each bulk field, solve its equation of motion with prescribed boundary values; uniqueness follows because no nonzero square-integrable solution of the Laplace equation exists on AdS [s:007].
3. Evaluate the classical supergravity action on the solution; this on-shell action I(φ₀) is a functional of the boundary data [s:010].
4. For massless scalars, the two-point function is obtained by reducing the action to a surface integral at the boundary, yielding the expected CFT two-point function form [s:013].
5. For gauge fields, the same procedure gives the two-point function of a conserved current with the correct form, and the Chern-Simons term in the bulk reproduces the chiral anomaly on the boundary [s:015][s:016].
6. For massive scalars, the near-boundary behavior φ ~ x₀^Δ determines the conformal dimension Δ = λ₊ + d, and the on-shell action gives the two-point function of an operator of that dimension [s:021].
7. Kaluza-Klein modes of Type IIB supergravity on AdS₅ × S⁵ match with chiral operators of N=4 super Yang-Mills in four dimensions, providing quantitative confirmation [s:001].

## 5. Concrete Walkthrough / Core Equation
The core algebraic identity is the mass-dimension relation for a scalar field in AdS: Δ(Δ − d) = m², where Δ is the conformal dimension of the dual boundary operator and m² is the bulk mass squared [s:022]. Solving the quadratic Δ² − dΔ − m² = 0 gives Δ = d/2 + √(d²/4 + m²). For d = 4 and m² = 0 (massless scalar), we get Δ = 4, matching the conformal dimension of the boundary operator coupled to a massless bulk scalar [s:009]. For d = 4 and m² = −3 (a specific massive mode), Δ = 2 + √(4 + 3) = 2 + √7. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Mass-dimension relation: Delta*(Delta - d) = m^2
# Solve for Delta given d and m^2
def delta_from_mass(d, m2):
    """Return Delta = d/2 + sqrt(d^2/4 + m^2)"""
    return d / 2.0 + np.sqrt(d**2 / 4.0 + m2)

# Case 1: massless scalar in AdS_5 (d=4, m^2=0) -> Delta = 4
d, m2 = 4, 0.0
Delta = delta_from_mass(d, m2)
assert np.isclose(Delta, 4.0), f"Expected Delta=4, got {Delta}"

# Case 2: verify Delta*(Delta - d) = m^2 for arbitrary inputs
d, m2 = 4, 7.0
Delta = delta_from_mass(d, m2)
assert np.isclose(Delta * (Delta - d), m2), "Mass-dimension relation failed"

# Case 3: d=3, m^2=2 -> Delta = 1.5 + sqrt(2.25+2) = 1.5 + sqrt(4.25)
d, m2 = 3, 2.0
Delta = delta_from_mass(d, m2)
assert np.isclose(Delta * (Delta - d), m2), "Mass-dimension relation failed for d=3"
```

## 6. Verification & Where It Breaks
The correspondence is verified quantitatively by matching Kaluza-Klein modes of Type IIB supergravity on AdS₅ × S⁵ with chiral primary operators of N=4 super Yang-Mills theory in four dimensions [s:001]. The 't Hooft large-N scaling is confirmed: the supergravity action is of order N², matching the expected scaling of the CFT partition function [s:010]. The conformal anomaly in even dimensions emerges from logarithmically divergent terms in the regularized on-shell action, matching the standard CFT anomaly structure [s:019]. However, the Graham-Lee uniqueness theorem for extending boundary data into the bulk could fail in regions where the CFT partition function develops nonanalyticity in the large-N limit [s:012]. Such singularities, arising only at large N, signal phase transitions or other non-perturbative phenomena that the classical supergravity approximation cannot capture [s:012]. Stringy and quantum corrections beyond classical supergravity also modify the correspondence at finite coupling [s:003].
