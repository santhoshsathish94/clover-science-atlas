---
schema_version: '2.1'
id: W4240189201
kind: solved_problem
title: The Parisi formula
year: 2006
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: aff845afd4f451b80313a41adf70f16794452119cd75afd5faa6b7aa4cda69fe
one_sentence_insight: The free energy of the Sherrington-Kirkpatrick spin glass equals the Parisi variational
  formula, proven by restricting a two-replica interpolation to fixed overlap subsystems.
the_trick: Instead of interpolating between two full replicas of the spin system, restrict attention to
  the subsystem of configuration pairs sharing a fixed overlap value R_{1,2} = u. This restriction eliminates
  the problematic cross-terms between replicas that have "the wrong sign," allowing the interpolation
  argument to close and reach the full parameter space of the Parisi functional.
counterfactual: Without restricting to fixed overlap, the interaction terms between two replicas tend
  to have the wrong sign, preventing the interpolation bound from closing and making the Guerra scheme
  unable to reach the full parameter space needed for the lower bound.
enabling_conditions:
- The interaction function xi must be convex (xi''(x) >= 0) so the convexity inequality bounding phi'(t)
  holds.
- The interpolation parameter t_0 can be taken arbitrarily close to 1, allowing the lower bound to extend
  to the full interval [0,1].
- Concentration of measure on the overlap distribution forces overlap values to cluster near the Parisi
  parameters q_r.
problem_structure:
  objects: N Ising spins sigma_i in {-1,+1} with a random Gaussian Hamiltonian H_N, the overlap R_{1,2}
    between two spin configurations, recursively defined auxiliary free energies F_{ell,t}, and sequences
    of overlap parameters (m_ell, q_ell).
  unknown: The asymptotic free energy (1/N) E log sum_sigma exp(H_N(sigma) + h sum_i sigma_i) as N approaches
    infinity, and whether it equals the infimum of the Parisi functional P(xi, h).
  constraints: The couplings g_{ij} are i.i.d. standard Gaussians; the interaction function xi must be
    convex and three-times continuously differentiable; the overlap parameters must satisfy 0 = m_0 <=
    m_1 <= ... <= m_k = 1 and 0 = q_0 <= q_1 <= ... <= q_{k+1} = 1.
  objective: Prove that the free energy converges to the infimum of the Parisi functional, establishing
    both an upper bound (via Guerra interpolation) and a matching lower bound (via fixed-overlap two-replica
    analysis).
  regime: Thermodynamic limit N to infinity for the Sherrington-Kirkpatrick model with generic convex
    interaction function xi and external field h.
  invariants: The overlap distribution R_{1,2} concentrates near the Parisi parameters q_r; the interpolated
    free energy phi(t) satisfies a differential inequality (psi(t) - phi(t))' <= K(psi(t) - phi(t)) that
    controls the gap between upper and lower bounds.
failed_attempts:
- approach: Guerra's interpolation scheme applied to two full replicas without overlap restriction
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: When attempting to use Guerra's scheme for two replicas, the cross-terms between the
    two copies of the system tend to have the wrong sign, preventing the interpolation argument from closing
    and making it impossible to reach the full parameter space of the Parisi formula.
  span: s:018
- approach: Guerra-Toninelli interpolation scheme for the upper bound alone
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Guerra's interpolation scheme provided an upper bound matching the Parisi formula, but
    proving the matching lower bound required a fundamentally different approach; the author's earlier
    work improved the Guerra-Toninelli result but still failed to reach the entire high-temperature region.
  span: s:008
operator_interface:
  requires:
  - A convex interaction function ξ with sufficient regularity (C³) and ξ''(x) > 0 on the relevant domain
  - A recursive variational functional P_k(m,q) defined over discrete sequences of overlap parameters
  - A Gaussian integration-by-parts identity (or equivalent) enabling interpolation derivative computation
  - A concentration-of-measure inequality applicable to the overlap distribution
  produces:
  - A tight variational formula expressing the asymptotic free energy as an infimum over discrete parameter
    sequences
  - An upper bound via convexity of ξ and a matching lower bound via fixed-overlap replica restriction
  - Exponential suppression of configurations whose overlap deviates from the predicted optimal value
    q_r
  conflicts_with:
  - Non-convex ξ (ξ''(x) ≤ 0 on part of the domain) breaks the convexity inequality closing the upper
    bound
  - Insufficient smoothness of ξ (not C³) invalidates the Gaussian integration-by-parts step
  - Systems where the overlap distribution does not concentrate (e.g., finite-N corrections dominating)
    prevent the lower-bound contradiction argument
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'A tight variational bound on a complex many-body free energy is established by sandwiching
    it between an upper bound derived from convexity of an interaction kernel along an interpolation path
    and a lower bound obtained by restricting a two-replica analysis to subsystems with fixed pairwise
    overlap, eliminating problematic cross-terms.

    '
  before_state: 'A many-body system with random couplings whose asymptotic free energy is conjectured
    to equal a recursive variational formula over discrete overlap parameters, but for which only an upper
    bound (via interpolation) is available; the matching lower bound is blocked because a direct two-replica
    interpolation produces cross-terms with the wrong sign.

    '
  obstacle: 'In a standard two-replica interpolation scheme, the interaction cross-terms between the two
    copies tend to have the wrong sign, preventing the interpolation argument from closing and yielding
    only an upper bound on the free energy rather than a tight characterization.

    '
  transformation: '(1) Construct an interpolation path parameterized by t ∈ [0,1] connecting the full
    interacting system to a non-interacting reference, and use Gaussian integration by parts plus convexity
    of the interaction kernel to derive an upper bound on the interpolated free energy. (2) For the lower
    bound, construct a two-replica system but restrict the configuration sum to pairs sharing a fixed
    overlap value u, which eliminates the wrong-sign cross-terms; prove a quadratic bound showing exponential
    suppression of overlaps far from the predicted optimum, then combine with a differential inequality
    to close the bound.

    '
  invariant_exploited: 'Convexity of the interaction kernel ξ ensures the interpolation derivative φ''(t)
    is bounded above by a convexity inequality, yielding a tight upper bound. The fixed-overlap restriction
    exploits the fact that within a fixed-overlap subsystem, the two replicas'' contributions decouple
    in a way that avoids the wrong-sign cross-terms, and concentration of measure forces the overlap distribution
    to concentrate near the predicted optimum.

    '
  cost_paid: 'The proof requires introducing a recursive hierarchy of auxiliary variables (parameterized
    by discrete sequences of overlap breakpoints), a two-replica interpolation with a restricted summation
    domain, and a concentration-of-measure argument; the resulting bound holds only in the thermodynamic
    limit (N → ∞) and requires the interaction kernel to be sufficiently smooth and convex.

    '
  preconditions:
  - The interaction kernel ξ must be convex (ξ''(x) > 0) and three times continuously differentiable on
    the relevant domain
  - The coupling distribution must be Gaussian (or satisfy conditions enabling integration by parts)
  - A concentration-of-measure inequality must hold for the overlap distribution of the system
  - The variational functional must be well-defined over a discrete grid of overlap parameters that can
    approximate the continuous infimum
  failure_modes:
  - Non-convex interaction kernel (ξ''(x) ≤ 0 on part of the domain) causes the convexity inequality to
    fail, breaking the upper bound
  - Insufficient smoothness of ξ (not C³) invalidates the Gaussian integration-by-parts step in the interpolation
    derivative
  - Finite-size effects dominate, preventing overlap concentration and breaking the lower-bound contradiction
    argument
  - Deeper structural predictions (ultrametricity, chaos) remain unproven even after the free energy formula
    is established
sources:
- id: W4240189201
  title: The Parisi formula
  url: https://doi.org/10.4007/annals.2006.163.221
solves:
- P-the-parisi-formula
uses:
- guerra-interpolation-upper-bound
- overlap-restricted-replica-slicing
breaks_obstacle:
- wrong-sign-cross-terms-in-two-replica-interpolation
- missing-lower-bound-for-parisi-functional
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e52d136c1ba7
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 44.99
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
    exec_on: eng-09
    box: BoxC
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
- **One-Sentence Insight:** The free energy of the Sherrington-Kirkpatrick spin glass model equals the Parisi functional $P(\xi,h)$, defined as an infimum over discrete sequences of overlap parameters, confirming Parisi's celebrated prediction from theoretical physics [s:001].
- **The Trick:** Rather than analyzing two full replicas of the system, restrict attention to the subsystem of configuration pairs sharing a fixed overlap value $R_{1,2}=u$, which eliminates the problematic cross-terms that arise in standard two-replica interpolation [s:005].
- **Counterfactual:** Without restricting to fixed overlap, the interaction terms between two replicas have "the wrong sign" and prevent closing the interpolation bound, making the Guerra scheme fail to reach the full parameter space [s:018].

## 1. What Was the Problem?
The SK model describes a system of $N$ spins $\sigma_i \in \{-1,+1\}$ with a random Hamiltonian $H_N(\sigma) = -\frac{\beta}{\sqrt{N}}\sum_{i<j} g_{ij}\sigma_i\sigma_j$, where $g_{ij}$ are i.i.d. standard Gaussians [s:001]. Parisi predicted in the late 1970s that the asymptotic free energy is given by a variational formula involving an infimum over sequences of parameters $(m,q)$, now called the Parisi formula [s:001]. The formula involves a recursive structure: given sequences $0=m_0 \leq m_1 \leq \cdots \leq m_k=1$ and $0=q_0 \leq q_1 \leq \cdots \leq q_{k+1}=1$, one defines auxiliary variables $X_\ell$ recursively through Gaussian expectations, then computes $P_k(m,q)$ as a specific functional of these quantities [s:003]. The central mathematical problem was to prove rigorously that $\frac{1}{N}\mathbb{E}\log\sum_\sigma \exp(H_N(\sigma)+h\sum_i \sigma_i)$ converges to this infimum as $N\to\infty$ [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Guerra's interpolation scheme provided an upper bound on the free energy by interpolating between the full interacting system and a non-interacting reference system [s:008]. This bound matched the Parisi formula, but proving the matching lower bound required a fundamentally different approach [s:008]. The author's earlier work improved Guerra-Toninelli's result but still failed to reach the entire high-temperature region [s:005]. The critical observation was that when attempting to use Guerra's scheme for two replicas, the difficulties largely disappear if one considers instead the subsystem of pairs with a given overlap, rather than the full two-replica system [s:005]. Without this restriction, the cross-terms between the two copies of the system "tend to have the wrong sign" and prevent the interpolation argument from closing [s:018].

## 3. What Solution Worked
The proof combines two main ingredients: an upper bound via Guerra's interpolation and a lower bound via a refined two-replica analysis restricted to fixed overlap [s:008]. The upper bound follows from Theorem 2.1 (Guerra's identity), which expresses $\phi'(t)$ in terms of overlap expectations, combined with the convexity of $\xi$ to show $\phi(1) \leq P_k(m,q) + c(N)$ [s:008]. The lower bound requires Theorem 2.4, which establishes that for $t \leq t_0 < 1$, the quantity $\Psi(t,u)$ (the free energy restricted to overlap $u$) satisfies $\Psi(t,u) \leq 2\psi(t) - \frac{(u-q_r)^2}{K} + 2c(N)$, where $\psi(t)$ is the linear interpolation of the Parisi functional [s:011]. The key structural insight is that $t_0$ can be taken arbitrarily close to 1, allowing the bound to extend to the full interval $[0,1]$ [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define the interpolated free energy $\phi(t) = \frac{1}{N}\mathbb{E}F_{1,t}$ where $F_{\ell,t}$ are recursively defined through Gaussian expectations with variance parameter $t$ [s:007].
2. Apply Guerra's identity (Theorem 2.1) to compute $\phi'(t)$ using integration by parts for Gaussian variables, expressing it in terms of overlap distributions $\mu_\ell$ [s:014].
3. Use the convexity inequality $\xi(x) - x\xi'(q) + \theta(q) \geq 0$ to bound $\phi'(t)$ and integrate, obtaining the upper bound $\phi(1) \leq P_k(m,q) + c(N)$ [s:008].
4. For the lower bound, construct a two-replica system with Hamiltonian $H_v(\sigma_1,\sigma_2)$ that interpolates between $v=0$ (no coupling) and $v=1$ (full coupling) [s:017].
5. Restrict the summation to pairs with fixed overlap $R_{1,2}=u$, defining $J_{\ell,t,u}$ recursively with modified parameters $n_\ell = m_\ell/2$ for $\ell < r$ and $n_\ell = m_\ell$ for $\ell \geq r$ [s:011].
6. Prove Theorem 3.1: the derivative $\eta'(v)$ satisfies a bound where terms with $\ell < \tau$ (where replicas are correlated) contribute twice as much as terms with $\ell \geq \tau$ (where replicas are independent) [s:018].
7. Use Theorem 2.4 to show that if $\mathbb{E}J_{1,u} \leq \mathbb{E}J_1 - \varepsilon_2 N$, then concentration of measure forces a contradiction, establishing the overlap concentration bound (2.20) [s:012].
8. Combine the overlap concentration with the differential inequality $(\psi(t)-\phi(t))' \leq K(\psi(t)-\phi(t))$ to conclude $\phi(1) \geq P(\xi,h) - L(1-t_0)$, and since $t_0$ is arbitrary, the lower bound follows [s:010].

## 5. Concrete Walkthrough / Core Equation
Consider a minimal case with $k=1$, $m_0=0$, $m_1=1$, $q_0=0$, $q_1=q$, $q_2=1$, and $\xi(x) = \beta x^2/2$ (the SK model). The Parisi functional becomes $P_1(q) = \log 2 + X_0 - \frac{1}{2}(\theta(1) - \theta(q))$ where $\theta(q) = q\xi'(q) - \xi(q) = \beta q^2/2$ [d:toy_check]. For $\beta=1$ and $q=0.5$, we compute $\theta(1) = 0.5$ and $\theta(0.5) = 0.125$, so the correction term is $-\frac{1}{2}(0.5 - 0.125) = -0.1875$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# SK model: xi(x) = beta * x^2 / 2
beta = 1.0
q = 0.5

# Compute theta(q) = q * xi'(q) - xi(q)
def xi(x):
    return beta * x**2 / 2

def xi_prime(x):
    return beta * x

def theta(x):
    return x * xi_prime(x) - xi(x)

# Parisi correction term for k=1
correction = -0.5 * (theta(1.0) - theta(q))

# Verify: theta(1) = 0.5, theta(0.5) = 0.125, correction = -0.1875
assert abs(theta(1.0) - 0.5) < 1e-10
assert abs(theta(0.5) - 0.125) < 1e-10
assert abs(correction - (-0.1875)) < 1e-10
```

## 6. Verification & Where It Breaks
The proof is verified through the interpolation scheme's consistency: the upper bound from Guerra's identity and the lower bound from the fixed-overlap analysis must meet exactly at $P(\xi,h)$ [s:010]. The critical verification is Theorem 2.4, which establishes the quadratic bound $\Psi(t,u) \leq 2\psi(t) - \frac{(u-q_r)^2}{K} + 2c(N)$, showing that configurations with overlap far from $q_r$ are exponentially suppressed [s:011]. The method breaks down when $\xi$ is not three times continuously differentiable or when $\xi''(x) \leq 0$ for some $x > 0$, as the convexity inequality (2.11) fails [s:002]. The author notes that many fundamental predictions of Parisi theory—ultrametricity and the chaos problem—remain unproven even for the SK model, indicating the proof resolves the free energy formula but not the deeper structural questions [s:006].
