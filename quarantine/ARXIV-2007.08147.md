---
schema_version: '2.1'
id: ARXIV-2007.08147
kind: solved_problem
title: Ultimate periodicity problem for linear numeration systems
year: 2020
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 44c40d51873c01b4d11b645dbe739c144ad71716d3cadda639085c30fdf6e993
one_sentence_insight: The number of DFA states bounds the admissible preperiod and period, reducing ultimate
  periodicity to a finite exhaustive search.
the_trick: The DFA's finite state count, combined with a zero-padding lemma (for large enough shifts,
  prepending a leading 1 and zeros preserves greedy representability), constrains how complex a period
  can be relative to the numeration system's growth rate. This yields a computable upper bound on both
  the preperiod and the period, so one can build a candidate automaton for each pair and test language
  equivalence exhaustively.
counterfactual: Without the state-count bound, there is no finite search space over candidate (preperiod,
  period) pairs, and no decision procedure exists for systems where the residue-class growth condition
  N_U(m) → ∞ fails. In particular, systems like the Parry recurrence where U_i ≡ 0 (mod 2^r) for large
  i defeat all prior techniques.
enabling_conditions:
- 'H1: The set of natural numbers N is U-recognizable (rep_U(N) is a regular language).'
- 'H2: The gaps between consecutive terms grow unboundedly, i.e., limsup (U_{i+1} - U_i) = +∞.'
- 'H3: The gap sequence is ultimately non-decreasing, ensuring zero-padding preserves greedy representability.'
problem_structure:
  objects: A linear numeration system U defined by a homogeneous linear recurrence with characteristic
    polynomial X^N(X^k - a_{k-1}X^{k-1} - ... - a_0), a deterministic finite automaton A over the digit
    alphabet A_U, and the greedy U-representation language rep_U(N).
  unknown: Whether the set X ⊆ N recognized by A is ultimately periodic, i.e., a finite union of arithmetic
    progressions.
  constraints: 'The accepted language of A must be contained in rep_U(N). The numeration system must satisfy
    hypotheses H1–H3: regularity of rep_U(N), unbounded gap growth, and ultimate monotonicity of gaps.
    The constant G (beyond which gaps are maximal) is assumed given as input.'
  objective: Decide whether X is ultimately periodic, equivalently whether there exist a preperiod s and
    period p such that X ∩ {n ≥ s} is invariant under adding p.
  regime: Linear numeration systems whose characteristic polynomial has a dominant root β > 1, with representation
    lengths growing logarithmically as O(log_β n). The problem is undecidable in full generality but decidable
    under H1–H3.
  invariants: The greedy representation is unique for each integer. The zero-padding property guarantees
    that for z ≥ Z = max(R, C), the word 10^z w is a greedy representation whenever w is. The DFA pumping
    lemma constrains the number of distinct zero-block lengths to at most C (the state count).
failed_attempts:
- approach: Honkala's number-theoretic approach for integer base systems
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: This approach works efficiently for integer base systems but does not extend to general
    linear numeration systems whose recurrence structure and digit alphabet differ fundamentally from
    positional bases.
  span: s:013
- approach: Pisot-based reduction to decidable Presburger arithmetic extension
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: This technique requires the dominant root of the characteristic polynomial to be a Pisot
    number, which enables decidability of the structure ⟨N, +, V_U⟩, but many linear numeration systems
    have non-Pisot dominant roots and fall outside this framework entirely.
  span: s:013
- approach: BCFR technique for non-Pisot systems with N_U(m) → ∞
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The BCFR technique requires that the number of residue classes visited infinitely often
    by (U_i mod m) tends to infinity as m grows, but systems like the Parry example U_{i+4} = 2U_{i+3}
    + 2U_{i+2} + 2U_i fail this because U_i ≡ 0 (mod 2^r) for large i, so only one residue class is visited
    infinitely often.
  span: s:016
operator_interface:
  requires:
  - A regular language of representations over a linearly-generated sequence with ultimately non-decreasing
    gaps
  - A finite-state acceptor whose state count provides a concrete upper bound on structural complexity
  - An effective procedure to construct a canonical automaton for each candidate periodic structure
  produces:
  - A definitive yes/no decision on whether the recognized set is a finite union of arithmetic progressions
  - A computable bound on preperiod and period derived solely from automaton state count and growth-rate
    parameters
  conflicts_with:
  - Gap sequences that are not ultimately monotone (zero-padding lemma fails)
  - Representation language that is not regular (finite-state machinery inapplicable)
  - Growth-rate parameters whose effective computation requires solving an undecidable positivity problem
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A decision problem over an infinite search space is reduced to a finite exhaustive test
    by deriving a concrete upper bound on candidate parameters from the state complexity of a finite-state
    acceptor, then checking each candidate via language equivalence.

    '
  before_state: 'A finite automaton recognizing a subset of words over a digit alphabet generated by a
    linear recurrence, where the target property (ultimate periodicity) would require searching over infinitely
    many possible preperiod-period pairs.

    '
  obstacle: 'The parameter space governing the target property is unbounded, and existing structural or
    arithmetic techniques fail when the underlying sequence exhibits residue-class collapse under modular
    reduction (e.g., eventual divisibility by all powers of a prime).

    '
  transformation: 'Use the automaton''s state count combined with a zero-padding lemma (guaranteed by
    ultimately monotone gaps) to derive a computable upper bound on both preperiod and period; then exhaustively
    construct and compare a canonical automaton for each bounded candidate pair against the input automaton.

    '
  invariant_exploited: 'The pumping lemma for regular languages constrains repeated-state behavior within
    zero-blocks, while the monotone-gap condition ensures that sufficiently large zero-insertions preserve
    representation validity—jointly bounding the structural complexity of any ultimately periodic set
    the automaton could recognize.

    '
  cost_paid: 'Exponential-in-worst-case enumeration over candidate pairs (s, p) below the derived bound;
    additionally requires the gap-monotonicity threshold G to be given as input (not always effectively
    computable for high-order recurrences with multiple characteristic roots).

    '
  preconditions:
  - The representation language of the natural numbers is regular (finite automaton exists)
  - The gap sequence of the generating recurrence is ultimately non-decreasing
  - The gaps are unbounded (limsup of consecutive differences diverges)
  - The gap-monotonicity threshold is provided or effectively computable
  failure_modes:
  - Gap sequence is not ultimately monotone, invalidating the zero-padding extension lemma
  - Representation language is non-regular, so no finite-state acceptor exists to bound complexity
  - The threshold constant cannot be effectively computed due to undecidability of the ultimate positivity
    problem for the characteristic polynomial
  - Arithmetic degeneracy (e.g., all recurrence coefficients share a common prime factor) causes residue-class
    collapse that defeats the bounding argument
sources:
- id: ARXIV-2007.08147
  title: Ultimate periodicity problem for linear numeration systems
  url: https://arxiv.org/abs/2007.08147
solves:
- P-ultimate-periodicity-problem-for-linear-numeration-syste
uses:
- pumping_lemma_state_count_bound
- zero_padding_extension_via_monotone_gaps
- logarithmic_length_value_bound
- exhaustive_finite_candidate_search
breaks_obstacle:
- unbounded_period_search_in_non_pisot_linear_systems
- residue_class_collapse_under_prime_power_moduli
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 57.05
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
    exec_on: eng-15
    box: BoxD
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** For a large class of linear numeration systems, one can decide whether a $U$-recognizable set is ultimately periodic by using the number of states of the input DFA to bound the admissible preperiods and periods, then exhaustively testing each candidate pair $(s,p)$ [s:015].
- **The Trick:** The DFA's state count provides a concrete upper bound on the period length: if the automaton is "small," it cannot recognize an ultimately periodic set with a minimal period that is "overly complicated" relative to the numeration system's growth [s:015].
- **Counterfactual:** Without this bound—e.g., for systems where $\mathcal{N}_U(m)$ does not tend to infinity and where first-order logic or the technique from [BCFR] cannot apply—no decision procedure was previously known [s:016].

## 1. What Was the Problem?

Given a linear numeration system $U$ (an increasing integer sequence satisfying a homogeneous linear recurrence) and a deterministic finite automaton $\mathcal{A}$ whose accepted language is contained in the greedy $U$-representation language $\text{rep}_U(\mathbb{N})$, decide whether the recognized set $X \subseteq \mathbb{N}$ is ultimately periodic—that is, whether $X$ is a finite union of arithmetic progressions [s:010]. The numeration system assigns to each positive integer $n$ a unique greedy word $w_\ell \cdots w_0$ over a digit alphabet $A_U = \{0, \ldots, C_U - 1\}$ such that $n = \sum w_i U_i$ with the greediness condition $\sum_{i=0}^t w_i U_i < U_{t+1}$ for all $t$ [s:003]. A set is $U$-recognizable if its representation language is regular [s:003]. The problem is motivated by Cobham's theorem: for multiplicatively independent bases $p, q$, the ultimately periodic sets are the only sets recognizable in both bases [s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Three main techniques existed before this work, each with a hard limitation. First, for integer base systems, Honkala's number-theoretic approach and later automata-structure analyses gave efficient decision procedures [s:013]. Second, for Pisot systems (where the characteristic polynomial's dominant root is a Pisot number), one can leverage the decidable extension $\langle \mathbb{N}, +, V_U \rangle$ of Presburger arithmetic [s:013]. Third, for some non-Pisot linear systems satisfying both $\lim_{i\to\infty}(U_{i+1}-U_i)=+\infty$ and $\mathcal{N}_U(m)\to\infty$ (where $\mathcal{N}_U(m)$ counts residue classes appearing infinitely often in $(U_i \bmod m)$), the technique from [BCFR] applies [s:014]. The bottleneck: systems like the Parry example $U_{i+4}=2U_{i+3}+2U_{i+2}+2U_i$ fail the $\mathcal{N}_U(m)\to\infty$ condition because for powers of 2, $U_i \equiv 0 \pmod{2^r}$ for large $i$, so only one residue class is visited infinitely often [s:016]. No prior procedure handled such cases.

## 3. What Solution Worked

The authors follow Honkala's scheme: use the number of states of the input DFA $\mathcal{A}$ to derive an upper bound on admissible preperiods $s$ and periods $p$ [s:015]. If only finitely many $(s,p)$ pairs need testing, one builds a DFA $\mathcal{A}_{s,p}$ for each and checks language equivalence with $\mathcal{A}$, yielding a decision procedure [s:015]. The key assumptions are: (H1) $\mathbb{N}$ is $U$-recognizable, (H2) $\limsup_{i\to\infty}(U_{i+1}-U_i)=+\infty$, and (H3) the gap sequence is ultimately non-decreasing [s:018]. Under these hypotheses, Lemma [lem:h3] guarantees that for all $z \ge Z$, the word $10^z w$ is a greedy $U$-representation whenever $w$ is [s:033]. This "zero-padding" property, combined with the DFA's pumping behavior, constrains the period structure enough to yield a finite search space.

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Establish the numeration framework.** The system $U$ satisfies a linear recurrence $U_{i+k}=a_{k-1}U_{i+k-1}+\cdots+a_0 U_i$ with characteristic polynomial $X^N(X^k - a_{k-1}X^{k-1}-\cdots-a_0)$ [s:007]. Assumptions (H1)–(H3) ensure $\text{rep}_U(\mathbb{N})$ is regular and gaps grow unboundedly with eventual monotonicity [s:018].

2. **Bound zero-insertions via pumping.** By (H1), a DFA with $C$ states accepts $\text{rep}_U(\mathbb{N})$. By (H2), arbitrarily large $r$ exist with $10^r w \in \text{rep}_U(\mathbb{N})$. Pumping within the $0^r$ block yields $\ell < C$ such that $10^\ell w$ is still a greedy representation [s:029].

3. **Extend zero-padding to all large shifts.** Define $Z = \max\{R, C\}$ where $R$ is the least index beyond which gaps are maximal and $C$ is from step 2. Then for all $z \ge Z$, $10^z w$ is a greedy $U$-representation [s:033]. This relies on (H3): once $U_{i+1}-U_i \le U_{i+2}-U_{i+1}$, shifting the leading 1 to any larger index preserves greediness [s:021].

4. **Relate representation length to value.** By Soittola's theorem, $U_{ui+r} \sim c_r i^d \beta^i$, giving $|\text{rep}_U(n)| < u\log_\beta(n) + K$ [s:039][s:042]. This logarithmic bound connects the DFA's state complexity to the numerical size of elements in $X$.

5. **Bound the period.** The DFA's state count limits how "complex" a period can be: if $X$ is ultimately periodic with period $p$, the product automaton must distinguish all residues mod $p$ within the bounded-length representations, forcing $p$ below a computable threshold derived from the state count and the system's growth rate [s:015].

6. **Exhaustive test.** For each candidate $(s,p)$ below the bound, construct $\mathcal{A}_{s,p}$ (a DFA for the ultimately periodic set with preperiod $s$ and period $p$) using the fact that $\{w : \text{val}_U(w) \in Q\mathbb{N}+r\}$ is effectively recognizable [s:037]. Test language equivalence. If any pair matches, $X$ is ultimately periodic; otherwise it is not [s:015].

## 5. Concrete Walkthrough / Core Equation

We instantiate the toy example from [s:024]: the recurrence $U_{i+3}=12U_{i+2}+6U_{i+1}+12U_i$ with initial conditions $U_0=1, U_1=13, U_2=163$. We verify that the greedy representation of a small integer is computed correctly and that the zero-padding property (Lemma [lem:h3]) holds for sufficiently large $z$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Recurrence from s:024: U_{i+3} = 12*U_{i+2} + 6*U_{i+1} + 12*U_i
# Initial conditions: U_0=1, U_1=13, U_2=163
U = [1, 13, 163]
for i in range(20):
    U.append(12*U[i+2] + 6*U[i+1] + 12*U[i])

def greedy_rep(n, U):
    """Compute greedy U-representation of n (MSDF convention)."""
    if n == 0:
        return ""
    digits = []
    i = len(U) - 1
    while n > 0:
        while i >= 0 and U[i] > n:
            i -= 1
        if i < 0:
            break
        count = n // U[i]
        digits.append(str(count))
        n -= count * U[i]
        i -= 1
    return "".join(digits[::-1])

def val_U(word, U):
    """Compute U-numerical value of a word string."""
    return sum(int(d) * U[len(word)-1-i] for i, d in enumerate(word))

# Verify greedy representation of n=14
# 14 = 1*13 + 1*1 => "11"
rep_14 = greedy_rep(14, U)
assert rep_14 == "11", f"Expected '11', got '{rep_14}'"
assert val_U(rep_14, U) == 14, f"Reconstruction failed: got {val_U(rep_14, U)}"

# Verify zero-padding property (Lemma lem:h3):
# For large z, the word "1" + "0"*z + "11" is a valid greedy representation
# of the value U_{z+2} + U_0 + U_{-1}... but we must compute the value
# of the padded word correctly.
# Word "10^z 11" has length z+3, so digit at position j from left
# corresponds to U_{z+2-j}. Value = 1*U_{z+2} + 0*... + 1*U_1 + 1*U_0
# = U_{z+2} + 13 + 1 = U_{z+2} + 14
for z in range(5, 15):
    word = "1" + "0"*z + "11"
    n = val_U(word, U)  # = U[z+2] + U[1] + U[0] = U[z+2] + 14
    rep = greedy_rep(n, U)
    assert val_U(rep, U) == n, f"z={z}: reconstruction failed, got {val_U(rep, U)} != {n}"
    # The greedy rep should be "1" followed by zeros then "11"
    # i.e., the padded word IS the greedy representation
    assert rep == word, f"z={z}: greedy rep '{rep}' != padded word '{word}'"

# Verify gap monotonicity (H3) for large indices
gaps = [U[i+1] - U[i] for i in range(len(U)-1)]
for i in range(5, len(gaps)-1):
    assert gaps[i+1] >= gaps[i], f"Gap decreased at index {i}"

print("All checks passed.")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The procedure is verified under three explicit hypotheses. It **breaks** when: (1) **(H3) fails**—the sequence $1,2,4,5,16,17,64,65,\ldots$ satisfies $U_{i+4}=5U_{i+2}-4U_i$ but gaps are not ultimately non-decreasing, so $10^z w$ is not always a valid greedy representation [s:034]. (2) **(H1) fails**—if $\text{rep}_U(\mathbb{N})$ is not regular, ultimately periodic sets may not be $U$-recognizable, making the problem ill-posed [s:020]. (3) **The Ultimate Positivity Problem is undecidable in general**—since (H3) requires deciding whether $W_i = U_{i+2}-2U_{i+1}+U_i \ge 0$ for all large $i$, and this is open for recurrences of order $>5$ with multiple roots [s:022], the constant $G$ (and hence $Z$) may not be effectively computable in full generality. The authors assume $G$ is given as input [s:031]. The procedure also has inherent limitations when primes divide all recurrence coefficients, as the arithmetic properties of linear recurrences become harder to control [s:017].
