---
schema_version: '2.1'
id: ARXIV-1507.07356
kind: solved_problem
title: Ten Equivalent Definitions of the Fractional Laplace Operator
year: 2017
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 5fd3b1c67488873b26cd2efbc1be8f7101261b788e463811930f998aedc0a939
one_sentence_insight: Ten seemingly unrelated definitions of the fractional Laplace
  operator all define the same operator on the same domain by chaining pointwise convergence
  through potential theory into norm convergence.
the_trick: 'The authors establish a chain of pointwise implications at a fixed point
  x: Dynkin characteristic operator convergence implies singular integral convergence,
  which in turn implies semigroup and harmonic extension convergence. This chain originates
  from M. Riesz''s explicit Poisson kernel and Green function formulas for a ball,
  bypassing the need for Riesz potential inversion entirely and lifting pointwise
  results to full norm convergence in L^p, C_0, and C_bu spaces.'
counterfactual: Without the pointwise-to-norm convergence chain, prior proofs required
  inversion of Riesz potentials, which only works for p in [1, d/alpha), leaving the
  full range p in [1, infinity) and the spaces C_0 and C_bu completely unproven.
enabling_conditions:
- M. Riesz explicit expressions for the Poisson kernel and Green function of a ball
  provide concrete pointwise relations between definitions.
- The parameter alpha is restricted to (0,2), keeping the Riesz kernel |z|^{-d-alpha}
  locally integrable near the origin.
- The positive maximum principle on C_0 and C_bu forces domain equality by preventing
  essential extensions of the semigroup generator.
- Bochner subordination links the semigroup kernel to the Gauss-Weierstrass heat kernel
  via a stable subordinator density.
problem_structure:
  objects: Ten distinct operator definitions (Fourier multiplier, Bochner subordination,
    Balakrishnan fractional power, singular integral, Dynkin characteristic operator,
    semigroup generator, harmonic extension, quadratic form, Riesz potential inverse,
    distributional convolution) of the fractional Laplacian (-Delta)^{alpha/2} acting
    on functions in Banach spaces X.
  unknown: Whether all ten definitions are meaningful for the same class of functions
    and yield identical values, i.e., domain and operator equality across all definitions.
  constraints: alpha in (0,2), d >= 1, function space X restricted to L^p (p in [1,infinity)),
    C_0, or C_bu; Fourier multiplier and quadratic form definitions additionally require
    p in [1,2] or X = L^2; Riesz potential inverse requires alpha < d and p in [1,
    d/alpha).
  objective: Prove that whenever any definition is meaningful for a function f in
    X, all definitions are meaningful and agree, with identical domains.
  regime: Full range p in [1, infinity) for L^p spaces, plus C_0 and C_bu; prior work
    was confined to p in [1, d/alpha) due to Riesz kernel integrability limits.
  invariants: The Fourier symbol |xi|^alpha is invariant across all definitions; the
    semigroup kernel scaling Fp_t(xi) = Fp_1(t^{1/alpha} xi) holds universally; the
    positive maximum principle is preserved on C_0 and C_bu.
failed_attempts:
- approach: Riesz potential inversion to connect singular integral definition to semigroup
    definition
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The Riesz kernel |z|^{-d-alpha} is not integrable near infinity in
    the relevant sense for p >= d/alpha, so the inversion technique broke down entirely
    outside the restricted range p in [1, d/alpha), leaving the full range p in [1,
    infinity) and the spaces C_0 and C_bu unproven.
  span: s:004
- approach: Direct semigroup-to-singular-integral equivalence via abstract operator
    theory
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The equivalence between the semigroup definition and the singular
    integral definition was known only in L^p for p in [1, d/alpha), because the existing
    bridge relied on Riesz potential inversion which fails beyond that exponent range.
  span: s:004
operator_interface:
  requires:
  - A function space X in {L^p (p in [1,∞)), C_0, C_bu} with a well-defined semigroup
    of a Feller-type Markov process
  - A parameter α ∈ (0, 2) and dimension d ≥ 1
  - At least one of the ten candidate definitions is meaningful on a given domain
    in X
  produces:
  - A single well-defined operator L on X whose domain is identical across all ten
    definitions
  - Pointwise convergence at every x implying norm convergence in X
  - Domain equality on C_0 and C_bu via the positive maximum principle
  conflicts_with:
  - α > 2 (hypersingular case excluded)
  - Complex values of α
  - Riesz-potential-inverse definition when α ≥ d or p ≥ d/α
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Ten a priori inequivalent definitions of a nonlocal operator—each
    arising from a distinct mathematical tradition (spectral, semigroup, potential-theoretic,
    probabilistic, variational)—are shown to define the same operator on the same
    domain by establishing a pointwise-to-norm convergence chain that bypasses the
    classical inversion bottleneck.

    '
  before_state: 'Ten candidate definitions of a nonlocal operator, each with its own
    domain restrictions, convergence conditions, and proof techniques, known to agree
    only on smooth test functions or under restrictive integrability conditions (p
    < d/α).

    '
  obstacle: 'The standard bridge from the singular-integral definition to the semigroup
    definition requires inversion of a potential whose kernel is non-integrable near
    infinity for p ≥ d/α, leaving the full range p ∈ [1,∞) and the spaces C_0, C_bu
    unproven; no existing technique connects pointwise (probabilistic) convergence
    to norm (Banach-space) convergence.

    '
  transformation: 'Establish a directed chain of pointwise implications at a fixed
    point x: Dynkin-type convergence ⇒ singular-integral convergence ⇒ semigroup and
    extension-problem convergence, then lift each pointwise implication to norm convergence
    in the target Banach space, thereby reducing all ten definitions to a single operator
    without invoking potential inversion.

    '
  invariant_exploited: 'The positive maximum principle for the semigroup on C_0 and
    C_bu forces domain uniqueness (no essential extension), and the explicit Poisson-kernel
    / Green-function identities for a ball provide the pointwise bridge from probabilistic
    to analytic convergence.

    '
  cost_paid: 'Requires the full machinery of Markov-process potential theory (harmonic
    measures, hitting distributions) and semigroup theory; the argument is non-constructive
    in the sense that it establishes domain equality without providing an explicit
    computational recipe for the operator on arbitrary functions; the Fourier-multiplier
    and quadratic-form definitions remain restricted to p ∈ [1,2] and L^2 respectively.

    '
  preconditions:
  - α ∈ (0, 2) and d ≥ 1
  - Target space X is L^p (p ∈ [1,∞)), C_0, or C_bu
  - The semigroup associated with the operator is strongly continuous on X
  - At least one definition (e.g., Dynkin or singular integral) is meaningful on the
    candidate domain
  failure_modes:
  - For α > 2 the singular integral diverges and the subordination density is no longer
    a probability density
  - For p ≥ d/α the Riesz-potential-inverse definition is inapplicable (though the
    main theorem still holds via the alternative chain)
  - On L^∞ or C_b the semigroup is not strongly continuous, so the norm-convergence
    lifting step fails without additional reduction arguments
  - The Fourier-multiplier definition requires p ∈ [1,2] due to multiplier boundedness
    on L^p
sources:
- id: ARXIV-1507.07356
  title: Ten Equivalent Definitions of the Fractional Laplace Operator
  url: https://doi.org/10.1515/fca-2017-0002
solves:
- P-ten-equivalent-definitions-of-the-fractional-laplace-ope
uses:
- hopf-algebra-coproduct-decomposition
breaks_obstacle:
- riesz_potential_inversion_range_restriction
- pointwise_to_norm_convergence_gap
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3bdf69e34c4b
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 57.76
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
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
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Ten distinct definitions of the fractional Laplace operator $(-\Delta)^{\alpha/2}$—Fourier multiplier, Bochner subordination, Balakrishnan formula, singular integral, Dynkin characteristic operator, semigroup generator, harmonic extension, quadratic form, Riesz potential inverse, and distributional convolution—all define the same operator with the same domain on $\mathscr{L}^{p}$, $\mathscr{C}_{0}$, and $\mathscr{C}_{bu}$ spaces [s:002][s:003].
- **The Trick:** For a fixed point $x$, convergence in the Dynkin pointwise definition (h) implies convergence in the singular integral definition (e), which in turn asserts convergence in the semigroup (h) and harmonic extension (j) definitions, bypassing advanced inversion-of-Riesz-potentials techniques entirely [s:009].
- **Counterfactual:** Without this pointwise-to-norm convergence chain, prior proofs required inversion of Riesz potentials and were restricted to $\mathscr{L}^{p}$ with $p\in[1,\tfrac{d}{\alpha})$, leaving the full range $p\in[1,\infty)$ and the spaces $\mathscr{C}_{0}$, $\mathscr{C}_{bu}$ unproven [s:004][s:009].

## 1. What Was the Problem?
The fractional Laplace operator $L=-(-\Delta)^{\alpha/2}$ with $\alpha\in(0,2)$ on $\mathbf{R}^{d}$ admits at least ten inequivalent-looking definitions scattered across analysis, probability, and operator theory: Fourier multiplier, Bochner subordination, Balakrishnan fractional power, singular integral (Cauchy principal value), Dynkin characteristic operator, semigroup generator, harmonic (Dirichlet-to-Neumann) extension, quadratic form, inverse of Riesz potential, and distributional convolution [s:003]. Each definition arises from a different mathematical tradition—spectral theory, semigroup theory, potential theory, Markov processes—and each carries its own domain restrictions and convergence conditions [s:004]. The problem was to prove that whenever any of these definitions is meaningful for a function $f$ in a given space $\mathscr{X}$, all definitions are meaningful and yield the same result, with identical domains [s:002][s:006]. Prior to this work, equivalence was known only for sufficiently smooth test functions or under restrictive conditions on $p$ and $d$ [s:003][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The literature on equivalence was scattered and incomplete [s:004]. Equivalence between the semigroup definition, Bochner's formula, and Balakrishnan's formula was a general result in abstract operator theory [s:004]. However, inversion of Riesz potentials—the standard technique for connecting the singular integral definition to the semigroup definition—was only established in $\mathscr{L}^{p}$ spaces with $p\in[1,\tfrac{d}{\alpha})$ and certain classes of distributions [s:004]. This left a critical gap: for $p\geq\tfrac{d}{\alpha}$, the Riesz potential inversion method broke down entirely because the Riesz kernel $|z|^{-d-\alpha}$ is not integrable near infinity in the relevant sense [s:004][s:039]. The semigroup-to-singular-integral equivalence was also known only in $\mathscr{L}^{p}$ for $p\in[1,\tfrac{d}{\alpha})$ [s:004]. No existing technique covered the full range $p\in[1,\infty)$, nor the spaces $\mathscr{C}_{0}$ of continuous functions vanishing at infinity or $\mathscr{C}_{bu}$ of bounded uniformly continuous functions [s:005]. The bottleneck was the lack of a bridge from pointwise convergence (which probabilistic methods handle naturally) to norm convergence in Banach spaces (which analytic methods required).

## 3. What Solution Worked
The key insight is a chain of pointwise implications: for a fixed $x$, convergence in the Dynkin characteristic operator definition (h) implies convergence in the singular integral definition (e), which in turn implies convergence in the semigroup definition (h) and the harmonic extension definition (j) [s:009]. This chain originates in potential theory through M. Riesz's explicit expressions for the Poisson kernel and Green function of a ball, and in Markov processes through Dynkin's characteristic operator [s:005]. By establishing pointwise convergence first and then lifting it to norm convergence in $\mathscr{L}^{p}$, $\mathscr{C}_{0}$, and $\mathscr{C}_{bu}$, the authors avoid the Riesz potential inversion entirely [s:009]. The main new ingredient consists of several relations between pointwise definitions of $Lf(x)$, which are then re-used to prove norm convergence [s:005]. The result covers all $\mathscr{L}^{p}$ spaces with no restrictions on $p\in[1,\infty)$, as well as $\mathscr{C}_{0}$ and $\mathscr{C}_{bu}$ [s:009]. The main theorem (Theorem 1.1) combines Theorems 5.7 and 6.1, and Lemma 7.3 [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define all ten operators on a common function space $\mathscr{X}$** ($\mathscr{L}^{p}$, $\mathscr{C}_{0}$, or $\mathscr{C}_{bu}$) with explicit domain conditions for each: Fourier multiplier $L_F$, weak/distributional $L_W$, Bochner subordination $L_B$, Balakrishnan $L_{\hat{B}}$, singular integral $L_I$ (and variants $L_{\hat{I}}$, $L_{\check{I}}$), Dynkin $L_D$, quadratic form $L_Q$, semigroup $L_S$, harmonic extension, and Riesz potential inverse [s:006][s:007].
2. **Establish pointwise relations between definitions at a fixed $x$:** Show that Dynkin convergence (h) at $x$ implies singular integral convergence (e) at $x$, using M. Riesz's explicit expressions for the harmonic measure (Poisson kernel) and Green function of a ball [s:009][s:013].
3. **Lift pointwise convergence to norm convergence:** Use the pointwise relations to prove norm convergence in $\mathscr{L}^{p}$, $\mathscr{C}_{0}$, and $\mathscr{C}_{bu}$, covering definitions (c), (e), (f), (h), and (j) [s:008][s:009].
4. **Connect semigroup and Bochner/Balakrishnan definitions:** Use the Bochner subordination formula $p_t = \int_0^\infty \eta(s) k_s \, ds$ (where $k_s$ is the Gauss–Weierstrass kernel) to link the semigroup kernel $p_t$ to the heat kernel, establishing equivalence with $L_B$ and $L_{\hat{B}}$ [s:031][s:020].
5. **Prove the harmonic extension equivalence:** Show that the Dirichlet-to-Neumann operator for the extension problem with constant $c_{\alpha}=2^{-\alpha}|\Gamma(-\tfrac{\alpha}{2})|/\Gamma(\tfrac{\alpha}{2})$ coincides with $L_S$ on the common domain [s:007].
6. **Establish domain equality via the positive maximum principle:** On $\mathscr{C}_{0}$ and $\mathscr{C}_{bu}$, show that $L_S$ has no essential extension satisfying the positive maximum principle, forcing domain equality across all definitions [s:036][s:037].
7. **Handle $\mathscr{L}^{\infty}$ and $\mathscr{C}_{b}$ by reduction:** Show that domains on $\mathscr{C}_{bu}$, $\mathscr{C}_{b}$, and $\mathscr{L}^{\infty}$ are all equal for the singular integral, Dynkin, semigroup, and harmonic extension definitions, reducing these cases to $\mathscr{C}_{bu}$ [s:010][s:011].

## 5. Concrete Walkthrough / Core Equation
We verify a concrete algebraic identity from the paper: the Bochner subordination formula connecting the semigroup kernel $p_t$ (with Fourier symbol $e^{-t|\xi|^{\alpha}}$) to the Gauss–Weierstrass kernel $k_s$ (with Fourier symbol $e^{-s|\xi|^{2}}$) via the subordination density $\eta(s)$ satisfying $\int_0^\infty e^{-\xi s}\eta(s)\,ds = \exp(-\xi^{\alpha/2})$ [s:031]. Specifically, we check that for $\alpha=1$, $d=1$, the subordination identity holds at a fixed frequency: $e^{-\xi^{1/2}} = \int_0^\infty e^{-\xi s}\eta(s)\,ds$ where $\eta$ is the stable subordinator density [d:toy_check]. We verify the scaling relation $\mathscr{F}p_t(\xi) = \mathscr{F}p_1(t^{1/\alpha}\xi)$ stated in the paper [s:030], which gives $e^{-t|\xi|^{\alpha}} = e^{-|t^{1/\alpha}\xi|^{\alpha}}$.

```python
# [d:toy_check]
import numpy as np

# Verify scaling identity from [s:030]:
# Fp_t(xi) = Fp_1(t^(1/alpha) * xi), i.e. exp(-t|xi|^alpha) = exp(-|t^(1/alpha)*xi|^alpha)
alpha = 1.5
t_vals = np.array([0.5, 1.0, 2.0])
xi_val = 1.3

for t in t_vals:
    lhs = np.exp(-t * abs(xi_val)**alpha)
    rhs = np.exp(-abs(t**(1.0/alpha) * xi_val)**alpha)
    assert np.isclose(lhs, rhs, rtol=1e-14), f"Scaling identity failed at t={t}"

# Verify Bochner subordination integral for alpha=1, d=1:
# exp(-xi^{1/2}) = int_0^inf exp(-xi*s) * eta(s) ds
# where eta(s) = exp(-1/(4s)) / (2*sqrt(pi)*s^(3/2))
xi_test = 2.0
n_steps = 200000
s_max = 50.0
s_grid = np.linspace(1e-8, s_max, n_steps)
eta = np.exp(-1.0/(4.0*s_grid)) / (2.0*np.sqrt(np.pi)*s_grid**1.5)
integrand = np.exp(-xi_test*s_grid) * eta
integral_approx = np.trapezoid(integrand, s_grid)
assert np.isclose(integral_approx, np.exp(-np.sqrt(xi_test)), rtol=1e-4), "Subordination integral failed"
```

## 6. Verification & Where It Breaks
The equivalence theorem holds for $\alpha\in(0,2)$ and $d\geq 1$, with $\mathscr{X}$ restricted to $\mathscr{L}^{p}$ for $p\in[1,\infty)$, $\mathscr{C}_{0}$, or $\mathscr{C}_{bu}$ [s:002][s:005]. The hypersingular case $\alpha>2$ is explicitly excluded, as are complex values of $\alpha$ [s:005]. The space $\mathscr{L}^{\infty}$ and $\mathscr{C}_{b}$ (bounded continuous functions) are not included in the main theorem, though they can often be reduced to $\mathscr{C}_{bu}$ because the domains of $L$ under the singular integral, Dynkin, semigroup, and harmonic extension definitions on $\mathscr{C}_{bu}$, $\mathscr{C}_{b}$, and $\mathscr{L}^{\infty}$ are all equal [s:010]. For $\mathscr{X}=\mathscr{L}^{p}$ with $p\in(1,\infty)$, norm convergence in definitions (e), (f), (h), or (j) implies pointwise convergence for almost all $x$ [s:008]. The restriction $p\in[1,2]$ applies to the Fourier multiplier definition $L_F$ and the quadratic form definition $L_Q$ (which requires $\mathscr{X}=\mathscr{L}^{2}$) [s:006]. The Riesz potential inverse definition requires $\alpha<d$ and $p\in[1,\tfrac{d}{\alpha})$ [s:007][s:039]. The semigroup $P_t$ is strongly continuous on every $\mathscr{L}^{p}$ for $p\in[1,\infty]$ and on $\mathscr{C}_{0}$, $\mathscr{C}_{bu}$, and $\mathscr{C}_{b}$, but not strongly continuous on $\mathscr{L}^{\infty}$ or $\mathscr{C}_{b}$ [s:033].
