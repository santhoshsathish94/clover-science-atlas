---
schema_version: '2.1'
id: ARXIV-2303.01709
kind: solved_problem
title: 'Streaming Algorithms for Learning with Experts: Deterministic Versus Robust'
year: 2023
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: ecd3b1cf0114ed725c4aedf8c5f73ef090975c7e50cc82e1c2855ed09f08653c
one_sentence_insight: The number of mistakes M made by the best expert is an intrinsic
  bottleneck that forces deterministic streaming algorithms to use Ω(nM/RT) space.
the_trick: The authors reduce the deterministic experts problem to the ε-diffdist
  communication problem, then lower-bound the total information cost of any protocol
  via a chain-rule decomposition of mutual information into per-round terms. They
  show that if the sum of "informative message" probabilities is too small, Markov's
  inequality lets an adversary flip uninformative bits to force protocol failure,
  yielding a contradiction with the required success probability.
counterfactual: Without the information-complexity lower bound, one might hope a clever
  deterministic algorithm could bypass the M-dependence entirely and achieve space
  efficiency independent of the best expert's mistake count. The tight characterization
  would remain open, leaving the pool-based approach as merely an upper bound with
  no proof of optimality.
enabling_conditions:
- Reduction from experts problem to ε-diffdist communication complexity with ε = M/T
- Chain-rule decomposition of mutual information into per-round conditional terms
  amenable to per-message analysis
- Definition of "informative messages" as those whose probability distribution shifts
  by at least a constant c on the input bit
- Markov's inequality applied to the distribution of informative-message probabilities
  to construct adversarial input modifications
- Differential privacy with advanced composition to build a robust randomized algorithm
  that tolerates adaptive adversaries
problem_structure:
  objects: A set of n experts making binary predictions over T rounds; a streaming
    algorithm with bounded memory; a communication protocol over T players in the
    ε-diffdist problem; per-round messages and their conditional mutual information
    terms.
  unknown: The tight space complexity (in bits) for deterministic streaming algorithms
    achieving regret R when the best expert makes M mistakes, as a function of n,
    M, R, and T.
  constraints: The algorithm must be deterministic (or robust to adaptive adversaries);
    the adversary may choose inputs adaptively based on past algorithm outputs; the
    lower bound holds for n = o(2^T); the robust randomized algorithm requires R >
    64 log²(n)/T and M ≤ R²T/(128 log²(n)).
  objective: 'Prove a tight space-regret trade-off: show that Õ(nM/RT) space is both
    achievable (upper bound via pool-based algorithm) and necessary (lower bound via
    communication complexity) for deterministic algorithms.'
  regime: Sublinear-space streaming regime where n is large relative to available
    memory, T is the time horizon, M is the mistake count of the best expert, and
    R is the target regret; the bound is tight up to polylogarithmic factors.
  invariants: The mistake count M of the best expert is invariant across all algorithms;
    the total communication cost Ω(nM) in the diffdist reduction is preserved through
    the chain-rule decomposition; the success probability requirement (1 − 2^{−Θ(T)})
    is maintained throughout the lower-bound argument.
failed_attempts:
- approach: Randomized sampling-based algorithms from Srinivas, Woodruff, Xu, and
    Zhou (STOC 2022) that sample a small number of experts to achieve space lower
    bounds for random-order streams.
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These randomized approaches crucially rely on sampling and internal
    randomness, making them vulnerable to adaptive adversaries who can observe the
    algorithm's outputs or randomness seed to manipulate future inputs, so they fail
    in the deterministic or robust setting where adversarial adaptivity is allowed.
  span: s:007
- approach: Assuming the straightforward pool-based deterministic approach (iterating
    through pools of experts) might be suboptimal and searching for more space-efficient
    deterministic algorithms without first proving a matching lower bound.
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: It was unknown whether the pool-based approach was optimal or whether
    more space-efficient deterministic algorithms existed, because no information-theoretic
    lower bound tying M to deterministic space complexity had been established, leaving
    the fundamental limit uncharacterized.
  span: s:011
operator_interface:
  requires:
  - A streaming decision problem with n candidates and T sequential rounds
  - A known or bounded parameter M (mistakes of the best candidate) governing input
    difficulty
  - Communication complexity lower-bound framework applicable to the problem structure
  produces:
  - Tight space-regret tradeoff characterization (Omega(nM/RT) for deterministic,
    O(n/(R*sqrt(T))) for robust randomized)
  - Proof that a simple pool-based strategy is optimal up to polylog factors
  - A differentially-private robust algorithm tolerating adaptive adversaries
  conflicts_with:
  - When M = Omega(T) (best candidate makes linearly many mistakes), the tight bound
    weakens and requires set-disjointness arguments instead
  - When target regret R <= O(log^2(n)/T), the robust randomized construction's space
    guarantee does not hold
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'A communication-complexity lower bound for a distributed hypothesis-testing
    problem is established by decomposing mutual information via the chain rule, identifying
    "informative" messages whose probability sum concentrates, and applying Markov''s
    inequality to derive a contradiction when too few messages are informative—yielding
    a tight space-regret tradeoff for streaming algorithms.

    '
  before_state: 'A distributed protocol with T players must distinguish two input
    distributions (i.i.d. fair vs. one-index biased) while minimizing total communication,
    with no known tight lower bound as a function of the bias parameter.

    '
  obstacle: 'Randomized protocols that achieve good average-case bounds are vulnerable
    to adaptive adversaries who observe internal randomness; deterministic alternatives
    lack any proven space lower bound, leaving open whether the naive pool-based approach
    is optimal or a fundamentally more space-efficient strategy exists.

    '
  transformation: 'Reduce the streaming problem to an epsilon-diffdist communication
    problem; decompose the mutual information of the transcript into per-player conditional
    mutual information terms via the chain rule; define each message as "informative"
    if it shifts the posterior probability of the hidden index by at least a constant;
    show the total information cost is lower-bounded by the sum of informative-message
    probabilities; apply Markov''s inequality to argue that if this sum is too small,
    most indices are uninformative, and modifying those bits constructs a hard input
    that forces protocol failure with constant probability.

    '
  invariant_exploited: 'The chain rule for mutual information provides an exact additive
    decomposition across players, and the concentration of informative-message probabilities
    (via Markov''s inequality) creates a tight information-cost bottleneck that cannot
    be circumvented by any protocol succeeding with exponentially high probability.

    '
  cost_paid: 'The lower bound holds only up to polylogarithmic factors; the robust
    randomized upper bound incurs a sqrt(T) multiplicative overhead from running multiple
    oblivious copies and aggregating via a private median; the construction requires
    M to satisfy M <= R^2*T / polylog^2(n) for the robust algorithm''s space guarantee
    to apply.

    '
  preconditions:
  - The problem admits a reduction to a distributed hypothesis-testing (diffdist or
    set-disjointness) communication problem
  - The difficulty parameter M (e.g., mistakes of the best expert) is bounded and
    known or estimable
  - The number of candidates n satisfies n = o(2^T) for the diffdist-based bound to
    be tight
  failure_modes:
  - When M = Omega(T), the diffdist reduction weakens and set-disjointness arguments
    give only a weaker bound
  - When the target regret R is too small (R <= O(log^2(n)/T)), the robust randomized
    algorithm's space-efficiency guarantee breaks down
  - The deterministic lower bound does not extend to randomized algorithms in the
    random-order model, where different techniques are needed
sources:
- id: ARXIV-2303.01709
  title: 'Streaming Algorithms for Learning with Experts: Deterministic Versus Robust'
  url: https://arxiv.org/abs/2303.01709
solves:
- P-streaming-algorithms-for-learning-with-experts-determini
uses:
- information_complexity_chain_rule_decomposition
- informative_message_probability_lower_bound
- markov_inequality_contradiction_construction
- differential_privacy_advanced_composition
- private_median_aggregation
breaks_obstacle:
- randomized_algorithms_vulnerable_to_adaptive_adversary
- unknown_space_optimality_of_deterministic_experts
- tight_space_regret_tradeoff_for_sublinear_memory
depends_on: []
combines_with:
- ARXIV-2404.06720
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 52.17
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
    exec_on: eng-11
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
- **One-Sentence Insight:** For deterministic streaming algorithms in the experts problem, the number of mistakes $M$ made by the best expert is an intrinsic parameter that governs the space-regret trade-off, forcing a lower bound of $\widetilde{\Omega}\left(\frac{nM}{RT}\right)$ space [s:013].
- **The Trick:** The authors prove a communication complexity lower bound for the $\eps$-diffdist problem using information complexity, showing that any protocol succeeding with probability $1-2^{-\Theta(T)}$ requires $\Omega(nM)$ total communication [s:016][s:017].
- **Counterfactual:** Without this information-theoretic lower bound, one might hope a clever deterministic algorithm could bypass the $M$-dependence and achieve better space efficiency than the natural pool-based approach [s:012].

## 1. What Was the Problem?
In the online learning with experts problem, an algorithm must make predictions over $T$ days given $n$ experts, aiming to minimize regret compared to the best expert [s:002]. Recent work introduced memory constraints, but existing algorithms crucially used randomization, making them vulnerable to adaptive inputs where future outcomes depend on past predictions [s:003]. The problem asks for deterministic or robust algorithms that can handle adaptive adversaries while using sublinear space [s:010]. Specifically, the goal is to characterize the space complexity for deterministic algorithms achieving regret $R$ when the best expert makes $M$ mistakes [s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work by Srinivas, Woodruff, Xu, and Zhou (STOC 2022) showed space lower bounds for random-order streams but relied on randomized algorithms that sample a small number of experts [s:007]. These randomized approaches fail against adaptive adversaries who can observe the algorithm's internal randomness or outputs to manipulate future inputs [s:003]. While deterministic algorithms are naturally robust to adaptive inputs, it was unknown whether the straightforward pool-based approach (iterating through pools of experts) was optimal or if more space-efficient deterministic algorithms existed [s:011]. The bottleneck was proving that $M$, the mistakes of the best expert, fundamentally limits deterministic performance in this streaming model [s:013].

## 3. What Solution Worked
The authors provide a tight characterization for deterministic algorithms: a simple pool-based algorithm using $\tO{\frac{nM}{RT}}$ space is optimal up to polylogarithmic factors [s:011][s:012]. For the positive side, they design a randomized algorithm robust to adaptive inputs using differential privacy, which uses $\widetilde{O}\left(\frac{n}{R\sqrt{T}}\right)$ space for $M=O\left(\frac{R^2 T}{\log^2 n}\right)$ [s:004][s:023]. This creates a smooth space-regret trade-off, almost reaching the information-theoretic limit for general worst-case input [s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Reduction to Communication Complexity:** The proof reduces the experts problem to the $\eps$-diffdist problem, where $T$ players must distinguish between a NO case (all bits i.i.d. fair coin) and a YES case (one index $L$ has biased bits) [s:016].
2.  **Information Cost Lower Bound:** The authors analyze the mutual information $I(C_1,\ldots,C_T;\Pi)$ of the communication transcript, decomposing it into individual terms $I(M_j; C_j \mid M_{<j})$ using the chain rule [s:019][s:021].
3.  **Informative Messages:** They define a message as "informative" if it reveals significant information about the input bit (difference in probabilities $\geq c$). They prove that the total information cost is lower bounded by the sum of probabilities of informative messages [s:020][s:021].
4.  **Contradiction via Markov's Inequality:** If the sum of informative probabilities is small ($o(M)$), Markov's inequality implies most indices are uninformative. Modifying these uninformative bits allows constructing an input $C'$ that forces the protocol to fail, contradicting the success probability requirement [s:022].
5.  **Robust Algorithm Construction:** For the upper bound, the algorithm runs $\tO{\sqrt{T}}$ copies of an oblivious algorithm and uses a private median to aggregate results, ensuring differential privacy via advanced composition [s:024][s:041].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified scenario to verify the space bound scaling $\widetilde{\Omega}\left(\frac{nM}{RT}\right)$ [d:toy_check].
Let $n=100$ experts, $T=1000$ days, and the best expert makes $M=10$ mistakes [d:toy_check].
Target regret $R=0.1$ [d:toy_check].
The theoretical space bound (ignoring log factors) is proportional to $\frac{nM}{RT}$ [d:toy_check].
Calculation: $\frac{100 \times 10}{0.1 \times 1000} = \frac{1000}{100} = 10$ [d:toy_check].
This implies the algorithm needs to track a pool size of roughly 10 experts [d:toy_check].
If we double the mistakes $M$ to 20, the space requirement doubles to 20 [d:toy_check].
If we halve the regret $R$ to 0.05, the space requirement doubles to 20 [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def calculate_space_bound(n, M, R, T):
    """
    Calculates the proportional space bound for deterministic experts algorithm.
    Formula: n * M / (R * T)
    """
    return (n * M) / (R * T)

# Parameters from the walkthrough
n_experts = 100
T_days = 1000
M_mistakes = 10
R_regret = 0.1

# Calculate base space requirement
space_base = calculate_space_bound(n_experts, M_mistakes, R_regret, T_days)

# Verify base calculation
assert space_base == 10.0, f"Expected 10.0, got {space_base}"

# Verify scaling with M (linear)
M_new = 20
space_new_M = calculate_space_bound(n_experts, M_new, R_regret, T_days)
assert space_new_M == 20.0, "Space should scale linearly with M"

# Verify scaling with R (inverse)
R_new = 0.05
space_new_R = calculate_space_bound(n_experts, M_mistakes, R_new, T_days)
assert space_new_R == 20.0, "Space should scale inversely with R"

# Verify scaling with n (linear)
n_new = 200
space_new_n = calculate_space_bound(n_new, M_mistakes, R_regret, T_days)
assert space_new_n == 20.0, "Space should scale linearly with n"

print("All assertions passed. Space bound scales as nM/RT.")
``` [d:toy_check]

## 6. Verification & Where It Breaks
The deterministic lower bound holds for $n=o(2^T)$ [s:012]. The proof relies on the $\eps$-diffdist problem where $\epsilon = M/T$ [s:016]. If $M$ is very large (specifically $M=\Omega(T)$), the authors provide an alternative proof using set disjointness communication complexity, though this result is technically weaker [s:014]. The randomized robust algorithm requires $R > \frac{64\log^2 n}{T}$ and $M\le\frac{R^2 T}{128\log^2 n}$ [s:023]. If $M$ exceeds this threshold, the space efficiency of the robust algorithm is not guaranteed by this specific construction [s:023]. The robust algorithm incurs a $\widetilde{O}(\sqrt{T})$ space overhead compared to oblivious algorithms [s:023].
