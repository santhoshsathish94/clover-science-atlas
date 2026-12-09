---
schema_version: '2.1'
id: ARXIV-2006.05192
kind: solved_problem
title: An Optimal Distributionally Robust Auction
year: 2020
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 27200d03d8d8b13081caa0f9b8b2aa86aaef8256e44131c876bd0da3c3622680
one_sentence_insight: When only bidder means and a valuation cap are known, the worst-case
  revenue-optimal mechanism is a linear score auction with bidder-specific affine
  scoring functions.
the_trick: The worst-case expected revenue of any mechanism equals the convex closure
  of its transfer function evaluated at the known mean vector, which converts a semi-infinite
  maxmin problem into a tractable linear-programming form via strong LP duality for
  moment problems. This duality then enables a constructive proof — using Brouwer's
  fixed-point theorem on a piecewise-linear map — that for every feasible mechanism
  there exists a linear score auction guaranteeing at least as much worst-case revenue.
counterfactual: Without the convex-closure reformulation and LP duality, the seller
  faces a semi-infinite optimization over mechanisms against infinitely many distributions,
  making it impossible to prove that any simple mechanism class suffices or to characterize
  the full optimal set.
enabling_conditions:
- Support of the joint valuation distribution is known and bounded in [0, vbar]^n
- Each bidder's marginal mean is known exactly
- Mechanisms are restricted to deterministic, DSIC, and ex-post individually rational
- Private values (no interdependent valuations)
- Finite number of bidders n >= 2
problem_structure:
  objects: Deterministic DSIC and ex-post IR mechanisms mapping a valuation profile
    in [0, vbar]^n to an allocation rule and transfer payments; the joint distribution
    F over valuation profiles; bidder-specific affine score functions s_i(v_i) = beta_i
    * v_i - alpha_i.
  unknown: The maxmin-optimal mechanism parameters (alpha_i, beta_i) that maximize
    guaranteed worst-case expected revenue over all distributions consistent with
    known means and support bounds.
  constraints: Dominant-strategy incentive compatibility, ex-post individual rationality,
    deterministic allocation, known marginal means m_i, bounded support [0, vbar]^n,
    and the mechanism must perform well against the worst-case distribution in the
    set Delta(m, vbar).
  objective: 'Maximize worst-case expected revenue: sup over mechanisms of the inf
    over feasible distributions of expected revenue, a maxmin criterion.'
  regime: Finite n bidders, bounded valuations, no asymptotic or large-market assumption
    required; the problem is exact for any n >= 2.
  invariants: The convex closure of the transfer function evaluated at the mean vector
    is invariant across distributions in Delta(m, vbar); the LP dual variables lambda
    provide a distribution-free revenue lower bound; optimal reserve prices decrease
    in n in strong set order for symmetric bidders.
failed_attempts:
- approach: Myersonian optimal auction requiring full knowledge of the joint distribution
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The classical Myersonian framework requires the seller to know the
    full joint distribution of valuations in order to compute virtual value functions
    and derive the optimal allocation rule; when the distribution is unknown, these
    virtual values cannot be written down, rendering the approach inapplicable.
  span: s:006
- approach: Prior robust mechanism design restricted to single-bidder or specific
    mechanisms (e.g., second-price with reserve)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior robust mechanism design work either restricted attention to
    single-bidder settings or studied specific mechanisms like second-price auctions
    with reserves without proving whether they are optimal among all DSIC/IR mechanisms,
    leaving the full characterization of optimal mechanisms unsolved.
  span: s:018
- approach: Direct optimization over mechanisms without distributional knowledge (semi-infinite
    program)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Without distributional knowledge the seller faces a semi-infinite
    optimization problem — optimizing over mechanisms while adversarially choosing
    among infinitely many distributions consistent with known means and bounds — and
    existing approaches could not characterize the full set of optimal mechanisms
    or prove that simple mechanisms suffice.
  span: s:007
operator_interface:
  requires:
  - Known first-moment vector m in R^n for each agent
  - Known compact support bound [0, vbar]^n for the joint distribution
  - Deterministic, DSIC, and ex-post IR mechanism class
  - Finite number of agents n >= 2
  produces:
  - Worst-case revenue-optimal linear score auction parameters (alpha_i, beta_i)
  - Guaranteed worst-case expected revenue equal to convex closure of transfer at
    m
  - Characterization of the full set of optimal mechanisms
  conflicts_with:
  - Interdependent or correlated-type settings where private-value DSIC/IR decomposition
    fails
  - Settings where the uncertainty set is non-convex (e.g., i.i.d. constraint)
  - Randomized mechanisms without commitment power
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'A semi-infinite maxmin optimization over mechanisms and adversarial
    distributions is reduced to a finite-dimensional convex program via strong LP
    duality on moment problems, yielding a simple parametric family (linear score
    functions) that dominates all feasible mechanisms in worst-case performance.

    '
  before_state: 'A seller faces n agents with private types, knows only each agent''s
    mean and a support bound, and must select a mechanism maximizing worst-case expected
    revenue over all consistent distributions — a semi-infinite problem with infinitely
    many adversarial distributions.

    '
  obstacle: 'Without full distributional knowledge, the seller cannot compute virtual-value-based
    optimal allocations; the maxmin problem couples an infinite-dimensional inner
    minimization (over distributions) with an infinite-dimensional outer maximization
    (over mechanisms), making direct solution intractable.

    '
  transformation: '(1) Express worst-case revenue of any mechanism as the convex closure
    of its transfer function evaluated at the known mean vector. (2) Apply strong
    LP duality for moment problems to obtain an analytic dual representation. (3)
    For any feasible mechanism, construct a dominating linear score auction via a
    Brouwer fixed point of a piecewise-linear map. (4) Solve a finite-dimensional
    optimization over score parameters to identify the revenue-optimal LSA.

    '
  invariant_exploited: 'Strong duality of the moment-problem LP: the convex closure
    of a function at a point equals the supremum of expectations of that function
    over all distributions with the given first moments and support — collapsing the
    inner infinite-dimensional minimization to a tractable dual.

    '
  cost_paid: 'The construction sacrifices full distributional optimality (Myersonian
    revenue) for robustness; the guaranteed revenue is the worst-case, not the average-case,
    and the optimal parameters depend only on means and support bounds, discarding
    higher-moment information. The fixed-point construction requires finite dimensionality
    and piecewise-linearity.

    '
  preconditions:
  - First moments m_i are known exactly for each agent
  - Support is contained in a known compact box [0, vbar]^n
  - Mechanism class is restricted to deterministic DSIC and ex-post IR
  - Private-values environment (each agent's type affects only their own valuation)
  failure_modes:
  - If the uncertainty set is non-convex (e.g., i.i.d. constraint), the convex-closure
    duality no longer characterizes the worst case
  - If valuations are interdependent, the DSIC/IR payment identity breaks and the
    transfer-function reformulation fails
  - If only partial or noisy moment information is available, the convex closure bound
    is not tight and the LSA may be suboptimal
  - Randomization without commitment can in principle improve revenue beyond the deterministic
    LSA bound, leaving a gap
sources:
- id: ARXIV-2006.05192
  title: An Optimal Distributionally Robust Auction
  url: https://arxiv.org/abs/2006.05192
solves:
- P-an-optimal-distributionally-robust-auction
uses: []
breaks_obstacle:
- semi_infinite_maxmin_robustness
- unknown_distribution_mechanism_design
depends_on: []
combines_with:
- PMC-4015143
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 58.12
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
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
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** When a seller knows only each bidder's mean valuation and an upper bound on valuations (but not the full joint distribution), the worst-case revenue-maximizing mechanism is a **linear score auction** — award the object to the bidder with the highest bidder-specific linear function of bids, provided it is nonnegative [s:003].
- **The Trick:** The worst-case expected revenue of any mechanism equals the **convex closure** of its transfer function evaluated at the known mean vector; strong LP duality then shows that for any feasible mechanism, a linear score auction exists that does no worse [s:015].
- **Counterfactual:** Without this duality-based construction, the seller would need to know the full joint distribution $F$ to implement a Myersonian optimal auction, which is infeasible when the distribution is unknown or too complex to estimate non-parametrically [s:006].

## 1. What Was the Problem?

A seller must allocate one indivisible object among $n \geq 2$ buyers who privately know their valuations $v_i$, which may be correlated [s:029]. The seller wants to maximize expected revenue but knows only two things about the joint distribution $F$: (1) the support is contained in $[0, \bar{v}]^n$, and (2) each bidder's mean is $m_i = \int v_i \, dF$ [s:029]. She must choose a mechanism that guarantees the best possible **worst-case** expected revenue over all distributions in the set $\Delta(m, \bar{v})$ [s:032]. The mechanism must be deterministic, dominant-strategy incentive compatible (DSIC), and ex post individually rational (IR) [s:030]. This is a maxmin problem: $\sup_{M \in \mathcal{M}} \inf_{F \in \Delta(m,\bar{v})} R(M, F)$ [s:032].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The classical Myersonian optimal auction requires full knowledge of the joint distribution of valuations — either as an objective fact or as the seller's subjective prior [s:005]. When the distribution is unknown, the seller cannot write down the virtual value functions needed to compute the Myersonian allocation rule [s:006]. Prior robust mechanism design work either restricted to single-bidder settings (Carrasco et al.) or studied specific mechanisms like second-price auctions with reserves without proving whether they are optimal among all DSIC/IR mechanisms [s:018]. The key bottleneck was that without distributional knowledge, the seller faces a semi-infinite optimization problem — optimizing over mechanisms while adversarially choosing among infinitely many distributions consistent with known means and bounds [s:007]. Existing approaches could not characterize the full set of optimal mechanisms or prove that simple mechanisms suffice [s:021].

## 3. What Solution Worked

The solution is a **linear score auction (LSA)**: each bidder $i$ has a score $s_i(v_i) = \beta_i v_i - \alpha_i$ with $\alpha_i \geq 0$, $\beta_i > 0$, and the object goes to the bidder with the highest score if that score is nonnegative [s:034]. A special subclass called **corner-hitting LSAs** sets $\beta_i = 1/(\bar{v} - r_i)$ and $\alpha_i = r_i/(\bar{v} - r_i)$, where $r_i$ acts as a generalized reserve price [s:036]. When bidders are symmetric and $n$ is large enough, the optimal reserve is zero — meaning a plain second-price auction without reserve is optimal [s:003]. The optimal LSA discriminates against stronger bidders (higher means) by giving them lower scores for the same bid, reducing information rents and intensifying competition [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Reformulate revenue as convex closure.** The worst-case expected revenue $\underline{R}(M)$ of any mechanism $M$ equals the convex closure of its transfer function evaluated at the mean vector $m$ [s:015]. This converts the maxmin problem into a tractable form.
2. **Apply strong LP duality.** Using a classic duality result for moment problems, the convex closure admits an analytic representation via dual variables $\lambda$ [s:015]. This gives a linear-programming characterization of the worst-case revenue.
3. **Construct a dominating LSA.** For any feasible mechanism, construct a linear score auction whose worst-case revenue is at least as high. The key is finding a fixed point of a piecewise-linear map derived from the original mechanism's structure, guaranteed by Brouwer's theorem [s:015].
4. **Characterize optimal parameters.** Solve a finite-dimensional optimization problem to find which $(\alpha_i, \beta_i)$ parameters maximize the guaranteed revenue [s:016]. The optimal reserve prices decrease in $n$ (in strong set order) for symmetric bidders [s:016].
5. **Characterize the full optimal set.** A mechanism is optimal if and only if it is "sufficiently close" to the optimal LSA; when means are high, any optimal mechanism must coincide with the LSA in the high-value region [s:017].

## 5. Concrete Walkthrough / Core Equation

Consider two bidders with $n=2$, $\bar{v}=1$, and known means $m_1 = m_2 = 0.6$ (so $m_1 + m_2 = 1.2 \geq 1$) [s:014]. The paper's intuition: under a second-price auction without reserve, if Nature moves probability mass from $(v_1, v_2)$ with $v_1 > v_2$ to $(1, v_2)$, the seller's revenue (which equals $v_2$) stays the same but $\mathbb{E}[v_1]$ increases [s:014]. So the worst-case distribution must push mass to the boundary where $\max\{v_1, v_2\} = 1$, yielding $\mathbb{E}[\max\{v_1, v_2\}] = 1$ [s:014]. The guaranteed revenue for SPA-no-reserve is therefore $\min$ over feasible distributions of $\mathbb{E}[\min\{v_1, v_2\}]$ subject to $\mathbb{E}[v_i] = 0.6$ and $v_i \in [0,1]$. By linearity of expectation and the constraint, the worst case gives $\mathbb{E}[\min\{v_1,v_2\}] = 2 \cdot 0.6 - 1 = 0.2$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Two bidders, vbar=1, means m1=m2=0.6
# Worst-case distribution for SPA-no-reserve revenue:
# Revenue = E[min(v1,v2)]. Worst case pushes mass to boundary max(v1,v2)=1.
# Feasible: v1=1, v2=0.2 w.p. 0.6; v1=0.2, v2=1 w.p. 0.4 (symmetric split)
# Check: E[v1] = 1*0.6 + 0.2*0.4 = 0.68 ... not 0.6
# Correct worst-case: v1=1, v2=0.2 w.p. p; v1=0.2, v2=1 w.p. (1-p)
# E[v1] = p*1 + (1-p)*0.2 = 0.2 + 0.8p = 0.6 => p = 0.5
# E[min(v1,v2)] = 0.5*0.2 + 0.5*0.2 = 0.2

m1, m2, vbar = 0.6, 0.6, 1.0
# Symmetric worst-case: mass at (vbar, m1+m2-vbar) and (m1+m2-vbar, vbar)
v_low = m1 + m2 - vbar  # = 0.2
p = (m1 - v_low) / (vbar - v_low)  # = (0.6-0.2)/(1-0.2) = 0.5
# Verify means
E_v1 = p * vbar + (1 - p) * v_low
E_v2 = p * v_low + (1 - p) * vbar
assert abs(E_v1 - m1) < 1e-12, f"E[v1]={E_v1} != {m1}"
assert abs(E_v2 - m2) < 1e-12, f"E[v2]={E_v2} != {m2}"
# Worst-case revenue for SPA-no-reserve = E[min(v1,v2)]
revenue = p * v_low + (1 - p) * v_low  # min is v_low in both cases
assert abs(revenue - 0.2) < 1e-12, f"revenue={revenue} != 0.2"
# Verify this equals 2*m - vbar = 2*0.6 - 1 = 0.2
assert abs(revenue - (2 * m1 - vbar)) < 1e-12
print(f"Worst-case SPA revenue = {revenue:.4f} (matches 2m - vbar)")
```

## 6. Verification & Where It Breaks

The LSA solution is verified through strong LP duality: the convex closure representation guarantees no mechanism can beat the LSA's worst-case revenue [s:015]. The construction relies on Brouwer's fixed-point theorem applied to a piecewise-linear map, which works in finite dimensions but requires careful analysis of the fixed-point set structure [s:015]. The result breaks down or requires modification in several scenarios: (1) if valuations are known to be i.i.d., the uncertainty set is no longer convex (it's a singleton within a symmetric set), so the maxmin EU framework with convex priors no longer applies [s:026]; (2) the analysis assumes deterministic mechanisms — randomization may be difficult to commit to but could potentially improve revenue [s:008]; (3) the result assumes private values only and does not extend to interdependent values [s:023]. The paper also notes that when means are sufficiently high, the set of optimal mechanisms collapses to essentially the LSA alone, but for lower means, multiple distinct optimal mechanisms exist [s:017].
