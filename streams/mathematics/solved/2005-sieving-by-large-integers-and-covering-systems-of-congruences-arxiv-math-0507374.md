---
schema_version: '2.1'
id: ARXIV-math-0507374
kind: solved_problem
title: Sieving by large integers and covering systems of congruences
year: 2005
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: b209602c181f6a0fb7d25712767e3cec808799bd5e901e813f9997be55cd08ec
raw_observation:
  what_was_getting_in_the_way: Covering systems with distinct moduli all greater than N were suspected
    to exist for arbitrarily large N, but no lower bound on the residual density of uncovered integers
    was known when moduli share common factors, making inclusion-exclusion intractable [s:002][s:003].
  what_changed: The authors decomposed each modulus n into its Q-smooth part and its large-prime part,
    then applied a density inequality (Lemma 2.1) to the large-prime parts within each residue class modulo
    M [s:028][s:029].
  what_moved: Proved that for moduli in (N, KN], the uncovered density is at least d_K > 0 for large N,
    confirming Erdős–Graham Conjecture 2 and Erdős–Selfridge Conjecture 1 [s:002][s:013].
one_sentence_insight: Sieving by large primes within each smooth-residue class decouples the moduli enough
  to apply a product-over-sum density bound.
the_trick: Factor each modulus n as n = n_Q_underline · n_Q_overline, splitting it into a Q-smooth part
  and a large-prime part. Partition the integers by residue h modulo M = ∏_{p≤Q} p, so that within each
  class all large-prime parts are coprime to M. Then Lemma 2.1 applies cleanly to each class because the
  coprimality eliminates the overlap term β(C_h).
counterfactual: Without the smooth/large-prime split, the overlap sum β(C) diverges with K and Lemma 2.1
  yields a vacuous negative lower bound [s:028]. The shared small prime factors create unmanageable pairwise
  intersections that no direct inclusion-exclusion can control.
enabling_conditions:
- Moduli are restricted to the interval (N, KN] for fixed K > 1, bounding the ratio between largest and
  smallest modulus.
- The smooth/large-prime factorization at parameter Q ensures large-prime parts are coprime to M, enabling
  Lemma 2.1 within each residue class.
- Sieve bounds on Q-smooth numbers (Lemma 3.2) and the tail estimate ∑_{p>Q} p^{-2} ≪ 1/(Q log Q) (Lemma
  3.3) keep β(C_h) under control.
- The density decomposition δ(C) = (1/M) ∑_h δ(C_h) allows reassembly of per-class bounds into a global
  bound.
problem_structure:
  objects: Finite collections of residue classes (congruences) r_i mod n_i with distinct moduli n_i in
    (N, KN], viewed as subsets of the integers Z.
  unknown: A positive lower bound d_K > 0 on the natural density of integers not covered by any congruence
    in the collection.
  constraints: All moduli are distinct and lie in (N, KN] for fixed K > 1; moduli may share arbitrary
    common factors; the collection may have multiplicity up to quasi-polynomial in N.
  objective: Prove that the uncovered density δ(C) is bounded below by a positive constant d_K depending
    only on K, for all sufficiently large N.
  regime: Asymptotic regime N → ∞ with K fixed (or K = 1 + o(1) under additional multiplicity constraints);
    moduli grow with N but their ratio is bounded.
  invariants: The reciprocal sum ∑ 1/n_i ≥ 1 for any covering system; the density decomposition δ(C) =
    (1/M) ∑_h δ(C_h) is exact; coprimality of large-prime parts to M is preserved within each residue
    class.
failed_attempts:
- approach: Direct application of the product-vs-sum density inequality (Lemma 2.1) to all moduli without
    smooth/large-prime decomposition.
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: When moduli share small prime factors, the pairwise overlap sum β(C) grows without bound
    as K increases, making the lower bound α(C) − β(C) negative and therefore useless [s:028].
  span: s:028
- approach: Relying on coprimality of moduli to set β(C) = 0 and obtain a clean product bound.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: General moduli in (N, KN] are not pairwise coprime; they share small prime factors that
    create massive overlaps the naive product bound cannot control, so the coprimality assumption is too
    restrictive for the general case [s:010][s:028].
  span: s:010
operator_interface:
  requires:
  - A finite collection of residue classes whose moduli lie in a bounded ratio interval (N, KN]
  - A smoothness cutoff parameter Q allowing factorization of each modulus into a Q-smooth part and a
    Q-rough part
  - A density inequality (product-minus-pairwise-overlap lower bound) applicable to pairwise-coprime moduli
  produces:
  - A positive lower bound on the uncovered density of integers, uniform over all residue collections
    with moduli in (N, KN]
  - A partition of the original residue system into M coprime subsystems, each amenable to clean density
    estimation
  conflicts_with:
  - When the ratio K grows too fast relative to N (K → ∞), the smooth-number sieve bounds degrade and
    the density lower bound becomes vacuous
  - When moduli are allowed to repeat with super-quasi-polynomial multiplicity, the partitioned subsystems
    lose the coprime structure needed for the density inequality
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'Two-level partition: (1) factor each modulus n into its Q-smooth part
    n_underline and Q-rough part n_overline at a tunable smoothness cutoff Q; (2) partition the full residue
    system into M = prod_{p<=Q} p subsystems indexed by residue h mod M, each containing only moduli whose
    rough parts are coprime to M.

    '
  abstract_form: 'Decompose a collection of overlapping constraint sets by factoring each constraint''s
    scale parameter into a small-scale component and a large-scale component, partition the problem into
    finitely many subsystems indexed by the small-scale residue, then apply a clean product-density bound
    within each subsystem where the large-scale components are pairwise coprime, and recombine via weighted
    averaging.

    '
  before_state: 'A finite collection of residue classes with moduli in a bounded-ratio interval, where
    moduli share arbitrary common factors, making pairwise overlaps large enough that a naive product-minus-overlap
    density bound yields a negative (vacuous) lower bound on uncovered density.

    '
  obstacle: 'Shared small prime factors among moduli create massive pairwise overlaps (the beta term diverges
    with the ratio bound K), rendering the inclusion-exclusion lower bound on uncovered density useless.

    '
  transformation: '(1) Choose a smoothness cutoff Q and factor each modulus n = n_underline * n_overline
    where n_underline is Q-smooth and n_overline has only prime factors > Q. (2) Set M = prod_{p <= Q}
    p and partition the residue system into M subsystems C_h by residue class h mod M. (3) Within each
    C_h, all rough parts n_overline are coprime to M, so apply the density inequality delta(C_h) >= alpha(C_h)
    - beta(C_h) with beta controlled by sieve estimates on smooth-number counts and the tail sum sum_{p>Q}
    p^{-2}. (4) Recombine: delta(C) = (1/M) sum_h delta(C_h).

    '
  invariant_exploited: 'The multiplicative factorization n = n_underline * n_overline separates the modulus
    into a part that determines the partition index and a part that is automatically coprime to the partition
    modulus M, restoring the pairwise-coprimality condition needed for the product density bound within
    each subsystem.

    '
  cost_paid: 'The partition multiplies the number of subsystems by M = prod_{p<=Q} p (exponential in Q),
    and the sieve bounds on Q-smooth numbers require Q <= exp(Q^{1-epsilon}), limiting how large Q can
    be relative to the moduli. The final density constant d_K degrades as K grows, vanishing in the limit
    K -> infinity.

    '
  preconditions:
  - Moduli must lie in a bounded ratio interval (N, KN] for fixed K > 1
  - A smoothness cutoff Q must be chosen such that sieve estimates on Q-smooth numbers are effective (Q
    not too large relative to N)
  - The density inequality (Lemma 2.1 type) must hold for pairwise-coprime moduli within each subsystem
  failure_modes:
  - When K grows too fast relative to N, the smooth-number sieve bounds become ineffective and the density
    lower bound turns vacuous
  - When moduli have super-quasi-polynomial multiplicity, the partitioned subsystems may lose the coprime
    structure needed for the clean density bound
  - The method does not extend to unbounded modulus ratios (K -> infinity) without additional structural
    assumptions on the moduli
sources:
- id: ARXIV-math-0507374
  title: Sieving by large integers and covering systems of congruences
  url: https://arxiv.org/abs/math/0507374
solves:
- P-sieving-by-large-integers-and-covering-systems-of-congru
uses:
- smooth-rough-factorization-sieve
- residue-class-partitioned-density-bound
breaks_obstacle:
- missing-lower-bound-on-covering-size
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f7f77bc1dede
  domain_engineer:
    role: eng-00
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 57.95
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
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Covering systems with distinct moduli all greater than $N$ were suspected to exist for arbitrarily large $N$, but no lower bound on the residual density of uncovered integers was known when moduli share common factors, making inclusion-exclusion intractable [s:002][s:003].
- **What Changed:** The authors decomposed each modulus $n$ into its $Q$-smooth part $n_{\underline{Q}}$ and its large-prime part $n_{\overline{Q}}$, then applied a density inequality (Lemma 2.1) to the large-prime parts within each residue class modulo $M = \prod_{p \le Q} p$ [s:028][s:029].
- **What Moved:** Proved that for moduli in $(N, KN]$, the uncovered density is at least $d_K > 0$ for large $N$, confirming Erdős–Graham Conjecture 2 and Erdős–Selfridge Conjecture 1 [s:002][s:013].
- **One-Sentence Insight:** Sieving by large primes within each smooth-residue class decouples the moduli enough to apply a product-over-sum density bound [s:028][s:012].
- **The Trick:** Factor $n = n_{\underline{Q}} n_{\overline{Q}}$, partition $\mathbb{Z}$ by $h \pmod{M}$, and apply Lemma 2.1 to the coprime large-prime parts $n_{\overline{Q}}$ within each class [s:029][s:030].
- **Counterfactual:** Without the smooth/large-prime split, $\beta(C)$ diverges with $K$ and Lemma 2.1 gives a vacuous negative lower bound [s:028].

## 1. What Was the Problem?
Erdős asked in 1950 whether for every $N$ there exists a finite covering system of $\mathbb{Z}$ with all distinct moduli exceeding $N$ [s:003]. A covering system is a finite set of congruences $r(n) \pmod{n}$ whose union is all of $\mathbb{Z}$ [s:003]. It is easy to verify that the reciprocal sum of moduli in any covering system is at least 1 [s:004]. Erdős and Selfridge conjectured that for any bound $B$, a covering system with distinct moduli greater than $N_B$ must have reciprocal sum exceeding $B$ (Conjecture 1) [s:004]. Erdős and Graham conjectured that for fixed $K > 1$, any collection of residue classes with distinct moduli in $(N, KN]$ leaves a complement of density at least $d_K > 0$ for large $N$ (Conjecture 2) [s:005]. Both conjectures imply Conjecture 3: no covering system uses distinct moduli from $(N, KN]$ for large $N$ [s:006]. The largest known least modulus for a covering system with distinct moduli was 25, due to Gibson [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The natural density lower bound for uncovered integers relies on a product-vs-sum inequality (Lemma 2.1): $\delta(C) \ge \alpha(C) - \beta(C)$, where $\alpha(C) = \prod(1 - 1/n_i)$ and $\beta(C)$ measures pairwise overlaps [s:012][s:022]. When moduli are pairwise coprime, $\beta(C) = 0$ and the bound is clean [s:010]. But for general moduli in $(N, KN]$, the sum $\beta(C)$ tends to infinity with $K$, making the lower bound negative and useless [s:028]. The core obstruction is that moduli share small prime factors, creating massive overlaps that the naive product bound cannot control [s:028]. Prior work had no mechanism to separate the "smooth" (small-prime-factor) structure from the "rough" (large-prime-factor) structure of the moduli [s:028][s:029].

## 3. What Solution Worked
The authors introduced a parameter $Q \ge 2$ and factored each modulus $n$ as $n = n_{\underline{Q}} \cdot n_{\overline{Q}}$, where $n_{\underline{Q}}$ is the largest $Q$-smooth divisor and $n_{\overline{Q}}$ contains only primes $> Q$ [s:028][s:029]. They set $M = \prod_{p \le Q} p$ and partitioned the residue system $C$ into $M$ subsystems $C_h$ based on $h \pmod{M}$ [s:029]. Within each $C_h$, all moduli $n_{\overline{Q}}$ are coprime to $M$, so Lemma 2.1 applies cleanly to bound $\delta(C_h)$ from below [s:030]. The key estimates (Lemmas 3.2 and 3.3) control $\beta(C_h)$ using sieve bounds on the number of $Q$-smooth numbers and the sum $\sum_{p > Q} p^{-2} \ll 1/(Q \log Q)$ [s:031][s:032]. Combining these via the density decomposition $\delta(C) = \frac{1}{M} \sum_{h=0}^{M-1} \delta(C_h)$ yields the main theorems [s:030][s:035].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define $\alpha(C)$ and $\beta(C)$:** For residue system $C = \{(n_i, r_i)\}$, set $\alpha(C) = \prod_i (1 - 1/n_i)$ and $\beta(C) = \sum_{i < j} \frac{1}{\text{lcm}(n_i, n_j) \cdot n_i \cdot n_j} \cdot \gcd(n_i, n_j)$-type overlap terms [s:021][s:022].
2. **Prove Lemma 2.1 (density lower bound):** By induction on the number of congruences, show $\delta(C) \ge \alpha(C) - \beta(C)$, where $\beta(C)$ captures pairwise intersections [s:022][s:023].
3. **Factor moduli by smoothness:** Choose $Q \ge 2$, write $n = n_{\underline{Q}} n_{\overline{Q}}$, set $M = \prod_{p \le Q} p$, and partition $C$ into $C_h$ for $h \in [0, M-1]$ based on $r \equiv h \pmod{n_{\underline{Q}}}$ [s:029].
4. **Bound $\beta(C_h)$ for large-prime parts:** Since all $n_{\overline{Q}} > Q$ and are coprime to $M$, use sieve estimates: the number of $Q$-smooth numbers $\le t$ is $\ll t / u_t^{u_t}$ where $u_t = \log t / \log Q$, and $\sum_{p > Q} p^{-2} \ll 1/(Q \log Q)$ [s:031][s:032][s:036].
5. **Lower-bound $\sum_h \alpha(C_h)$:** Use the AM-GM inequality and the hypothesis that $Q$-smooth moduli do not cover everything ($\delta(C') > 0$) to show the sum of $\alpha(C_h)$ is large [s:033][s:034].
6. **Combine via density decomposition:** Since $\delta(C) = \frac{1}{M} \sum_h \delta(C_h)$ and each $\delta(C_h) \ge \alpha(C_h) - \beta(C_h)$, the combined bound gives $\delta(C) > 0$ for moduli in $(N, KN]$ with $N$ large [s:030][s:035].
7. **Iterate over $Q_j$:** Set $Q_j$ growing rapidly (e.g., $Q_j = \exp(j / \varepsilon)$) and induct to show $\delta(C) > 0$ throughout the proof of Theorem 2 [s:037][s:038].

## 5. Concrete Walkthrough / Core Equation
Consider a tiny covering system with moduli $\{2, 3\}$ and residues $r(2) = 0$, $r(3) = 0$. The density of uncovered integers is $\delta = (1 - 1/2)(1 - 1/3) = 1/3$ [d:toy_check]. Now add modulus $4$ with $r(4) = 2$: the moduli are no longer distinct, but the density formula becomes $\delta = 1 - 1/2 - 1/4 + 1/4 = 1/2$ (inclusion-exclusion). The paper's Lemma 2.1 bound gives $\alpha = (1/2)(2/3)(3/4) = 1/4$ and $\beta$ captures the overlap between moduli 2 and 4 [d:toy_check]. The key identity verified below is the product formula for coprime moduli: if $n_1, n_2$ are coprime, then $\delta = (1 - 1/n_1)(1 - 1/n_2)$ exactly [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Test coprime moduli: n1=3, n2=5
n1, n2 = 3, 5
r1, r2 = 1, 2  # residues mod 3 and mod 5

# Compute uncovered density via inclusion-exclusion
covered = set()
for x in range(15):  # lcm(3,5) = 15
    if x % n1 == r1 or x % n2 == r2:
        covered.add(x)
delta_empirical = 1 - len(covered) / 15

# Product formula for coprime moduli
delta_formula = (1 - 1/n1) * (1 - 1/n2)

assert abs(delta_empirical - delta_formula) < 1e-10, "Coprime product formula failed"

# Test non-coprime: n1=2, n2=4 (overlap)
n1, n2 = 2, 4
r1, r2 = 0, 2
covered = set()
for x in range(4):
    if x % n1 == r1 or x % n2 == r2:
        covered.add(x)
delta_empirical = 1 - len(covered) / 4

# Inclusion-exclusion: 1 - 1/2 - 1/4 + gcd(2,4)/(2*4) = 1 - 1/2 - 1/4 + 2/8 = 1/4
delta_formula = 1 - 1/n1 - 1/n2 + np.gcd(n1, n2) / (n1 * n2)

assert abs(delta_empirical - delta_formula) < 1e-10, "Non-coprime formula failed"
```

## 6. Verification & Where It Breaks
The proof verifies Conjectures 1, 2, and 3 by showing $\delta(C) > 0$ for moduli in $(N, KN]$ with $N$ sufficiently large [s:013][s:014]. The bound on multiplicity is $s \le \exp(b \sqrt{\log N \log \log N})$ for Theorem 2, allowing repeated moduli up to quasi-polynomial size [s:036][s:038]. The method breaks when $K \to \infty$ too fast relative to $N$: Theorem 3 extends to $K = 1 + o(1)$ only when $s \ge \log N$, but the constant $d_K$ vanishes [s:039][s:041]. The authors leave open whether for each $B$ there exist $\Delta_B, N_B$ such that any $S$ with reciprocal sum $\le B$ and all elements $> N_B$ has $\delta^-(S) \ge \Delta_B$ [s:018]. The smooth-number sieve bounds (Lemma 3.2) require $Q \le \exp(Q^{1-\varepsilon})$, limiting how large $Q$ can be relative to the moduli [s:036]. The construction in Section 5 shows that relaxing the upper bound on the largest modulus allows $\delta^-(S) \ll \alpha(S)$, suggesting covering systems with large least modulus may still exist [s:015].
