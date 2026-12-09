---
schema_version: '2.1'
id: ARXIV-2001.03192
kind: solved_problem
title: Secure multiparty computations in floating-point arithmetic
year: 2020
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 96cfa858c7fdc339ec0483ca68d747e0cb90a2035eb920c5b201079c0d1f45fd
one_sentence_insight: Privacy-preserving secure multiparty computation for machine
  learning is achievable using only standard IEEE double-precision floating-point
  arithmetic with carefully controlled information leakage.
the_trick: Secret data is masked by adding large uniformly random noise matrices whose
  magnitude γ is tuned so that the information leakage (bounded by β/γ bits per Theorem
  1) stays strictly below the precision floor imposed by floating-point roundoff error
  (roughly 10⁻⁵). This reframes leakage from a failure mode into a controllable parameter
  that can be balanced against numerical precision, enabling all arithmetic to run
  on commodity CPUs and GPUs without specialized integer-modular hardware.
counterfactual: Without the controlled-leakage design, alternative methods based on
  integer modular arithmetic would require difficult specialized optimizations to
  attain comparable performance on commodity CPUs and GPUs. Perfect zero-leakage cryptography
  would also demand impractical overhead, since any practical floating-point computation
  inevitably leaks some information through numerical precision.
enabling_conditions:
- Additive secret sharing with uniformly random masks whose scale γ is a tunable privacy-precision
  dial
- Beaver's multiplication protocol using precomputed random masks stored on disk,
  requiring only two all-reduce rounds
- Rigorous information-theoretic leakage bounds (Theorems 1–3) proving leakage stays
  below the roundoff floor
- Data-processing inequality guaranteeing deterministic post-processing adds no extra
  leakage
- Chebyshev series and Newton iterations to approximate nonlinear functions using
  only additions and multiplications
- Honest-but-curious threat model where parties follow the protocol but may observe
  intermediate values
problem_structure:
  objects: Secret data matrices X shared additively among n parties as masked shares;
    uniformly random noise matrices Y, P, Q, T of scale γ; precomputed masked products
    PR − T stored on disk; polynomial and Chebyshev approximations of nonlinear functions.
  unknown: The maximum information leakage (in bits) about a secret X observable by
    any subset of parties during a secure computation protocol, and the optimal noise
    scale γ that keeps leakage below the floating-point roundoff floor.
  constraints: '[''All arithmetic must use standard IEEE double-precision floating-point
    operations (addition, multiplication only)'', ''Parties are honest-but-curious—they
    follow the protocol but may try to infer secrets from observations'', ''No collusion
    among all parties; any proper subset must remain unable to reconstruct the secret'',
    ''Leakage must be bounded information-theoretically, not just computationally'',
    ''Nonlinear functions must be expressible via additions and multiplications (polynomial/rational
    approximation)'']'
  objective: Prove that information leakage per operation is at most β/γ bits (Theorem
    1), composes subadditively (Theorem 2), and totals at most 5/γ + 1/γ² for the
    full Beaver squaring protocol (Theorem 3), while keeping roundoff error below
    the leakage threshold.
  regime: Finite-precision floating-point regime with IEEE double precision (ε ≈ 10⁻¹⁶);
    noise scale γ chosen around 10⁵ so that leakage ≈ 10⁻⁵ bits sits just above the
    roundoff floor; two-party and multi-party honest-but-curious settings with matrix-valued
    secrets.
  invariants: The sum of all additive shares always reconstructs the original secret;
    the noise scale γ is fixed across all operations in a protocol run; deterministic
    post-processing cannot increase mutual information about the secret (data-processing
    inequality); leakage bounds are subadditive across sequential masking operations.
failed_attempts:
- approach: Integer modular arithmetic-based secure multiparty computation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior schemes built on integer modular arithmetic cannot leverage
    the highly optimized floating-point units in modern CPUs and GPUs, requiring difficult
    specialized optimizations to attain performance on par with standard floating-point
    arithmetic on commodity hardware.
  span: s:003
- approach: Perfect zero-leakage cryptographic privacy as a hard constraint
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior approaches treated any information leakage as a failure mode
    rather than a controllable parameter, demanding perfect privacy with zero leakage,
    which is incompatible with any practical computation that inevitably leaks information
    through numerical precision.
  span: s:002
operator_interface:
  requires:
  - Secret values bounded in magnitude (|X| <= beta) so that uniform masking noise
    scale gamma can be calibrated
  - Arithmetic domain closed under IEEE double-precision floating-point (addition,
    multiplication, and polynomial-approximable nonlinearities)
  - Honest-but-curious adversary model (parties follow protocol but observe intermediate
    values)
  - Precomputed random multiplication triples available on disk or in memory for Beaver
    protocol
  produces:
  - Correct arithmetic results (addition, multiplication, polynomial-approximated
    nonlinear functions) on masked shares
  - Provable information-leakage bound of O(beta/gamma) bits per masked observation,
    with subadditivity across compositions
  - Perfect privacy at a specified finite precision (leakage below roundoff floor)
  conflicts_with:
  - Malicious adversaries who deviate from the protocol (no robustness guarantee)
  - Full collusion of all parties (shares combine to reveal secrets)
  - Requirements for exact arithmetic beyond double-precision roundoff tolerance
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Replace exact secret values with uniformly randomized additive shares
    in a standard floating-point arithmetic domain, calibrating the noise magnitude
    so that information leakage provably stays below the precision floor imposed by
    roundoff error, thereby converting a zero-leakage impossibility into a controllable
    privacy-accuracy tradeoff.

    '
  before_state: 'A secret value X that must be processed collaboratively by multiple
    parties, each holding only a masked share, with a requirement that no individual
    party learns X beyond a specified bound, while computations must run on commodity
    floating-point hardware.

    '
  obstacle: 'Perfect cryptographic privacy (zero information leakage) is unattainable
    in any practical finite-precision computation; prior approaches using integer
    modular arithmetic cannot exploit highly optimized floating-point hardware, and
    prior approaches treating leakage as a failure mode rather than a tunable parameter
    cannot achieve efficient performance.

    '
  transformation: '(1) Mask each secret X by adding a large uniform random noise Y
    ~ Uniform[-gamma, gamma], distributing additive shares so no single party holds
    X. (2) Perform all arithmetic (addition, multiplication via precomputed random
    triples, nonlinear functions via polynomial/Newton approximations) entirely in
    IEEE double-precision floating-point on the masked shares. (3) Calibrate gamma
    so that the proven leakage bound beta/gamma bits falls below the roundoff-error
    floor (~10^{-5}), achieving "perfect privacy at a given precision."

    '
  invariant_exploited: 'The data-processing inequality: deterministic post-processing
    (polynomial iterations, gradient computations) of masked values leaks no additional
    information beyond the individual masking steps, so leakage bounds compose subadditively
    across arbitrary computation depth.

    '
  cost_paid: 'Increased roundoff error proportional to ~6*gamma^2*epsilon for squaring
    operations; precomputed random multiplication triples must be stored on disk;
    nonlinear functions require polynomial approximation (Chebyshev series, Newton
    iterations) rather than exact evaluation; the privacy-accuracy tradeoff means
    gamma cannot be arbitrarily large without degrading output precision.

    '
  preconditions:
  - Secret magnitudes are bounded (|X| <= beta) to enable gamma calibration
  - Arithmetic operations are expressible as compositions of addition, multiplication,
    and polynomial-approximable nonlinearities
  - Adversary model is honest-but-curious (protocol followed, observations passive)
  - Commodity hardware with IEEE double-precision floating-point units is available
  failure_modes:
  - All parties collude to combine shares, fully exposing secrets (no collusion resistance)
  - A party deviates from the protocol (no malicious-security guarantee)
  - gamma set too large causes roundoff error to exceed acceptable accuracy bounds
  - Secret magnitudes unbounded or unknown prevent proper gamma calibration
  - Nonlinear functions outside the polynomial-approximable class cannot be securely
    evaluated
sources:
- id: ARXIV-2001.03192
  title: Secure multiparty computations in floating-point arithmetic
  url: https://arxiv.org/abs/2001.03192
solves:
- P-secure-multiparty-computations-in-floating-point-arithme
uses:
- additive-secret-sharing
- beaver-triplication-precomputation
- uniform-random-masking
- chebyshev-polynomial-approximation
- newton-iteration-for-nonlinearities
breaks_obstacle:
- integer-modular-arithmetic-cannot-leverage-commodity-hardware
- zero-leakage-impossible-under-any-practical-computation
depends_on: []
combines_with:
- ARXIV-2010.05867
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 57.0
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
    exec_on: eng-17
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
- **One-Sentence Insight:** Privacy-preserving secure multiparty computations for machine learning are possible using solely standard IEEE double-precision floating-point arithmetic, with information leakage carefully controlled to be less than the loss of accuracy due to roundoff error [s:001].
- **The Trick:** Mask secret data by adding large uniformly random noise matrices, then perform all arithmetic in floating-point; the noise magnitude $\gamma$ is chosen so that information leakage ($\le \beta/\gamma$ bits) stays below the precision floor imposed by floating-point roundoff ($\sim 10^{-5}$) [s:003].
- **Counterfactual:** Without this controlled-leakage design, alternative methods based on integer modular arithmetic would require difficult specialized optimizations to attain comparable performance on commodity CPUs and GPUs [s:003].

## 1. What Was the Problem?
Passwords and long account numbers dominate security measures not because they are the most secure, but because they are the most conveniently implemented [s:002]. The challenge is to enable multiple parties to collaboratively process sensitive data—such as training machine-learning models—without any individual party learning the underlying data [s:001]. Each party receives only a masked "share" of the data, and the true value can only be reconstructed if all parties conspire together [s:008]. The system must operate under the honest-but-curious threat model, where parties follow the protocol correctly but may try to glean information from what they observe [s:004]. The solution must run efficiently on existing commodity hardware, including both CPUs and GPUs [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior secure multiparty computation schemes were largely based on integer modular arithmetic, which requires difficult specialized optimizations to attain performance on par with standard floating-point arithmetic on commodity hardware [s:003]. These integer-based schemes cannot easily leverage the highly optimized floating-point units present in modern CPUs and GPUs [s:003]. The fundamental tension is that perfect cryptographic privacy demands zero information leakage, but any practical computation inevitably leaks some information through numerical precision [s:002]. Prior approaches treated this leakage as a failure mode rather than a controllable parameter that could be balanced against roundoff error to achieve what the paper terms "perfect privacy at a specified finite precision" [s:002].

## 3. What Solution Worked
The solution uses additive sharing: a secret $X$ is hidden by a random mask $Y$, with one party holding $X - Y$ and the other holding $Y$ [s:009]. Addition is trivial—parties sum their shares independently [s:009]. Multiplication uses Beaver's protocol, where precomputed random masks $P$ and $R$ are stored on disk, and two rounds of communication (all-reduce) suffice to compute $UX$ [s:010]. The key insight is that the noise scale $\gamma$ controls a tradeoff: larger $\gamma$ means less information leakage ($\le \beta/\gamma$ bits per Theorem 1) but also larger roundoff error ($\sim 6\gamma^2 \cdot \epsilon$ for squaring) [s:013]. By choosing $\gamma$ so that leakage stays below the roundoff floor, one achieves "perfect privacy at a given precision" [s:003]. Nonlinear functions like $\tanh$, logistic, and $\exp$ are approximated via Chebyshev series and Newton iterations using only additions and multiplications [s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Distribute shares:** For secret $X$, generate $n$ i.i.d. uniform random matrices $Y_1, \ldots, Y_n$ and distribute permuted additive shares $X + Y_1 - Y_2,\; Y_2 - Y_3,\; \ldots,\; Y_n - Y_1$ to $n$ parties [s:015].
2. **Add locally:** Parties sum their shares to compute $(U-V)+(X-Y)$ and $V+Y$, recovering $U+X$ when all shares are combined [s:009].
3. **Multiply via Beaver protocol:** Precompute masked products $PR - T$ on disk; exchange $U-P$ and $X-R$ via all-reduce; combine locally to recover $UX$ without revealing $U$ or $X$ [s:010][s:012].
4. **Bound leakage:** Theorem 1 proves that observing $X+Y$ leaks at most $\beta/\gamma$ bits when $|X| \le \beta$ and $Y \sim \text{Uniform}[-\gamma, \gamma]$ [s:022]. Theorem 2 (subadditivity) shows that multiple maskings leak at most the sum of individual leakages [s:024].
5. **Bound full protocol leakage:** Theorem 3 proves that all observations in the Beaver squaring protocol leak at most $5/\gamma + 1/\gamma^2$ bits about $X$ [s:027].
6. **Compose nonlinear functions:** Deterministic post-processing (polynomial iterations) causes no additional leakage beyond the individual maskings, by the data-processing inequality [s:029].
7. **Approximate nonlinearities:** Use Newton iterations for $\text{sgn}$, $1/x$, $1/\sqrt{x}$, and ReLU; Chebyshev series for $\tanh$, logistic, and probit; scaling-and-squaring for $\exp$ [s:030][s:031].

## 5. Concrete Walkthrough / Core Equation
Consider a toy Beaver squaring protocol with two parties, secret $X = 3$, and masking parameters $\gamma = 100$ [d:toy_check]. Party 1 holds $X - Y$ and $P - Q$; Party 2 holds $Y$, $Q$, and $T$. The protocol recovers $X^2$ by summing shares across both parties. The information leakage bound is $5/\gamma + 1/\gamma^2 = 5/100 + 1/10000 = 0.0501$ bits [s:027].

```python
# [d:toy_check]
import numpy as np

np.random.seed(42)
gamma = 100.0
X = 3.0  # secret scalar

# Generate random masks (Party 1 and Party 2 shares)
Y = np.random.uniform(-gamma, gamma)
P = np.random.uniform(-gamma, gamma)
Q = np.random.uniform(-gamma, gamma)
T = np.random.uniform(-gamma**2, gamma**2)

# Beaver squaring protocol (Table 2)
# Party 1 shares: X-Y, P-Q, P^2-T, (X-Y)-(P-Q), X-P, (P^2-T)+2(P-Q)(X-P)+(X-P)^2/2
# Party 2 shares: Y, Q, T, Y-Q, X-P, T+2Q(X-P)+(X-P)^2/2

# Line 6 sum across both parties should recover X^2
party1_line6 = (P**2 - T) + 2*(P - Q)*(X - P) + (X - P)**2 / 2
party2_line6 = T + 2*Q*(X - P) + (X - P)**2 / 2
recovered = party1_line6 + party2_line6

# Verify recovery of X^2
assert abs(recovered - X**2) < 1e-10, f"Expected {X**2}, got {recovered}"

# Verify leakage bound: 5/gamma + 1/gamma^2
leakage_bound = 5.0/gamma + 1.0/gamma**2
assert leakage_bound < 0.06, f"Leakage bound {leakage_bound} exceeds expected"
print(f"Recovered X^2 = {recovered}, leakage bound = {leakage_bound:.4f} bits")
```

## 6. Verification & Where It Breaks
The leakage bounds are rigorously proven: Theorem 1 gives $\beta/\gamma$ bits for simple additive masking [s:022], Theorem 2 gives subadditivity across multiple maskings [s:024], and Theorem 3 gives $5/\gamma + 1/\gamma^2$ bits for the full Beaver squaring protocol [s:027]. The data-processing inequality guarantees that any deterministic post-processing (polynomial iterations, gradient computations) leaks no additional information beyond these individual bounds [s:029]. However, the scheme provides **no guarantees** about what leaks when all parties collude to reveal the final results—if all shares are combined, the secrets are fully exposed [s:005]. The scheme assumes the honest-but-curious model; it offers no protection against parties who deviate from the protocol [s:004]. The precision-privacy tradeoff means that at $\gamma = 10^5$, roundoff error reaches about $10^{-5}$, setting the floor below which privacy is "perfect" but accuracy degrades [s:003].
