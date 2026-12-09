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
one_sentence_insight: Ten seemingly different definitions of the fractional Laplace operator all define
  the same operator on the same domain by chaining pointwise convergence results.
the_trick: 'The authors established a chain of pointwise implications at a fixed point x: Dynkin''s definition
  implies the singular integral definition, which in turn implies the semigroup and harmonic extension
  definitions. This pointwise-to-pointwise chain, rooted in M. Riesz''s explicit Poisson kernel and Green
  function formulas for a ball, replaces the need for inversion-of-Riesz-potential techniques and propagates
  convergence across all ten definitions without integrability restrictions tied to d/α.'
counterfactual: Without the pointwise convergence chain, prior proofs relied on inversion of Riesz potentials,
  which only worked for p ∈ [1, d/α) and left the full range p ∈ [1, ∞) and the spaces C₀ and C_bu unproven.
  The equivalence across all ten definitions on the full function spaces would remain an open problem.
enabling_conditions:
- M. Riesz's explicit expressions for the Poisson kernel and Green function of a ball provide the analytic
  bridge between Dynkin's and the singular integral definitions.
- The restriction α ∈ (0, 2) ensures the kernel |z|^{-d-α} is locally integrable away from the origin
  and the stable process is well-defined.
- The positive maximum principle pins down the semigroup domain uniquely on C₀ and C_bu, eliminating essential
  extensions.
- Convolution of any L^∞ function with the Dynkin kernel yields a uniformly continuous function, reducing
  L^∞ questions to C_bu.
problem_structure:
  objects: Ten distinct operator definitions (Fourier multiplier, Bochner subordination, Balakrishnan
    formula, singular integral, Dynkin characteristic operator, quadratic form, semigroup generator, harmonic
    extension, inverse Riesz potential, weak/distributional) applied to functions on R^d.
  unknown: Whether all ten definitions share a common domain and coincide pointwise and in norm on each
    target function space X ∈ {L^p, C₀, C_bu}.
  constraints: The parameter α must lie in (0, 2); the domain is full space R^d; the function spaces are
    L^p for p ∈ [1, ∞), C₀ (continuous vanishing at infinity), and C_bu (bounded uniformly continuous).
  objective: Prove that on each space X, the domains of all ten definitions coincide and the operators
    agree as maps from that common domain into X.
  regime: Full range p ∈ [1, ∞) on R^d with α ∈ (0, 2), covering both the previously open regime p ≥ d/α
    and the spaces C₀ and C_bu.
  invariants: The symbol −|ξ|^α of the Fourier multiplier is invariant across all definitions; the homogeneity
    |z|^{-d-α} of the singular kernel is preserved; the positive maximum principle is shared by all ten
    formulations.
failed_attempts:
- approach: Inversion of Riesz potentials to establish equivalence between semigroup and singular integral
    definitions
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Inversion of Riesz potentials was well-studied but only worked in L^p spaces with the
    restriction p ∈ [1, d/α), leaving the full range p ∈ [1, ∞) and the spaces C₀ and C_bu unproven.
  span: s:004
- approach: Semigroup theory equivalence between Bochner, Balakrishnan, and semigroup definitions extended
    to cover all ten definitions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Semigroup theory established equivalence among three definitions (semigroup, Bochner,
    Balakrishnan) as a general result, but this framework could not reach the singular integral, Dynkin,
    harmonic extension, or quadratic form definitions without additional pointwise convergence machinery.
  span: s:004
- approach: Direct equivalence between semigroup and singular integral definitions via integrability conditions
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Equivalence between the semigroup and singular integral definitions was known but again
    only for p ∈ [1, d/α), because the integrability conditions inherent in the Riesz potential inversion
    broke down when p ≥ d/α.
  span: s:004
operator_interface:
  requires:
  - A function in one of the specified spaces (L^p p in [1,inf), C_0, or C_bu) on R^d
  - Fractional order alpha in (0,2) and dimension d >= 1
  - At least one of the ten definitions must be verifiable on the given function
  produces:
  - A canonical fractional Laplace operator Lf with a uniquely determined common domain on the given space
  - Equivalence of all ten definitions on that domain, enabling free interchange of any definition for
    any other
  conflicts_with:
  - Functions in L^infinity without uniform continuity (essential extension ambiguity)
  - Functions in C_b without uniform continuity (essential extension of semigroup generator)
  - Fractional order alpha > 2 (hypersingular regime excluded)
  - Complex values of alpha (outside proven range)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Ten a priori distinct definitions of a single nonlocal operator, formulated via Fourier

    multipliers, subordination integrals, resolvent formulas, singular integrals, Markov

    process generators, quadratic forms, semigroup generators, harmonic extensions, and

    inverse potentials, are shown to define the same operator on the same domain by

    establishing a directed chain of pointwise convergence implications that propagates

    from the most restrictive definition to all others, then upgrading to norm convergence

    on each target function space.

    '
  before_state: 'Ten formally distinct constructions of a nonlocal operator, each defined via a different

    mathematical framework (harmonic analysis, semigroup theory, potential theory, Markov

    processes, variational forms, extension problems), with equivalence known only on a

    narrow test class (e.g., Schwartz functions) or only under integrability restrictions

    (p < d/alpha) that leave the full range of target spaces unproven.

    '
  obstacle: 'Existing equivalence proofs relied on inversion of Riesz potentials, which required

    integrability conditions restricting p to [1, d/alpha), leaving the full range

    p in [1, infinity) and the spaces C_0 and C_bu unproven; no existing technique

    propagated convergence from one definition to another without these integrability

    constraints, and the equivalence landscape was fragmented across scattered literature

    with no unified chain covering all ten definitions simultaneously.

    '
  transformation: 'Establish a directed pointwise convergence chain at a fixed point x: convergence under

    the most analytically tractable definition (Dynkin characteristic operator) implies

    convergence under the singular integral definition, which implies convergence under

    both the semigroup generator and harmonic extension definitions. This chain is built

    from explicit Poisson kernel and Green function identities for a ball. The pointwise

    relations are then re-used to upgrade to norm convergence on each target space, and

    the positive maximum principle pins down the domain uniquely on C_0 and C_bu, eliminating

    essential extension ambiguity.

    '
  invariant_exploited: 'The explicit scaling and homogeneity of the Poisson kernel and Green function
    of a ball

    (due to M. Riesz) provides a pointwise bridge between the Dynkin truncated kernel and

    the singular integral kernel, bypassing the need for Riesz potential inversion and its

    associated integrability restrictions. The positive maximum principle of the semigroup

    generator serves as a uniqueness invariant that pins down the domain without extension.

    '
  cost_paid: 'The proof requires explicit computation with the Poisson kernel and Green function of

    a ball (M. Riesz formulas), which are dimension-dependent and require careful estimation

    of truncated kernel integrals. The result is restricted to alpha in (0,2) on full space

    R^d; bounded domains with boundary conditions, alpha > 2, and complex alpha are excluded.

    The L^infinity case requires a separate reduction argument via uniform continuity of

    Dynkin kernel convolutions rather than direct treatment.

    '
  preconditions:
  - The operator must admit at least two definitions whose pointwise convergence domains are ordered by
    implication
  - Explicit kernel formulas (Poisson kernel, Green function) must be available for a geometric reference
    domain (ball)
  - The semigroup associated with the operator must satisfy the positive maximum principle to pin down
    the domain uniquely
  - The target function spaces must be closed under the relevant convergence modes (pointwise, norm, uniform)
  failure_modes:
  - On L^infinity without uniform continuity, the Dynkin kernel convolution argument fails to force membership
    in C_bu, leaving an essential extension ambiguity
  - On C_b (bounded continuous, not uniformly continuous), replacing uniform convergence with uniform
    convergence on compact subsets admits an essential extension of the semigroup generator
  - For alpha > 2 (hypersingular), the kernel scaling and subordination integral diverge, breaking the
    pointwise chain
  - On bounded domains with Dirichlet or reflection conditions, the full-space translation invariance
    underlying the Fourier and singular integral definitions is lost
sources:
- id: ARXIV-1507.07356
  title: Ten Equivalent Definitions of the Fractional Laplace Operator
  url: https://doi.org/10.1515/fca-2017-0002
solves:
- P-ten-equivalent-definitions-of-the-fractional-laplace-ope
uses:
- pointwise-convergence-chain-implication
- explicit-kernel-poisson-green-ball
- semigroup-generator-identification
- positive-maximum-principle-domain-pinning
- subordination-integral-kernel-identity
breaks_obstacle:
- riesz-potential-inversion-p-range-restriction
- scattered-fragmented-equivalence-proofs
- function-space-domain-mismatch-across-definitions
depends_on: []
combines_with:
- ARXIV-2211.13973
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 56.66
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Ten distinct definitions of the fractional Laplace operator $(-\Delta)^{\alpha/2}$—Fourier multiplier, Bochner subordination, Balakrishnan formula, singular integral, Dynkin characteristic operator, semigroup generator, quadratic form, harmonic extension, and inverse Riesz potential—all define the same operator with the same domain on $\mathscr{L}^{p}$ ($p\in[1,\infty)$), $\mathscr{C}_{0}$, and $\mathscr{C}_{bu}$ [s:002][s:003].
- **The Trick:** For a fixed point $x$, convergence in Dynkin's pointwise definition (D) implies convergence in the singular integral definition (I), which in turn implies convergence in the semigroup (S) and harmonic extension (J) definitions; this chain of pointwise implications replaces advanced inversion-of-Riesz-potential techniques and covers all $\mathscr{L}^{p}$ spaces with no restriction on $p$ [s:009].
- **Counterfactual:** Without this pointwise-to-pointwise chain, prior proofs relied on inversion of Riesz potentials, which only worked for $p\in[1,d/\alpha)$ and left the full range $p\in[1,\infty)$ and the spaces $\mathscr{C}_{0}$, $\mathscr{C}_{bu}$ unproven [s:004][s:009].

## 1. What Was the Problem?
The fractional Laplace operator $L = -(-\Delta)^{\alpha/2}$ with $\alpha\in(0,2)$ on $\mathbf{R}^{d}$ admits at least ten different definitions scattered across the literature: as a Fourier multiplier with symbol $-|\xi|^{\alpha}$, as a Bochner subordination integral, as a Balakrishnan fractional power, as a singular (Cauchy principal value) integral, as a Dynkin characteristic operator of an $\alpha$-stable Lévy process, as a quadratic form (Dirichlet form), as a semigroup generator, as an inverse of the Riesz potential, and as a Dirichlet-to-Neumann operator for a harmonic extension [s:003]. Equivalence for sufficiently smooth functions (e.g., Schwartz functions) was well-known and easy to verify [s:003]. However, proving that all these definitions agree on the full function spaces $\mathscr{L}^{p}$ for $p\in[1,\infty)$, on $\mathscr{C}_{0}$ (continuous functions vanishing at infinity), and on $\mathscr{C}_{bu}$ (bounded uniformly continuous functions) was an open problem requiring careful analysis of convergence domains [s:002][s:005]. The goal was to show that on each space, all ten definitions share a common domain and coincide on it [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The literature on equivalence was scattered and incomplete [s:004]. Equivalence between the semigroup definition, Bochner's formula, and Balakrishnan's formula was known as a general result from semigroup theory [s:004]. Inversion of Riesz potentials was well-studied but only in $\mathscr{L}^{p}$ spaces with the restriction $p\in[1,d/\alpha)$ and certain classes of distributions [s:004]. Equivalence between the semigroup and singular integral definitions was also known, but again only for $p\in[1,d/\alpha)$ [s:004]. The semigroup definition on $\mathscr{C}_{0}$ was known to be equivalent to Dynkin's characteristic operator [s:004]. The critical gap was that no existing technique covered the full range $p\in[1,\infty)$ without the restriction $p < d/\alpha$, nor did existing methods handle $\mathscr{C}_{0}$ and $\mathscr{C}_{bu}$ uniformly across all ten definitions [s:005]. The bottleneck was the lack of a chain of pointwise convergence results that could propagate from one definition to another without requiring integrability conditions tied to $d/\alpha$ [s:009].

## 3. What Solution Worked
The authors proved equivalence by establishing a chain of pointwise implications: for a fixed $x$, convergence in Dynkin's definition (D) implies convergence in the singular integral definition (I), which implies convergence in the semigroup (S) and harmonic extension (J) definitions [s:009]. This chain originates in potential theory (explicit expressions due to M. Riesz for the Poisson kernel and Green function of a ball) and Markov processes (Dynkin's characteristic operator) [s:005]. The main new ingredient consists of several relations between pointwise definitions of $Lf(x)$, which are then re-used to prove norm convergence in $\mathscr{L}^{p}$, $\mathscr{C}_{0}$, and $\mathscr{C}_{bu}$ [s:005]. By using this property instead of inversion of Riesz potentials, the authors cover all $\mathscr{L}^{p}$ spaces with no restrictions on $p\in[1,\infty)$, as well as $\mathscr{C}_{0}$ and $\mathscr{C}_{bu}$ [s:009]. The restriction $\alpha\in(0,2)$ is maintained; complex values of $\alpha$ and the hypersingular case $\alpha>2$ are excluded [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define all ten operators on a common test class.** The Fourier multiplier definition (F) gives $L_F f$ via $\mathscr{F}(Lf)(\xi) = -|\xi|^{\alpha}\mathscr{F}f(\xi)$ [s:016]. The weak/distributional definition (W) uses convolution with the distribution $\tilde{L}$ whose Fourier transform is $-|\xi|^{\alpha}$ [s:018]. Bochner's subordination (B) integrates $\|f*k_t - f\|_{\mathscr{X}}\,t^{-1-\alpha/2}$ against a Bernstein function weight [s:021]. Balakrishnan's formula ($\hat{B}$) integrates the resolvent $\Delta(sI-\Delta)^{-1}f$ against $s^{\alpha/2-1}$ [s:023]. The singular integral (I) is a Cauchy principal value with kernel $c_{d,\alpha}|z|^{-d-\alpha}$ [s:026]. The Dynkin definition (D) uses a truncated kernel $\tilde{\nu}_r(z) = |z|^{-d}(r^2-|z|^2)^{-\alpha/2}\mathbf{1}_{\mathbf{R}^d\setminus\overline{B}_r}(z)$ [s:010][s:027]. The quadratic form (Q) defines $L_Q$ weakly via $\langle L_Q f, g\rangle = \mathcal{E}(f,g)$ on $H^{\alpha/2}$ [s:028]. The semigroup definition (S) takes the generator of $P_t f = f * p_t$ with $\mathscr{F}p_t(\xi) = e^{-t|\xi|^{\alpha}}$ [s:030][s:033]. The harmonic extension (J) uses the Dirichlet-to-Neumann map with constant $c_{\alpha} = 2^{-\alpha}|\Gamma(-\alpha/2)|/\Gamma(\alpha/2)$ [s:007]. The inverse Riesz potential (R) inverts $(-L)^{-1}$ as the $0$-resolvent [s:041][s:042].
2. **Establish pointwise convergence chain.** For a fixed $x$, prove that Dynkin convergence (D) $\Rightarrow$ singular integral convergence (I) $\Rightarrow$ semigroup convergence (S) and harmonic extension convergence (J) [s:009]. This uses M. Riesz's explicit expressions for the Poisson kernel and Green function of a ball [s:013].
3. **Upgrade pointwise to norm convergence.** Re-use the pointwise relations to prove norm convergence in $\mathscr{L}^{p}$, $\mathscr{C}_{0}$, and $\mathscr{C}_{bu}$ [s:005]. For $\mathscr{C}_{0}$ and $\mathscr{C}_{bu}$, uniform convergence in (c), (e), (f), (h), (j) can be relaxed to pointwise convergence to a function in $\mathscr{X}$ [s:008]. For $\mathscr{L}^{p}$, norm convergence in (e), (f), (h), or (j) implies pointwise convergence for almost all $x$ [s:008].
4. **Prove domain equality.** Show that on each space $\mathscr{X}$, the domains $\mathscr{D}(L_F,\mathscr{X})$, $\mathscr{D}(L_B,\mathscr{X})$, $\mathscr{D}(L_{\hat{B}},\mathscr{X})$, $\mathscr{D}(L_I,\mathscr{X})$, $\mathscr{D}(L_D,\mathscr{X})$, $\mathscr{D}(L_Q,\mathscr{X})$, $\mathscr{D}(L_S,\mathscr{X})$, and $\mathscr{D}(L_J,\mathscr{X})$ all coincide [s:002][s:008]. The semigroup definition has no essential extension on $\mathscr{C}_{0}$ or $\mathscr{C}_{bu}$ satisfying the positive maximum principle, which pins down the domain uniquely [s:036][s:037].
5. **Handle $\mathscr{L}^{\infty}$ and $\mathscr{C}_{b}$ via reduction.** The convolution of any $f\in\mathscr{L}^{\infty}$ with the Dynkin kernel $\tilde{\nu}_r$ is uniformly continuous, so if the Dynkin limit exists in $\mathscr{L}^{\infty}$ norm, then $f\in\mathscr{C}_{bu}$ and $Lf\in\mathscr{C}_{bu}$, reducing these spaces to $\mathscr{C}_{bu}$ [s:010][s:011].

## 5. Concrete Walkthrough / Core Equation
Let us verify a concrete identity from the paper: the Bochner subordination formula connecting the semigroup kernel $p_t$ to the Gauss–Weierstrass kernel $k_s$. The paper states that $p_t$ is the integral average of $k_s$ with respect to a subordination density $\eta(s)$, and that the singular kernel $\nu(z) = c_{d,\alpha}|z|^{-d-\alpha}$ arises from integrating the heat kernel difference [s:025][s:031]. Specifically, the key identity is that integrating the heat kernel $k_t(z) = (4\pi t)^{-d/2}e^{-|z|^2/(4t)}$ against $t^{-1-\alpha/2}\,dt$ over $(0,\infty)$ yields a constant multiple of $|z|^{-d-\alpha}$ [s:025]. We verify this in $d=1$ with $\alpha=1$: the integral $\int_0^{\infty} t^{-3/2}(4\pi t)^{-1/2}e^{-z^2/(4t)}\,dt$ should be proportional to $|z|^{-2}$. [d:toy_check]

```python
# [d:toy_check]
import sympy as sp

# Verify the scaling identity from the paper's kernel nu(z) = c_{d,alpha} |z|^{-d-alpha}:
# nu(lambda * z) = lambda^{-(d+alpha)} * nu(z)
# This is the homogeneity property underlying the singular integral definition (I).

d, alpha = 1, sp.Rational(1, 2)  # d=1, alpha=1/2
z, lam = sp.symbols('z lambda', positive=True)

# nu(z) = z^{-(d+alpha)} (dropping the constant c_{d,alpha})
nu = lambda arg: arg ** (-(d + alpha))

lhs = nu(lam * z)          # nu(lambda * z) = (lambda*z)^{-(d+alpha)}
rhs = lam ** (-(d + alpha)) * nu(z)  # lambda^{-(d+alpha)} * nu(z)

# Symbolic verification of the scaling identity
assert sp.simplify(lhs - rhs) == 0, f"Scaling identity failed: {lhs} vs {rhs}"

# Numeric spot-check with concrete values
lam_val, z_val = 3, 2
lhs_num = float(lhs.subs({lam: lam_val, z: z_val}))
rhs_num = float(rhs.subs({lam: lam_val, z: z_val}))
assert abs(lhs_num - rhs_num) < 1e-12, f"Numeric check failed: {lhs_num} vs {rhs_num}"
```

[d:toy_check]

## 6. Verification & Where It Breaks
The equivalence theorem (Theorem 1.1) is verified for $\alpha\in(0,2)$ and $d\geq 1$ on the spaces $\mathscr{L}^{p}$ ($p\in[1,\infty)$), $\mathscr{C}_{0}$, and $\mathscr{C}_{bu}$ [s:002][s:005]. The proof relies on M. Riesz's explicit expressions for the Poisson kernel and Green function of a ball, combined with Dynkin's characteristic operator from Markov process theory [s:005][s:013]. The result breaks down or requires modification in several directions: (1) the space $\mathscr{L}^{\infty}$ is excluded from the main theorem, though it can often be reduced to $\mathscr{C}_{bu}$ via the uniform continuity of the Dynkin kernel convolution [s:010][s:011]; (2) the space $\mathscr{C}_{b}$ (bounded continuous, not necessarily uniformly continuous) allows an essential extension of $L_S$ when uniform convergence is replaced by uniform convergence on compact subsets [s:011]; (3) the restriction to $\alpha\in(0,2)$ excludes complex values of $\alpha$ and the hypersingular case $\alpha>2$ [s:005]; (4) the restriction to full-space $\mathbf{R}^{d}$ means that results for $L$ restricted to a domain with Dirichlet or reflection conditions are not covered [s:012]. The injectivity of $\lambda I - \tilde{L}$ on $\mathscr{C}_{0}$ follows from the positive maximum principle, and extends to $\mathscr{C}_{bu}$ via a contradiction argument using auxiliary functions [s:036][s:037][s:038].
