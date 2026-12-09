---
schema_version: '2.1'
id: ARXIV-1209.5807
kind: solved_problem
title: Fundamental Limits of Caching
year: 2014
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: fbb86e960942fb98bfc40c760ae0a39f9d094fb5b300f02830b2b8d7e1485873
raw_observation:
  what_was_getting_in_the_way: Prior caching schemes treated the delivery phase as fixed orthogonal unicast
    or multicast transmissions, so the only gain came from making popular content available locally at
    each user — a gain that vanishes when individual cache sizes are small relative to the library [s:006][s:007].
  what_changed: The authors jointly optimized placement and delivery so that coded multicast opportunities
    are created simultaneously for all possible demand tuples, even when every user requests a different
    file [s:008][s:023].
  what_moved: The delivery-phase rate drops from K(1−M/N) (uncoded) to K(1−M/N)/(1+KM/N) (coded), a multiplicative
    improvement on the order of the number of users, with a cut-set lower bound proving no scheme beats
    this by more than a factor of 12 [s:011][s:003][s:012][s:027][s:028].
one_sentence_insight: Caching gains are not limited to local cache hits; a global caching gain exists
  that depends on aggregate cache size across all users, even without cooperation.
the_trick: Split every file into binomial(K,t) subfiles and place each subfile into the caches of users
  indexed by a specific subset of size t, where t = KM/N. This demand-independent placement guarantees
  that for any set of user requests, there exist groups of t+1 users who each hold a subfile that another
  user in the group is missing. The server then transmits a single XOR of the missing subfiles for each
  such group, simultaneously serving all t+1 users in one transmission.
counterfactual: Without coded placement, the rate reduction is purely additive from local hits — each
  user's cache only helps that user, yielding rate K(1−M/N). With coded placement, the reduction becomes
  multiplicative, scaling with K through the global gain factor 1/(1+KM/N).
enabling_conditions:
- All users share a single bottleneck link so that one broadcast transmission reaches every user simultaneously
- Placement is demand-independent (done during off-peak) but structured so that coded multicast opportunities
  exist for every possible demand tuple
- Cache size M is an integer multiple of subfile granularity, i.e., t = KM/N is a positive integer so
  that binomial subset placement is well-defined
- The number of files N is at least the number of users K, so that distinct-file demands are the generic
  case and natural multicasting does not already solve the problem
problem_structure:
  objects: N files of F bits each stored on a server; K users each with a cache of MF bits; a shared broadcast
    link connecting server to all users; placement functions mapping files to cache contents; encoding
    functions mapping files plus demands to transmitted signals.
  unknown: The optimal memory-rate tradeoff R*(M) — the minimum peak delivery rate as a function of per-user
    cache size M, normalized by file size F, for every possible demand tuple.
  constraints: Placement must be demand-independent (performed before requests are known). Delivery must
    serve every possible demand tuple over a single shared bottleneck link. Each user's cache holds exactly
    MF bits. Each user requests exactly one file.
  objective: Minimize the peak delivery rate R over the shared link, establishing both an achievable upper
    bound (explicit scheme) and a converse lower bound (cut-set argument) on R*(M).
  regime: 'Finite regime with N files, K users, and cache size M ∈ [0, N] (normalized). The key scaling
    is in K: the global gain factor 1/(1+KM/N) grows as K increases, making coded caching most impactful
    in large-user systems.'
  invariants: Each subfile W_{n,T} of size F/binom(K,t) is placed in exactly t caches (those indexed by
    subset T). Every group of t+1 users requesting distinct files has exactly one missing subfile per
    member that the other t members hold, enabling one XOR transmission per group. The total number of
    XOR transmissions is binom(K, t+1), each of size F/binom(K,t).
failed_attempts:
- approach: Fixed orthogonal unicast or multicast delivery with optimized content placement only
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The delivery protocol had no mechanism for coded multicasting, so the only way to reduce
    rate was to make popular content available locally — a local caching gain that vanishes when individual
    cache sizes are small relative to the library. Multiple users requesting different files could not
    benefit from a single shared transmission because the delivery structure was too rigid to create simultaneous
    multicasting opportunities for all possible demand combinations.
  span: s:006
operator_interface:
  requires:
  - A library of N items each of uniform size F, partitionable into binomial(K,t) subfiles
  - K users each with cache capacity M*F, and a shared bottleneck link for delivery
  - Demand-independent placement phase decoupled from delivery phase (two-phase protocol)
  - t = KM/N must be a positive integer (or handled via memory sharing / time-sharing between corner points)
  produces:
  - A delivery rate R_C(M) = K*(1-M/N)/(1+KM/N) achieving both local and global caching gains
  - A factor-12 approximation guarantee to the optimal memory-rate tradeoff R*(M)
  - A combinatorial placement scheme creating coded multicast opportunities for all demand tuples simultaneously
  conflicts_with:
  - Heterogeneous file sizes or heterogeneous user cache capacities (original formulation assumes uniformity)
  - N < K where natural multicast opportunities dominate and the subfile combinatorics must be adjusted
  - M >= N where trivial full caching makes delivery rate zero and the scheme is degenerate
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: coded_multicast_opportunity_synthesis
  abstract_form: 'Decompose each of N items into combinatorially indexed subfiles placed across K caches
    so that, for any demand tuple, groups of t+1 users can each recover a missing subfile from a single
    shared XOR transmission — converting a per-user delivery cost into a per-clique cost and yielding
    a multiplicative (not additive) rate reduction scaling with K.

    '
  before_state: 'A server holds N items accessible to K users via a shared link; each user has a cache
    of M/N fraction of one item. Prior schemes fix the delivery protocol to orthogonal unicast or multicast,
    so the only rate reduction comes from local cache hits (additive gain proportional to M/N), which
    vanishes when M << N.

    '
  obstacle: 'The delivery protocol is structurally rigid: it cannot create simultaneous coded multicast
    opportunities for all possible demand combinations, because placement is designed without knowledge
    of demands and the delivery format has no mechanism for users requesting different items to benefit
    from a single shared transmission.

    '
  transformation: '(1) Split each of N items into C(K,t) subfiles of size F/C(K,t), where t = KM/N. (2)
    Place subfile indexed by subset T into the caches of exactly the users in T (demand-independent).
    (3) In delivery, for any demand tuple, identify cliques of t+1 users each missing a distinct subfile
    that the other t users in the clique already hold; transmit a single XOR of those t+1 missing subfiles.
    (4) Count: C(K,t+1) XOR transmissions each of size F/C(K,t), yielding rate K*(1-M/N)/(1+KM/N).

    '
  invariant_exploited: 'The combinatorial overlap structure of t-element subsets of [K]: any (t+1)-element
    subset contains exactly t+1 distinct t-element subsets, so in any clique of t+1 users requesting distinct
    items, each user holds exactly the t subfiles needed by the other users in the clique to recover their
    own missing subfile via a single XOR — an algebraic identity of subset lattices enabling simultaneous
    multicasting for all demand tuples.

    '
  cost_paid: 'Placement complexity scales as C(K,t) subfiles per item (combinatorial explosion in K and
    t); the scheme requires exact integer t = KM/N or memory sharing between corner points; the cut-set
    lower bound is within a factor of 12 but not tight in general, leaving a residual optimality gap.

    '
  preconditions:
  - All N items have uniform size F (homogeneous item sizes)
  - All K users have uniform cache capacity MF (homogeneous cache sizes)
  - N >= K (more items than users, so no trivial full-multicast shortcut)
  - Two-phase protocol with demand-independent placement and demand-dependent delivery
  - Shared bottleneck link with broadcast capability (all users receive the same transmission)
  failure_modes:
  - When M >= N, caches hold full items and delivery rate is trivially zero; the coded scheme degenerates
  - When N < K, natural multicast opportunities (multiple users requesting the same item) dominate and
    the subfile combinatorics must be restructured
  - When file sizes or cache capacities are heterogeneous, the uniform subfile partitioning does not apply
    without modification
  - The cut-set lower bound is not tight for small K (e.g., K=2), so the factor-12 guarantee is loose
    in some regimes
  - The scheme assumes all demands are realized simultaneously; sequential or adaptive delivery could
    outperform the worst-case rate
sources:
- id: ARXIV-1209.5807
  title: Fundamental Limits of Caching
  url: https://doi.org/10.1109/tit.2014.2306938
solves:
- P-fundamental-limits-of-caching
uses:
- combinatorial-subfile-partitioning
- xor-multicast-coding
- demand-independent-placement-design
breaks_obstacle:
- rigid-orthogonal-delivery-protocol
- local-cache-hit-only-gain
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 0b3caeebe07e
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 60.69
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Prior caching schemes treated the delivery phase as fixed orthogonal unicast or multicast transmissions, so the only gain came from making popular content available locally at each user — a gain that vanishes when individual cache sizes are small relative to the library [s:006][s:007].
- **What Changed:** The authors jointly optimized placement and delivery so that coded multicast opportunities are created simultaneously for *all possible demand tuples*, even when every user requests a different file [s:008][s:023].
- **What Moved:** The delivery-phase rate drops from $K(1-M/N)$ (uncoded) to $K\frac{1-M/N}{1+KM/N}$ (coded), a multiplicative improvement on the order of the number of users [s:011][s:003].
- **One-Sentence Insight:** Caching gains are not limited to local cache hits; a *global* caching gain exists that depends on the aggregate cache size across all users, even without cooperation [s:002][s:023].
- **The Trick:** Split every file into subfiles placed so that any subset of users requesting different files can each recover their missing subfiles via a single XOR-coded multicast transmission [s:033][s:034].
- **Counterfactual:** Without coded placement, the rate reduction is purely additive from local hits; with it, the reduction is multiplicative, scaling with $K$ [s:011][s:024].

## 1. What Was the Problem?
A server holds $N$ files of $F$ bits each and serves $K$ users, each with a cache of $MF$ bits, through a shared bottleneck link [s:009][s:010]. During off-peak hours the caches are filled (placement phase); during peak hours each user requests one file and the server must broadcast over the shared link (delivery phase) [s:005][s:016]. The goal is to minimize the *peak rate* $R$ — the load normalized by file size — over the shared link, for every possible demand tuple $(d_1,\dots,d_K)$ [s:017]. The fundamental question is the memory-rate tradeoff $R^\star(M)$: the minimum delivery rate as a function of cache size [s:017]. Conventional systems achieve $R = K(1 - M/N)$, where the factor $K$ is the no-cache rate and $(1-M/N)$ is the local caching gain from having a fraction of each file stored locally [s:011][s:019]. This local gain is only significant when $M$ is on the order of $N$; for small caches it is negligible [s:007][s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work fixed the delivery phase to simple orthogonal unicast or multicast transmissions and then optimized only the content placement [s:006]. Under that constraint, the only way to reduce rate is to make popular content available locally so that cache hits serve requests directly — the *local caching gain* [s:007]. This approach cannot exploit the fact that multiple users requesting *different* files could still benefit from a single shared transmission, because the delivery protocol has no mechanism for coded multicasting [s:006][s:008]. The bottleneck is structural: placement is designed without knowledge of demands, yet the delivery protocol is too rigid to create simultaneous multicasting opportunities for all possible demand combinations [s:008][s:023]. No prior formulation isolated the two distinct gains (local vs. global) or established fundamental limits on the memory-rate tradeoff [s:003][s:010].

## 3. What Solution Worked
The authors introduce a **coded caching scheme** with two phases [s:003][s:010]. In the **placement phase**, each file is split into $\binom{K}{t}$ subfiles (where $t = KM/N$), and each subfile is placed into the caches of the users indexed by a specific subset of size $t$ [s:041]. This placement is demand-independent but carefully structured so that, for *any* set of user requests, there exist groups of $t+1$ users who each hold a subfile that another user in the group is missing [s:023][s:035]. In the **delivery phase**, for each such group the server transmits a single XOR of the missing subfiles, which simultaneously serves all $t+1$ users in the group [s:034][s:042]. The achievable rate is $R_C(M) = K\frac{1-M/N}{1+KM/N}$, which captures both the local gain $(1-M/N)$ and the new global gain $1/(1+KM/N)$ [s:011][s:022][s:023]. A cut-set lower bound shows no scheme can beat $R_C(M)$ by more than a factor of 12 for any $N$, $K$, $M$ [s:012][s:027][s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Formalize the two-phase model.** Define placement functions $\phi_{k,n}$ mapping files to cache content $Z_k$, and $N^K$ encoding functions mapping files plus demands to a shared-link signal $X_{(d_1,\dots,d_K)}$ of $RF$ bits [s:016][s:020].
2. **Identify the two gains.** The local gain $(1-M/N)$ comes from each user holding a fraction $M/N$ of every file; the global gain $1/(1+KM/N)$ comes from coded multicasting opportunities created by the placement [s:011][s:022][s:023].
3. **Design placement via subfile combinatorics.** Split each file into $\binom{K}{t}$ subfiles of size $F/\binom{K}{t}$, where $t = KM/N$. Place subfile $W_{n,\mathcal{T}}$ into cache $Z_k$ for every user $k \in \mathcal{T}$, where $\mathcal{T}$ ranges over all $t$-element subsets of $[K]$ [s:041].
4. **Exploit XOR multicasting in delivery.** For any demand tuple, group users into cliques of size $t+1$. Each clique of $t+1$ users requesting distinct files can be served by a single XOR transmission of their missing subfiles — each user already holds the other $t$ subfiles in the XOR [s:033][s:034][s:042].
5. **Count transmissions.** The number of distinct XOR transmissions needed is $\binom{K}{t+1}$, each of size $F/\binom{K}{t}$, yielding total rate $R = \binom{K}{t+1} \cdot \frac{1}{\binom{K}{t}} = \frac{K-t}{t+1} = K\frac{1-M/N}{1+KM/N}$ [s:021][s:022].
6. **Prove the lower bound via cut-set.** Two cuts — one separating the server signal plus caches from the users, another separating all signals except one user's perspective — yield $R^\star(M) \geq \max\!\left(K(1-M/N),\; K\frac{1-M/N}{1+KM/N}\right)$ divided by constants, establishing the factor-12 gap [s:027][s:037][s:038].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider the simplest non-trivial case: $N=2$ files ($A$, $B$), $K=2$ users, $M=1$ (each cache holds one file's worth). Split each file into two subfiles: $A=(A_1,A_2)$, $B=(B_1,B_2)$. Place $Z_1=(A_1,B_1)$ and $Z_2=(A_2,B_2)$ [s:033]. If user 1 requests $A$ and user 2 requests $B$, user 1 needs $A_2$ (held by user 2) and user 2 needs $B_1$ (held by user 1). The server sends $A_2 \oplus B_1$ — a single transmission of size $F/2$ — and both users recover their missing subfile [s:034]. The rate is $R = 1/2$, matching $K\frac{1-M/N}{1+KM/N} = 2\cdot\frac{1-1/2}{1+2\cdot1/2} = 2\cdot\frac{1/2}{2} = 1/2$ [s:032].

```python
# [d:toy_check]
import numpy as np

# N=2 files, K=2 users, M=1 => t = KM/N = 1
N, K, M = 2, 2, 1
t = int(K * M / N)  # t = 1

# Achievable rate formula: R_C(M) = K * (1 - M/N) / (1 + K*M/N)
R_coded = K * (1 - M / N) / (1 + K * M / N)

# Uncoded rate: R_uncoded = K * (1 - M/N)
R_uncoded = K * (1 - M / N)

# Verify coded rate matches the XOR example: R = 1/2
assert np.isclose(R_coded, 0.5), f"Expected 0.5, got {R_coded}"

# Verify uncoded rate: R = 1 (worse by factor 2)
assert np.isclose(R_uncoded, 1.0), f"Expected 1.0, got {R_uncoded}"

# Verify XOR logic: user1 has A1, user2 has B1 (and A2, B2 respectively)
# Server sends A2 XOR B1; user1 recovers A2 = (A2 XOR B1) XOR B1
A2, B1 = np.array([1, 0, 1, 1]), np.array([0, 1, 1, 0])
signal = np.bitwise_xor(A2, B1)
assert np.array_equal(np.bitwise_xor(signal, B1), A2), "User1 recovery failed"
assert np.array_equal(np.bitwise_xor(signal, A2), B1), "User2 recovery failed"
```

## 6. Verification & Where It Breaks
The upper bound $R_C(M)$ is verified by explicit construction of placement and delivery schemes at corner points $M \in \{0, N/K, 2N/K, \dots, N\}$, with memory sharing (time-sharing between corner points) filling in the convex envelope [s:021][s:036]. The lower bound from the cut-set argument is proven for all $M \in [0,N]$ [s:027][s:037]. The ratio $R_C(M)/R^\star(M) \leq 12$ holds universally, though numerical simulations suggest the actual gap is much smaller [s:028]. The scheme breaks down or requires modification when: (1) $M$ is very large ($M \geq N$), where trivial full caching makes delivery rate zero [s:031]; (2) $N < K$, where natural multicasting opportunities already exist and the analysis must account for the $\max$ of local and natural multicast gains [s:026]; (3) files have unequal sizes or users have heterogeneous cache sizes, which the original formulation does not cover [s:010]. The cut-set bound is not tight in general — for $N=K=2$ the exact tradeoff is strictly better than the cut-set lower bound, as shown by an additional non-cut-set argument [s:038][s:039].
