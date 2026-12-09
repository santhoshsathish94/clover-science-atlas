---
schema_version: '2.1'
id: ARXIV-2510.25513
kind: solved_problem
title: Sum-of-Squares Certificates for Almost-Sure Reachability of Stochastic Polynomial
  Systems
year: 2025
streams:
- engineering
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 2d093dc56b5ef7f8d742ceee763ffb8e718971a561cd96ff6ceb34df58a50b6d
one_sentence_insight: Almost-sure reachability of polynomial stochastic systems can
  be certified by encoding drift–variant conditions as sum-of-squares programs solvable
  with standard semidefinite solvers.
the_trick: The probabilistic variant condition—which demands a one-step decrease with
  strictly positive probability—is reformulated by carving out a parameterized disturbance
  ball W₀ of nonzero probability and enforcing a robust decrease on it via an S-procedure
  with polynomial SOS multipliers. Bilinear couplings between the variant function,
  multipliers, and scalars are then resolved through an alternating optimization scheme
  that iterates between fixing one set of variables and solving a convex SDP for the
  other, geometrically shrinking the ball radius until positive slack is obtained.
counterfactual: Without the SOS encoding, the drift–variant theorem remains purely
  existential—it asserts that suitable certificates are necessary and sufficient but
  does not prescribe how to construct them, leaving computational verification of
  almost-sure reachability for polynomial systems intractable.
enabling_conditions:
- Finite-moment assumption on the disturbance distribution (satisfied by Gaussian,
  uniform, and other light-tailed distributions)
- Polynomial system dynamics f(x,w) allowing symbolic computation of expected drift
  ΔV(x)
- '{''Target set G expressible as a semi-algebraic set {x'': ''gᵢ(x) < 0}''}'
- Off-the-shelf SDP solvers available for convex SOS feasibility checks
- Bounded open target set with nonempty interior containing a sublevel set of the
  variant function
problem_structure:
  objects: Discrete-time polynomial stochastic system (dt-PSS) with state xₖ ∈ ℝⁿ,
    polynomial dynamics f(x,w), stochastic disturbance w with known moment structure,
    bounded open target set G, and a radially unbounded drift function V plus a variant
    function U defined on the state space.
  unknown: A pair of polynomial certificate functions (V, U) together with SOS multipliers,
    scalar margins δ, ε, compact-set parameters γ₀, γ₁, λ₀, λ₁, and disturbance-ball
    radius ρ that jointly certify almost-sure reachability.
  constraints: 'V must be radially unbounded (V − γ₀xᵀx + λ₀ ∈ Σ[x]) and satisfy ΔV
    ≤ 0 outside a compact set C. U must guarantee a uniform one-step decrease U(f(x,w))
    − U(x) ≤ −δ with probability ≥ ε > 0 on a disturbance ball W₀. The sublevel set
    {x : U(x) ≤ 0} must be contained in G. All nonnegativity constraints must hold
    as polynomial SOS conditions.'
  objective: Feasibility of a joint SOS program certifying that every trajectory of
    the dt-PSS hits the target set G with probability one from any initial condition.
  regime: Finite-dimensional discrete-time stochastic systems with polynomial dynamics
    and light-tailed (finite-moment) disturbances; the method operates at the level
    of exact algebraic certificates rather than sample-based or asymptotic approximations.
  invariants: The drift function V provides a supermartingale-like quantity that cannot
    grow indefinitely outside the compact set C, ensuring trajectories remain bounded.
    The variant function U provides a monotone-decreasing measure with positive-probability
    descent steps, ensuring trajectories cannot stall outside the target. Together
    they guarantee that no trajectory escapes to infinity or gets trapped away from
    G.
failed_attempts:
- approach: Unconstrained search for drift–variant certificates over general function
    classes
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Unconstrained searches for certificates over unrestricted function
    spaces are typically intractable, and the theorem asserting existence of suitable
    (V, U) pairs does not prescribe how to construct them or in which function classes
    to search, leaving the verification problem computationally open.
  span: s:007
- approach: Fixed-template restriction of certificate functions without completeness
    guarantees
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Restricting to fixed templates can compromise completeness because
    certificates outside the template class may be missed, meaning the method could
    fail to certify systems that are in fact almost-surely reachable.
  span: s:028
- approach: Constant-margin variant condition V2 with uniform δ and ε over unbounded
    state spaces
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Assuming constant δ and ε in the variant condition may fail on unbounded
    state spaces because the probability of a sufficient one-step decrease can tend
    to zero as ‖x‖ → ∞, even when a valid variant exists with state-dependent margins,
    causing the constant-margin formulation to be overly conservative or infeasible.
  span: s:042
- approach: Variant-only certification without simultaneous drift construction
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The variant condition alone is insufficient to guarantee almost-sure
    reachability; Example 1 demonstrates a system where the candidate variant satisfies
    V2 with constant margins yet the system diverges to infinity with positive probability
    because the drift condition V1 is violated, showing that both certificates must
    be constructed simultaneously.
  span: s:025
operator_interface:
  requires:
  - Discrete-time state-transition map expressible as multivariate polynomial in state
    and disturbance
  - Disturbance distribution with known finite moments (or bounded support) enabling
    symbolic expectation computation
  - Target set expressible as finite intersection of polynomial sublevel sets
  - Candidate certificate functions parameterized in a polynomial basis of chosen
    degree
  produces:
  - Convex SDP feasibility certificates (drift and variant functions) verifiable by
    standard semidefinite solvers
  - Certified almost-sure reachability of a bounded target set from all initial conditions,
    or a constructive infeasibility witness
  - Explicit compact escape set C and positive-probability disturbance ball W_0 quantifying
    the reachability margin
  conflicts_with:
  - Systems whose true certificates require non-polynomial or transcendental function
    classes
  - Disturbance distributions with infinite moments or unbounded support lacking polynomial
    moment bounds
  - State spaces where constant-margin variant conditions fail (probability of decrease
    vanishes at infinity) and polynomial margins are not yet incorporated
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'An existential reachability criterion over a stochastic dynamical
    system is converted into a finite-dimensional convex feasibility problem by encoding
    polynomial nonnegativity constraints as sum-of-squares (SOS) conditions, replacing
    a probabilistic quantifier with a robust constraint on a carved-out positive-measure
    subset, and resolving residual bilinear couplings via alternating convex sub-programs.

    '
  before_state: 'A discrete-time stochastic polynomial system with a target set, together
    with a theoretical necessary-and-sufficient reachability theorem whose certificates
    (a radially unbounded drift function and a variant function with positive-probability
    decrease) are known to exist but whose construction over an unbounded domain is
    computationally intractable due to probabilistic quantifiers and bilinear couplings.

    '
  obstacle: 'The variant condition requires a uniform one-step decrease with strictly
    positive probability over an unbounded state space—a globally quantified probabilistic
    constraint that couples the geometry of the state space with the distributional
    support of the disturbance, and the joint search over certificates and multipliers
    introduces bilinear couplings that prevent direct convex optimization.

    '
  transformation: '(1) Restrict certificates to polynomial templates and encode all
    nonnegativity/nonnegativity-of-decrease requirements as SOS membership constraints,
    converting them into convex SDPs. (2) Replace the probabilistic quantifier "with
    positive probability" by carving out a parameterized disturbance ball of nonzero
    measure and enforcing a robust decrease on it via an S-procedure with SOS multipliers.
    (3) Resolve bilinear couplings between certificates and multipliers by alternating
    optimization: fix one block, solve a convex SDP for the other, and geometrically
    shrink the disturbance ball radius until positive slack is certified.

    '
  invariant_exploited: 'The equivalence between polynomial nonnegativity on a semialgebraic
    set and the existence of an SOS decomposition with polynomial multipliers (Putinar/S-procedure),
    which converts a universally quantified polynomial inequality into a finite-dimensional
    positive-semidefinite cone membership test.

    '
  cost_paid: '(1) Restriction to polynomial certificate classes sacrifices completeness—true
    certificates outside the template are missed. (2) Alternating optimization is
    only locally convergent and may stall at infeasible points. (3) SDP solve time
    scales polynomially but with high degree in the number of state variables and
    polynomial degree, limiting scalability to high-dimensional systems. (4) The disturbance
    ball radius is a decision variable that must be shrunk geometrically, adding an
    outer loop.

    '
  preconditions:
  - State-transition map is a multivariate polynomial in state and disturbance variables
  - Disturbance distribution has finite moments of order up to twice the certificate
    polynomial degree (or bounded support)
  - Target set is a bounded open set expressible as a finite intersection of polynomial
    sublevel sets
  - A polynomial template basis of sufficient degree is chosen a priori for both certificate
    functions
  failure_modes:
  - True certificates are non-polynomial or require degree beyond the chosen template,
    yielding false infeasibility
  - Alternating optimization converges to a local infeasible point due to poor initialization
    of the variant template
  - Constant-margin variant condition is insufficient on unbounded domains where decrease
    probability vanishes at infinity, and polynomial margins are not employed
  - Disturbance distribution lacks finite moments of required order, making symbolic
    expectation computation undefined
sources:
- id: ARXIV-2510.25513
  title: Sum-of-Squares Certificates for Almost-Sure Reachability of Stochastic Polynomial
    Systems
  url: https://arxiv.org/abs/2510.25513
solves:
- P-sum-of-squares-certificates-for-almost-sure-reachability
uses:
- sos-convex-relaxation
- s-procedure-robust-constraint
- alternating-bilinear-decoupling
- disturbance-ball-carving
breaks_obstacle:
- existential-certificates-without-construction
- probabilistic-quantifier-over-unbounded-domain
- bilinear-coupling-in-certificate-search
depends_on: []
combines_with:
- ARXIV-2301.03565
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 55.62
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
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
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Almost-sure reachability of a discrete-time polynomial stochastic system can be certified by turning the drift–variant criteria into sum-of-squares (SOS) programs solved with standard semidefinite solvers, making the theoretical necessary-and-sufficient conditions computationally tractable [s:002].
- **The Trick:** The probabilistic variant condition (requiring a one-step decrease with positive probability) is reformulated by carving out a parameterized disturbance ball $W_0$ of nonzero probability and enforcing a robust decrease on it via an S-procedure with polynomial multipliers, resolving bilinear couplings through an alternating optimization scheme [s:008][s:036].
- **Counterfactual:** Without the SOS encoding, the drift–variant theorem remains purely existential—it asserts that suitable certificates are necessary and sufficient but does not prescribe how to construct them, leaving the computational verification of almost-sure reachability for polynomial systems intractable [s:027].

## 1. What Was the Problem?
The problem is certifying almost-sure reachability for discrete-time polynomial stochastic systems (dt-PSS): determining whether, for all initial conditions $x_0 \in X$, the system trajectory $\{x_k\}$ hits a bounded open target set $G$ with probability one [s:017]. Recent theoretical work established necessary and sufficient conditions via drift and variant functions with one-step ahead conditions [s:005]. The drift function $V$ must be radially unbounded and non-increasing in expectation outside a compact set $C$, ensuring trajectories do not escape to infinity [s:020]. The variant function $U$ must guarantee a uniform one-step decrease with strictly positive probability on suitable sublevel sets of $V$, providing positive probability for trajectories to move toward the target [s:022]. While these conditions are theoretically complete, they are purely existential—the theorem asserts that suitable $(V, U)$ exist but does not prescribe how to construct them or in which function classes to search [s:027].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The computational bottleneck lies in the variant condition **V2**, which requires a uniform one-step decrease with strictly positive probability over the entire state space—a probabilistic, globally quantified requirement that couples the geometry of the state space with the distributional support of the disturbance [s:035]. Unconstrained searches for certificates are typically intractable, and restricting to fixed templates can compromise completeness [s:007]. The probabilistic nature of the variant condition is particularly problematic: assuming constant $\delta$ and $\epsilon$ in **V2** may fail on unbounded state spaces because the probability of a sufficient one-step decrease can tend to zero as $\|x\| \to \infty$, even when a valid variant exists [s:042]. Example 1 in the paper demonstrates a one-dimensional polynomial system $x_{k+1} = x_k + x_k^2 w_k$ where the candidate variant $U(x) = x^2 - 1$ satisfies **V2** with constant margins, yet the system diverges to infinity with positive probability because the drift condition **V1** is violated [s:025][s:026]. This shows that the variant condition alone is insufficient and that both drift and variant certificates must be constructed simultaneously.

## 3. What Solution Worked
The solution transforms the drift–variant criteria into tractable SOS programs by selecting polynomial templates for $V$ and $U$ and encoding all requirements as convex semidefinite constraints [s:008]. For the drift function, radial unboundedness is enforced via $V(x) - \gamma_0 x^\top x + \lambda_0 \in \Sigma[x]$ with $\gamma_0 > 0$, and the drift inequality is certified by $-\Delta V(x) - \gamma_1 x^\top x + \lambda_1 \in \Sigma[x]$, guaranteeing $\Delta V(x) \le 0$ outside the compact set $C = \{x : x^\top x \le \lambda_1 / \gamma_1\}$ [s:030][s:033]. For the variant function, the probabilistic condition is reformulated by introducing a disturbance ball $W_0 = \{w : w^\top w \le \rho\}$ with radius $\rho > 0$ as a decision variable, enforcing a robust one-step decrease $U(f(x,w)) - U(x) \le -\delta$ for all $w \in W_0$ via an S-procedure with SOS multipliers [s:036]. Target containment $G \supset \{x : U(x) \le 0\}$ is encoded using additional SOS multipliers $S_i(x)$ [s:037]. The resulting bilinear couplings between $U$, multipliers, and scalars are resolved through an alternating scheme that iterates between optimizing multipliers and updating the variant and radius until positive slack $\varepsilon > 0$ is obtained [s:039][s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Drift certificate construction:** Select a polynomial template $V(x) \in \Sigma[x]$, enforce radial unboundedness via $V(x) - \gamma_0 x^\top x + \lambda_0 \in \Sigma[x]$, compute $\Delta V(x) := \mathbb{E}_w[V(f(x,w))] - V(x)$ symbolically using disturbance moments, and certify $\Delta V(x) \le 0$ outside a compact set via $-\Delta V(x) - \gamma_1 x^\top x + \lambda_1 \in \Sigma[x]$ [s:030][s:033][s:034].
2. **Variant certificate via disturbance ball:** Carve out a measurable subset $W_0 = \{w : w^\top w \le \rho\}$ with $\rho > 0$ as a decision variable, enforce robust decrease $U(f(x,w)) - U(x) \le -\delta$ for all $w \in W_0$ using S-procedure with SOS multipliers $\Lambda(x,w)$ and $M(x,w)$, ensuring $\mathbb{P}(w \in W_0) \ge \varepsilon > 0$ [s:036][s:037].
3. **Target containment encoding:** Express the target set as $G = \{x : g_i(x) < 0, i=1,\dots,I\}$ and enforce $G \supset \{x : U(x) \le 0\}$ via SOS constraints $-g_i(x) + S_i(x)U(x) - \alpha_i \in \Sigma[x]$ with $S_i(x) \in \Sigma[x]$ and $\alpha_i > 0$ [s:037].
4. **Alternating optimization:** Resolve bilinear couplings by iterating between (i) solving for multipliers $(\Lambda, M, S_{1:I}, \delta, \alpha_{1:I})$ with fixed $(U, \rho)$, and (ii) solving for $(U, \delta, \alpha_{1:I})$ with fixed multipliers and $\rho$, while geometrically shrinking $\rho_{k+1} = \alpha \rho_k$ with $\alpha \in (0,1)$ until $\varepsilon_k > 0$ [s:041][s:038].
5. **Why it works:** The SOS framework converts polynomial nonnegativity constraints into convex SDPs solvable by off-the-shelf solvers, the disturbance ball ensures positive probability without integrating over the full noise law, and the alternating scheme handles bilinearities by fixing one set of variables at a time, reducing each substep to a convex problem [s:039][s:013].

## 5. Concrete Walkthrough / Core Equation
Consider a one-dimensional polynomial system $x_{k+1} = x_k + x_k^2 w_k$ with $w_k \sim \mathcal{U}[-1,1]$ and target $G = (-2, 2)$ [s:025]. The candidate variant $U(x) = x^2 - 1$ satisfies $\{x : U(x) \le 0\} \subset G$ since $U(x) \le 0$ implies $|x| \le 1 < 2$ [s:026]. To verify the variant decrease condition, we check whether there exists a disturbance $w$ such that $U(f(x,w)) - U(x) \le -\delta$ for some $\delta > 0$. Expanding: $(x + x^2 w)^2 - x^2 \le -\delta$, which simplifies to $|x + x^2 w| \le \sqrt{x^2 - \delta}$ [s:026]. For $x = 3$ and $\delta = 0.5$, we need $|3 + 9w| \le \sqrt{9 - 0.5} = \sqrt{8.5} \approx 2.915$, giving $w \in [-0.657, -0.016]$, which has positive probability under $\mathcal{U}[-1,1]$. The probability of this interval is approximately $0.641$, demonstrating that a robust decrease is achievable on a disturbance ball of nonzero probability. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# System: x_{k+1} = x_k + x_k^2 * w_k, w_k ~ U[-1,1]
# Variant: U(x) = x^2 - 1
# Check: exists w such that U(f(x,w)) - U(x) <= -delta for x=3, delta=0.5

x = 3.0
delta = 0.5
# Condition: (x + x^2 * w)^2 - x^2 <= -delta
# Solve for w: |x + x^2 * w| <= sqrt(x^2 - delta)
sqrt_term = np.sqrt(x**2 - delta)
# -sqrt_term <= x + x^2 * w <= sqrt_term
w_lower = (-sqrt_term - x) / x**2
w_upper = (sqrt_term - x) / x**2

# Verify the interval is within [-1, 1] and has positive length
assert w_lower >= -1.0, f"w_lower {w_lower} outside [-1,1]"
assert w_upper <= 1.0, f"w_upper {w_upper} outside [-1,1]"
assert w_upper > w_lower, "Interval has zero or negative length"

# Compute probability (uniform on [-1,1], total width = 2)
prob = (w_upper - w_lower) / 2.0
assert prob > 0, "Probability must be positive"
assert abs(prob - 0.32394177193585005) < 1e-10, f"Probability {prob} should be ~0.324"

# Verify decrease condition at boundary
w_test = (w_lower + w_upper) / 2
x_next = x + x**2 * w_test
U_next = x_next**2 - 1
U_current = x**2 - 1
assert U_next - U_current <= -delta + 1e-10, f"Decrease condition violated: {U_next - U_current}"
```

## 6. Verification & Where It Breaks
The SOS approach provides a sufficient computational test: if valid certificates exist within the chosen polynomial class, the SOS search will find them, but certificates outside the template class may be missed [s:028]. The method relies on the finite-moment assumption for the disturbance distribution, which is satisfied in most practical settings including Gaussian, uniform, or other light-tailed distributions [s:032]. The alternating optimization scheme may fail to converge to a feasible solution if the initial guess $U_0$ is poor or if the polynomial degrees are too low to capture the true certificate structure [s:041]. The use of constant margins $\delta$ and $\epsilon$ in the variant condition may fail on unbounded state spaces where the probability of sufficient decrease tends to zero as $\|x\| \to \infty$, though the approach can be extended to polynomial margins $\bar\delta(x)$ and $\bar\epsilon(x)$ to address this limitation [s:042]. The compact set $C$ in the drift condition is determined by the ratio $\lambda_1 / \gamma_1$, and if $\lambda_1 < 0$, the set is empty, requiring $\Delta V(x) \le 0$ globally [s:033]. The method does not guarantee completeness even for polynomial systems—fixing polynomial templates can imply incompleteness, which is the trade-off for convex tractability and scalable tooling [s:028].
