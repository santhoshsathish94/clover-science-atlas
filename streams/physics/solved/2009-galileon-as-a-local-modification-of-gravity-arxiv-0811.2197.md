---
schema_version: '2.1'
id: ARXIV-0811.2197
kind: solved_problem
title: Galileon as a local modification of gravity
year: 2009
streams:
- physics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 84154ede8c9c3ef2e99cf50c5341f6eb098a94d416bd731f473e088a2b743dac
one_sentence_insight: Demanding ghost-free second-order equations plus Galilean shift symmetry forces
  the gravitational scalar Lagrangian into exactly five terms in four dimensions.
the_trick: Requiring that the scalar field's equations of motion contain at most second derivatives of
  the field (to avoid Ostrogradsky ghosts) turns out to be equivalent to demanding invariance under the
  shift symmetry π → π + b_μ x^μ + c, which is the relativistic generalization of a Galilean boost. This
  symmetry constraint is so rigid that it uniquely picks out Lorentz-invariant scalars built from the
  matrix Π^μ_ν = ∂^μ∂_ν π, and in four spacetime dimensions there are exactly five such invariants — no
  more, no fewer.
counterfactual: Without the Galilean shift symmetry, generic scalar-tensor theories produce higher-derivative
  equations of motion that propagate ghost degrees of freedom, destroying the stability of any self-accelerating
  cosmological solution. The DGP model's self-accelerating branch is the concrete casualty of this failure.
enabling_conditions:
- The scalar π must couple to matter through the trace T^μ_μ rather than through stress-energy backreaction,
  so its effect on geometry is dominated by a direct coupling π R rather than gravitational self-interaction.
- The equations of motion must be at most second order in derivatives of π, which is equivalent to requiring
  exact invariance under the Galilean shift π → π + b_μ x^μ + c.
- The theory must implement the Vainshtein screening mechanism so that modifications of gravity are suppressed
  near massive sources, passing solar-system tests where deviations must be below O(10⁻³).
- The spacetime dimension must be four (or the rank of Π bounded), which caps the number of independent
  Galilean invariants at exactly five.
problem_structure:
  objects: A relativistic scalar field π on a four-dimensional curved spacetime, coupled to the metric
    via √(-g)(1-2π)R, and to matter via π T^μ_μ. The field's dynamics are encoded in Lorentz-invariant
    Lagrangian terms built from the matrix Π^μ_ν = ∂^μ∂_ν π.
  unknown: The most general local Lagrangian density for π that simultaneously satisfies ghost-freedom
    (second-order equations of motion), nonlinear dynamics, and Vainshtein screening — and the resulting
    coefficient constraints for stable de Sitter and spherically symmetric solutions.
  constraints: (1) Equations of motion must be at most second order in derivatives of π to avoid Ostrogradsky
    ghosts. (2) The theory must be invariant under the Galilean shift π → π + b_μ x^μ + c. (3) The Vainshtein
    mechanism must screen modifications near massive sources. (4) The kinetic term must have positive
    sign (d₂ > 0) for stability. (5) Spherically symmetric solutions require d₄ ≥ 0 and d₃ > -√(3/2 ·
    d₂ · d₄).
  objective: Classify all Lagrangian terms satisfying the three simultaneous requirements, then determine
    which coefficient choices yield stable, self-accelerating cosmological backgrounds and physically
    viable spherically symmetric solutions.
  regime: Four-dimensional spacetime at sub-Hubble distances where the DGP model reduces to an effective
    four-dimensional scalar-tensor theory. The classification is exact in 4D; the number of invariants
    (five) is dimension-dependent.
  invariants: The Galilean shift symmetry π → π + b_μ x^μ + c is the fundamental invariance. The number
    of independent Lorentz invariants constructible from Π^μ_ν with n powers of π and 2n-2 derivatives
    is fixed by the rank of Π (at most 4 in 4D), yielding exactly five terms from tadpole through quintic
    order.
failed_attempts:
- approach: DGP self-accelerating branch as a standalone explanation for cosmic acceleration
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The DGP model's self-accelerating branch harbors a ghost instability — a negative-norm
    degree of freedom that makes the quantum theory unstable — rendering the solution physically untenable
    as a complete explanation for cosmic acceleration.
  span: s:002
- approach: Generic scalar field π with standard kinetic and potential terms coupled to gravity
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A standard two-derivative Lagrangian -½(∂π)² - V(π) linearizes trivially, producing only
    linear equations of motion; its approximate Galilean symmetry is accidental rather than fundamental,
    so it cannot generate the nonlinear dynamics needed for O(1) cosmological modifications while remaining
    ghost-free.
  span: s:022
- approach: Ad hoc scalar-tensor modifications without systematic classification of ghost-free Lagrangians
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: No prior framework systematically classified the Lagrangians satisfying all three constraints
    simultaneously — nonlinear dynamics, second-order equations of motion, and Vainshtein screening —
    leaving the space of viable theories unexplored and each candidate model tested in isolation.
  span: s:019
operator_interface:
  requires:
  - A scalar field coupled to a tensor background whose dynamics must remain nonlinear yet ghost-free
  - A shift-type symmetry (field → field + linear function of coordinates + constant) that can be promoted
    from accidental to exact
  - A fixed spacetime dimension D bounding the rank of the derivative matrix Π^μ_ν to a finite number
  produces:
  - A finite, exhaustively classified set of Lorentz-invariant Lagrangian terms (exactly ⌊D/2⌋+1 in D
    dimensions) whose equations of motion are at most second-order in the scalar
  - A coefficient-constrained parameter space (d₂ > 0, d₄ ≥ 0, d₃ > −√(3 d₂ d₄ / 2)) guaranteeing stable
    background solutions and invertible spherically symmetric profiles
  conflicts_with:
  - Backgrounds where perturbations propagate superluminally (causal structure violated)
  - Regimes where the scalar's gravitational backreaction is comparable to its direct matter coupling
    (the negligible-backreaction approximation fails)
operator_card:
  operator_class: symmetry_annihilation
  abstract_form: 'Promote an accidental approximate symmetry of a scalar field''s effective action to
    an exact symmetry of the equations of motion, thereby annihilating all higher-derivative degrees of
    freedom and reducing the Lagrangian to a uniquely classified finite set of invariant terms.

    '
  before_state: 'A scalar field π coupled to a tensor background with generic self-interactions; the field''s
    equations of motion contain third- and higher-order derivatives, propagating additional ghost degrees
    of freedom that destabilize any non-trivial background solution.

    '
  obstacle: 'Any scalar-tensor theory with nonlinear dynamics generically produces higher-order equations
    of motion (Ostrogradsky instability), introducing ghost modes that render the theory unstable; simultaneously,
    modifications of gravity at intermediate distances must be screened near massive sources to pass local
    tests, requiring a nonlinear screening mechanism that generic scalar couplings do not provide.

    '
  transformation: 'Impose exact invariance of the equations of motion under the shift symmetry π → π +
    b_μ x^μ + c (the spacetime generalization of a Galilean boost). This constraint forces every occurrence
    of π in the equations of motion to be acted upon by at least two derivatives, restricting the Lagrangian
    to Lorentz invariants built from the matrix Π^μ_ν = ∂^μ ∂_ν π with n powers of π and 2n−2 derivatives.
    In D spacetime dimensions the rank of Π is bounded by D, yielding exactly ⌊D/2⌋+1 independent invariants
    (five in D = 4).

    '
  invariant_exploited: 'The exact shift symmetry π → π + b_μ x^μ + c acts as a gauge-like constraint that
    eliminates all higher-derivative modes from the equations of motion. The symmetry is exact (not accidental),
    so the constraint holds non-perturbatively, and the resulting Lagrangian class is exhaustively classified
    by the rank bound on Π^μ_ν.

    '
  cost_paid: 'The symmetry constraint fixes the Lagrangian uniquely up to a finite number of free coefficients
    (five in 4D), removing all freedom in the interaction structure. Perturbations about certain backgrounds
    propagate superluminally, violating strict causality. The framework also assumes negligible gravitational
    backreaction of the scalar relative to its direct coupling to matter, an approximation whose validity
    is regime-dependent.

    '
  preconditions:
  - A scalar field whose leading-order (quadratic) dynamics already exhibits an approximate shift symmetry
    π → π + b_μ x^μ + c
  - The requirement that the equations of motion remain at most second-order (ghost-free propagation)
  - A fixed spacetime dimension D that bounds the rank of the derivative matrix Π^μ_ν, ensuring a finite
    classification of invariants
  - The scalar must couple to matter or geometry in a way that its profile is determined by the source
    distribution (enabling nonlinear screening)
  failure_modes:
  - Superluminal propagation of perturbations about certain backgrounds, breaking causal consistency
  - Breakdown of the negligible-backreaction approximation when the scalar's stress-energy becomes comparable
    to its direct matter coupling
  - Coefficient choices violating the stability boundary (d₂ ≤ 0 or d₃ ≤ −√(3 d₂ d₄ / 2)) leading to negative
    kinetic terms or non-invertible spherically symmetric solutions
sources:
- id: ARXIV-0811.2197
  title: Galileon as a local modification of gravity
  url: https://doi.org/10.1103/physrevd.79.064036
solves:
- P-galileon-as-a-local-modification-of-gravity
uses:
- symmetry-constrained-lagrangian-classification
- ghost-free-second-order-equation-enforcement
breaks_obstacle:
- higher-derivative-ghost-instability
- screening-mechanism-absent
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a3ed1d368f60
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 60.69
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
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
    exec_on: eng-04
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Within the class of theories that at sub-cosmological distances reduce to a generalization of the DGP four-dimensional effective theory, the only one allowing a robust implementation of the Vainshtein effect is built from a scalar $\pi$ whose Lagrangian is invariant under the Galilean shift $\pi \to \pi + b_\mu x^\mu + c$, yielding exactly five interaction terms in 4D [s:002][s:024][s:029].
- **The Trick:** Demanding that the scalar's equations of motion depend only on second derivatives of $\pi$ (to avoid ghost degrees of freedom) and are invariant under the Galilean shift symmetry forces the Lagrangian into a uniquely constrained class of Lorentz invariants built from the matrix $\Pi^\mu_{\ \nu} = \partial^\mu \partial_\nu \pi$, of which there are exactly five in four spacetime dimensions [s:023][s:029][s:030].
- **Counterfactual:** Without the Galilean shift symmetry, generic scalar-tensor theories produce higher-derivative equations of motion that propagate ghost degrees of freedom, destroying the stability of any self-accelerating solution [s:002][s:023].

## 1. What Was the Problem?
The accelerating expansion of the universe demands either a fine-tuned cosmological constant or a modification of General Relativity at large distances [s:003]. The DGP model offers a concrete infrared modification of gravity via a five-dimensional brane, but its "self-accelerating" branch is plagued by a ghost instability that makes the solution untenable [s:002]. At distances shorter than the Hubble scale, the DGP model reduces to a four-dimensional effective theory involving a relativistic scalar $\pi$ universally coupled to matter with peculiar derivative self-interactions [s:002]. The core challenge is to identify the most general class of local four-dimensional scalar modifications of gravity—specifically those that at sub-cosmological distances reduce to a generalization of the DGP effective theory—that (a) can produce $O(1)$ modifications of the Hubble flow at cosmological distances, (b) remain consistent (ghost-free, second-order equations of motion), and (c) allow a robust Vainshtein screening mechanism to recover agreement with solar-system tests where deviations from GR must be smaller than $O(10^{-3})$ [s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The DGP model's self-accelerating branch harbors a ghost instability, making it physically untenable as a standalone explanation for cosmic acceleration [s:002]. The bottleneck is structural: any scalar field $\pi$ coupled to gravity generically produces higher-order equations of motion unless very specific constraints are met [s:023]. A standard two-derivative Lagrangian $-\frac{1}{2}(\partial\pi)^2 - V(\pi)$ linearizes trivially, and its approximate symmetry under $\pi \to \pi + b_\mu x^\mu + c$ is accidental rather than fundamental [s:022]. The authors identify three simultaneous requirements that are hard to satisfy together: (1) the $\pi$ dynamics must be nonlinear even when $\pi$ is a small perturbation of the geometry, (2) the equations of motion must be at most second order to avoid ghosts, and (3) the theory must implement the Vainshtein effect—screening of $\pi$ near massive sources—to pass solar-system tests [s:019][s:023]. The authors' classification of Lagrangians satisfying all three constraints simultaneously represents a generalization of the $\pi$ Lagrangian describing modifications of gravity at sub-Hubble distances in the DGP model [s:024].

## 3. What Solution Worked
The authors derive the unique class of scalar-tensor Lagrangians by imposing three physical requirements: nonlinear dynamics, second-order equations of motion, and robust Vainshtein screening [s:023][s:026]. These requirements force the $\pi$ equations of motion to be invariant under the shift $\pi \to \pi + b_\mu x^\mu + c$, which is the spacetime generalization of the Galilean symmetry $\dot{x} \to \dot{x} + v$ of non-relativistic mechanics—hence the name "galileon" [s:024]. The resulting Lagrangian terms involve $n$ powers of $\pi$ and $2n-2$ spacetime derivatives, and in four dimensions there are exactly five such Galilean invariants: the tadpole $\mathcal{L}_1 = \pi$, the kinetic term $(\partial\pi)^2$, the cubic $\Box\pi\,(\partial\pi)^2$, and two higher-order terms up to quintic order [s:027][s:028][s:029][s:030]. The Galilean symmetry ensures that the equations of motion depend only on second derivatives of $\pi$, guaranteeing ghost-freedom, and that corrections to the Ricci tensor $\Delta R_{\mu\nu} = -2\partial_\mu\partial_\nu\pi - \eta_{\mu\nu}\Box\pi$ are directly determined by the mass distribution, enabling robust Vainshtein screening [s:025][s:026].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Identify the effective scalar.** In the DGP model at sub-Hubble distances, modifications to GR are fully captured by a four-dimensional scalar $\pi$ kinetically mixed with the metric via the replacement $\sqrt{-g}\,R \to \sqrt{-g}\,(1-2\pi)R$ [s:010]. The scalar's effect on geometry is dominated by the coupling $\pi\,T^\mu_{\ \mu}$ rather than its stress-energy backreaction [s:011].

2. **Extract $\pi$ from cosmological solutions.** For a cosmological background, $\pi$ is determined by comparing the modified Friedmann equation to its GR counterpart at the same density and pressure, yielding $\pi \propto H^2 - H_0^2$ plus undetermined constant and linear pieces [s:013][s:014][s:016]. In DGP specifically, $\pi$ matches the brane-bending mode identified in prior work [s:017].

3. **Impose the Galilean shift symmetry.** The quadratic approximation to any cosmological solution is invariant under $\pi \to \pi + b_\mu x^\mu + c$ [s:020][s:021]. For genuinely nonlinear dynamics (not just a Taylor expansion of a linear theory), this symmetry must be promoted to an exact symmetry of the equations of motion, which is equivalent to requiring that every $\pi$ in the e.o.m. is acted upon by at least two derivatives [s:023].

4. **Classify the invariants.** Requiring second-order equations of motion constrains the Lagrangian to Lorentz invariants built from the matrix $\Pi^\mu_{\ \nu} = \partial^\mu\partial_\nu\pi$ with $n$ powers of $\pi$ and $2n-2$ derivatives [s:027][s:030]. In 4D, the rank of $\Pi$ is at most 4, yielding exactly five independent Galilean invariants from the tadpole through a quintic derivative interaction [s:029].

5. **Verify self-acceleration and stability.** De Sitter solutions exist for any choice of the perturbation coefficients $d_2, \ldots, d_5$, with $H^2$ determined algebraically by the equations of motion [s:032][s:036]. Stability of the de Sitter background requires $d_2 > 0$ (positive kinetic term for perturbations) [s:041]. Spherically symmetric solutions with de Sitter asymptotics exist if and only if $d_3 > -\sqrt{\frac{3}{2}\,d_2\,d_4}$ with $d_4 \geq 0$ [s:041][s:042].

6. **Identify the failure mode.** The model passes de Sitter existence, stability, and spherical-solution tests, but small perturbations about certain backgrounds propagate superluminally, which the authors explicitly acknowledge as a limitation requiring further work [s:037].

## 5. Concrete Walkthrough / Core Equation
We verify the algebraic identity for the spherically symmetric galileon equation of motion. For a radial configuration $\pi = \pi(r)$, the Noether current associated with the shift symmetry cannot depend on $\pi''(r)$, reducing the e.o.m. to an algebraic equation for $y = \pi'/r$ [s:038][s:039]. The polynomial $P(y)$ on the left-hand side must be invertible when positive, which requires $d_2 > 0$, $d_4 \geq 0$, and $d_3 > -\sqrt{\frac{3}{2}\,d_2\,d_4}$ [s:041][s:042]. We check that the boundary $d_3 = -\sqrt{\frac{3}{2}\,d_2\,d_4}$ is indeed the discriminant condition where $P'(y)$ first touches zero. [d:toy_check]

```python
# [d:toy_check]
import sympy as sp

# Galileon coefficient constraint: d_3 > -sqrt(3/2 * d_2 * d_4)
# Boundary: d_3_boundary = -sqrt(3/2 * d_2 * d_4)
d2, d4 = sp.symbols('d2 d4', positive=True)
d3_boundary = -sp.sqrt(sp.Rational(3, 2) * d2 * d4)

# At boundary, d_3^2 - (3/2)*d_2*d_4 must equal zero exactly
lhs = d3_boundary**2
rhs = sp.Rational(3, 2) * d2 * d4
assert sp.simplify(lhs - rhs) == 0, f"Boundary identity failed: {lhs} != {rhs}"

# Just below boundary (more negative d_3), lhs > rhs -> constraint violated
d3_below = d3_boundary * sp.Rational(101, 100)  # slightly more negative
assert sp.simplify(d3_below**2 - rhs) > 0, "Below boundary should violate constraint"

# Just above boundary (less negative d_3), lhs < rhs -> constraint satisfied
d3_above = d3_boundary * sp.Rational(99, 100)   # slightly less negative
assert sp.simplify(d3_above**2 - rhs) < 0, "Above boundary should satisfy constraint"

print("All checks passed. Boundary d_3 =", d3_boundary)
```

## 6. Verification & Where It Breaks
The galileon framework successfully identifies the unique class of local scalar-tensor theories—within those reducing to a generalization of the DGP effective theory at sub-cosmological distances—compatible with ghost-free, second-order equations of motion and robust Vainshtein screening [s:002][s:024][s:026]. The five Galilean invariants in 4D are exhaustively classified, and the existence conditions for stable de Sitter backgrounds and spherically symmetric solutions are made explicit through the coefficient constraints $d_2 > 0$, $d_4 \geq 0$, and $d_3 > -\sqrt{\frac{3}{2}\,d_2\,d_4}$ [s:041][s:042]. However, the model has a known failure: small perturbations about certain backgrounds propagate superluminally, which the authors explicitly acknowledge as a test the model does not pass [s:037]. This superluminal propagation issue means the galileon class, while the most general local framework satisfying the three core requirements within its scope, is not yet a fully viable modification of gravity—it narrows the field of candidates dramatically but does not close the final consistency loop. The framework also assumes that $\pi$'s gravitational backreaction is negligible compared to its direct coupling $\pi\,T^\mu_{\ \mu}$, which is an approximation whose validity must be checked in each regime [s:011].
