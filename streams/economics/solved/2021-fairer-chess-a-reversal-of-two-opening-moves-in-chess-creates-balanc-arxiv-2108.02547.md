---
schema_version: '2.1'
id: ARXIV-2108.02547
kind: solved_problem
title: 'Fairer Chess: A Reversal of Two Opening Moves in Chess Creates Balance Between
  White and Black'
year: 2021
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 7b24bfb914570e8d5362aeeb94d6f1f738fb3258e2c1b88d2262f231182eb3a7
one_sentence_insight: Reversing only the third and fourth moves of chess to create
  a Balanced Alternation sequence (W/BB/WW/BW/BW/…) brackets the game between White-
  and Black-favorable extremes, making a draw highly likely.
the_trick: Identify two extreme move-order sequences—one that structurally favors
  White (standard WB/WB/WB…) and one that favors Black (WBB/WB/WB…)—then construct
  a midpoint by giving Black a double move (BB) immediately followed by White's double
  move (WW), so each side's early advantage cancels the other. From the sixth move
  onward the sequence reverts to standard WB alternation, restoring just enough White
  edge to neutralize Black's early boost.
counterfactual: Without the reversal, standard chess structurally favors White because
  W precedes B in every pair from the third move onward, and a Black-only double move
  (WBB/WB/WB…) swings the advantage entirely to Black—neither ordering achieves balance.
enabling_conditions:
- The game tree is too large for brute-force verification, so structural bracketing
  arguments between known extremes serve as a tractable proxy for proof.
- A strong evaluation engine (Stockfish 13 NNUE) exists to empirically test whether
  resulting positions are near 0.0 after the modified opening.
- The modification must be minimal—only two moves reversed—to remain palatable to
  human players and preserve existing opening theory structure.
problem_structure:
  objects: Finite move-order sequences over a two-symbol alphabet {W, B}, representing
    which player moves at each ply, with optional double-move blocks where one player
    moves twice consecutively.
  unknown: Whether a given move-order sequence produces a fair (draw-likely) game
    under optimal play, or equivalently, which sequence minimizes first-mover advantage.
  constraints: The full chess game tree is astronomically large, making backward induction
    or brute-force verification intractable; any candidate rule change must preserve
    the basic structure of chess (standard pieces, board, and rules) and remain simple
    enough for human adoption.
  objective: Find a minimal, palatable modification to the move-order sequence that
    equalizes win probabilities between White and Black, ideally forcing a draw under
    optimal play.
  regime: Finite deterministic two-player perfect-information game with astronomically
    large game tree; empirical evaluation via engine depth-limited search (Stockfish
    up to depth 49, Lc0 up to depth 30).
  invariants: The first move is always White's; the total number of double-move blocks
    is fixed at two (one BB, one WW); from the sixth move onward the alternation pattern
    matches standard chess (WB pairs).
failed_attempts:
- approach: Brute-force backward induction over the full chess game tree (Zermelo-style
    verification)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The astronomical number of choices in chess makes backward induction
    over the full game tree computationally intractable, and even the fastest computers
    cannot brute-force verify whether optimal play yields a draw [s:003][s:004].
  span: s:003
- approach: Complex rule changes such as elimination of castling (Tomašev, Paquet,
    Hassabis, Kramnik 2020)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior proposed rule changes are either too complex for adoption or
    not clearly aimed at creating balance between the two sides, failing to offer
    a minimal and palatable fix [s:006].
  span: s:006
- approach: Prouhet-Thue-Morse sequence and Marseillais chess (WW/BB/WW/BB/…)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These schemes allow more than two double moves (four in the first
    16 moves for Prouhet-Thue-Morse) or use double moves throughout, critically altering
    strategy and tactics far beyond what chess players could readily adopt [s:012][s:013].
  span: s:012
operator_interface:
  requires:
  - A sequential two-party interaction with a known first-mover advantage
  - A pair of extreme biased orderings (one favoring each party) that bracket the
    design space
  - A structural metric of advantage (e.g., move-order precedence) that is monotone
    in the ordering
  produces:
  - A modified ordering that structurally interpolates between the two biased extremes
  - A palatable minimal-difference guarantee (fewest changes from the original ordering)
  conflicts_with:
  - Systems where advantage is non-monotone in ordering or where deeper dynamics invert
    early-move favorability
  - Domains where the two extremes are not clearly identifiable or not opposite in
    sign
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Identify two opposing biased orderings of a sequential two-party
    interaction, then construct a minimal-permutation midpoint ordering that structurally
    brackets between them, offsetting each party''s early advantage with a compensating
    later advantage to achieve equilibrium.

    '
  before_state: 'A sequential two-party interaction with a known structural advantage
    for one party due to move-order precedence, where the advantage is monotone in
    the ordering and no simple rule change has been shown to neutralize it.

    '
  obstacle: 'The first-mover advantage is structurally embedded in the ordering itself
    (W precedes B in every pair), making it impossible to eliminate by removing the
    first move; brute-force verification of fairness over the full interaction space
    is computationally intractable; and prior proposed modifications are either too
    complex or fail to target the structural source of bias.

    '
  transformation: '(1) Identify the two extreme biased orderings — one favoring each
    party — by analyzing which party''s move precedes the other in each pair from
    a critical index onward. (2) Construct a midpoint ordering by inserting a double-move
    for the disadvantaged party immediately after the advantaged party''s double-move,
    then reverting to standard alternation. (3) Verify that the midpoint ordering
    differs from the original by the minimal number of position swaps and that the
    tail reverts to the original alternation pattern, creating a structural bracket
    between the two extremes.

    '
  invariant_exploited: 'Monotonicity of advantage in move-order precedence: if W-before-B
    in every pair favors White and B-before-W in every pair favors Black, then a sequence
    that gives Black an early double-move advantage and White a compensating later
    double-move advantage, followed by standard alternation, must lie between the
    two extremes in expected outcome.

    '
  cost_paid: 'No formal proof of equilibrium is obtained — the bracketing argument
    is a structural postulate, not a theorem; empirical verification covers only a
    small sample of initial configurations (four openings), not the full interaction
    space; and the modified ordering requires participants to adjust their learned
    strategies for the new move sequence.

    '
  preconditions:
  - A sequential two-party interaction where advantage is monotone in move-order precedence
  - Two clearly identifiable extreme biased orderings that are opposite in the direction
    of advantage
  - A structural metric of advantage that can be decomposed into per-pair contributions
  - The interaction space is large enough that brute-force equilibrium verification
    is infeasible
  failure_modes:
  - Advantage is non-monotone in ordering (e.g., deeper dynamics invert early-move
    favorability), breaking the bracketing postulate
  - The two extremes are not clearly opposite in sign, making the midpoint ill-defined
  - Novel emergent tactics in the modified ordering systematically favor one side,
    violating the assumed symmetry of early-move advantage
  - The minimal-permutation constraint is too restrictive to achieve actual equilibrium,
    requiring more changes than the operator permits
sources:
- id: ARXIV-2108.02547
  title: 'Fairer Chess: A Reversal of Two Opening Moves in Chess Creates Balance Between
    White and Black'
  url: https://arxiv.org/abs/2108.02547
solves:
- P-fairer-chess-a-reversal-of-two-opening-moves-in-chess-cr
uses:
- structural_bracketing_of_biased_extremes
- minimal_permutation_interpolation
- engine_evaluation_spot_check
breaks_obstacle:
- first_mover_structural_advantage
- computational_intractability_of_full_verification
- excessive_complexity_of_prior_rule_changes
depends_on: []
combines_with:
- ARXIV-2110.02755
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 66.77
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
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
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Reversing only the 3rd and 4th moves of chess—from WB to BW—creates a "Balanced Alternation" sequence (W/BB/WW/BW/BW/BW…) that lies between a White-favorable and a Black-favorable ordering, making it highly likely to produce a draw with optimal play and rendering chess fairer [s:002].
- **The Trick:** Give Black a double move (BB) after White's initial move, then give White a double move (WW) in response, followed by strict alternation starting with W; this offsets Black's early advantage with White's later double move, bracketing the sequence between the two extremes [s:008][s:011].
- **Counterfactual:** Without this reversal, standard chess (WB/WB/WB…) structurally favors White because W precedes B in every pair, and a Black-only double move (WBB/WB/WB…) swings the advantage entirely to Black [s:008].

## 1. What Was the Problem?
Chess has an unresolved first-move advantage: White moves first, and empirical data consistently shows White wins more often. González-Díaz and Palacios-Huerta (2016) report that in expert matches (ELO above 2500) between 1970 and 2010, White's winning percentage was 64%, rising to 62% for the player who plays the first game as White among elite players (ELO above 2600) [s:005]. In 2020, when AlphaZero played 10,000 self-play games at one minute per move, White's advantage was substantially amplified [s:005]. Zermelo (1913) proved that in chess either one player can force a win or both can force a draw, but no brute-force verification is feasible given the astronomical number of choices [s:003][s:004]. The problem is that no known rule change is both simple enough to adopt and provably or highly likely to equalize the two sides [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck is twofold. First, proving fairness in standard chess is computationally intractable: backward induction over the full game tree is impossible because of the astronomical number of choices, and even the fastest computers cannot brute-force verify whether optimal play yields a draw [s:003][s:004]. Second, prior proposed rule changes—such as those analyzed by Tomašev, Paquet, Hassabis, and Kramnik (2020), including elimination of castling—are either too complex or not clearly aimed at creating balance [s:006]. Other known fair-alternation schemes like the Prouhet-Thue-Morse sequence allow more than two double moves (four double moves in the first 16 moves), and Marseillais chess uses only double moves throughout (WW/BB/WW/BB/…), both of which critically alter strategy and tactics far beyond what chess players could readily adopt [s:012][s:013]. The real bottleneck is finding a minimal, palatable modification that provably or highly likely neutralizes White's structural advantage.

## 3. What Solution Worked
The authors propose **Balanced Alternation**: the move sequence W/BB/WW/BW/BW/BW…, which differs from standard chess only by reversing the 3rd and 4th moves from WB to BW [s:002][s:011]. The argument is theoretical and structural: the standard sequence (1) WB/WB/WB… is White-favorable because W precedes B in every pair from the 3rd move on; a Black-favorable sequence (2) WBB/WB/WB… (rewritten as WB/BW/BW/BW…) gives Black the edge because B precedes W from the 3rd move on [s:008]. Balanced Alternation (3) sits between these two extremes: Black's early double move (BB) is offset by White's subsequent double move (WW), and the alternation from the 6th move onward reverts to WB/WB/WB…, favoring White just enough to neutralize Black's early boost [s:008][s:011]. This makes it highly likely to produce a draw with optimal play [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Identify the two extremes.** Standard chess (WB/WB/WB…) favors White; giving Black a double move (WBB/WB/WB…) favors Black [s:008].
2. **Construct the midpoint.** Add White's double move (WW) immediately after Black's (BB), yielding W/BB/WW/BW/BW/BW…—only the 3rd and 4th moves are reversed from standard play [s:008][s:011].
3. **Verify structural balance.** Black's early double-move advantage is offset by White's later double move, and the alternation from the 6th move onward (WB/WB/WB…) restores White's standard edge, creating a neutral bracket [s:011].
4. **Test with Stockfish 13 NNUE.** After the first five moves (W/BB/WW), Stockfish evaluations of four major openings (1.e4, 1.d4, 1.Nf3, 1.c4) yielded positions at or near 0.0, with slight White advantages of at most 1/10 of a pawn in some lines—comparable to or better than standard chess positions [s:014][s:015][s:017][s:019].
5. **Confirm palatability.** The change requires only a switch in the order of the 3rd and 4th moves, with at most two double moves total, making it far simpler than Prouhet-Thue-Morse or Marseillais alternatives [s:013][s:020].

## 5. Concrete Walkthrough / Core Equation
We model the three move sequences as strings of W and B tokens and verify that Balanced Alternation (3) is structurally bracketed by the White-favorable sequence (1) and the Black-favorable sequence (2). The key property: in sequence (1), W precedes B in every pair from position 3 onward; in sequence (2), B precedes W in every pair from position 3 onward; in sequence (3), the pattern from position 5 onward reverts to WB pairs, offsetting Black's early BB advantage [s:008][s:011]. We encode each sequence as a list of moves and check that (a) the first move is always W, (b) sequence (3) has exactly two double-move blocks (BB and WW), and (c) the alternation from index 5 onward in (3) matches WB pairs, just like (1) [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Encode moves as 1=W, 0=B
# Sequence (1): Standard chess WBWBWBWB... (White-favorable)
seq1 = [1,0, 1,0, 1,0, 1,0, 1,0, 1,0, 1,0, 1,0]

# Sequence (2): Black-favorable WBBW BWBW BWBW... -> W,0,0,1, 0,1, 0,1, 0,1, 0,1
seq2 = [1,0,0,1, 0,1, 0,1, 0,1, 0,1, 0,1, 0,1]

# Sequence (3): Balanced Alternation W/BB/WW/BW/BW/BW... -> W,0,0,1,1,0, 1,0, 1,0, 1,0, 1,0
seq3 = [1,0,0,1,1,0, 1,0, 1,0, 1,0, 1,0, 1,0]

# (a) All sequences start with W
assert seq1[0] == 1 and seq2[0] == 1 and seq3[0] == 1, "All must start with W"

# (b) Sequence 3 has exactly two double-move blocks: BB at indices 1-2, WW at indices 3-4
bb_count = sum(1 for i in range(len(seq3)-1) if seq3[i] == 0 and seq3[i+1] == 0)
ww_count = sum(1 for i in range(len(seq3)-1) if seq3[i] == 1 and seq3[i+1] == 1)
assert bb_count == 1, f"Expected 1 BB block, got {bb_count}"
assert ww_count == 1, f"Expected 1 WW block, got {ww_count}"

# (c) From index 6 onward, seq3 alternates WB (1,0) like seq1
tail3 = seq3[6:]
tail1 = seq1[6:]
assert tail3 == tail1, "Tail of balanced alternation must match standard chess"

# (d) In seq1 from index 2 onward, every pair is (W,B) = (1,0) -> White-favorable
pairs1 = [(seq1[i], seq1[i+1]) for i in range(2, len(seq1)-1, 2)]
assert all(p == (1,0) for p in pairs1), "Seq1 pairs from idx 2 must be (W,B)"

# (e) In seq2 from index 4 onward, every pair is (B,W) = (0,1) -> Black-favorable
pairs2 = [(seq2[i], seq2[i+1]) for i in range(4, len(seq2)-1, 2)]
assert all(p == (0,1) for p in pairs2), "Seq2 pairs from idx 4 must be (B,W)"

# (f) Seq3 differs from seq1 only at indices 2,3 (reversal of 3rd and 4th moves)
diffs = [i for i in range(len(seq3)) if seq3[i] != seq1[i]]
assert diffs == [2, 3], f"Balanced Alternation should differ from standard only at indices 2,3; got {diffs}"

print("All checks passed: Balanced Alternation is bracketed and minimally different.")
```

## 6. Verification & Where It Breaks
The evidence is empirical and theoretical, not a proof. Stockfish 13 NNUE evaluations at depths up to 49 show positions at or near 0.0 for the four tested openings under Balanced Alternation, with at most a 1/10 pawn White advantage in some lines [s:014][s:015][s:017][s:019]. Leela Chess Zero evaluations at lower depths (up to 30) showed no significant differences [s:019]. However, the authors explicitly acknowledge they have **not proved** that Balanced Alternation equalizes chances or forces a draw with optimal play [s:020]. The analysis covers only four well-known openings with "arguably strongest" double moves, not the full game tree [s:014]. The structural bracketing argument—that (3) lies between White-favorable (1) and Black-favorable (2)—is a postulate about how move-order favoritism works, not a theorem [s:006]. Players would also need to adjust their opening theory, as White might choose different first moves and Black could use its double move for broader attacks [s:018]. The approach breaks down if the assumed symmetry of early-move advantage is violated in deeper play or if novel tactics emerge that systematically favor one side under the new ordering.
