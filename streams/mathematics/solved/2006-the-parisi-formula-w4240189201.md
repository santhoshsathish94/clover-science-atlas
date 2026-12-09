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
one_sentence_insight: The free energy of the Sherrington-Kirkpatrick spin glass equals the infimum of
  a Parisi functional over discrete overlap sequences, confirming a 20-year-old prediction.
the_trick: Talagrand restricted attention to the subsystem of spin-configuration pairs sharing a fixed
  overlap value R_{1,2} = u, rather than analyzing two full independent replicas. This restriction eliminates
  the problematic cross-terms between replicas that had wrong signs, making the interpolation bound closable
  via a quadratic penalty in (u − q_r)² that forces overlap concentration near the predicted value.
counterfactual: Without restricting to fixed overlap, the interaction terms between two independent replicas
  produce wrong-sign contributions that prevent closing the interpolation bound, leaving the proof incomplete
  even at high temperature.
enabling_conditions:
- The Hamiltonian satisfies the overlap condition |1/N E[H_N(σ¹)H_N(σ²)] − ξ(R_{1,2})| ≤ c(N) with c(N)
  → 0.
- The function ξ is three times continuously differentiable, symmetric (ξ(x) = ξ(−x)), with ξ(0) = 0 and
  ξ''(x) > 0 for x > 0.
- Gaussian integration by parts is available to compute φ'(t) and drive the interpolation scheme.
- The Parisi functional P_k(m,q) is well-defined via recursive Gaussian expectations over discrete overlap
  sequences.
problem_structure:
  objects: A system of N Ising spins σ_i ∈ {−1,+1} with random Gaussian couplings g_{ij}, an external
    field h, and a Hamiltonian H_N(σ) = −(β/√N) Σ_{i<j} g_{ij} σ_i σ_j. Replica configurations σ¹, σ²
    with overlap R_{1,2} = (1/N) Σ_i σ¹_i σ²_i. Discrete sequences of overlap parameters m_ℓ and q_ℓ defining
    the Parisi functional.
  unknown: The asymptotic free energy (1/N) E log Σ_σ exp(H_N(σ) + h Σ_i σ_i) as N → ∞, specifically proving
    it equals inf P(ξ,h) over all discrete Parisi sequences.
  constraints: The couplings g_{ij} are i.i.d. standard Gaussians. The function ξ must be convex (ξ''
    > 0), symmetric, and thrice differentiable. The overlap condition must hold with error c(N) → 0. The
    interpolation parameter t ∈ [0,1] controls the coupling strength.
  objective: Prove that the free energy equals the infimum of the Parisi functional P(ξ,h) = inf P_k(m,q)
    over all k ≥ 1 and valid discrete sequences, establishing both upper and lower bounds simultaneously.
  regime: Thermodynamic limit N → ∞ for the Sherrington-Kirkpatrick model at arbitrary temperature (any
    β > 0), with the most interesting regime being low temperature where the infimum is not attained by
    any finite discrete sequence.
  invariants: The overlap distribution R_{1,2} concentrates near the predicted values q_ℓ. The interpolated
    free energy φ(t) satisfies a differential inequality driven by Gaussian integration by parts. The
    function θ(q) = qξ'(q) − ξ(q) encodes the interpolation weights and is determined entirely by ξ.
failed_attempts:
- approach: Guerra's interpolation scheme applied to two full replicas without overlap restriction
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The cross-terms between two independent replica systems produced wrong-sign contributions
    that scaled unfavorably, preventing the interpolation bound from closing even at high temperature.
  span: s:005
- approach: Guerra and Toninelli's simplified interpolation approach
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The approach was more straightforward but still failed to reach the entire high-temperature
    region, leaving a gap in the proof that Talagrand's fixed-overlap restriction was needed to close.
  span: s:005
- approach: Guerra's upper bound alone without matching lower bound
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Guerra's scheme provided an upper bound φ(1) ≤ P_k(m,q) + c(N) via convexity and integration
    by parts, but proving the matching lower bound required demonstrating that the optimal m,q sequences
    actually achieve the minimum, which the scheme alone could not deliver.
  span: s:009
operator_interface:
  requires:
  - A convex interaction function ξ with ξ(0)=0, ξ''>0 on (0,∞), and three-times continuous differentiability
  - A family of configurations admitting a well-defined pairwise overlap statistic R_{1,2} ∈ [0,1]
  - Gaussian (or sub-Gaussian) coupling variables amenable to integration-by-parts differentiation
  - A candidate variational functional P(ξ,h) conjectured as the infimum of the free energy
  produces:
  - A rigorous lower bound φ(1) ≥ P(ξ,h) matching the upper bound from interpolation, closing the variational
    formula
  - '{''Overlap concentration'': ''R_{1,2} concentrates near the predicted breakpoint q_r with quadratic
    penalty (u−q_r)²/K''}'
  - A differential inequality (ψ−φ)' ≤ K(ψ−φ) + Lε₁ + c(N) closable by Gronwall's lemma
  conflicts_with:
  - Systems where the overlap R_{1,2} does not concentrate (e.g., above a de Almeida-Thouless instability
    line in non-mean-field geometries)
  - Interaction functions ξ that are not convex or lack sufficient smoothness (ξ''(x) ≤ 0 for some x >
    0)
  - Models where cross-replica terms cannot be controlled even after overlap restriction (e.g., non-Gaussian
    couplings violating integration-by-parts)
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Prove that a conjectured variational infimum equals the true free energy by establishing
    a matching lower bound via a two-replica interpolation restricted to fixed overlap slices, converting
    a global minimization problem into a family of localized concentration estimates closed by a Gronwall-type
    differential inequality.

    '
  before_state: 'A conjectured variational formula P(ξ,h) = inf P_k(m,q) for the asymptotic free energy
    of a disordered system, with an upper bound already established via interpolation but no matching
    lower bound; the gap φ(1) − P(ξ,h) remains uncontrolled.

    '
  obstacle: 'Direct interpolation between two full replicas produces cross-terms with wrong signs that
    prevent closing the bound; the interaction between independent copies generates unresolvable contributions
    even at high temperature, leaving the lower bound unprovable by standard interpolation alone.

    '
  transformation: 'Restrict the two-replica system to the subsystem of configuration pairs sharing a fixed
    overlap value R_{1,2} = u, define a recursive interpolation J_{ℓ,t,u} with halved parameters n_ℓ =
    m_ℓ/2 below a breakpoint r and n_ℓ = m_ℓ above it, derive a quadratic penalty (u − q_r)²/K forcing
    overlap concentration, and close via the differential inequality (ψ − φ)'' ≤ K(ψ − φ) + Lε₁ + c(N)
    with Gronwall''s lemma.

    '
  invariant_exploited: 'The overlap R_{1,2} between two replicas is a scalar statistic that, when conditioned
    upon, decouples the problematic cross-terms: within a fixed-overlap slice the interaction structure
    becomes tractable, and the convexity of ξ ensures the interpolation derivative φ''(t) retains a sign
    structure amenable to integration by parts.

    '
  cost_paid: 'The proof requires restricting to t ≤ t₀ < 1 (not t = 1 directly), introducing a constant
    K that likely scales as L/(1−t₀)² (explicit dependence unproven), and paying a vanishing error c(N)
    → 0 from the overlap condition; the argument does not establish ultrametricity or solve the chaos
    problem.

    '
  preconditions:
  - The interaction function ξ must be convex (ξ''(x) > 0 for x > 0), symmetric (ξ(x) = ξ(−x)), three-times
    continuously differentiable, with ξ(0) = 0
  - The Hamiltonian must satisfy the overlap condition |N⁻¹ E[H(σ₁)H(σ₂)] − ξ(R₁₂)| ≤ c(N) with c(N) →
    0
  - Coupling variables must be Gaussian (or satisfy conditions enabling Gaussian integration by parts)
  - A discrete sequence of overlap breakpoints (m_ℓ, q_ℓ) must be given as a candidate minimizer of the
    variational functional
  failure_modes:
  - If ξ is not convex, the interpolation derivative φ'(t) loses its sign structure and the upper bound
    argument fails
  - If the overlap does not concentrate (no quadratic penalty), the differential inequality cannot be
    closed and the lower bound remains open
  - The method does not extend to systems where the overlap R_{1,2} is not a well-defined scalar or where
    multiple overlap scales interact non-trivially
  - The proof does not establish ultrametricity of the state space or resolve the chaos problem, which
    remain open even for the mean-field model
sources:
- id: W4240189201
  title: The Parisi formula
  url: https://doi.org/10.4007/annals.2006.163.221
solves:
- P-the-parisi-formula
uses:
- guerra-interpolation-scheme
- overlap-restriction-concentration
breaks_obstacle:
- wrong-sign-cross-terms-in-replica-interpolation
- missing-lower-bound-for-variational-free-energy
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d1694e09dd81
  domain_engineer:
    role: eng-00
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 52.82
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The free energy of the Sherrington-Kirkpatrick spin glass model equals the infimum of a Parisi functional $P(\xi,h)$ over all discrete sequences of overlap parameters, confirming a prediction made over 20 years earlier [s:001].
- **The Trick:** Rather than analyzing two full replicas of the system, restrict attention to the subsystem of configuration pairs sharing a fixed overlap value $R_{1,2}=u$, which eliminates the problematic cross-terms that arise when comparing two independent replicas [s:005].
- **Counterfactual:** Without restricting to fixed overlap, the interaction terms between two replicas produce wrong-sign contributions that prevent closing the interpolation bound, leaving the proof incomplete even at high temperature [s:018].

## 1. What Was the Problem?

The Sherrington-Kirkpatrick model describes a spin glass with Hamiltonian $H_N(\sigma) = -\frac{\beta}{\sqrt{N}}\sum_{i<j} g_{ij}\sigma_i\sigma_j$ where spins $\sigma_i \in \{-1,+1\}$ and couplings $g_{ij}$ are i.i.d. standard Gaussians [s:001]. The central open problem was computing the asymptotic free energy $\frac{1}{N}\mathbb{E}\log\sum_\sigma \exp(H_N(\sigma) + h\sum_i \sigma_i)$ as $N\to\infty$ [s:008]. Parisi predicted this equals $P(\xi,h) = \inf P_k(m,q)$, where the infimum runs over all integers $k\geq 1$ and sequences $0=m_0\leq m_1\leq\cdots\leq m_k=1$, $0=q_0\leq q_1\leq\cdots\leq q_{k+1}=1$ [s:003]. The functional $P_k(m,q)$ involves a recursive expectation structure $X_\ell = \mathbb{E}_\ell X_{\ell+1}$ when $m_\ell=0$, and $X_\ell = \frac{1}{m_\ell}\log\mathbb{E}_\ell\exp(m_\ell X_{\ell+1})$ otherwise [s:003]. For the SK model specifically, $\xi(x) = \beta x^2/2$ [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Guerra's interpolation scheme provided an upper bound matching $P_k(m,q)$ by interpolating between $t=0$ (no interaction) and $t=1$ (full Hamiltonian) [s:008]. The upper bound $\phi(1) \leq P_k(m,q) + c(N)$ follows from convexity of $\xi$ and integration by parts [s:008]. However, proving the matching lower bound required showing $\phi(1) \geq P(\xi,h)$, which demands demonstrating that the optimal $m,q$ sequences actually achieve the minimum [s:009]. Previous attempts using Guerra's scheme for two full replicas encountered intractable technical problems—the cross-terms between two independent systems had wrong signs that prevented closing the bound [s:005]. Even Guerra and Toninelli's more straightforward approach failed to reach the entire high-temperature region [s:005]. The critical observation was that difficulties largely disappear when considering the subsystem of pairs with given overlap rather than two complete replicas [s:005].

## 3. What Solution Worked

Talagrand proved the lower bound by introducing a two-replica system restricted to fixed overlap $R_{1,2}=u$, defining $J_{\ell,t,u}$ recursively with modified parameters $n_\ell = m_\ell/2$ for $\ell < r$ and $n_\ell = m_\ell$ for $\ell \geq r$ [s:011]. The key estimate is Theorem 2.4: for $t \leq t_0 < 1$, one has $\Psi(t,u) \leq 2\psi(t) - \frac{(u-q_r)^2}{K} + 2c(N)$ where $\psi(t)$ is the linear interpolation of the free energy [s:011]. This quadratic penalty in $(u-q_r)^2$ forces the overlap to concentrate near $q_r$ with high probability [s:010]. Proposition 2.3 converts this into a bound showing $\mu_r(\{(σ_1,σ_2); (R_{1,2}-q_r)^2 \geq K(\psi(t)-\phi(t))+\varepsilon_1\}) \leq \varepsilon_1$ [s:010]. The proof then uses a differential inequality $(\psi(t)-\phi(t))' \leq K(\psi(t)-\phi(t)) + L\varepsilon_1 + c(N)$ and Gronwall's lemma to conclude $\phi(1) \geq P(\xi,h) - L(1-t_0)$ for any $t_0 < 1$ [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the interpolated free energy** $\phi(t) = \frac{1}{N}\mathbb{E}F_{1,t}$ where $F_{\ell,t}$ builds recursively through Gaussian expectations with variance parameter $t$ [s:007].

2. **Compute $\phi'(t)$ via integration by parts** using Gaussian integration by parts formula $\mathbb{E}h_iF(h) = \sum_j \mathbb{E}(h_ih_j)\mathbb{E}\frac{\partial F}{\partial x_j}(h)$ [s:014].

3. **Establish Guerra's identity** showing $\phi'(t) = -\frac{1}{2}\sum_{\ell=1}^k m_\ell(\theta(q_{\ell+1})-\theta(q_\ell)) + \text{positive terms involving } \mu_\ell(\xi(R_{1,2})-R_{1,2}\xi'(q_\ell)+\theta(q_\ell))$ [s:017].

4. **Introduce two-replica system** with Hamiltonian $H_v(\sigma_1,\sigma_2)$ coupling through shared Gaussian variables $y_p^1, y_p^2$ that are correlated ($y_p^1 = \eta y_p^2$) for $p < \tau$ and independent for $p \geq \tau$ [s:017].

5. **Restrict to fixed overlap** $R_{1,2}=u$ by defining $J_{k+1,t,u} = \log\sum_{R_{1,2}=u}\exp H_t(\sigma_1,\sigma_2)$ and building $J_{\ell,t,u}$ recursively [s:011].

6. **Prove Theorem 3.1** showing $\eta'(v) \leq -t(\sum_{\ell<\tau}n_\ell(\theta(\rho_{\ell+1})-\theta(\rho_\ell)) + \sum_{\ell\geq\tau}n_\ell(\theta(\rho_{\ell+1})-\theta(\rho_\ell))) + 4c(N)$ where the restriction to fixed overlap makes cross-terms controllable [s:018].

7. **Derive quadratic concentration** showing the overlap $R_{1,2}$ concentrates near $q_r$ with error controlled by $(\psi(t)-\phi(t))$, enabling the differential inequality that closes the proof [s:010].

## 5. Concrete Walkthrough / Core Equation

Consider a minimal case with $k=1$, $m_0=0$, $m_1=1$, $q_0=0$, $q_1=0.5$, $q_2=1$, and $\xi(x) = x^2/2$ (corresponding to $\beta=1$). The function $\theta(q) = q\xi'(q) - \xi(q) = q^2 - q^2/2 = q^2/2$ [d:toy_check]. The Parisi functional becomes $P_1(m,q) = \log 2 + X_0 - \frac{1}{2}m_1(\theta(q_2)-\theta(q_1))$ where $X_0 = \mathbb{E}_0 X_1$ involves nested Gaussian expectations [d:toy_check]. For this discrete case, $X_1$ depends on the external field $h$ through $X_1 = \frac{1}{m_1}\log\mathbb{E}\exp(m_1 X_2)$ with $X_2$ encoding the field contribution [d:toy_check]. The key identity to verify is that $\theta(q) = q^2/2$ for $\xi(x)=x^2/2$, which determines the interpolation weights in Guerra's bound [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify theta(q) = q*xi'(q) - xi(q) for xi(x) = x^2/2
def xi(x):
    return x**2 / 2

def xi_prime(x):
    return x

def theta(q):
    return q * xi_prime(q) - xi(q)

# Test at q = 0.5
q_test = 0.5
theta_computed = theta(q_test)
theta_expected = q_test**2 / 2  # Should equal q^2/2

assert np.isclose(theta_computed, theta_expected), f"theta({q_test}) = {theta_computed}, expected {theta_expected}"
assert np.isclose(theta_computed, 0.125), f"theta(0.5) should be 0.125"

# Verify theta(0) = 0 and theta(1) = 0.5
assert np.isclose(theta(0), 0), "theta(0) should be 0"
assert np.isclose(theta(1), 0.5), "theta(1) should be 0.5"
```

## 6. Verification & Where It Breaks

The proof establishes the Parisi formula for Hamiltonians satisfying the overlap condition $\left|\frac{1}{N}\mathbb{E}H_N(\sigma_1)H_N(\sigma_2) - \xi(R_{1,2})\right| \leq c(N)$ with $c(N) \to 0$ [s:002]. The method requires $\xi$ to be three times continuously differentiable with $\xi(0)=0$, $\xi(x)=\xi(-x)$, and $\xi''(x)>0$ for $x>0$ [s:002]. The result holds for any temperature, but the most interesting regime is when the infimum in $P(\xi,h)$ is not attained, which is expected for the SK model when $\beta$ is large enough [s:004]. The proof does not establish ultrametricity or solve the chaos problem—these remain open conjectures even for the SK model [s:006]. The constant $K$ in Theorem 2.4 likely depends on $t_0$ as $K = L/(1-t_0)^2$, which would give a rate of convergence, but this explicit dependence was not proven [s:011]. Extensions to spherical models and general spin values were obtained subsequently [s:006].
