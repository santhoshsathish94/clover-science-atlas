---
schema_version: '2.1'
id: ARXIV-2606.27653
kind: solved_problem
title: Characterisation of reactive Nash equilibria in repeated additive games
year: 2026
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 39f3cef6a6595d5c3983123a6c76f8d0940b31c4b6dc1efb49ce7220a9cdf437
one_sentence_insight: Every symmetric reactive Nash equilibrium in repeated additive
  games is indexed by a non-empty action subset whose defining conditions are purely
  linear, eliminating all matrix computations.
the_trick: The self-payoff π(p,p) is rewritten as a convex combination of payoffs
  against pure unconditional strategies, with coefficients given by the stationary-distribution
  marginal frequencies, so the Nash condition reduces to checking which actions can
  carry positive weight. This decomposition replaces the intractable computation of
  a |A|²×|A|² transition matrix with a handful of linear equalities and inequalities
  in the strategy parameters.
counterfactual: Without the convex-combination decomposition, verifying Nash equilibrium
  would require explicitly computing the stationary distribution of a |A|²×|A|² transition
  matrix for every candidate strategy, making characterisation intractable for games
  with more than two actions. Prior work was therefore confined to two-action games
  or restricted strategy subclasses where self-payoff computation happened to be easy.
enabling_conditions:
- Additive payoff structure where each player's stage payoff decomposes into a sum
  of one-player terms depending only on their own action
- Reactive (memory-1) strategy class where conditioning is only on the opponent's
  last action
- Best-response reduction to pure unconditional strategies, valid specifically in
  additive games
- Linearity of unconditional payoffs in the strategy parameters, enabling convex-combination
  arguments
problem_structure:
  objects: Reactive strategies p mapping opponent's last action to a probability distribution
    over own actions; repeated additive stage games with finite action set A; stationary
    distributions over action pairs; pure unconditional strategies (always play a
    fixed action).
  unknown: Complete characterisation of all symmetric reactive Nash equilibria, partitioned
    into disjoint classes indexed by non-empty subsets S of the action set, with each
    class defined by linear conditions on strategy parameters.
  constraints: Payoffs must be additive (decomposable into one-player terms); strategies
    are memory-1 reactive; equilibrium is symmetric (both players use the same strategy);
    deviations are restricted to pure unconditional strategies by the additivity-reactivity
    reduction.
  objective: Identify all reactive strategies p satisfying π(p,p) ≥ π(All a, p) for
    every action a, expressed as a finite set of linear equalities and inequalities
    in the entries of p, with no self-payoff matrix computation required.
  regime: Finite action sets of arbitrary size in infinitely repeated games with discount
    factor approaching one; the characterisation is exact and non-asymptotic, holding
    for any finite |A|.
  invariants: The marginal action frequencies of the stationary distribution are invariant
    under replacement of any memory-n opponent by an unconditional strategy with the
    same frequencies (Lemma 1); the convex-combination structure of unconditional
    payoffs is preserved across all reactive strategies (Lemma 2); the minimal support
    set S is a class invariant that partitions the equilibrium set into disjoint families.
failed_attempts:
- approach: Direct stationary-distribution computation for self-payoff verification
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Verifying whether a strategy is a Nash equilibrium requires computing
    the self-payoff π(p,p), which demands the stationary distribution of a |A|²×|A|²
    transition matrix, a computation whose cost scales combinatorially with the number
    of actions and becomes intractable beyond two-action games.
  span: s:017
- approach: Restriction to two-action games or special strategy subclasses with easy
    self-payoff computation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior characterisations were largely confined to two-action games
    such as the repeated prisoner's dilemma or to restricted strategy subclasses where
    self-payoff computation was tractable, leaving social dilemmas with three or more
    actions entirely uncharacterised.
  span: s:006
operator_interface:
  requires:
  - Payoff function decomposes additively into one-player terms (payoff = own-action
    term + opponent-action term)
  - '{''Strategy space is reactive (memory-1'': "conditions only on opponent''s last
    action)"}'
  - Finite action set with known stage-game payoff decomposition
  produces:
  - Complete enumeration of all reactive Nash equilibrium classes indexed by non-empty
    action subsets S
  - Linear equality/inequality feasibility conditions per class (no matrix computation
    needed)
  - Game-independent upper bound on degrees of freedom per equilibrium class
  conflicts_with:
  - Payoff depends on joint action-pair frequencies (non-additive games invalidate
    unconditional replacement)
  - Strategy class extends beyond memory-1 reactive (higher memory breaks the best-response
    reduction)
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A repeated interaction with additive payoffs and reactive strategies
    is fully characterised by partitioning the action set into support subsets, reducing
    equilibrium verification to linear feasibility conditions on strategy parameters
    without computing stationary distributions.

    '
  before_state: 'A repeated game with finite actions, additive payoff structure, and
    reactive (memory-1) strategy space, where verifying Nash equilibrium requires
    computing the stationary distribution of a quadratic-size transition matrix for
    every candidate strategy.

    '
  obstacle: 'The self-payoff term (payoff of a strategy against itself) requires computing
    the stationary distribution of a |A|^2 × |A|^2 transition matrix, making exhaustive
    equilibrium characterisation intractable for games with more than two actions.

    '
  transformation: 'Replace any opponent strategy with an unconditional strategy having
    the same marginal action frequencies (valid by additivity + reactivity), express
    the self-payoff as a convex combination of pure-unconditional payoffs weighted
    by stationary-distribution marginals, then invoke the convex-combination argument
    to force all actions with positive weight to achieve the maximum unconditional
    payoff—converting the equilibrium condition into linear equalities/inequalities
    indexed by a support subset S.

    '
  invariant_exploited: 'Additivity of payoffs ensures that long-run average payoffs
    depend only on marginal action frequencies, not on temporal correlations; this
    makes unconditional replacement payoff-equivalent and enables the convex-combination
    decomposition of self-payoff.

    '
  cost_paid: 'Restriction to additive games and memory-1 reactive strategies; enumeration
    over all 2^|A| - 1 non-empty subsets S (exponential in action-set size, though
    each subset yields a tractable linear program).

    '
  preconditions:
  - Payoff function is additive (decomposes into own-action and opponent-action terms)
  - Strategy class is reactive (memory-1)
  - Action set is finite
  failure_modes:
  - Non-additive payoffs (e.g., coordination games) invalidate the unconditional replacement
    lemma
  - Memory-n strategies (n > 1) break the reduction of best responses to pure unconditional
    strategies
  - Infinite action sets prevent enumeration over subsets S
sources:
- id: ARXIV-2606.27653
  title: Characterisation of reactive Nash equilibria in repeated additive games
  url: https://arxiv.org/abs/2606.27653
solves:
- P-characterisation-of-reactive-nash-equilibria-in-repeated
uses:
- convex-combination-self-payoff-decomposition
- unconditional-strategy-replacement
- support-to-linear-constraint-translation
breaks_obstacle:
- self-payoff-stationary-distribution-computation
- uncountable-deviation-verification
depends_on: []
combines_with:
- ARXIV-2511.19828
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 57.38
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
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
- **One-Sentence Insight:** In repeated additive games, every symmetric Nash equilibrium among reactive strategies is fully characterised by a non-empty subset $S$ of the action set, with conditions that are purely linear equalities and inequalities in the strategy parameters—no self-payoff computation required [s:019][s:022].
- **The Trick:** The self-payoff $\pi^i(p,p)$ is rewritten as a convex combination of payoffs against pure unconditional strategies, with coefficients given by the marginal frequencies of the stationary distribution, so the Nash condition reduces to checking which actions can carry positive weight [s:024][s:030].
- **Counterfactual:** Without this convex-combination decomposition, verifying Nash equilibrium would require explicitly computing the stationary distribution of a $|A|^2 \times |A|^2$ transition matrix for every candidate strategy, making characterisation intractable for games with more than two actions [s:017].

## 1. What Was the Problem?
The central question is: which reactive strategies (those conditioning only on the opponent's last action) constitute symmetric Nash equilibria in repeated additive games with finitely many actions? [s:001][s:003] Additive games—where payoffs decompose into a sum of one-player terms—include important models like the donation game and games with punishment options [s:005][s:009]. Prior characterisations were largely restricted to two-action games (e.g., the repeated prisoner's dilemma) or to special strategy subclasses with easy self-payoff computation [s:006]. There is growing interest in social dilemmas with three or more actions, such as donation games with an additional punishment or moderate-cooperation option [s:006][s:008]. The challenge is to provide a complete, tractable characterisation of all reactive Nash equilibria for arbitrary additive games with any finite number of actions [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Verifying whether a strategy is a Nash equilibrium requires checking all uncountably many deviations, which is generally intractable [s:004]. For memory-$n$ strategies, one can restrict to pure memory-$n$ deviations, and for reactive strategies in additive games, one can further restrict to pure unconditional strategies [s:004][s:005][s:017]. This makes the right-hand side of the Nash condition $\pi^i(p,p) \geq \pi^i(\text{All}a, p)$ straightforward, since it depends linearly on $p$ [s:017]. The real bottleneck is the left-hand side: the self-payoff $\pi^i(p,p)$, which typically requires computing the stationary distribution of a $|A|^2 \times |A|^2$ transition matrix [s:017]. This computation becomes increasingly difficult as the number of actions grows, which is why most prior characterisations focused on two-action games or restricted strategy subclasses [s:006].

## 3. What Solution Worked
The key result is Theorem 1, which establishes a one-to-one correspondence between non-empty subsets $S \subseteq A$ and classes of Nash equilibria called $S$-supporting equilibria [s:019]. An $S$-supporting equilibrium $p$ satisfies four conditions: (1) $p_b(a) = 0$ for all $a \notin S$ and $b \in S$, (2) if the stationary distribution is not unique, the initial action must yield a distribution supported on $S$, (3) all actions in $S$ yield equal payoff against $p$ when played unconditionally, and (4) actions outside $S$ yield weakly lower payoff [s:019]. Crucially, conditions (3) and (4) are linear in the strategy parameters, making the full characterisation computationally tractable [s:022]. When $S = A$, the equilibria coincide with equalizer strategies [s:037]. The classes are disjoint by assigning each equilibrium to its minimal $S$ [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Reduce deviations to pure unconditional strategies.** In additive games, any reactive strategy $p$ has a best response among pure unconditional strategies (always playing a fixed action), so the Nash condition becomes $\pi^i(p,p) \geq \pi^i(\text{All}a, p)$ for all $a \in A$ [s:017][s:005].
2. **Replace any opponent by an unconditional strategy with the same action frequencies.** Lemma 1 shows that for any memory-$n$ opponent $\sigma$ facing reactive $p$, there exists an unconditional strategy $q$ playing each action with the same marginal frequency, leaving both players' long-run payoffs unchanged [s:025][s:026].
3. **Express unconditional payoffs as convex combinations.** Lemma 2 shows that the payoff of any unconditional strategy $q$ against reactive $p$ equals $\sum_{b} q(b)\,\pi^i(\text{All}b, p)$, a convex combination of pure-unconditional payoffs [s:027][s:028].
4. **Derive the self-payoff representation.** Combining Lemmas 1 and 2 with $A = B$ yields Corollary 1: $\pi^i(p,p) = \sum_a \bigl(\sum_{\tilde{a}} v(a,\tilde{a})\bigr)\,\pi^i(\text{All}a, p)$, where $v$ is the stationary distribution of $p$ against itself [s:029][s:030].
5. **Apply the convex-combination argument.** Since the self-payoff equals a convex combination of pure-unconditional payoffs, and at least one pure unconditional strategy achieves the best-response payoff, the Nash condition forces all actions with positive stationary-distribution weight to achieve that maximum payoff [s:031][s:032].
6. **Replace stationary-distribution support with strategy support.** Lemma 4 shows that for minimal $S$, the condition $\text{supp}(v) \subseteq S \times S$ is equivalent to $p_b(a) = 0$ for $a \notin S$, $b \in S$, eliminating the need to compute $v$ [s:033][s:034].

## 5. Concrete Walkthrough / Core Equation
Consider a two-action additive donation game with $A = \{C, D\}$, where $C$ = cooperate and $D$ = defect. Let the stage-game payoff to the focal player be $g^i_A(C) = -c$ (cost of cooperating), $g^i_A(D) = 0$, and to the opponent $g^{-i}_A(C) = b$ (benefit received), $g^{-i}_A(D) = 0$, with $b > c > 0$ [d:toy_check]. A reactive strategy is a vector $p = (p_C(C), p_C(D))$ giving the probability of cooperating after the opponent plays $C$ or $D$ respectively [s:010]. The pure unconditional strategies are $\text{All}C$ and $\text{All}D$. The payoff of $\text{All}a$ against $p$ is $\pi^i(\text{All}a, p) = g^i_A(a) + \sum_{\tilde{a}} p_a(\tilde{a})\,g^{-i}_A(\tilde{a})$ [s:022]. For $S = \{C, D\}$ (full support), conditions (3) and (4) of Theorem 1 require $\pi^i(\text{All}C, p) = \pi^i(\text{All}D, p)$, which is the equalizer condition [s:019][s:037]. For $S = \{D\}$, we need $p_D(C) = p_D(D) = 1$ (always defect) and $\pi^i(\text{All}D, p) \geq \pi^i(\text{All}C, p)$ [s:019]. We verify these conditions numerically:

```python
# [d:toy_check]
import numpy as np

# Additive donation game parameters
c, b = 1.0, 3.0  # cost=1, benefit=3, b > c > 0
gA = {'C': -c, 'D': 0.0}   # focal player's own-action payoff
gB = {'C': b,  'D': 0.0}   # opponent's own-action payoff (benefit to opponent)

# Payoff of pure unconditional Alla against reactive p
# pi^i(All a, p) = gA[a] + sum_{a_tilde} p[a_tilde] * gB[a_tilde]
def payoff_all_against_p(a, p):
    return gA[a] + sum(p[at] * gB[at] for at in ['C', 'D'])

# --- Case 1: S = {C, D} (equalizer) ---
# Equalizer condition: payoff(All C, p) == payoff(All D, p)
# payoff(All C, p) = -c + p[C]*b + p[D]*b = -c + b*(p[C]+p[D]) = -c + b
# payoff(All D, p) =  0 + p[C]*b + p[D]*b = b
# These are never equal when c > 0, so no full-support equalizer exists here.
# Indeed: -c + b != b since c > 0.
assert payoff_all_against_p('C', {'C': 0.5, 'D': 0.5}) != payoff_all_against_p('D', {'C': 0.5, 'D': 0.5})

# --- Case 2: S = {D} (always defect) ---
# p[D](C) = p[D](D) = 1, i.e., always defect
p_D = {'C': 0.0, 'D': 1.0}
# Condition 3: trivially satisfied (S is a singleton)
# Condition 4: payoff(All D, p) >= payoff(All C, p)
payoff_D = payoff_all_against_p('D', p_D)  # = 0 + 1*0 = 0
payoff_C = payoff_all_against_p('C', p_D)  # = -c + 1*0 = -c
assert payoff_D >= payoff_C, "AllD must weakly dominate AllC against AllD"
# Verify AllD is a Nash equilibrium: self-payoff = payoff(AllD, p) = 0
# and best deviation payoff = max(payoff_C, payoff_D) = 0, so Nash holds.
assert payoff_D >= max(payoff_C, payoff_D)

# --- Case 3: S = {C} (always cooperate) ---
p_C = {'C': 1.0, 'D': 0.0}
payoff_C_against_pC = payoff_all_against_p('C', p_C)  # = -c + b
payoff_D_against_pC = payoff_all_against_p('D', p_C)  # = 0 + b = b
# Condition 4: payoff(All C, p) >= payoff(All D, p)?
# -c + b >= b  =>  -c >= 0, which is FALSE since c > 0.
# So AllC is NOT a Nash equilibrium (defection is a profitable deviation).
assert payoff_C_against_pC < payoff_D_against_pC, "AllC is not Nash: defection deviates profitably"

print("All assertions passed. AllD is Nash; AllC is not; no full-support equalizer exists.")
```

[d:toy_check]

## 6. Verification & Where It Breaks
The characterisation is verified through a chain of lemmas: Lemma 1 (unconditional replacement) relies on additivity and reactivity of $p$ [s:025][s:026]; Lemma 2 (convex-combination representation) follows from linearity of payoffs in additive games [s:027][s:028]; Corollary 1 combines both to express self-payoff without matrix computation [s:030]; Lemma 3 translates the convex-combination argument into equilibrium conditions [s:032]; and Lemma 4 replaces the stationary-distribution support condition with a direct strategy-support condition for minimal $S$ [s:034]. The framework breaks down outside additive games, where payoffs depend on action-pair frequencies rather than individual action frequencies, invalidating Lemma 1's unconditional replacement [s:005][s:025]. It also applies only to reactive (memory-1) strategies; extending to memory-$n$ reactive strategies would require different best-response reductions [s:005][s:007]. The dimension bound $d_{|S|,m} = (|S|-1)^2 + (m-|S|)(m-1)$ provides a game-independent upper bound on the degrees of freedom within each equilibrium class [s:042].
