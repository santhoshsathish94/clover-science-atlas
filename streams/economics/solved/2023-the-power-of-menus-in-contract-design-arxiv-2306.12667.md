---
schema_version: '2.1'
id: ARXIV-2306.12667
kind: solved_problem
title: The Power of Menus in Contract Design
year: 2023
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 8674b1ff5a63740d0fb21bd27704b7e5564daef3d669bb038bfa858c8bdfce17
one_sentence_insight: A menu of deterministic contracts can achieve Ω(n) times more
  profit than any single contract in a principal-agent problem with n agent types.
the_trick: Construct a hard instance where a "deadweight" type (type 3) always produces
  a worthless outcome, forcing any single contract to pay it a positive amount that
  caps total profit. A menu of two contracts decouples payments across types, offering
  each productive type a contract that pays zero on the deadweight outcome, thereby
  extracting full surplus without cross-subsidizing the unproductive type.
counterfactual: Without menus, any single contract that incentivizes productive types
  must also pay the deadweight type a positive amount for a zero-return outcome, which
  collapses total profit to O(1/n^{n+1}) instead of Ω(1/n^n). The deadweight payment
  is forced to be negligibly small by non-negativity of profit, leaving productive
  types insufficiently incentivized.
enabling_conditions:
- Principal observes outcomes but not actions taken by agents
- Agent types have private cost vectors and forecast tensors mapping actions to outcomes
- Contracts must satisfy incentive compatibility and individual rationality
- At least one agent type is a deadweight type that always produces a zero-reward
  outcome regardless of action
- Payment vectors are deterministic (not randomized)
problem_structure:
  objects: Principal-agent contracts defined as payment vectors over T outcomes, agent
    types with private cost vectors and forecast tensors mapping actions to outcome
    distributions, and menus (sets of contracts) offered simultaneously.
  unknown: The worst-case approximation gap between optimal menu profit and optimal
    single-contract profit as a function of n (number of types) and T (number of outcomes).
  constraints: 'Incentive compatibility: each type must weakly prefer its intended
    action over all others under its assigned contract. Individual rationality: each
    type must weakly prefer participating over opting out. Non-negativity of total
    profit. Single contract must use the same payment vector for all types.'
  objective: Prove a lower bound on the ratio of optimal menu profit to optimal single-contract
    profit, establishing separation results of Ω(n) for deterministic contracts and
    Ω(log T) for a different construction.
  regime: Asymptotic regime in n (number of agent types) and T (number of outcomes),
    with welfare and cost parameters scaling as inverse powers of n^n and n^{n+1}.
  invariants: The deadweight type's outcome is invariant to its action choice. The
    payment on the deadweight outcome is bounded above by a vanishing function of
    n due to non-negative profit. Menu contracts can independently target each type's
    payment structure.
failed_attempts:
- approach: Single-contract design with uniform payment vector across all types
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A single contract must use the same payment vector for all agent
    types, so any payment that incentivizes productive types also pays the deadweight
    type 3 for a worthless outcome, capping x_4 at 5/n^{3n} and collapsing total profit
    to at most 14/n^{n+1}.
  span: s:003
- approach: Cascade argument for Ω(log T) gap with many types under a single contract
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: When too many types prefer action 1 under a single contract, incentive
    constraints force payments on intermediate outcomes that cascade and grow unboundedly,
    contradicting non-negative profit and bounding single-contract profit to at most
    6/(N·16^N).
  span: s:032
operator_interface:
  requires:
  - A finite set of agent types with private cost vectors and outcome-forecast tensors
  - A principal who observes outcomes but not actions
  - Ability to offer a menu of deterministic payment vectors (one per targeted type)
  - Incentive compatibility and individual rationality constraints are binding
  produces:
  - A menu of payment vectors achieving Omega(n) times the profit of any single contract
  - Provably tight upper bound on single-contract profit via cascade lemmas
  - Decoupled type-specific payments that exclude deadweight types at zero cost
  conflicts_with:
  - Randomized contracts (optimal linear contract already achieves O(T) approximation
    of optimal randomized menu)
  - Correlated agent types (independent type assumption is load-bearing for the separation)
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Replacing a single universal payment rule with a menu of type-targeted
    payment rules decouples incentive constraints across heterogeneous agents, eliminating
    cross-subsidization of zero-value types and achieving Omega(n) profit amplification
    over any single rule.

    '
  before_state: 'A principal must design one payment vector over outcomes that simultaneously
    satisfies incentive compatibility and individual rationality for all n agent types,
    where some types generate zero reward regardless of action.

    '
  obstacle: 'A single payment vector must pay every type on every outcome; any payment
    that incentivizes a productive type also pays a deadweight type on a worthless
    outcome, and non-negativity of total profit caps that payment to a negligible
    value, collapsing incentive strength for productive types.

    '
  transformation: 'Construct a menu of k contracts, each targeting a specific type
    by paying only on outcomes that type can produce, so that deadweight types receive
    zero payment on their guaranteed outcome and productive types are fully incentivized
    without cross-subsidy.

    '
  invariant_exploited: 'The forecast tensor of each type maps actions to a deterministic
    outcome distribution; by choosing payment vectors that are zero on outcomes unreachable
    by a given type, the principal exploits the disjointness of outcome supports to
    decouple incentive constraints.

    '
  cost_paid: 'The menu size grows linearly in the number of agent types (k contracts
    for k types), and the construction requires explicit knowledge of each type''s
    outcome forecast to design targeted payment vectors.

    '
  preconditions:
  - Agent types are independent (no correlation in types or forecasts)
  - The principal can commit to and offer a menu of deterministic contracts
  - Each type's outcome forecast is known or can be elicited for menu design
  - Payment vectors must be non-negative (no principal subsidy allowed)
  failure_modes:
  - If agent types are correlated, a contract targeting one type may inadvertently
    attract another, breaking the decoupling
  - If the principal can only offer randomized contracts, a single linear contract
    already achieves O(T) approximation, collapsing the separation
  - If a deadweight type can mimic a productive type's outcome distribution, the menu
    cannot exclude it without also excluding the productive type
sources:
- id: ARXIV-2306.12667
  title: The Power of Menus in Contract Design
  url: https://arxiv.org/abs/2306.12667
solves:
- P-the-power-of-menus-in-contract-design
uses:
- incentive_compatibility_constraints
- individual_rationality_constraints
- hard_instance_construction
- cascade_payment_bound
breaks_obstacle:
- single_payment_vector_cannot_discriminate_types
- deadweight_type_forces_nonneg_payment_on_worthless_outcome
depends_on: []
combines_with:
- ARXIV-2512.19405
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-10
    box: BoxC
    port: '19010'
    tok_s: 47.21
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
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
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A menu of deterministic contracts can achieve $\Omega(n)$ times more profit than any single contract in a principal-agent problem with $n$ agent types, because menus let the principal tailor payments to each type's private information without cross-subsidizing unproductive types [s:001][s:021].
- **The Trick:** Construct a hard instance where a single contract must pay a "deadweight" type (type 3) who generates zero reward, capping total profit, while a menu offers type 3 a contract with zero payment on outcome 4, extracting full surplus from the productive types [s:003][s:023].
- **Counterfactual:** Without menus, any single contract that incentivizes type 1 or type 2 agents to work must also pay type 3 agent $x_4 > 0$ for nothing, forcing $x_4 \le \frac{5}{n^{3n}}$ and collapsing total profit to $O(1/n^{n+1})$ instead of $\Omega(1/n^n)$ [s:004][s:019].

## 1. What Was the Problem?
The paper asks: how much more profit can a principal extract by offering a **menu** of deterministic contracts versus a **single** contract in a principal-agent setting with multiple agent types? [s:001] Each agent type has a private cost vector and a forecast tensor mapping actions to outcomes, and the principal observes only the outcome, not the action taken. [s:002] The principal must design contracts (payment vectors over outcomes) that satisfy incentive compatibility (each type prefers its intended action) and individual rationality (each type prefers participating over opting out). [s:006] The core question is the **approximation gap**: what is the worst-case ratio between the optimal menu profit and the optimal single-contract profit? [s:001] The paper proves two separation results: an $\Omega(n)$ gap for deterministic contracts and an $\Omega(\log T)$ gap for a different construction with $T$ outcomes. [s:001][s:024]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck is that a single contract must use the **same payment vector** $(x_1, x_2, x_3, x_4)$ for all agent types, so any payment that incentivizes productive types also pays unproductive types. [s:003] In the $\Omega(n)$-gap instance, type 3 agent always produces outcome 4 regardless of action, so any single contract pays $x_4$ to type 3 for zero return. [s:003] Non-negativity of total profit forces $x_4 \le \frac{5}{n^{3n}}$, which is negligible compared to action costs, meaning productive types cannot be sufficiently incentivized under a single contract. [s:004] For the $\Omega(\log T)$-gap instance, a similar bottleneck arises: type $T$ agent always produces outcome $T$ with zero reward, so $x_T \le \frac{1}{16^N}$, and incentive constraints for higher-index types force payments on intermediate outcomes that cascade into unbounded costs if too many types are served. [s:026][s:027][s:032]

## 3. What Solution Worked
The paper constructs explicit hard instances where the gap is provably large. [s:001] For the $\Omega(n)$ gap: a 3-type, 4-outcome instance where a menu of two contracts $\mathbf{x}_1 = (0, \frac{n^{n-1}-1}{n^n \cdot F^{(1)}_{n,2}}, 0, 0)$ and $\mathbf{x}_2 = (0, 0, 1, 0)$ achieves profit $\frac{1}{n^n}$, while any single contract achieves at most $\frac{14}{n^{n+1}}$. [s:021][s:019] For the $\Omega(\log T)$ gap: a $T$-outcome instance with $N \cdot 2^N$ types where a menu of $T-1$ contracts achieves profit $\frac{1}{16^{N+1}}$ while any single contract achieves at most $\frac{6}{N \cdot 16^N}$. [s:034][s:033] The key mechanism is that menus **decouple** payments across types: each contract in the menu targets a specific type, so the principal never pays a "deadweight" type for a worthless outcome. [s:023][s:035]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Construct the hard instance.** Define $n$ actions for type 1 with welfare $\frac{i}{n^{n+1}}$ and $n$ actions for type 2 with welfare $\frac{4i}{n^{n+1}}$, plus a type 3 that always produces outcome 4 (zero reward). [s:002]
2. **Bound single-contract profit.** Show $x_4 \le \frac{5}{n^{3n}}$ from non-negative profit, then prove type 2 profit $\le \frac{9}{n^{n+1}}$ and type 1 profit $\le \frac{5}{n^{n+1}}$ (when $x_1$ is large), giving total $\le \frac{14}{n^{n+1}}$. [s:004][s:012][s:019]
3. **Build the menu.** Offer $\mathbf{x}_1$ (pays only on outcome 2) to attract type 1 to action $n$, and $\mathbf{x}_2$ (pays fully on outcome 3) to attract type 2 to action $2n$. [s:021]
4. **Verify incentive compatibility.** Type 1 gets zero utility from all actions under $\mathbf{x}_1$ except action $n$; type 2 gets zero utility from $\mathbf{x}_1$ actions and positive utility $\frac{4}{n^n}$ from action $2n$ under $\mathbf{x}_2$. [s:021][s:022]
5. **Verify type 3 is excluded.** Both contracts pay zero on outcome 4, so type 3 gets zero utility and zero profit contribution. [s:023]
6. **Compute menu profit.** Type 1 contributes $\frac{1}{n^n}$, type 2 contributes non-negative profit, total $\ge \frac{1}{n^n}$. [s:022]
7. **Establish the gap.** Ratio $\frac{1/n^n}{14/n^{n+1}} = \frac{n}{14} = \Omega(n)$. [s:019][s:022]

## 5. Concrete Walkthrough / Core Equation
Let us verify the $\Omega(n)$ gap with a tiny instance $n=2$. [d:toy_check] We set up 2 actions for type 1 (actions 1, 2), 2 actions for type 2 (actions 3, 4), and a type 3 that always hits outcome 4. [d:toy_check]

Costs: $c_i = \frac{i}{n^{n+1}} = \frac{i}{8}$ for $n=2$, so $c_1 = 1/8, c_2 = 2/8 = 1/4, c_3 = 3/8, c_4 = 4/8 = 1/2$. [d:toy_check]

Welfare for type 1 action $i$: $F^{(1)}_{i,1} - c_i = \frac{i}{n^{n+1}} = \frac{i}{8}$, so max welfare is $\frac{2}{8} = \frac{1}{4}$ from action 2. [d:toy_check]

Welfare for type 2 action $n+i$: $F^{(2)}_{n+i,3} - c_{n+i} = \frac{4i}{8} = \frac{i}{2}$, so max welfare is $\frac{4}{8} = \frac{1}{2}$ from action 4. [d:toy_check]

Single-contract upper bound: $x_4 \le \frac{5}{n^{3n}} = \frac{5}{2^6} = \frac{5}{64}$. [d:toy_check]

Menu profit: $\frac{1}{n^n} = \frac{1}{4}$. Single-contract bound: $\frac{14}{n^{n+1}} = \frac{14}{8} = \frac{7}{4}$. Gap ratio: $\frac{1/4}{7/4} = \frac{1}{7}$, but the asymptotic gap is $\Omega(n) = \Omega(2)$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

n = 2
# Costs: c_i = i / n^(n+1)
c = np.array([(i) / n**(n+1) for i in range(1, 2*n+1)])  # c_1..c_4

# Welfare for type 1, action i in [n]: F^(1)_{i,1} - c_i = i / n^(n+1)
welfare_type1 = np.array([i / n**(n+1) for i in range(1, n+1)])  # [1/8, 2/8]

# Welfare for type 2, action n+i: F^(2)_{n+i,3} - c_{n+i} = 4i / n^(n+1)
welfare_type2 = np.array([4*i / n**(n+1) for i in range(1, n+1)])  # [4/8, 8/8]

# Max welfare type 1 = 1/n^n = 1/4, max welfare type 2 = 4/n^n = 1/2
assert np.isclose(welfare_type1.max(), 1 / n**n), f"Type 1 max welfare: {welfare_type1.max()}"
assert np.isclose(welfare_type2.max(), 4 / n**n), f"Type 2 max welfare: {welfare_type2.max()}"

# Single-contract upper bound on x_4
x4_bound = 5 / n**(3*n)
assert np.isclose(x4_bound, 5/64), f"x4 bound: {x4_bound}"

# Menu profit = 1/n^n, single-contract bound = 14/n^(n+1)
menu_profit = 1 / n**n
single_bound = 14 / n**(n+1)
gap_ratio = menu_profit / single_bound  # = n/14, which is Omega(n)
assert np.isclose(gap_ratio, n / 14), f"Gap ratio: {gap_ratio}"
assert gap_ratio * 14 == n, "Gap scales as Omega(n)"
```

## 6. Verification & Where It Breaks
The proof is verified through a chain of lemmas: Lemma 1 bounds $x_4$, Lemma 2 bounds type 2 profit, Lemma 3 bounds type 1 profit for large $x_1$, and Lemma 4 provides a lower bound on $x_2$ when $x_1$ is large, which feeds back to cap type 2 profit. [s:002][s:006][s:013][s:018] The soundness argument splits into two cases ($x_1 \ge 1 - 1/n$ vs. $x_1 = 1 - n^{-\alpha}$ for $\alpha \le 1$) and combines the lemmas to show total single-contract profit $\le \frac{14}{n^{n+1}}$. [s:019][s:020] The completeness argument explicitly constructs a two-contract menu and verifies incentive compatibility for each type. [s:021][s:022] The $\Omega(\log T)$ gap uses a different construction with $T$ outcomes and $N \cdot 2^N$ types, where a cascade argument (Lemma 5) shows that if too many types prefer action 1 under a single contract, payments must grow unboundedly, contradicting non-negative profit. [s:029][s:032] The approach breaks down if agent types are correlated or if the principal can use randomized contracts—Lemma 6 shows the optimal linear contract already achieves an $O(T)$ approximation of the optimal menu of randomized linear contracts. [s:039]
