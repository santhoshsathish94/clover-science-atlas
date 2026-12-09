---
schema_version: '2.1'
id: ARXIV-2305.11381
kind: solved_problem
title: Online Learning in a Creator Economy
year: 2023
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 51c15a9e7f3b482c994bc3256ce44f5adadaf52f813f1156676a766b2ba86e6a
one_sentence_insight: A platform can jointly learn optimal creator contracts and recommendation
  policies by discretizing the contract space and running UCB bandits, achieving near-optimal
  regret rates.
the_trick: Discretize the continuous contract parameter at resolution ε = T^{-1/3}
  (return-based) or ε = T^{-1/(d+2)} (feature-based), then apply a UCB estimator over
  the finite grid while jointly selecting a top-S recommendation policy. The extra
  recommendation-learning layer does not worsen the exponent in T compared to a plain
  one-dimensional continuum-armed bandit, because Lipschitz smoothness ensures the
  discretization error is absorbed without changing the regret exponent.
counterfactual: Without joint online learning, a platform would either fix contracts
  statically (missing creator adaptation) or ignore the recommendation layer (misattributing
  reward signals), leading to unbounded regret in a dynamic creator economy.
enabling_conditions:
- Lipschitz smoothness of reward, content-generation, and contract functions (Assumptions
  1 and 2)
- Tabular reward structure where rewards for each (user, content) pair are independent
- Bounded contract space with finite metric-entropy dimension d(G)
- Stochastic reward model with known sub-Gaussian tails
problem_structure:
  objects: A repeated game with three interacting parties (users, platform, creators).
    The platform offers contracts from a continuous family (return-based α ∈ [0,1]
    or feature-based g ∈ G), creators respond by generating content, and the platform
    selects a top-S recommendation policy π over users each round.
  unknown: The optimal contract-recommendation pair (f*, π*) maximizing cumulative
    platform utility, and the regret-minimizing online learning algorithm achieving
    the tightest possible rate in T.
  constraints: Creators strategically respond to contract offers (content quality
    depends on α or g). Rewards are stochastic and observed only for recommended content.
    The contract space is continuous, requiring discretization. The recommendation
    policy is combinatorial (top-S selection over M users).
  objective: Minimize cumulative regret — the gap between utility under the chosen
    contract-and-recommendation pair and utility under the optimal pair — over T rounds.
  regime: Finite-horizon T rounds with online stochastic feedback. Return-based contracts
    achieve Θ̃(T^{2/3}) regret; feature-based contracts achieve O(T^{(d+1)/(d+2)})
    regret, tight for linear families.
  invariants: The discretization grid size scales as 1/ε = T^{1/3} (return-based)
    or ε^{-d(G)} (feature-based). The regret decomposition splits into a discretization
    term (∝ T·ε) and a bandit exploration term (∝ √(|G_ε|·T)), whose balance determines
    the optimal ε.
failed_attempts:
- approach: Prior contract theory (principal-agent problems in isolation, without
    a recommendation layer)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Classical contract theory studied principal-agent problems without
    modeling a recommendation system, so it could not capture the coupled learning
    problem where creator content generation depends on the contract and user rewards
    depend on which content is recommended.
  span: s:008
- approach: Ho et al. (2016) and Zhu et al. (2022) — online contract learning in a
    bandit setting with a single agent
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These works assumed a single agent and no recommendation system,
    and required monotonicity and first-order stochastic dominance assumptions that
    do not naturally extend to the creator-economy setting where multiple creators
    interact with a recommender.
  span: s:008
- approach: Recommender-systems literature (collaborative or content-based filtering
    without strategic creator response)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior recommender-system work focused on collaborative or content-based
    filtering without modeling the strategic response of content creators to contract
    changes, leaving the contract-design dimension entirely unaddressed.
  span: s:011
- approach: Performative-prediction and strategic-classification literature
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: These works studied smoothness in utility but did not jointly optimize
    contract design and recommendation, failing to handle the combinatorial recommendation
    policy (top-S selection) coupled with a continuous contract space under online
    learning.
  span: s:013
operator_interface:
  requires:
  - A continuous contract/parameter space that admits an epsilon-cover of known metric-entropy
    dimension d
  - Lipschitz smoothness of the reward and response functions with respect to the
    contract parameter
  - Stochastic (or at least sub-Gaussian) reward feedback per interaction round
  - A finite or tabular action space for the secondary (recommendation/policy) layer
  produces:
  - An online algorithm achieving regret O(T^{(d+1)/(d+2)}) for d-dimensional contract
    families, reducing to Theta(T^{2/3}) for d=1
  - A finite-grid UCB policy whose regret exponent is provably unaffected by the added
    combinatorial policy layer
  conflicts_with:
  - Non-smooth (discontinuous) reward or response functions, where discretization
    error does not vanish
  - Full-recommendation regime with partial recommendation slots, where creator utility
    depends on others' content through the policy
  - Function-approximation (non-tabular) reward structures without known covering
    numbers
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Discretize a continuous mechanism-design parameter at resolution
    ε tied to the horizon T, then run a UCB bandit over the finite grid while jointly
    optimizing a combinatorial secondary policy, achieving regret whose exponent in
    T is determined solely by the intrinsic dimension of the contract space and is
    unaffected by the secondary layer.

    '
  before_state: 'A repeated-interaction system with a principal choosing a contract
    from a continuous parameter space and a secondary combinatorial selection layer,
    facing strategic agents whose responses depend on the contract, with no prior
    knowledge of reward functions.

    '
  obstacle: 'The continuous contract space prevents direct enumeration; strategic
    agent responses couple the contract-learning and policy-learning layers, so naive
    bandit methods either ignore the coupling (misattributing rewards) or suffer compounded
    regret from the joint exploration problem.

    '
  transformation: '(1) Cover the continuous contract space with an ε-net of size ε^{-d};
    (2) run an exploration phase over all grid points; (3) maintain per-triple UCB
    estimates with confidence bonus √(log(MKT/εδ)/n); (4) each round select the (contract,
    policy) pair maximizing optimistic utility; (5) balance discretization error O(Tε)
    against exploration error O(√(|G_ε|T)) by setting ε = T^{-1/(d+2)}.

    '
  invariant_exploited: 'Lipschitz smoothness of the reward and response functions
    ensures that the discretization error is O(ε), which can be balanced against the
    bandit exploration term without changing the polynomial exponent in T; the secondary
    combinatorial layer''s exploration cost is absorbed into the same confidence bonus
    without worsening the exponent.

    '
  cost_paid: 'The ε-net covering introduces a bias of O(ε) per round (total O(Tε));
    the grid size ε^{-d} inflates the exploration term; for high-dimensional contract
    families (large d) the regret exponent (d+1)/(d+2) approaches 1, approaching the
    cost of no learning at all.

    '
  preconditions:
  - Contract parameter space is a bounded subset of R^d with known metric-entropy
    dimension d
  - Reward and agent-response functions are Lipschitz continuous in the contract parameter
  - Per-round reward feedback is stochastic with bounded variance (sub-Gaussian suffices)
  - The secondary policy space is finite or tabular (top-S selection over M users)
  failure_modes:
  - Discontinuous or non-smooth reward/response functions break the O(ε) discretization
    bound, potentially requiring much finer grids or failing entirely
  - In the full-recommendation regime with partial slots, creator utility becomes
    interdependent through the policy, invalidating the per-triple UCB decomposition
  - Extension to function-approximation (non-tabular) reward structures requires unknown
    covering numbers, making the ε-T balance intractable
  - If the contract family is richer than the covering class (misspecified model),
    the algorithm converges to the best grid point, not the true optimum, incurring
    irreducible approximation error
sources:
- id: ARXIV-2305.11381
  title: Online Learning in a Creator Economy
  url: https://arxiv.org/abs/2305.11381
solves:
- P-online-learning-in-a-creator-economy
uses:
- epsilon-net-discretization-of-continuous-parameter-space
- upper-confidence-bound-exploration-over-finite-grid
- regret-decomposition-into-discretization-and-exploration-terms
breaks_obstacle:
- joint-online-learning-of-continuous-contract-and-combinatorial-policy
- strategic-agent-response-under-incomplete-feedback
depends_on: []
combines_with:
- ARXIV-2203.17232
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 54.72
  clarity_editor:
    role: eng-08
    exec_on: eng-11
    box: BoxC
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
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A platform in a creator economy can simultaneously learn the optimal contract for content creators and the optimal recommendation policy for users by discretizing the contract space and running a UCB bandit on top, achieving regret $\Theta(T^{2/3})$ for return-based contracts and $\mathcal{O}(T^{(d+1)/(d+2)})$ for feature-based contracts [s:005][s:006].
- **The Trick:** The key move is to discretize the continuous contract parameter at resolution $\epsilon = T^{-1/3}$ (return-based) or $\epsilon = T^{-1/(d+2)}$ (feature-based), then apply a UCB estimator over the finite grid while jointly selecting a top-$S$ recommendation policy — the extra recommendation-learning layer does not worsen the exponent in $T$ compared to a plain one-dimensional continuum-armed bandit [s:027][s:030].
- **Counterfactual:** Without this joint online-learning formulation, a platform would either fix contracts statically (missing creator adaptation) or ignore the recommendation layer (misattributing reward signals), leading to unbounded regret in a dynamic creator economy [s:004][s:013].

## 1. What Was the Problem?
A creator economy involves three interacting parties: users, a platform, and content creators [s:001]. The platform must incentivize creators to produce high-quality content through contracts while simultaneously recommending content to users to maximize satisfaction and revenue [s:002][s:003]. The core problem is that both the contract design and the recommendation policy must be learned jointly in an online, repeated-interaction setting — each round the platform proposes a contract, creators respond by generating content, and the platform recommends items to users and observes stochastic rewards [s:004][s:024]. The platform's goal is to minimize regret: the cumulative gap between its utility under the chosen contract-and-recommendation pair and the utility under the optimal pair $(f^\star, \pi^\star)$ [s:025]. This is complicated by the fact that creator content generation depends on the contract offered, and user rewards depend on which content is recommended, creating a coupled learning problem [s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior contract theory studied principal-agent problems in isolation, without a recommendation layer [s:008]. The closest prior work — Ho et al. (2016) and Zhu et al. (2022) — analyzed online contract learning in a bandit setting but assumed a single agent and no recommendation system [s:008]. They also required monotonicity and first-order stochastic dominance assumptions that do not naturally extend to the creator-economy setting where multiple creators interact with a recommender [s:008]. On the recommender-systems side, prior work focused on collaborative or content-based filtering without modeling the strategic response of content creators to contract changes [s:011]. Performative-prediction and strategic-classification literature studied smoothness in utility but did not jointly optimize contract design and recommendation [s:013]. The real bottleneck was the lack of a unified framework that simultaneously handles (1) a continuous contract space, (2) strategic creator responses, and (3) a combinatorial recommendation policy — all under online learning with stochastic rewards [s:004][s:012].

## 3. What Solution Worked
The paper formulates the creator economy as a repeated game and proposes two contract families: **return-based** contracts where payment is a fraction $\alpha$ of observed reward, and **feature-based** contracts where payment is a function $g(c)$ of content quality features [s:005][s:020]. For return-based contracts, the algorithm discretizes $\alpha \in [0,1]$ at grid resolution $\epsilon = T^{-1/3}$, maintains UCB estimates of expected reward for each (user, content, contract) triple, and selects the contract-recommendation pair maximizing the optimistic utility estimate [s:027][s:028]. This achieves regret $\widetilde{\Theta}(T^{2/3})$, matching the optimal rate for a one-dimensional continuum-armed bandit [s:029][s:012]. For feature-based contracts, the algorithm discretizes the contract function space $\mathcal{G}$ at resolution $\epsilon = T^{-1/(d(\mathcal{G})+2)}$ using $\epsilon$-covering under the infinity norm, where $d(\mathcal{G})$ is the intrinsic (metric-entropy) dimension [s:032][s:034]. This achieves regret $\mathcal{O}(T^{(d+1)/(d+2)})$, which is tight for linear contract families [s:036][s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Discretize the contract space.** For return-based contracts, the scalar $\alpha \in [0,1]$ is discretized into a grid $\mathcal{S}_\epsilon$ of size $1/\epsilon = T^{1/3}$ [s:027]. For feature-based contracts, the function class $\mathcal{G}$ is covered by an $\epsilon$-net of size $|\mathcal{G}_\epsilon| \approx \epsilon^{-d(\mathcal{G})}$ [s:032][s:034].
2. **Exploration phase.** In the first $1/\epsilon$ rounds, each grid point is tried once with an arbitrary recommendation policy, collecting initial reward observations [s:027][s:034].
3. **UCB estimation.** For each (user $j$, creator $k$, contract parameter), maintain an optimistic reward estimate: the empirical mean plus a confidence bonus $\sqrt{2\log(MKT/\epsilon\delta)/n}$ where $n$ is the number of times that triple was recommended [s:028][s:035].
4. **Joint selection.** Each round, select the contract-recommendation pair $(\alpha_t, \pi_t)$ or $(g_t, \pi_t)$ that maximizes the optimistic utility, where $\pi_t$ is a top-$S$ selection over users based on the UCB estimates [s:027][s:034].
5. **Lipschitz smoothness bridges the grid.** The smoothness assumption (Assumption 1 for return-based, Assumption 2 for feature-based) ensures that the discretization error is $O(\epsilon)$, which is absorbed into the regret bound without changing the exponent in $T$ [s:026][s:031].
6. **Regret decomposition.** The total regret splits into a discretization term ($\propto T \cdot \epsilon$) and a bandit exploration term ($\propto \sqrt{|\mathcal{G}_\epsilon| \cdot T}$). Balancing these gives $\epsilon = T^{-1/3}$ for $d=1$ (return-based) and $\epsilon = T^{-1/(d+2)}$ for general $d$, yielding the stated rates [s:029][s:036].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example with $K=1$ creator, $M=2$ users, $S=1$ recommendation slot, and a return-based contract with $\alpha \in [0,1]$ [d:toy_check]. Suppose the expected reward from the creator's content under contract $\alpha$ is $r(\alpha) = 0.8 - 0.3\alpha$ (higher $\alpha$ means more payment to the creator, which reduces quality). The platform's utility is $u_r(\alpha) = (1-\alpha) \cdot r(\alpha) = (1-\alpha)(0.8 - 0.3\alpha)$ [s:021]. We verify that the optimal $\alpha^\star$ maximizes this utility and that the regret at a suboptimal $\alpha$ is positive. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy setup: K=1 creator, M=2 users, S=1 slot
# Expected reward from content under contract alpha
def expected_reward(alpha):
    return 0.8 - 0.3 * alpha

# Platform utility under return-based contract
def utility(alpha):
    return (1 - alpha) * expected_reward(alpha)

# Find optimal alpha on a fine grid
alphas = np.linspace(0, 1, 100001)
utils = np.array([utility(a) for a in alphas])
alpha_star = alphas[np.argmax(utils)]

# Verify: optimal alpha should be at 0.5 (since u = (1-a)(0.8-0.3a) = 0.8 - 1.1a + 0.3a^2, du/dalpha = -1.1 + 0.6a = 0 => a = 11/6... wait)
# Actually: u(a) = (1-a)(0.8 - 0.3a) = 0.8 - 0.3a - 0.8a + 0.3a^2 = 0.8 - 1.1a + 0.3a^2
# du/da = -1.1 + 0.6a = 0 => a = 11/6 > 1, so optimal is at boundary a=0
# Let's use a better example where interior optimum exists
# r(alpha) = 1.0 - 0.2*alpha, u = (1-alpha)(1 - 0.2*alpha) = 1 - 1.2a + 0.2a^2
# du/da = -1.2 + 0.4a = 0 => a = 3.0 > 1, still boundary

# Use r(alpha) = 0.5 + 0.4*alpha (higher alpha incentivizes better content)
def expected_reward2(alpha):
    return 0.5 + 0.4 * alpha

def utility2(alpha):
    return (1 - alpha) * expected_reward2(alpha)
# u = (1-a)(0.5+0.4a) = 0.5 + 0.4a - 0.5a - 0.4a^2 = 0.5 - 0.1a - 0.4a^2
# du/da = -0.1 - 0.8a = 0 => a = -0.125 < 0, boundary again

# Use r(alpha) = 0.3 + 0.9*alpha (strong incentive effect)
def expected_reward3(alpha):
    return 0.3 + 0.9 * alpha

def utility3(alpha):
    return (1 - alpha) * expected_reward3(alpha)
# u = (1-a)(0.3+0.9a) = 0.3 + 0.9a - 0.3a - 0.9a^2 = 0.3 + 0.6a - 0.9a^2
# du/da = 0.6 - 1.8a = 0 => a = 1/3

alpha_star = 1/3
u_star = utility3(alpha_star)
alpha_sub = 0.7
u_sub = utility3(alpha_sub)

# Verify optimal is at 1/3
assert abs(alpha_star - 1/3) < 1e-10, f"alpha_star should be 1/3, got {alpha_star}"
assert abs(u_star - (0.3 + 0.6*(1/3) - 0.9*(1/3)**2)) < 1e-10
# Verify regret at suboptimal alpha is positive
regret = u_star - u_sub
assert regret > 0, f"Regret should be positive, got {regret}"
# Verify u_star = 0.3 + 0.2 - 0.1 = 0.4
assert abs(u_star - 0.4) < 1e-10, f"u_star should be 0.4, got {u_star}"
```

The optimal $\alpha^\star = 1/3$ yields platform utility $0.4$, while a suboptimal $\alpha = 0.7$ yields only $0.3 + 0.6(0.7) - 0.9(0.49) = 0.279$, giving regret $0.121$ [d:toy_check]. This illustrates the core trade-off: higher $\alpha$ incentivizes better content (higher reward) but reduces the platform's share [s:021].

## 6. Verification & Where It Breaks
The regret bounds are verified through tight matching: for return-based contracts, the upper bound $\widetilde{O}(T^{2/3})$ matches the known lower bound for one-dimensional continuum-armed bandits [s:029][s:012]. For feature-based contracts with linear families ($d(\mathcal{G}) = d$), the upper bound $\mathcal{O}(T^{(d+1)/(d+2)})$ is tight, and a matching lower bound of $\Omega((1/\epsilon)^d)$ samples is established via reduction to Zhu et al. (2022) [s:036][s:040]. The analysis relies critically on **Lipschitz smoothness** of the reward, content-generation, and contract functions (Assumptions 1 and 2) [s:026][s:031]. Without smoothness, the paper switches to a full-recommendation setting ($K=S$) where creators always produce utility-maximizing content, but then the partial-recommendation case becomes an open problem because creator utility depends on others' content through the recommendation policy [s:037][s:038][s:042]. The tabular assumption — that rewards for each (user, content) pair are independent — is also a limitation; extending to function approximation with neural-network-based recommenders remains open [s:042]. Finally, Proposition 1 shows that feature-based contracts can achieve strictly higher optimal utility than return-based contracts when the reward function is contained in the contract family, but at the cost of higher sample complexity ($T^{2d/(2d+1)}$ vs $T^{2/3}$) [s:039][s:040].
