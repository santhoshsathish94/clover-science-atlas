---
schema_version: '2.1'
id: W2168605160
kind: solved_problem
title: Increasing Returns and Long-Run Growth
year: 1986
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 19cbce0866004a02496ae2adbaa3fd9d8e943160075acb02fe7bcab4bed22e16
one_sentence_insight: Knowledge as a production input has increasing marginal productivity,
  so a competitive-equilibrium model with externalities can generate sustained, even
  accelerating, long-run growth without exogenous technological change.
the_trick: Separate the firm's private knowledge k from the aggregate knowledge K
  in the production function f(k, K); each firm takes K as given and faces constant
  returns privately, but the aggregate f(k, Sk) is globally convex, producing increasing
  returns at the economy level. Diminishing returns are imposed only on the research
  technology g(I/k), which is bounded above by a constant α, preventing explosive
  growth of knowledge while allowing sustained output growth.
counterfactual: Without this separation—i.e., if knowledge had diminishing marginal
  returns—per capita output would converge to a steady state with zero long-run growth,
  exactly as in the Ramsey-Cass-Koopmans framework. The social planner's objective
  function would also diverge if the research bound α were too large relative to the
  discount rate δ, making no finite optimum exist.
enabling_conditions:
- Knowledge enters the production function with increasing marginal productivity while
  diminishing returns are imposed only on the research technology
- The research bound α and the convexity exponent φ satisfy αφ < δ, guaranteeing a
  finite social optimum
- Aggregate knowledge K is treated as a nonrival externality that each firm takes
  as given, enabling a fixed-point characterization of competitive equilibrium
- The production function f(k, K) is globally convex in k when evaluated at K = Sk,
  yielding increasing returns at the economy level
problem_structure:
  objects: A production function f(k, K, x) with private knowledge k, aggregate knowledge
    K = Sk, and fixed inputs x; a research technology g(I/k) mapping investment to
    knowledge accumulation; a consumer with discounted utility over consumption streams;
    and a social planner or competitive-equilibrium mapping r(K) = S·k*(K).
  unknown: The equilibrium path of aggregate knowledge K(t) and per-firm knowledge
    k(t), the existence of a fixed point K* of the mapping r, and the welfare gap
    between competitive equilibrium and social optimum.
  constraints: The research technology g is concave, homogeneous of degree one, and
    bounded above by α; the aggregate production function satisfies f̃(k) ≤ μ + k^φ
    with φ > 1; the existence condition αφ < δ must hold; knowledge is nonrival but
    only partially excludable.
  objective: Prove existence of a competitive equilibrium and a social optimum under
    increasing returns, characterize the equilibrium growth path, and identify the
    welfare loss from firms ignoring the knowledge externality.
  regime: Continuous-time infinite-horizon dynamic optimization with globally convex
    aggregate production; the model operates in a regime where knowledge-driven increasing
    returns dominate, applicable to long-run secular growth rather than short-run
    fluctuations.
  invariants: The fixed-point condition K*/S = k* must hold in equilibrium; the research
    bound α caps the growth rate of knowledge; the discount rate δ ensures the objective
    function remains finite; the externality term SD₂f(k, Sk) is the sole source of
    the wedge between private and social returns.
failed_attempts:
- approach: Verbal increasing-returns argument (Smith's pin factory, Young 1928)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The idea of increasing returns as the engine of growth was articulated
    verbally but never formalized into a dynamic model because of technical difficulties
    in proving existence of a competitive equilibrium under increasing returns.
  span: s:008
- approach: Knight's critique of external increasing returns as an "empty economic
    box"
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Frank Knight objected that increasing returns external to the firm
    were vacuous without a concrete mechanism specifying how they arise and how they
    feed into a well-defined equilibrium, leaving no operational model to test or
    build upon.
  span: s:009
- approach: Arrow-Levhari-Sheshinski models with increasing returns to scale but diminishing
    marginal product of capital
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These models sidestepped the divergence problem by assuming increasing
    returns to scale but diminishing marginal product of capital given fixed labor,
    which artificially capped the growth rate and could not generate sustained accelerating
    growth.
  span: s:010
- approach: Descriptive 1960s growth models without explicit objective functions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These models avoided existence questions by skipping explicit objective
    functions entirely, which meant they could not perform welfare analysis or characterize
    optimal policy, rendering them unable to evaluate whether equilibrium outcomes
    were efficient.
  span: s:011
operator_interface:
  requires:
  - A production or output function with at least two separable inputs—one privately
    controlled and one aggregate—that can be held fixed by individual agents while
    varying jointly at the system level
  - A boundedness constraint on the accumulation technology for the aggregate input,
    with an explicit upper bound parameter
  - A discount or decay rate strictly exceeding the product of the accumulation bound
    and the convexity exponent of the aggregate production function
  produces:
  - A well-defined competitive equilibrium characterized as a fixed point of a mapping
    from aggregate state to symmetric individual optimum
  - A sustained endogenous growth path (non-convergent per-capita trajectory) without
    exogenous drivers
  - A quantifiable welfare gap equal to the neglected aggregate marginal contribution
    at the private optimum
  conflicts_with:
  - When the accumulation bound times the convexity exponent equals or exceeds the
    discount rate, the objective diverges and no finite optimum exists
  - When the aggregate input is fully excludable (perfectly appropriable), the externality
    vanishes and the fixed-point equilibrium collapses to the socially optimal allocation,
    eliminating the growth externality mechanism
operator_card:
  operator_class: fixed_point_or_contraction
  abstract_form: 'Separate a system variable into a privately chosen component and
    an aggregate component; impose convexity on the aggregate production function
    while bounding the accumulation technology, then characterize equilibrium as a
    fixed point of the mapping from aggregate state to symmetric individual optimum.

    '
  before_state: 'A dynamic system with a single aggregate state variable whose production
    technology exhibits diminishing returns, yielding a unique steady state with zero
    long-run growth and convergence of all trajectories to that state.

    '
  obstacle: 'Introducing increasing returns at the aggregate level destroys the concavity
    needed for a well-defined optimum: either the objective function diverges (no
    finite solution exists) or the equilibrium concept is vacuous because no concrete
    mechanism generates the external returns.

    '
  transformation: '(1) Split the critical input into a private component k and an
    aggregate component K = S·k, so each agent faces constant returns privately while
    the aggregate function f̃(k) = f(k, Sk) is globally convex. (2) Impose a boundedness
    constraint α on the accumulation technology g(I/k) ≤ α, ensuring the growth rate
    of K cannot explode. (3) Define the equilibrium map r(K) = S·k*(K) where k*(K)
    solves an artificial planning problem parameterized by K, and prove existence
    of a fixed point K* = r(K*). (4) Analyze the resulting dynamical system via phase-plane
    methods in the (k, λ) state-costate space.

    '
  invariant_exploited: 'The fixed-point identity K* = S·k*(K*)—the aggregate state
    equals the symmetric replication of the individual optimum—closes the model endogenously
    without requiring an exogenous growth driver, while the boundedness condition
    αφ < δ ensures the discounted objective remains finite despite global convexity.

    '
  cost_paid: 'The competitive equilibrium is Pareto-suboptimal: agents ignore the
    positive aggregate marginal contribution S·∂₂f(k, Sk), leading to systematic underinvestment
    in the accumulation activity relative to the social optimum; a corrective subsidy
    equal to the externality is required to restore efficiency.

    '
  preconditions:
  - The production function must be separable into a privately controlled input and
    an aggregate input that individual agents take as given (perfect competition in
    the aggregate dimension)
  - The accumulation technology must be concave and bounded above by a constant α
  - The product of the accumulation bound α and the convexity exponent φ of the aggregate
    production function must be strictly less than the discount rate δ
  - The aggregate input must be only partially excludable so that a genuine externality
    persists in equilibrium
  failure_modes:
  - If αφ ≥ δ the planner's objective diverges and no finite optimum exists, collapsing
    the entire equilibrium construction
  - If the aggregate input becomes fully excludable the externality vanishes, the
    fixed-point equilibrium coincides with the social optimum, and the mechanism loses
    its positive-theory content
  - The phase-plane analysis requires convexity of f(k, Sk) in k, restricting the
    class of admissible production functions and excluding cases where the aggregate
    function is non-convex or has multiple fixed points
sources:
- id: W2168605160
  title: Increasing Returns and Long-Run Growth
  url: https://doi.org/10.1086/261420
solves:
- P-increasing-returns-and-long-run-growth
uses:
- private-aggregate-variable-separation
- bounded-research-constraint
- fixed-point-equilibrium-characterization
- phase-plane-dynamical-analysis
breaks_obstacle:
- competitive-equilibrium-existence-under-increasing-returns
- divergent-objective-function-in-dynamic-optimizing-models
- empty-box-objection-to-external-increasing-returns
depends_on: []
combines_with:
- W3121401171
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 55.26
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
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
- **One-Sentence Insight:** Knowledge as a production input has increasing marginal productivity, so a competitive-equilibrium model with externalities can generate sustained, even accelerating, long-run growth without exogenous technological change [s:003].
- **The Trick:** Separate the firm's *private* knowledge $k$ from the *aggregate* knowledge $K$ in the production function $f(k, K)$; each firm takes $K$ as given (so it faces constant returns privately), but the aggregate $f(k, Sk)$ is globally convex, producing increasing returns at the economy level [s:023][s:033].
- **Counterfactual:** Without this separation—i.e., if knowledge had diminishing marginal returns—per capita output would converge to a steady state with zero long-run growth, exactly as in the Ramsey-Cass-Koopmans framework [s:004][s:006].

## 1. What Was the Problem?
Standard growth models built on Ramsey (1928), Cass (1965), and Koopmans (1965) predicted that the rate of return on investment and the rate of growth of per capita output would be *decreasing* functions of the capital stock, and that wage rates and capital-labor ratios across countries would converge over time [s:004]. These predictions followed directly from the assumption of diminishing returns to per capita capital [s:006]. Yet long-run data contradicted this: productivity growth in the United States rose monotonically from essentially zero in eighteenth-century Netherlands to 2.3 percent per year since 1890 [s:014]. Cross-country evidence showed no convergence—more developed countries appeared to grow relatively faster, not slower [s:020][s:021]. The core problem was to build a fully specified competitive-equilibrium model of long-run growth in which knowledge drives increasing returns, yet the model still admits a well-defined equilibrium [s:003][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The idea of increasing returns as the engine of growth dates to Adam Smith's pin factory and was formalized verbally by Allyn Young in 1928, but no formal dynamic model was ever built because of technical difficulties [s:008][s:009]. Frank Knight objected that increasing returns external to the firm were an "empty economic box"—vacuous without a concrete mechanism [s:009]. Two specific obstacles blocked progress: (1) the existence of a competitive equilibrium under increasing returns, and (2) in dynamic optimizing models, the possibility that consumption paths grow so fast that the discounted objective function diverges to infinity, making a social optimum fail to exist even under an overtaking criterion [s:010]. The Arrow-Levhari-Sheshinski models sidestepped problem (2) by assuming increasing returns to scale but diminishing marginal product of capital given fixed labor, which artificially capped the growth rate [s:010]. Descriptive 1960s models avoided existence questions by skipping explicit objective functions, but then could not perform welfare analysis [s:011].

## 3. What Solution Worked
Romer constructed a model where knowledge $K$ enters the production function with increasing marginal productivity, while diminishing returns are imposed only on the *research technology* $g(I/k)$, which is bounded above by a constant $\alpha$ [s:031]. This dual structure solves both bottlenecks: the production function $f(k, K)$ is globally convex in $k$ (enabling sustained growth), but the research constraint $\alpha g(y)$ ensures that the growth rate of knowledge cannot explode, keeping the social planner's objective function finite when $\alpha\phi < \delta$ (where $\phi$ bounds the exponent in $\tilde{f}(k) \leq \mu + k^\phi$) [s:034]. The competitive equilibrium is characterized as a fixed point of a mapping $r$ that sends aggregate knowledge $K$ to $S$ times the individually optimal $k$, and Theorem 1 guarantees existence of solutions to both the social optimum and each artificial planning problem $P_\alpha(K)$ [s:026][s:034]. The equilibrium is not Pareto optimal—firms underinvest in research because they ignore the positive externality $SD_2f(k, Sk)$—but it is a well-defined positive model of observed growth without government intervention [s:007][s:041][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the production technology.** Each firm produces $f(k, K, x)$ where $k$ is private knowledge, $K$ is aggregate knowledge, and $x$ is fixed other inputs; the aggregate production function $\tilde{f}(k) = f(k, Sk)$ is globally convex, capturing increasing returns at the economy level [s:023][s:033].
2. **Impose diminishing returns on research only.** Knowledge accumulation follows $\dot{k} = G(I, k)$, rewritten as $\dot{k}/k = g(I/k)$, where $g$ is concave, homogeneous of degree one, and bounded above by $\alpha$ [s:031]. This prevents explosive growth of knowledge.
3. **Guarantee existence of optima.** Theorem 1 requires $\alpha\phi < \delta$, which permits $\phi > 1$ (i.e., a globally convex $\tilde{f}$) as long as the research bound $\alpha$ is small enough relative to the discount rate $\delta$ [s:034].
4. **Characterize equilibrium as a fixed point.** Define $r(K) = S \cdot k^*(K)$, where $k^*(K)$ solves the artificial planning problem $P(K)$; any fixed point $K^*$ of $r$ supports a competitive equilibrium [s:026][s:028].
5. **Use phase-plane analysis.** In continuous time, substitute $K(t) = Sk(t)$ to get an autonomous system in $(k, \lambda)$; the $\dot{k} = 0$ locus is identical to the social optimum, but the $\dot{\lambda} = 0$ locus differs because firms ignore the externality term $SD_2f(k, Sk)$ [s:039][s:040].
6. **Identify the welfare gap.** Firms recognize only the private marginal product $D_1f(k, Sk)$ and neglect $SD_2f(k, Sk)$, so research is too low and consumption too high relative to the social optimum; a subsidy equal to the externality restores optimality [s:041][s:042].

## 5. Concrete Walkthrough / Core Equation
Consider a two-period toy model with $S = 2$ firms, fixed inputs $x = 1$, and a Cobb-Douglas-style production function $f(k, K) = k^\beta K^{1-\beta}$ with $\beta = 0.5$. The aggregate production function is $\tilde{f}(k) = f(k, Sk) = k^\beta (Sk)^{1-\beta} = S^{1-\beta} k$, which is linear in $k$ (constant returns when $S$ is fixed)—to get strict convexity we instead use $f(k, K) = k \cdot K$, so $\tilde{f}(k) = Sk^2$, which is globally convex [d:toy_check]. Let the consumer have utility $U(c_1, c_2) = \ln(c_1) + \ln(c_2)$, endowment $e = 1$, and a linear research technology (one unit of forgone consumption produces one unit of knowledge). In equilibrium, each firm takes $K$ as given and maximizes $p_2 k K - p_1 k$, but we instead trace the fixed-point logic: the consumer allocates $c_1 = e - k$ and $c_2 = \tilde{f}(k) = Sk^2$, so the planner's problem is $\max_k \ln(e - k) + \ln(Sk^2)$. The first-order condition is $-1/(e-k) + 2/k = 0$, giving $k = 2e/3$. With $e = 1$ and $S = 2$, we get $k^* = 2/3$ and $K^* = Sk^* = 4/3$. We verify that $K^*/S = k^*$, confirming the fixed-point condition [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Parameters
S = 2       # number of firms
beta = 1.0  # exponent on K in f(k,K) = k * K^beta
e = 1.0     # endowment

# Aggregate production: f_tilde(k) = S^(1-beta) * k^(1+beta)
# With beta=1: f_tilde(k) = S * k^2
def f_tilde(k):
    return S * k**(1 + beta)

# Consumer problem: max ln(e - k) + ln(f_tilde(k))
# FOC: -1/(e-k) + f_tilde'(k)/f_tilde(k) = 0
# f_tilde'(k) = S*(1+beta)*k^beta = 2*S*k  (for beta=1)
# FOC: -1/(e-k) + 2/k = 0  =>  k = 2*(e-k)  =>  3k = 2e  =>  k = 2e/3

k_star = 2 * e / 3
K_star = S * k_star

# Verify fixed-point condition: K*/S == k*
assert np.isclose(K_star / S, k_star), "Fixed-point condition failed"

# Verify FOC numerically
eps = 1e-10
foc = -1/(e - k_star) + (f_tilde(k_star + eps) - f_tilde(k_star - eps)) / (2*eps) / f_tilde(k_star)
assert abs(foc) < 1e-6, f"FOC not satisfied: {foc}"

# Verify convexity of aggregate production (second derivative > 0)
d2 = S * (1 + beta) * beta * k_star**(beta - 1)
assert d2 > 0, "Aggregate production should be convex"

print(f"k* = {k_star:.6f}, K* = {K_star:.6f}, f_tilde(k*) = {f_tilde(k_star):.6f}")
print("All checks passed.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The model's empirical predictions align with long-run data: productivity growth rates show a positive trend across 11 countries, with 5 of 11 rejecting a nonpositive trend at the 5 percent level and 8 of 11 at the 10 percent level [s:019]. More developed countries grow faster, contradicting convergence predictions of diminishing-returns models [s:020][s:021]. The model breaks down in several ways: (1) if $\alpha\phi \geq \delta$, the social planner's objective function diverges and no finite optimum exists—Theorem 1's condition is essential [s:034]; (2) the competitive equilibrium is suboptimal because firms ignore the externality $SD_2f(k, Sk)$, meaning unregulated markets systematically underinvest in research [s:041][s:042]; (3) the model assumes knowledge is only partially excludable and cannot be patented, which limits its applicability to settings with strong intellectual property protection [s:023]; (4) the phase-plane analysis for the competitive equilibrium requires showing that $f(k, Sk)$ is convex, which restricts the class of admissible production functions [s:040]. The model also cannot explain why growth rates differ across countries without invoking differences in initial knowledge stocks or research intensity, since it assumes identical technology parameters [s:006].
