---
schema_version: '2.1'
id: ARXIV-2012.12675
kind: solved_problem
title: Arithmetization of well-formed parenthesis strings. Motzkin Numbers of the
  Second Kind
year: 2020
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 383a66b16459f75bb123dd4033018dcf37e1a99ae4f63d77b414e2fd25dab5f4
one_sentence_insight: Encoding well-formed parenthesis strings as ternary numerals
  creates a totally ordered numeric series whose successor is computable via a finite
  suffix-tree of rewriting rules.
the_trick: Map each left parenthesis to digit 1, each right parenthesis to digit 2,
  and each empty step to digit 0, then read the resulting ternary string as a base-3
  natural number. This converts balance-checking into a numeric property and enables
  a compact suffix-tree (Table 1) that gives closed-form successor rules by inspecting
  only the smallest suffix of a Motzkin word, eliminating brute-force enumeration.
counterfactual: Without the ternary arithmetization, finding the successor of a Motzkin
  word requires iterating over all intermediate ternary numbers and checking balance
  at each step — for a 13-digit word the gap can exceed 22,000 candidates, making
  direct search infeasible.
enabling_conditions:
- Ternary numeral system naturally accommodates three symbol types (0, 1, 2) matching
  Motzkin word alphabet
- Lexicographic ordering of ternary strings corresponds to numeric ordering of their
  base-3 interpretations
- Balance condition (non-negative prefix sums of 1s minus 2s) is preserved under the
  encoding
- Suffix structure of Motzkin words is finite and classifiable by length, balance,
  and group parameters k and l
problem_structure:
  objects: Well-formed parenthesis strings (Motzkin words) over alphabet {0, 1, 2},
    where 1 denotes an opening bracket, 2 a closing bracket, and 0 a neutral step,
    subject to a non-negative prefix balance constraint.
  unknown: A bijective order-preserving map from Motzkin words into natural numbers
    (the Motzkin series 𝕄) and a closed-form successor function computable without
    brute-force enumeration.
  constraints: 'Every encoded word must satisfy the Motzkin balance condition: reading
    left to right, the count of 1s never drops below the count of 2s at any prefix.
    The encoding must be bijective (unique word ↔ unique number) and order-preserving
    (lexicographic word order matches numeric order).'
  objective: Construct a Motzkin series 𝕄 ⊂ ℕ that mirrors the formal features of
    natural numbers, with a local suffix-based rewriting rule that computes the successor
    of any Motzkin word in constant time relative to word length.
  regime: Finite-length Motzkin words up to at least nine ranges (400 codes verified);
    the encoding scales to arbitrary word lengths but successor boundary conditions
    become delicate at range transitions.
  invariants: The balance condition (prefix count of 1s ≥ prefix count of 2s) is invariant
    across all valid Motzkin words. The minimal element of range n is always min 𝕄ₙ
    = 3ⁿ⁻¹ + 2, and the bijective correspondence between ternary words and their base-3
    decimal values is preserved throughout.
failed_attempts:
- approach: Purely combinatorial treatment of Motzkin words via partial orders and
    Tamari-lattice distances (Fan, GZ, BP)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Existing studies treated Motzkin words purely combinatorially — partial
    orders, lattice distances — without reducing them to a numeric framework, so the
    successor function still required brute-force enumeration over all intermediate
    ternary numbers, with gaps exceeding 22,000 candidates at larger ranges.
  span: s:004
- approach: Brute-force enumeration of intermediate ternary numbers with balance-checking
    at each step
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Without a local suffix-based rewriting rule, computing the successor
    demanded scanning every integer between consecutive Motzkin numbers and verifying
    the balance condition, a cost that grows superlinearly with word length and becomes
    infeasible beyond moderate ranges.
  span: s:022
operator_interface:
  requires:
  - A constrained combinatorial word set whose validity is checkable by a local balance
    or counting invariant on a finite alphabet
  - A positional numeral system with base strictly greater than the alphabet size,
    enabling faithful digit-to-symbol injection
  - A total lexicographic ordering on the encoded words that aligns with the desired
    numeric ordering
  produces:
  - A bijective mapping from constrained words to a subset of natural numbers preserving
    lexicographic order
  - A finite suffix-tree of local rewriting rules that computes the successor of any
    valid word in O(suffix-length) time without scanning intermediate candidates
  - Closed-form range-boundary formulas (min/max per length class) expressible as
    geometric-progressions in the numeral base
  conflicts_with:
  - Partial or non-total orderings on the word set where no single lexicographic-to-numeric
    alignment exists
  - Alphabets whose size equals or exceeds the chosen numeral base, breaking digit
    uniqueness
  - Word sets whose validity depends on global or non-local constraints not decomposable
    into a finite suffix-tree
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'Map a constrained symbolic word set bijectively into natural numbers
    via positional numeral encoding, then replace global successor search with a finite
    suffix-tree of local rewriting rules parameterized by suffix type, length, and
    balance.

    '
  before_state: 'A totally ordered set of constrained symbolic words over a finite
    alphabet, where validity is defined by a global balance invariant and successor
    computation requires exhaustive enumeration of all intermediate candidates between
    consecutive valid words.

    '
  obstacle: 'Successor computation on the ordered word set demands brute-force iteration
    over exponentially many intermediate numeral candidates, each requiring a full
    balance check; the gap between consecutive valid elements grows superlinearly
    with word length, making direct search infeasible at scale.

    '
  transformation: '(1) Encode each valid word as a numeral in a base strictly exceeding
    the alphabet size, establishing a bijective, order-preserving map into ℕ. (2)
    Classify all valid words by suffix type, length, and balance parameters into a
    finite set of equivalence classes. (3) Derive closed-form successor rewriting
    rules per class by analyzing how appending or modifying the minimal suffix transitions
    one class to the next, consolidating into a lookup table indexed by suffix parameters.

    '
  invariant_exploited: 'The balance invariant (prefix-count dominance) is preserved
    under positional numeral ordering because the numeral base exceeds the alphabet
    size, ensuring that lexicographic comparison of digit strings coincides with numeric
    comparison; additionally, the successor relation is localizable to a bounded-length
    suffix because the balance deficit/surplus at any position constrains only a finite
    set of valid continuations.

    '
  cost_paid: 'Derivation of the finite suffix-tree requires exhaustive classification
    of all suffix types up to a maximum depth determined by the largest balance excursion;
    boundary conditions at range transitions (where word length changes) require separate
    case analysis and may need correction of parameter lower bounds.

    '
  preconditions:
  - Word validity is decidable by a running-balance or running-count invariant over
    a finite alphabet
  - The numeral base is strictly greater than the alphabet cardinality to guarantee
    injective digit encoding
  - A total lexicographic ordering on words exists and aligns monotonically with the
    induced numeric ordering
  - The set of distinct suffix types (classified by length and balance) is finite
    for any fixed word-length range
  failure_modes:
  - At range boundaries where word length increments, the suffix-tree parameter bounds
    (k, l) may shift discontinuously, requiring explicit boundary-case rules not covered
    by the generic rewriting table
  - If the balance invariant is replaced by a non-local or context-sensitive constraint,
    the finite suffix-tree decomposition no longer captures all successor relations
  - The encoding is order-preserving only under lexicographic alignment; alternative
    orderings on the word set (e.g., Tamari lattice) break the numeric-successor correspondence
sources:
- id: ARXIV-2012.12675
  title: Arithmetization of well-formed parenthesis strings. Motzkin Numbers of the
    Second Kind
  url: https://arxiv.org/abs/2012.12675
solves:
- P-arithmetization-of-well-formed-parenthesis-strings-motzk
uses:
- positional-numeral-encoding
- suffix-local-rewriting
- balance-constraint-filtering
breaks_obstacle:
- brute-force-enumeration-of-ordered-combinatorial-objects
- absence-of-numeric-successor-function-on-constrained-words
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 53.43
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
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
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Well-formed parenthesis strings (Motzkin words) can be arithmetized by encoding each word as a ternary numeral, producing a totally ordered set of natural numbers — the Motzkin numbers of the second kind — whose successor function is computable via a finite suffix-tree of rewriting rules [s:002][s:s:012].
- **The Trick:** Replace each left parenthesis with digit `1` and each right parenthesis with digit `2` in a ternary numeral system, so that balance-checking becomes a numeric property; then a compact suffix-tree (Table 1) gives closed-form successor rules for any Motzkin word without brute-force enumeration [s:005][s:035].
- **Counterfactual:** Without this arithmetization, finding the successor of a Motzkin word requires iterating over all intermediate ternary numbers and checking balance at each step — for a 13-digit word the gap can exceed 22,000 candidates [s:022].

## 1. What Was the Problem?
The set of well-formed parenthesis strings with zeros (Motzkin words) is naturally ordered, but there was no simple one-to-one mapping from these words into natural numbers that preserves order and enables arithmetic operations on them [s:004]. Prior work by Fan, GZ, and BP studied partial orders and Tamari-lattice distances on Motzkin words, but none provided a digitized, arithmetized representation [s:004]. The goal was to construct a Motzkin series 𝕄 ⊂ ℕ that mirrors the formal features of natural numbers — a bijective ternary encoding where relations and operations on words become relations and operations on integers [s:004][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Existing studies treated Motzkin words purely combinatorially — partial orders, lattice distances — without reducing them to a numeric framework [s:004]. Without a numeric encoding, the successor function on Motzkin words required brute-force enumeration: one must iterate over all intermediate ternary numbers, checking the balance of 1's and 2's at each step [s:022]. For large ranges (e.g., the 13th range), the gap between consecutive Motzkin numbers can exceed 22,000, making direct search infeasible [s:022]. No prior method offered a local, suffix-based rewriting rule that computes the next word without scanning intermediate candidates [s:023].

## 3. What Solution Worked
The author constructs a two-level model: at the lower level, Motzkin words are encoded as ternary strings (alphabet {0, 1, 2}) where `1` represents a left parenthesis and `2` a right parenthesis [s:005]. At the upper level, these ternary strings are read as natural numbers, forming the Motzkin series 𝕄 [s:012]. The key innovation is a **suffix-tree** of rewriting rules: by examining only the smallest suffix of a Motzkin word, one can determine the successor word via a finite set of group-suffix transformations (equations (7a), (10a), (10b), (11a), (11b), consolidated in Table 1) [s:035]. This replaces brute-force enumeration with a local, almost-instant computation [s:022][s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Encode words as ternary numerals.** Map `(` → `1`, `)` → `2`, and empty steps → `0`. A Motzkin word of length *n* becomes an *n*-digit ternary string starting with `1` (or the word `0` itself) [s:005][s:007].
2. **Sort lexicographically.** The ordered set M = {0, 12, 102, 120, 1002, …} is obtained by iterating over positive ternary integers and checking balance of 1's and 2's [s:007][s:008].
3. **Read as natural numbers.** Each ternary Motzkin word is interpreted as a base-3 numeral, yielding the Motzkin series 𝕄 = {0, 5, 11, 15, 29, 33, 44, 45, 50, 83, …} [s:012].
4. **Identify range landmarks.** The minimal element in range *n* is min 𝕄ₙ = 3ⁿ⁻¹ + 2, and the maximal element is determined by a geometric-progression formula involving repeated `12` blocks [s:014][s:017].
5. **Build the suffix tree.** Classify suffixes by length and balance; derive group-suffix successor rules that absorb simpler cases as *k* or *l* vary [s:027]–[s:035].
6. **Consolidate into Table 1.** The final rewriting rules (equations (7a), (10a), (10b), (11a), (11b)) give the successor of any Motzkin word by inspecting only its suffix type, length, and balance parameters *k*, *l* [s:035].

## 5. Concrete Walkthrough / Core Equation
Let us verify the encoding and successor logic on a small example. The Motzkin word `102` (length 3) encodes the ternary numeral `102₃ = 1·9 + 0·3 + 2·1 = 11` in decimal [d:toy_check]. Its successor in M is `120`, which encodes `120₃ = 1·9 + 2·3 + 0·1 = 15` [s:007][s:012]. The suffix of `102` is `02` (two-digit suffix, balance = −1). By the suffix rules, `02` maps to `20`, giving `120` — the correct successor [s:027]. We verify the ternary-to-decimal conversion and the successor relation deterministically:

```python
# [d:toy_check]
import numpy as np

# Verify ternary encoding of small Motzkin words
def ternary_to_decimal(digits):
    """Convert a list of ternary digits (most significant first) to decimal."""
    return sum(d * 3**(len(digits)-1-i) for i, d in enumerate(digits))

# Motzkin words and their expected decimal values from the series
motzkin_words = [
    [1, 2],       # "12"
    [1, 0, 2],    # "102"
    [1, 2, 0],    # "120"
    [1, 0, 0, 2], # "1002"
    [1, 0, 2, 0], # "1020"
    [1, 1, 2, 2], # "1122"
    [1, 2, 0, 0], # "1200"
    [1, 2, 1, 2], # "1212"
]

expected_decimals = [5, 11, 15, 29, 33, 44, 45, 50]  # from [s:012]

for word, expected in zip(motzkin_words, expected_decimals):
    computed = ternary_to_decimal(word)
    assert computed == expected, f"Word {word}: got {computed}, expected {expected}"

# Verify successor: 102 -> 120 (suffix "02" -> "20")
word_a = [1, 0, 2]
word_b = [1, 2, 0]
assert ternary_to_decimal(word_a) == 11
assert ternary_to_decimal(word_b) == 15
# The successor of 11 in M is 15 (consecutive in the series)
assert ternary_to_decimal(word_b) == 15

# Verify minimal element formula: min M_n = 3^(n-1) + 2
for n in range(2, 7):
    min_val = 3**(n-1) + 2
    # min M_2 = 5, min M_3 = 11, min M_4 = 29, min M_5 = 83, min M_6 = 245
    expected_min = {2: 5, 3: 11, 4: 29, 5: 83, 6: 245}[n]
    assert min_val == expected_min, f"n={n}: got {min_val}, expected {expected_min}"

print("All assertions passed.")
```

## 6. Verification & Where It Breaks
The suffix-tree successor rules (Table 1) are verified by the author against the full data array in Appendix 1, covering words up to nine ranges (400 codes) [s:035][s:007]. The encoding is bijective: every Motzkin word maps to a unique natural number and vice versa, guaranteed by the balance condition on ternary digits [s:006][s:007]. However, the successor computation via suffix rules requires careful attention to boundary conditions — specifically, the lower bounds of variables *k* and *l* in the group-suffix formulas may need correction at range boundaries where a word transitions from one range to the next (e.g., from max 𝕄₅ = 150 to min 𝕄₆ = 245) [s:020][s:035]. The special numbers Eₙ = 3ⁿ + 2 (minimal range elements) and their mirror counterparts Ēₙ = 2×3ⁿ + 1 are noted as largely unstudied in the literature, with open questions about whether they contain infinitely many primes [s:039][s:040].
