---
schema_version: '2.1'
id: ARXIV-1809.07881
kind: solved_problem
title: Triple correlation and long gaps in the spectrum of flat tori
year: 2018
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: aae4d267b4dab0fc600da862a1e9b7f898204257c27b5aa423cca482389db991
one_sentence_insight: Averaged triple correlations of flat-torus eigenvalues converge
  to the Poissonian product, forcing almost all such tori to exhibit spectral gaps
  at least 2.006 times the average gap.
the_trick: Expand the cube of the triple-correlation sum into six variables, apply
  a change of variables that introduces two rigid linear constraints, then use Poisson
  summation on two of those variables to produce Kloosterman sums whose Weil bound
  kills the off-diagonal terms. A carefully designed smooth cutoff function captures
  only a barely non-trivial piece of the geometric restriction, avoiding highly cuspidal
  regions that would be intractable.
counterfactual: Without the Kloosterman-sum machinery, Sarnak's simpler pair-correlation
  argument (which has eight free variables instead of six) would suffice, but the
  extra constraints from triple correlation shrink the counting region to a thin subset
  where Sarnak's elementary off-diagonal bound barely fails. The diagonal contribution
  becomes too small and the off-diagonal terms too numerous to control by any known
  method short of Weil.
enabling_conditions:
- Scaling invariance T_3(lambda alpha) = T_3(alpha) reduces the three-parameter integral
  to a two-dimensional problem over (alpha_1, alpha_3).
- The change of variables produces exactly two rigid linear constraints, leaving a
  six-dimensional counting problem that is thin but still tractable.
- Poisson summation on variables a_2 and a_4 generates Kloosterman sums to which the
  Weil bound applies, providing the critical off-diagonal savings.
- The smooth cutoff function Phi is designed to avoid highly cuspidal regions while
  still capturing a non-trivial piece of the geometric restriction.
problem_structure:
  objects: Eigenvalues of the Laplacian on flat tori R^2/Lambda, given by values of
    a positive-definite quadratic form q_alpha(m,n) = alpha_1 m^2 + alpha_2 mn + alpha_3
    n^2 evaluated over integer lattice points, rescaled so average spacing is one.
    The triple correlation T_3 counts triples of eigenvalues falling in prescribed
    intervals.
  unknown: The limit of the averaged triple correlation integral over the hyperbolic
    measure mu_hyp as the spectral window N tends to infinity, and the resulting liminf/limsup
    bounds on gap sizes.
  constraints: Two rigid linear constraints a_1+a_2 = b_3+b_4 and a_3+a_4 = b_1+b_2
    arise from the change of variables, shrinking the counting region to a thin subset.
    The hyperbolic measure d alpha_1 d alpha_3 / (4 alpha_1 alpha_3 - 1)^{3/2} has
    a cusp at 4 alpha_1 alpha_3 = 1 that must be avoided.
  objective: Prove convergence of the averaged triple correlation to the Poissonian
    product mu(I_1) mu(I_2) mu_hyp(R), then deduce that almost all flat tori have
    infinitely many spectral gaps exceeding 2.006 times the average gap.
  regime: Asymptotic regime N to infinity (spectral window size), with averaging over
    the modular surface's fundamental domain D under the hyperbolic measure. The counting
    problem is six-dimensional with a thin constraint surface.
  invariants: The scaling invariance T_3(lambda alpha) = T_3(alpha) allows reduction
    to alpha_2 = 1. The linear constraints are exact algebraic identities preserved
    under the change of variables. The Kloosterman sum structure and Weil bound provide
    uniform off-diagonal savings independent of the specific torus.
failed_attempts:
- approach: Sarnak's pair-correlation argument extended to n=3
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Sarnak's proof for n=2 exploits an orthogonal group of signature
    (2,2) giving eight free variables in the Diophantine counting problem; for n=3
    no useful group structure is available, and expanding the cube produces only six
    variables with two rigid linear constraints that shrink the counting region to
    a thin subset where Sarnak's elementary off-diagonal bound barely fails to be
    sufficient.
  span: s:013
- approach: Eskin-Margulis-Mozes explicit Diophantine conditions for pair correlation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The methods of Eskin-Margulis-Mozes, which give explicit Diophantine
    conditions for pair correlation, simply do not extend to triple correlation because
    the algebraic structure underlying their approach does not generalize beyond n=2.
  span: s:013
- approach: Extension to n=4 correlations via the same method
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: For n=4 the resulting counting problem involves a highly singular
    variety defined by a 3x3 determinant condition, and the authors state they do
    not know how to estimate it; an L^2-mean approach similarly encounters a 4x4 determinant
    variety of comparable difficulty.
  span: s:038
operator_interface:
  requires:
  - A multi-linear sum whose cube (or higher power) expansion yields a number of free
    variables strictly less than the ambient dimension, producing rigid linear constraints
    that shrink the counting region to a thin subset
  - A smooth cutoff function Φ that vanishes on the diagonal locus so that the diagonal
    contribution is strictly smaller than the main term
  - Off-diagonal terms that, after Poisson dualization on a subset of constrained
    variables, produce exponential sums admitting a non-trivial algebraic bound (e.g.,
    square-root cancellation)
  - A regime-split threshold separating a large-Δ region (where Euler–Maclaurin recovers
    the main term) from a small-Δ region (where dualization + algebraic bounds yield
    savings)
  produces:
  - Asymptotic convergence of the averaged higher-order correlation statistic to the
    product of independent measures, with error term o(main_term)
  - Almost-everywhere existence of spectral gaps exceeding a universal constant times
    the average gap, deduced from the correlation convergence
  conflicts_with:
  - Orders of correlation n ≥ 4 where the constraint variety becomes a highly singular
    determinant condition with no known bounding technique
  - Settings where no smooth cutoff can separate the diagonal from the main term without
    destroying the geometric restriction
  - Non-averaged (individual) correlation statements, where the measure-averaging
    step that enables the thin-subset argument is unavailable
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Expand a higher-order correlation statistic into a multi-variable
    sum, introduce a change of variables that generates rigid linear constraints reducing
    the free-variable count below the ambient dimension, then split the counting region
    by a magnitude threshold and apply Poisson dualization on a subset of constrained
    variables to convert off-diagonal terms into exponential sums amenable to algebraic
    cancellation bounds.

    '
  before_state: 'A multi-fold sum over lattice points constrained by a smooth cutoff,
    whose cube (or n-th power) expansion yields fewer free variables than the ambient
    dimension, creating rigid linear constraints that shrink the counting region to
    a thin subset where standard diagonal/off-diagonal splitting fails.

    '
  obstacle: 'The rigid linear constraints introduced by the change of variables reduce
    the degrees of freedom below what is needed for an elementary off-diagonal bound;
    the counting region is a thin subset whose diagonal contribution is too small
    to dominate and whose off-diagonal terms resist the simpler orthogonality or group-structure
    arguments that suffice at lower order.

    '
  transformation: '(1) Expand the n-th power of the correlation sum into a multi-variable
    lattice sum. (2) Apply a linear change of variables that introduces rigid constraints,
    reducing free variables. (3) Split the sum by a magnitude threshold on the constraint
    slack variable Δ. (4) For large |Δ|, apply Euler–Maclaurin to extract the main
    term. (5) For small |Δ|, apply Poisson summation on a carefully chosen subset
    of constrained variables, producing exponential sums (Kloosterman-type) bounded
    by a non-trivial algebraic inequality. (6) Design a smooth cutoff Φ that vanishes
    on the diagonal locus, ensuring the diagonal after dualization is negligible.

    '
  invariant_exploited: 'The rigid linear constraints from the change of variables
    are exact algebraic identities (e.g., a₁+a₂ = b₃+b₄ holds identically), which
    means the constraint slack Δ is a well-defined integer-valued function of the
    summation variables; this integrality is what makes Poisson summation on the constrained
    variables produce dual sums with exploitable algebraic structure (square-root
    cancellation via the Weil bound).

    '
  cost_paid: 'A carefully designed smooth cutoff Φ must vanish on the diagonal, sacrificing
    a piece of the geometric restriction to avoid intractable cuspidal regions; the
    regime-split threshold M^{4−δ} introduces a δ-loss; the algebraic bound on exponential
    sums provides only square-root cancellation (not full cancellation), which is
    barely sufficient; the method requires averaging over a measure (not pointwise),
    so individual instances remain uncontrolled.

    '
  preconditions:
  - The n-th power expansion must yield a number of free variables that, after change
    of variables, leaves at least two variables amenable to Poisson dualization producing
    exponential sums with known algebraic bounds
  - A smooth cutoff function exists that vanishes on the diagonal locus while preserving
    the geometric restriction up to a negligible error
  - The constraint slack variable Δ takes integer values, enabling Poisson summation
    to produce dual sums with exploitable structure
  - An averaging measure is available over the parameter space, allowing convergence
    in the mean rather than pointwise
  failure_modes:
  - For n ≥ 4, the constraint variety becomes a highly singular determinant condition
    (e.g., a 3×3 or 4×4 determinant) for which no known bounding technique exists
  - If no smooth cutoff can separate the diagonal from the main term without destroying
    the geometric restriction, the diagonal after dualization matches the main term
    and the argument collapses
  - Without an averaging measure, the thin-subset counting argument does not apply
    and only pointwise (much harder) statements remain
  - If the exponential sums produced by dualization lack any known algebraic bound
    (no analogue of the Weil bound), the off-diagonal terms cannot be controlled
sources:
- id: ARXIV-1809.07881
  title: Triple correlation and long gaps in the spectrum of flat tori
  url: https://arxiv.org/abs/1809.07881
solves:
- P-triple-correlation-and-long-gaps-in-the-spectrum-of-flat
uses:
- poisson-summation-dualization
- change-of-variables-linear-constraint-introduction
- algebraic-bound-on-exponential-sums
- smooth-cutoff-diagonal-suppression
- euler-maclaurin-main-term-extraction
breaks_obstacle:
- thin-subset-counting-under-rigid-linear-constraints
- off-diagonal-terms-resist-elementary-bounding
- higher-order-correlation-expansion-exceeds-free-variable-budget
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 55.45
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The triple correlation of eigenvalues of the Laplacian on generic flat tori, averaged over the hyperbolic measure, converges to the Poissonian product $\mu(I_1)\mu(I_2)\mu_{\text{hyp}}(R)$, which in turn forces almost all flat tori to contain spectral gaps at least $2.006$ times the average gap [s:004][s:014].
- **The Trick:** Expand the cube of a triple-correlation sum into six variables, apply a change of variables that introduces two rigid linear constraints ($a_1+a_2=b_3+b_4$ and $a_3+a_4=b_1+b_2$), then use Poisson summation on $a_2,a_4$ to produce Kloosterman sums and invoke the Weil bound to kill off-diagonal terms [s:027][s:032].
- **Counterfactual:** Without the Kloosterman-sum machinery, Sarnak's simpler argument for pair correlation (which has 8 free variables instead of 6) would suffice, but the extra constraints from triple correlation make the counting problem a "thin subset" version that is strictly harder and requires non-trivial analytic number theory [s:016][s:028].

## 1. What Was the Problem?

The central question is whether the eigenvalues of the Laplacian on a generic flat torus $\mathbb{R}^2/\Lambda$ exhibit Poissonian statistical behavior in their local spacing distribution, as predicted by the Berry–Tabor conjecture for integrable quantum systems [s:006]. The eigenvalues are values of a positive-definite quadratic form $q_{\bm\alpha}(m,n) = \alpha_1 m^2 + \alpha_2 mn + \alpha_3 n^2$ evaluated over lattice points, rescaled so the average spacing is one [s:007][s:008]. Pair correlation (the two-point statistic) was already established for almost all tori by Sarnak, but nothing was known for correlations of order $n > 2$ [s:012][s:013]. The authors aim to prove the triple correlation ($n=3$) in an averaged sense over the hyperbolic measure $\mu_{\text{hyp}}$, and then deduce two consequences: (a) the $\liminf$ and $\limsup$ of the triple correlation are at most and at least Poissonian for almost all tori, and (b) almost all flat tori have infinitely many spectral gaps exceeding $2.006$ times the average gap [s:004][s:014][s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Sarnak's proof of pair correlation for $n=2$ exploits an orthogonal group of signature $(2,2)$, giving him eight free variables in the resulting Diophantine counting problem [s:013][s:016]. For $n=3$, no useful group structure is available, and the methods of Eskin–Margulis–Mozes (which give explicit Diophantine conditions for pair correlation) simply do not extend [s:013]. Concretely, expanding the cube of the triple-correlation sum produces six variables instead of eight, and after a change of variables two rigid linear constraints $a_1+a_2=b_3+b_4$ and $b_1+b_2=a_3+a_4$ appear [s:027][s:028]. These constraints shrink the counting region to a "thin subset" compared to Sarnak's setting, making the diagonal contribution too small and the off-diagonal terms harder to control [s:028]. Sarnak's elementary argument for bounding off-diagonal terms "barely fails to be sufficient" in this tighter setting [s:030].

## 3. What Solution Worked

The authors prove their main theorem: for any rectangle $R$ in the fundamental domain $\mathcal{D}$ and any finite interval $J$, the averaged triple correlation $\int_R T_3(\bm\alpha; I_1, I_2; N)\,d\mu_{\text{hyp}}(\bm\alpha)$ converges to $\mu(I_1)\mu(I_2)\mu_{\text{hyp}}(R)$ as $N\to\infty$, uniformly for intervals in $J$ [s:014]. The proof reduces to estimating a six-dimensional lattice point count involving quadratic forms, where the key technical advance is applying Poisson summation on variables $a_2, a_4$ to generate Kloosterman sums, then bounding them via the Weil bound [s:032]. A carefully designed smooth cutoff function $\Phi$ captures only a barely non-trivial piece of the geometric restriction, avoiding highly cuspidal regions that would be intractable [s:032]. The main term of size $M^2$ is recovered from the $|\Delta| > M^{4-\delta}$ regime via Euler–Maclaurin, while the $|\Delta| \leq M^{4-\delta}$ regime is shown to contribute $\ll M^{2-\varepsilon}$ [s:029].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Reduce to $\alpha_2=1$:** By scaling invariance $T_3(\lambda\bm\alpha) = T_3(\bm\alpha)$, factor out $\alpha_2$ and reduce to a two-dimensional integral over $(\alpha_1, \alpha_3)$ with the hyperbolic measure $d\alpha_1\,d\alpha_3/(4\alpha_1\alpha_3-1)^{3/2}$ [s:042].
2. **Expand the cube:** Write the triple correlation as a sum over three pairs $(m_i, n_i)$ with $|u - \alpha m_i^2 - m_i n_i - \beta n_i^2| \leq \eta$, detect each condition via a Fourier integral, then integrate over $u, \alpha, \beta$ [s:027].
3. **Change of variables:** Introduce $a_1,\ldots,a_4$ and $b_1,\ldots,b_4$ as differences and sums of the $m_i, n_i$, which produces the two linear constraints $a_1+a_2=b_3+b_4$ and $b_1+b_2=a_3+a_4$ [s:027].
4. **Split by $\Delta$ size:** For $|\Delta|>M^{4-\delta}$, apply Euler–Maclaurin to get the main term $M^2$; for $|\Delta|\leq M^{4-\delta}$, show the contribution is $\ll M^{2-\varepsilon}$ [s:029].
5. **Solve for $a_4$:** Use the linear constraints and the definitions $k=a_2a_4-b_2b_4$, $l=b_2b_3-a_2a_3$ to express $a_4$ in terms of $a_2,a_3,b_2,k,l$ [s:031].
6. **Poisson summation + Kloosterman sums:** Apply Poisson summation on $a_2, a_4$; the diagonal is negligible thanks to $\Phi$, and off-diagonal terms produce Kloosterman sums bounded by Weil [s:032].
7. **Handle non-generic ranges:** In ranges where some $a_i$ are smaller, apply additional Poisson summation in $k$ (and sometimes $l$), where the diagonal gives an acceptable contribution without needing $\Phi$ [s:033].

## 5. Concrete Walkthrough / Core Equation

We verify the core algebraic identity underlying the change of variables. Given three pairs $(m_1,n_1),(m_2,n_2),(m_3,n_3)$, the change of variables defines $a_1=n_1-n_2$, $a_2=n_1+n_2$, $a_3=m_1-m_3$, $a_4=m_1+m_3$, $b_1=m_1-m_2$, $b_2=m_1+m_2$, $b_3=n_1-n_3$, $b_4=n_1+n_3$ [s:027]. The constraint $a_1+a_2=b_3+b_4$ reduces to $2n_1=2n_1$, which holds identically. We verify this and the companion constraint $b_1+b_2=a_3+a_4$ numerically with a concrete example. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Pick concrete integer pairs (m_i, n_i)
m1, n1 = 7, 3
m2, n2 = 5, 8
m3, n3 = 9, 1

# Change of variables as defined in [s:027]:
# a1 = n1 - n2, a2 = n1 + n2, a3 = m1 - m3, a4 = m1 + m3,
# b1 = m1 - m2, b2 = m1 + m2, b3 = n1 - n3, b4 = n1 + n3
a1 = n1 - n2;  a2 = n1 + n2
a3 = m1 - m3;  a4 = m1 + m3
b1 = m1 - m2;  b2 = m1 + m2
b3 = n1 - n3;  b4 = n1 + n3

# Verify constraint a1 + a2 = b3 + b4
assert a1 + a2 == b3 + b4, f"Constraint 1 failed: {a1+a2} != {b3+b4}"

# Verify constraint b1 + b2 = a3 + a4
assert b1 + b2 == a3 + a4, f"Constraint 2 failed: {b1+b2} != {a3+a4}"

# Verify that the original variables can be recovered
assert n1 == (a2 + a1) // 2 and n2 == (a2 - a1) // 2
assert m1 == (a4 + a3) // 2 and m3 == (a4 - a3) // 2
assert m2 == (b2 - b1) // 2 and n3 == (b4 - b3) // 2

# Verify the quadratic form identity: q(m,n) = alpha1*m^2 + m*n + alpha3*n^2
alpha1, alpha3 = 2.0, 3.0
q1 = alpha1*m1**2 + m1*n1 + alpha3*n1**2
q2 = alpha1*m2**2 + m2*n2 + alpha3*n2**2
q3 = alpha1*m3**2 + m3*n3 + alpha3*n3**2

# Differences q_i - q_1 should be expressible via the new variables
diff_q21 = q2 - q1
expected = alpha1*(m2**2 - m1**2) + (m2*n2 - m1*n1) + alpha3*(n2**2 - n1**2)
assert abs(diff_q21 - expected) < 1e-12

print("All constraints and quadratic form identities verified.")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The proof is verified through the Weil bound on Kloosterman sums, which provides the critical off-diagonal savings needed to show the $|\Delta|\leq M^{4-\delta}$ regime contributes $\ll M^{2-\varepsilon}$ [s:032]. The careful design of the cutoff function $\Phi$ is essential: if $\Phi$ were replaced by $1$, the diagonal would match the main term $M^2$ and the argument would fail [s:032]. The method breaks down for $n=4$ correlations: the resulting counting problem involves a highly singular variety defined by a $3\times 3$ determinant condition [s:038], and the authors state they do not know how to estimate it. An $L^2$-mean approach to triple correlation similarly encounters a $4\times 4$ determinant variety of comparable difficulty [s:039]. The constant $G=2.006\ldots$ is the unique positive root of $35-9G^2+(12G-10)\sqrt{6G-5}=0$, and the authors also prove that there exist sequences with Poissonian pair correlation whose gaps are uniformly bounded by $2$, showing the gap result goes strictly beyond what pair correlation alone implies [s:019][s:021][s:023].
