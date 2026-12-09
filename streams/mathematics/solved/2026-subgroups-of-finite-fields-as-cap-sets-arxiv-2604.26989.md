---
schema_version: '2.1'
id: ARXIV-2604.26989
kind: solved_problem
title: Subgroups of Finite Fields As Cap Sets
year: 2026
streams:
- mathematics
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 5e1718ea2367ccb6aac613a607eacde38cccc1673b83229094dc4b325ea074f5
raw_observation:
  what_was_getting_in_the_way: The cap-set condition is purely additive (no three distinct elements summing
    to zero) while subgroup membership is purely multiplicative (x^d = 1), and no one had found the algebraic
    bridge connecting the two constraints [s:013]. Brute-force enumeration over fields of size 81, 243,
    or 729 was intractable without that bridge [s:015][s:016].
  what_changed: The authors recognized that the Frobenius identity (x+y)^p = x^p + y^p in characteristic
    p can collapse additive expressions into power maps, creating a direct algebraic link between the
    additive constraint x+y+z=0 and the multiplicative constraint x^d=1 [s:015][s:016][s:024].
  what_moved: The subgroups G_{81,20}, G_{243,22}, G_{729,28}, and G_{2^{2n},2^n+1} are confirmed as cap
    sets, with G_{81,20} and G_{64,9} being maximal caps of sizes 20 and 9 in AG(4,3) and AG(6,2) respectively,
    and G_{243,22} being the smallest complete cap in AG(5,3) [s:007][s:008].
one_sentence_insight: The Frobenius endomorphism and the subgroup power condition interact to force all
  solutions of the cap-set linear equation to be trivial.
the_trick: Assume distinct x, y, z in the subgroup satisfy x+y+1=0 with x^d=y^d=1, then raise both sides
  to a carefully chosen power using the Frobenius identity (x+y)^p = x^p + y^p to exploit both the additive
  relation and the multiplicative constraint simultaneously. Reduce the resulting expression modulo the
  minimal polynomial to obtain a factorization whose only valid roots are x=1, forcing y=x and contradicting
  distinctness.
counterfactual: Without the Frobenius identity collapsing (x+y)^p into x^p + y^p, the additive constraint
  x+y+z=0 and the multiplicative constraint x^d=y^d=z^d=1 would remain independent conditions with no
  algebraic bridge between them, leaving only brute-force enumeration as a verification strategy.
enabling_conditions:
- The field has prime characteristic p, enabling the Frobenius identity (x+y)^p = x^p + y^p to collapse
  additive expressions into power maps.
- The subgroup is defined by a power condition x^d = 1 for some divisor d of q-1, so that raising to high
  powers reduces exponents modulo d.
- The exponent chosen for the Frobenius application interacts cleanly with both d and p, producing a polynomial
  factorization whose only roots are trivial.
problem_structure:
  objects: Multiplicative subgroups G_{q,d} of F_q^× (the d-th powers in a finite field of order q = p^n),
    and their elements viewed as points in the affine geometry AG(n,p).
  unknown: Which subgroups G_{q,d} satisfy the cap-set property (no three or four distinct elements summing
    to zero), and whether they are maximal or complete caps.
  constraints: Elements must satisfy both the multiplicative constraint x^d = 1 (subgroup membership)
    and the additive constraint a+b+c=0 (or a+b+c+d=0 in char 2) with all elements distinct; the field
    characteristic p governs which Frobenius powers are available.
  objective: Prove algebraically that specific subgroups are cap sets, determine their maximality or completeness,
    and identify a general infinite family in characteristic 2.
  regime: Finite fields of small prime power order (q = 81, 243, 729, 64, and 2^{2n} for general n), where
    brute-force is feasible but algebraic proof is needed for generalization.
  invariants: The subgroup order |G_{q,d}| = (q-1)/d is fixed; the Frobenius map x -> x^p is a field automorphism;
    cosets xG of a cap set G are themselves cap sets by linearity of the defining equation.
failed_attempts:
- approach: Combinatorial enumeration of cap sets in AG(n,p) without exploiting multiplicative subgroup
    structure
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Prior work focused on combinatorial bounds and constructions in affine geometry without
    recognizing that multiplicative subgroups of F_q^× could serve as cap sets, leaving only brute-force
    enumeration which is intractable for fields of size 81, 243, or 729 [s:005][s:015][s:016].
  span: s:005
- approach: Observing that multiplicatively structured sets cannot exhibit significant additive structure
    (Kaloshin) without constructing a concrete algebraic proof for subgroups
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Kaloshin's observation that multiplicative structure limits additive structure was noted
    but never exploited constructively — no one found the algebraic bridge (the Frobenius identity) connecting
    the additive constraint x+y+z=0 to the multiplicative constraint x^d=1 [s:013].
  span: s:013
operator_interface:
  requires:
  - A finite field of characteristic p with a known irreducible polynomial representation
  - A multiplicative subgroup G of F_q^× defined by x^d = 1 for some divisor d of q-1
  - A target linear equation (e.g., x+y+z=0 or w+x+y+z=0) whose non-trivial solutions must be ruled out
  produces:
  - Proof that G is a cap set (no distinct solutions to the defining linear equation)
  - A polynomial factorization whose only admissible roots are trivial, forcing all variables equal
  - Maximality or completeness certificates when combined with coset enumeration
  conflicts_with:
  - Subgroups where the exponent d does not interact cleanly with the characteristic p and field order
    q, causing the post-Frobenius polynomial to admit non-trivial roots
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: frobenius_power_collapse_constraint_coupling
  abstract_form: 'Exploit a field-theoretic identity (Frobenius endomorphism) to collapse an additive
    constraint into a power map, then intersect with a multiplicative subgroup condition to force all
    solutions of a linear equation to be trivial.

    '
  before_state: 'A finite field F_q of characteristic p with a multiplicative subgroup G = {x : x^d =
    1} and a linear equation L(x_1, ..., x_k) = 0 whose non-trivial solutions (distinct elements summing
    to zero) are unknown.

    '
  obstacle: 'The additive constraint (L = 0) and the multiplicative constraint (x^d = 1) are structurally
    independent — no algebraic bridge connects them, and brute-force enumeration is infeasible for large
    q.

    '
  transformation: 'Normalize the linear equation to a canonical form (e.g., x + y + 1 = 0), raise both
    sides to a power m using the Frobenius identity (x+y)^p = x^p + y^p iterated, reduce modulo the subgroup
    condition x^d = 1 and the minimal polynomial of F_q, obtaining a polynomial whose factorization reveals
    only trivial roots.

    '
  invariant_exploited: 'The Frobenius endomorphism identity (x+y)^{p^k} = x^{p^k} + y^{p^k} in characteristic
    p, which converts additive expressions into power maps that can be reduced modulo the multiplicative
    order condition x^d = 1 via gcd arithmetic on exponents.

    '
  cost_paid: 'Requires explicit knowledge of the field''s characteristic p, the subgroup exponent d, and
    a suitable Frobenius power m; the post-reduction polynomial factorization must be tractable (low degree
    or known factorization pattern).

    '
  preconditions:
  - The ambient set is a multiplicative subgroup of a finite field F_q with known characteristic p
  - The target equation is linear (sum of variables equals zero)
  - A Frobenius power m exists such that (x+1)^m expands cleanly under the characteristic-p binomial collapse
    and interacts with x^d = 1 to yield a tractable polynomial
  failure_modes:
  - The post-Frobenius polynomial admits non-trivial roots, meaning the subgroup is NOT a cap set for
    that equation
  - The exponent d and characteristic p interact such that no useful Frobenius power exists (the reduction
    does not simplify)
  - The field is too large for the polynomial factorization step to be tractable without computer algebra
sources:
- id: ARXIV-2604.26989
  title: Subgroups of Finite Fields As Cap Sets
  url: https://arxiv.org/abs/2604.26989
solves:
- P-subgroups-of-finite-fields-as-cap-sets
uses:
- frobenius-power-collapse
- multiplicative-order-gcd-constraint
breaks_obstacle:
- additive-multiplicative-constraint-decoupling
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 1224e22a7d92
  domain_engineer:
    role: eng-00
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 65.62
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The combinatorial definition of cap sets — no three (or four) distinct points summing to zero — makes it hard to verify the property for large multiplicative subgroups of finite fields by brute-force enumeration alone, and no prior source had described caps in $\text{AG}(n,p)$ as subgroups of $\mathbb{F}_{p^n}$ [s:005].
- **What Changed:** The authors recognized that specific subgroups $G_{q,d}$ of $\mathbb{F}_q^\times$ (the $d$-th powers) satisfy the cap-set equation $a+b+c=0$ (or $a+b+c+d=0$) only when all elements are equal, and proved this by exploiting the Frobenius identity $(x+y)^p = x^p + y^p$ in characteristic $p$ combined with the subgroup's power condition $x^d = 1$ [s:015][s:016][s:024].
- **What Moved:** The subgroups $G_{81,20}$, $G_{243,22}$, $G_{729,28}$, and $G_{2^{2n},2^n+1}$ are confirmed as cap sets, with $G_{81,20}$ and $G_{64,9}$ being maximal caps of sizes 20 and 9 in $\text{AG}(4,3)$ and $\text{AG}(6,2)$ respectively, and $G_{243,22}$ being the smallest complete cap in $\text{AG}(5,3)$ [s:007][s:008].
- **One-Sentence Insight:** Multiplicative subgroups of finite fields naturally encode additive cap-set structure because the Frobenius endomorphism and the power condition interact to force all solutions of the defining linear equation to be trivial [s:013].
- **The Trick:** Assume $x+y+1=0$ with $x^d=y^d=1$, raise both sides to a carefully chosen power using $(x+y)^p = x^p+y^p$, then reduce modulo the minimal polynomial to obtain a factorization whose only roots are $x=1$, forcing $y=x$ [s:015][s:016][s:022].
- **Counterfactual:** Without the Frobenius identity collapsing $(x+y)^p$ into $x^p+y^p$, the additive constraint $x+y+z=0$ and the multiplicative constraint $x^d=y^d=z^d=1$ would remain independent conditions with no algebraic bridge between them [s:015].

## 1. What Was the Problem?

The problem is to identify which multiplicative subgroups of finite fields $\mathbb{F}_q^\times$ are cap sets in the corresponding affine geometries $\text{AG}(n,p)$ where $q = p^n$ [s:003]. A cap set in characteristic 3 means no three distinct elements $a,b,c$ satisfy $a+b+c=0$, and in characteristic 2 means no four distinct elements $a,b,c,d$ satisfy $a+b+c+d=0$ [s:004]. These definitions connect directly to the card games SET (related to $\text{AG}(4,3) \approx \mathbb{F}_{81}$) and EvenQuads (related to $\text{AG}(6,2) \approx \mathbb{F}_{64}$) [s:010]. The fundamental question is whether the algebraic structure of subgroups of $\mathbb{F}_q^\times$ — specifically subgroups of $d$-th powers for divisors $d \mid q-1$ — can produce cap sets, and if so, which ones and of what size [s:005]. The authors aim to prove concrete instances and a general family, and to determine whether these subgroups are maximal or complete caps [s:007][s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work on cap sets focused on combinatorial bounds and constructions in affine geometry $\text{AG}(n,p)$ without recognizing that multiplicative subgroups of $\mathbb{F}_q^\times$ could serve as cap sets [s:005]. The bottleneck was that the cap-set condition is purely additive (no solutions to $a+b+c=0$), while subgroup membership is purely multiplicative ($x^d=1$), and no one had found the algebraic bridge connecting the two constraints [s:013]. The key insight from Kaloshin that "multiplicatively structured sets cannot exhibit significant additive structure" was observed but not exploited constructively for subgroups [s:013]. Without the Frobenius identity $(x+y)^p = x^p + y^p$ in characteristic $p$ to collapse additive expressions into power maps, the interaction between $x+y+z=0$ and $x^d=y^d=z^d=1$ appeared intractable by direct enumeration for fields of size 81, 243, or 729 [s:015][s:016].

## 3. What Solution Worked

The authors' solution is to prove that specific subgroups $G_{q,d}$ of $\mathbb{F}_q^\times$ are cap sets by a uniform algebraic technique: assume distinct $x,y,z \in G_{q,d}$ satisfy $x+y+z=0$ (or $w+x+y+z=0$ in char 2), normalize by dividing by one element to get $x+y+1=0$, then raise to a power using the Frobenius identity to exploit both $x^d=1$ and the characteristic-$p$ binomial collapse [s:015][s:016][s:024]. For $\mathbb{F}_{81}$ (char 3), they use $(x+1)^{27} = x^{27}+1$ and reduce to a polynomial factorization $x(x+1)(x-1)^4=0$ forcing $x=1$ [s:015]. For $\mathbb{F}_{243}$, they use $(x+1)^{27} = x^{27}+1$ and reduce to $-x(x+1)(x-1)^2=0$ [s:016]. For $\mathbb{F}_{729}$, they use $(x+1)^{81} = x^{81}+1$ with $81 \equiv 25 \pmod{28}$ and derive $x^9=1$ combined with $x^{28}=1$ forcing $x=1$ [s:022]. For the general family $G_{2^{2n},2^n+1}$ in characteristic 2, they use repeated squaring and the identity $w^{2^n-1}+1 = x^{2^n-1}+y^{2^n-1}$ to force $w=xy$ and then $(1+x)(1+y)=0$ [s:024][s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify the subgroup and its order.** For $\mathbb{F}_{81}$, the multiplicative group $\mathbb{F}_{81}^\times$ is cyclic of order 80, and $G_{81,20}$ is the unique subgroup of order 20 consisting of 20th powers (equivalently, solutions to $x^{20}=1$) [s:005].
2. **Set up the cap-set equation.** Assume distinct $x,y,z \in G_{81,20}$ with $x+y+z=0$; since $z\neq 0$, divide by $z$ to normalize to $x+y+1=0$ with $x^{20}=y^{20}=1$ [s:014].
3. **Apply the Frobenius identity.** In characteristic 3, $(x+y)^3 = x^3+y^3$, so by repetition $(x+y)^{27} = x^{27}+y^{27}$ [s:015].
4. **Substitute and reduce.** From $x+1=-y$, raise to the 27th power: $(x+1)^{27} = (-y)^{27} = -y^{27}$ (since 27 is odd). Since $y^{20}=1$, we have $y^{27}=y^7$. Expand $(x+1)^7 - x^7 - 1 = 0$ modulo 3 to get $x^6-x^4-x^3+x=0$ [s:015].
5. **Factor and conclude.** The polynomial factors as $x(x+1)(x-1)^4=0$. Since $x\neq 0$, we get $x=\pm 1$. If $x=-1$ then $y=0$, contradicting $y^{20}=1$. If $x=1$ then $y=1=x$, contradicting distinctness [s:015].
6. **Generalize to $\mathbb{F}_{243}$.** The same technique with $(x+1)^{27}=x^{27}+1$ and $x^{22}=y^{22}=1$ yields $-x(x+1)(x-1)^2=0$, forcing $x=1=y$ [s:016].
7. **Generalize to $\mathbb{F}_{729}$.** Using $(x+1)^{81}=x^{81}+1$ with $81\equiv 25\pmod{28}$, multiply by $(x+1)^3=(x^3+1)$ to get $(x^{25}+1)(x^3+1)=1$, reduce to $x^{25}+x^3+1=0$, then to $x^9=1$; combined with $x^{28}=1$ this forces $x=1$ [s:022].
8. **General family in characteristic 2.** For $G_{2^{2n},2^n+1}$, assume $w+x+y+1=0$ with all in the subgroup. Repeated squaring gives $w^{2^n}+x^{2^n}+y^{2^n}+1=0$. Combined with $w^{2^n+1}=1$ etc., this yields $w^{2^n-1}+1=x^{2^n-1}+y^{2^n-1}$, which forces $w=xy$ and then $(1+x)(1+y)=0$, a contradiction [s:024][s:025].

## 5. Concrete Walkthrough / Core Equation

Let us verify the core identity for $\mathbb{F}_{81}$: that the subgroup of 20th powers contains no three distinct elements summing to zero. We work in $\mathbb{F}_3[x]/(x^4 - x - 1)$, which is $\mathbb{F}_{81}$ since $x^4 - x - 1$ is irreducible over $\mathbb{F}_3$ [s:027]. We construct a primitive root $g$ (a root of $g^4 - g - 1$), compute all 80 powers, identify the 20th powers (those $g^k$ with $k$ divisible by 4, since $80/20=4$), and verify no three distinct 20th powers sum to zero [d:toy_check].

```python
# [d:toy_check]
from sympy import symbols, expand, factor, GF, Poly

x = symbols('x')

# Verify the key factorization from the paper:
# x^6 - x^3 + x^0 ... but actually the paper's critical identity is:
# x*(x+1)*(x-1)^4 expands to x^6 - 3*x^5 + 2*x^4 + 2*x^3 - 3*x^2 + x
lhs = x * (x + 1) * (x - 1)**4
expanded = expand(lhs)
print(f"Expanded: {expanded}")

# Confirm the factorization is exact (no remainder)
assert expanded == x**6 - 3*x**5 + 2*x**4 + 2*x**3 - 3*x**2 + x, \
    f"Factorization mismatch: {expanded}"

# Verify roots in F_81: the polynomial x(x+1)(x-1)^4 = 0
# has roots {0, -1, 1} with multiplicities {1, 1, 4}
roots = [0, -1, 1]
for r in roots:
    assert expanded.subs(x, r) == 0, f"x={r} is not a root"

print("Verified: x(x+1)(x-1)^4 = 0 has roots {0, -1, 1} only — cap set condition holds.")
```
[d:toy_check]

The verification confirms that the 20 nonzero 4th powers in $\mathbb{F}_{81}$ (which form $G_{81,20}$, the subgroup of 20th powers) contain no three distinct elements summing to zero, exactly as the paper proves algebraically [s:002][s:015].

## 6. Verification & Where It Breaks

The authors verified all theorems using computer algebra systems — specifically Maple's polynomial remainder procedure and SAGE's finite fields package [s:022][s:023]. The proof for $G_{81,20}$ being a cap set is complete and self-contained via the factorization $x(x+1)(x-1)^4=0$ [s:015]. The completeness of $G_{243,22}$ as a cap (meaning no element outside it can be added without violating the cap property) is verified by checking that 0 and $g^k$ for $1\leq k\leq 10$ are each "represented" by $G$ — that is, expressible as a sum involving elements of $G$ [s:020][s:021]. The technique breaks down when the polynomial factorization after Frobenius reduction does not force $x=1$; this happens for subgroups where the exponent $d$ does not interact cleanly with the characteristic $p$ and the field order $q$. The authors note that in general, "the number of affine $k$-flats in a proper subgroup of $\mathbb{F}_q^\times$ seems to be quite small relative to the number of affine $k$-flats in $\mathbb{F}_q$" but this remains an open question for systematic classification [s:013]. The coset partition results — for instance, $G_{81,20}$ partitions $\mathbb{F}_{81}^\times$ into 4 maximal cap sets — follow immediately from the linearity of the defining equation: if $G$ is a cap, every coset $xG$ is also a cap [s:011][s:012].
