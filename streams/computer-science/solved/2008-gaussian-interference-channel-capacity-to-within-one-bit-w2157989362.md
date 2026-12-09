---
schema_version: '2.1'
id: W2157989362
kind: solved_problem
title: Gaussian Interference Channel Capacity to Within One Bit
year: 2008
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 56fc657ebcc572c8d373605a340fa3028285358969c0e6f043157c5a7967c365
raw_observation:
  what_was_getting_in_the_way: The two-user Gaussian interference channel capacity had been open for thirty
    years; the best known achievable region (Han-Kobayashi) was extremely complicated to characterize,
    and it was unknown how tight the existing outer bounds actually were [s:001].
  what_changed: The authors showed that existing outer bounds could be arbitrarily loose in certain parameter
    ranges, and derived a new outer bound by giving each receiver only a partial genie signal — a noisy
    combination of the interfering signal and its own noise — rather than the full interfering codeword
    [s:013].
  what_moved: A simplified Han-Kobayashi scheme was proven to achieve within one bit of capacity for all
    channel parameters, and the generalized degrees of freedom were characterized exactly in the high-SNR
    limit [s:003][s:016][s:022].
one_sentence_insight: By carefully calibrating how much side information the genie provides — just enough
  to prevent full decoding of the interferer — the gap between upper and lower bounds collapses to at
  most one bit.
the_trick: Split each user's message into a private part (decoded only by the intended receiver) and a
  common part (decoded by both receivers via a multiple-access-channel approach), then set the private-message
  power so that the interference it causes at the other receiver sits exactly at the Gaussian noise floor.
  On the outer-bound side, give each receiver a deliberately noisy and incomplete genie signal — a mixture
  of the interfering codeword and noise — so the genie cannot fully decode the interferer, preventing
  the bound from becoming arbitrarily loose.
counterfactual: Without the new partial genie, the old genie-aided bound (giving receiver 1 the full interfering
  signal) was arbitrarily loose in regime B₂ (INR < 1), making it impossible to certify the one-bit gap
  [s:012]. Without the private/common message split, the Han-Kobayashi scheme remained too complex to
  analyze cleanly and could not be pinned to a concrete rate expression [s:001][s:007].
enabling_conditions:
- Each user splits its message into private and common parts with Gaussian codebooks, and private power
  is set so private interference equals the noise floor (INR_p = 1).
- The genie signal given to each receiver is a noisy mixture (interfering signal plus noise) rather than
  the full interfering codeword, preventing full decoding of the interferer.
- The gap analysis is split into two regimes (INR >= 1 and INR < 1), each handled by a different bounding
  technique.
problem_structure:
  objects: Two transmitter-receiver pairs sharing a wireless medium, each transmitter sending a signal
    subject to a power constraint, each receiver observing a superposition of its own signal, the interfering
    signal, and additive white Gaussian noise.
  unknown: The exact capacity region — the set of all simultaneously achievable rate pairs (R₁, R₂) —
    or at minimum a characterization within a constant gap of one bit.
  constraints: Each transmitter has a fixed power budget P_i; noise is i.i.d. Gaussian; the channel gains
    h_ij are fixed and known; the two users must communicate simultaneously over the same time-frequency
    resources.
  objective: Prove that the gap between the best achievable rate region and the best outer bound is at
    most one bit per user for all channel parameters, and characterize the generalized degrees of freedom
    in the high-SNR limit.
  regime: All finite SNR and INR values for the one-bit gap result; the high-SNR asymptotic regime (SNR,
    INR → ∞ with α = log(INR)/log(SNR) fixed) for the generalized degrees of freedom characterization.
  invariants: The one-bit gap is uniform — it does not grow with SNR or INR; the private-power-to-noise-floor
    calibration (INR_p = 1) is the optimal operating point that balances interference decoding against
    noise-limited private decoding.
failed_attempts:
- approach: 'Full genie-aided outer bound: give receiver 1 the complete interfering signal x₂ so it can
    fully cancel interference, reducing the channel to a one-sided interference channel.'
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The genie gave too much information — it let receiver 1 fully decode the interfering
    message, which overestimated the channel's true capability. This produced an upper bound that was
    within one bit in regime B₁ (INR ≥ 1) but became arbitrarily loose in regime B₂ (INR < 1), making
    it impossible to certify a uniform gap [s:012].
  span: s:012
- approach: Han-Kobayashi achievable scheme in its original general form with arbitrary input distributions
    and time-sharing between multiple strategies.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The original Han-Kobayashi scheme was so complicated — involving arbitrary input distributions
    and time-sharing between multiple strategies — that its performance was extremely hard to pin down
    precisely, preventing a clean comparison with any outer bound [s:001][s:007].
  span: s:001
- approach: Orthogonalizing users via time or frequency division, or treating interference as pure noise.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Orthogonalizing users wastes degrees of freedom by not exploiting simultaneous transmission,
    while treating interference as pure noise ignores the fact that interference carries information with
    exploitable structure — both strategies are suboptimal across the full parameter range [s:002].
  span: s:002
operator_interface:
  requires:
  - A system with two or more coupled agents whose mutual interference is unknown in degree
  - A known noise-floor level at each receiver to calibrate partial side information
  - Ability to split each agent's signal into a decodable-by-all part and a decodable-by-one part
  produces:
  - A tight upper bound on the achievable rate region within a constant gap of the best known lower bound
  - A simplified coding scheme whose performance is analytically tractable for all parameter regimes
  conflicts_with:
  - Regimes where the interference structure is non-Gaussian or non-additive, breaking the entropy-maximizing
    property used in the bound derivation
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Calibrate the amount of side information provided by a genie to be exactly partial —
    a noisy mixture of the interfering signal and noise — so that the genie-aided outer bound is tight
    enough to certify a constant gap to the best achievable scheme.

    '
  before_state: 'Two coupled subsystems with mutual interference; a genie provides full side information
    of one subsystem''s signal to the other, yielding an outer bound that is arbitrarily loose in certain
    parameter regimes.

    '
  obstacle: 'The existing genie-aided outer bound gives too much information (full decoding of the interfering
    signal), overestimating the system''s true capability and producing an unbounded gap to the best known
    achievable rate in one parameter regime.

    '
  transformation: 'Replace the full genie signal with a calibrated partial genie signal — a noisy combination
    of the interfering signal and the receiver''s own noise — that is insufficient for full decoding but
    sufficient to tighten the entropy-based outer bound. Simultaneously simplify the achievable scheme
    by splitting each user''s message into private and common parts with power calibrated so that private
    interference sits at the noise floor.

    '
  invariant_exploited: 'The Gaussian entropy-maximizing property: among all distributions with a given
    covariance, Gaussian maximizes differential entropy, allowing closed-form bounding of the genie-aided
    mutual information terms.

    '
  cost_paid: 'The gap between the new upper bound and the simplified achievable rate is at most one bit
    (a constant independent of SNR and INR), but is not zero — the exact capacity remains unresolved.
    The simplified Han-Kobayashi scheme sacrifices some achievable rate compared to the full Han-Kobayashi
    region.

    '
  preconditions:
  - Additive Gaussian noise at each receiver
  - Known or estimable noise-floor level at each receiver for genie calibration
  - Ability to decompose each transmitter's signal into a common part (decodable by all receivers) and
    a private part (decodable by one receiver)
  - Power-splitting constraint P_private + P_common = P_total
  failure_modes:
  - If the noise is non-Gaussian, the entropy-maximizing property fails and the closed-form bound no longer
    holds
  - If the genie signal is calibrated too generously (full side information), the bound reverts to the
    old loose form
  - If the genie signal is calibrated too sparingly (no side information), the bound becomes trivially
    loose
  - The constant one-bit gap does not vanish in all parameter regimes, so exact capacity remains unknown
sources:
- id: W2157989362
  title: Gaussian Interference Channel Capacity to Within One Bit
  url: https://doi.org/10.1109/tit.2008.2006447
solves:
- P-gaussian-interference-channel-capacity-to-within-one-bit
uses:
- partial-genie-side-information
- message-splitting-private-common-decomposition
breaks_obstacle:
- loose-genie-aided-outer-bound
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: eb249143d93d
  domain_engineer:
    role: eng-01
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 62.6
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-14
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The capacity of the two-user Gaussian interference channel had been open for thirty years, the best known achievable region (Han-Kobayashi) was very complicated to characterize, and it was not known how tight the existing outer bounds actually were [s:001].
- **What Changed:** The authors showed that existing outer bounds could be arbitrarily loose in some parameter ranges, and derived a new outer bound by giving each receiver only a partial genie signal — a noisy mixture of the interfering signal and its own noise — rather than the full interfering codeword [s:013].
- **What Moved:** A simplified Han-Kobayashi type scheme was proven to achieve to within a single bit the capacity for all values of the channel parameters, and the scheme is asymptotically optimal at certain high-SNR regimes [s:001][s:003].
- **One-Sentence Insight:** By carefully calibrating how much side information the genie provides — just enough so that neither receiver can completely decode the interfering message — the gap between upper and lower bounds collapses to at most one bit [s:013][s:016].
- **The Trick:** Split each user's message into a private part and a common part, then set the power of the private information so that it is received at the level of the Gaussian noise at the other receiver, making the private interference small compared to impairments already present [s:003][s:007].
- **Counterfactual:** Without the new genie-aided bound, the old genie-aided bound (giving receiver 1 the full interfering signal $x_2$) was arbitrarily loose in parameter range $B_2$, making it impossible to certify the one-bit gap across all parameters [s:012].

## 1. What Was the Problem?

The two-user Gaussian interference channel is the basic information-theoretic model for two point-to-point links with additive white Gaussian noise that interfere with each other, and the question is what is the best performance achievable without making any a priori assumptions on how the common resource is shared [s:002]. Each transmitter sends a signal $x_i \in \mathbb{C}$ subject to a power constraint $P_i$, and receiver $i$ observes $y_i = h_{ii}x_i + h_{ji}x_j + z_i$ with Gaussian noise $z_i$, so the capacity region is the closure of the set of all simultaneously achievable rate pairs $(R_1, R_2)$ [s:005][s:006]. Two naive strategies were known to be suboptimal: orthogonalizing the links entails an a priori loss of degrees of freedom in both links no matter how weak the potential interference is, while treating interference as noise ignores the fact that interference actually carries information and has structure that can potentially be exploited [s:002]. The problem is particularly relevant in the high-SNR regime, which is the interference-limited scenario where achievable rates are high and grow unbounded as the noise level goes to zero, while the low-SNR regime is less interesting since each link is primarily noise-limited [s:003]. The best known achievable region was due to Han-Kobayashi but its characterization was very complicated, and it was also not known how tight the existing outer bounds were [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The existing outer bounds all relied, in one way or another, on giving side information to receiver 1 so that it could eventually cancel the interfering signal, which amounts to giving too much information to the genie [s:012]. Concretely, the genie-aided channel where a genie provides $x_2$ to receiver 1 is equivalent to a one-sided interference channel, whose sum-rate capacity yields the bound $R_{UB} = \frac{1}{2}\log(1+\text{SNR}) + \frac{1}{2}\log\frac{1+\text{SNR}}{1+\text{INR}}$ [s:010][s:011]. Comparing this bound with the rate obtained from the simple Han-Kobayashi scheme, the gap is at most one bit in parameter range $B_1$ (where $\text{INR} \geq 1$), but in parameter range $B_2$ the gap between the upper bound and the achievable rate can be arbitrarily large [s:012]. That large gap could have been due to a very suboptimal scheme, a loose upper bound, or both — and it turned out to be due to the looseness of the upper bound, since even the better bounds presented in prior work have the same worst-case 1-bit/s/Hz gap in $B_1$ and are arbitrarily loose in $B_2$ [s:012]. Meanwhile, the general Han-Kobayashi scheme allows generating codebooks using arbitrary input distributions and time sharing between multiple strategies, which makes its characterization very complicated [s:001][s:007]. The bottleneck was therefore twofold: the outer bound was too loose in one regime, and the achievable scheme was too complex to analyze cleanly [s:012][s:007].

## 3. What Solution Worked

The authors made two moves. First, they simplified the Han-Kobayashi scheme to a concrete version: for a given block length $n$, user $i$ chooses a private message from codebook $C_{i,n}^u$ and a common message from codebook $C_{i,n}^w$, with power constraints $P_u + P_w = P$, and transmits $x_i = c_i^u + c_i^w$ using i.i.d. Gaussian codebooks [s:007]. The private codewords are meant to be decoded by receiver $i$, while the common codewords must be decoded by both receivers, so the achievable rates correspond to the intersection of the capacity regions of the two multiple-access channels $\text{MAC}_1$ and $\text{MAC}_2$ formed by the virtual users, with the other user's private signal treated as noise [s:007][s:008]. The key feature is that the power of the private information of each user is set such that it is received at the level of the Gaussian noise at the other receiver, i.e. $\text{INR}_p = |h_c|^2 P_u / N_0 = 1$ [s:003][s:007]. Second, they derived a new tighter sum-rate upper bound by giving each receiver a partial genie: receiver 1 gets $s_1 = h_{12}x_1 + z_2$ and receiver 2 gets $s_2 = h_{21}x_2 + z_1$, information that does not allow either receiver to completely decode the message of the interfering transmitter [s:013]. This yields Theorem 1, $R_1 + R_2 \leq \log\frac{1+\text{INR}_1+\text{SNR}_1}{1+\text{INR}_2} + \log\frac{1+\text{INR}_2+\text{SNR}_2}{1+\text{INR}_1}$, which in the symmetric case gives $R_{UB}^{\text{new}} = \log\frac{1+\text{INR}+\text{SNR}}{1+\text{INR}}$ [s:013][s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Model the channel.** Two users transmit $x_1, x_2$ subject to $E[|x_i|^2] \leq P_i$, and receiver $i$ observes $y_i = h_{ii}x_i + h_{ji}x_j + z_i$ with Gaussian noise, with codewords satisfying the average power constraint over block length $n$ [s:005][s:006].
2. **Split each message into private and common parts.** User $i$ transmits $x_i = c_i^u + c_i^w$ with $|C_{i,n}^u|\cdot|C_{i,n}^w| = 2^{nR_i}$ and $P_u + P_w = P$, generated using i.i.d. Gaussian random variables with the appropriate variances [s:007].
3. **Set private power to the noise level.** Choose $P_u$ so that $\text{INR}_p = |h_c|^2 P_u / N_0 = 1$, so the interference caused by the private information has a small effect on the other link compared to the impairments already caused by noise [s:003][s:007].
4. **Decode via intersecting MAC regions.** At each receiver, decode the common messages of both users while treating the other user's private signal as noise; the achievable rates are the intersection of the $\text{MAC}_1$ and $\text{MAC}_2$ capacity regions, and the symmetric rate is the min of the two symmetric-rate expressions $R_{HK_1}$ and $R_{HK_2}$ [s:008][s:009].
5. **Build the new genie-aided channel.** Define $s_1 = h_{12}x_1 + z_2$ and $s_2 = h_{21}x_2 + z_1$ and give $s_1$ to receiver 1 and $s_2$ to receiver 2; since the genie-aided channel's capacity region is an outer bound, bounding it bounds the true sum rate [s:013].
6. **Bound the genie-aided sum rate by entropy.** Expand $n(R_1+R_2) \leq I(x_1^n; y_1^n, s_1^n) + I(x_2^n; y_2^n, s_2^n) + n\epsilon_n$ into differential entropies, cancel terms, and obtain $n(R_1+R_2) \leq \sum_{i=1}^n [h(y_{1i}|s_{1i}) + h(y_{2i}|s_{2i}) - h(z_{1i}) - h(z_{2i})] + n\epsilon_n$, then apply the Gaussian entropy-maximizing property and Jensen's inequality to reach the closed form [s:014].
7. **Verify the one-bit gap.** For $\text{INR} \geq 1$, direct algebra on $R_{UB} - R_{HK_1}$ gives $\frac{1}{2}\log\frac{1+\text{SNR}}{2\text{INR}+\text{SNR}} + 1 \leq 1$ bit; for $\text{INR} < 1$, set $\text{INR}_p = \text{INR}$ and use the single-user capacity as the upper bound, giving $\log(1+\text{SNR}) - \log\frac{1+\text{SNR}}{1+\text{INR}} \leq \log 2 \leq 1$ [s:012][s:016].
8. **Explain the tightness.** The gap decomposes into $\Delta_1$ (fixing $\text{INR}_p$ and changing the channel) and $\Delta_2$ (raising $\text{INR}_p$ to $\text{INR}$ in the genie-aided channel); the genie's role is to compensate for the harm interference produces on the other link by giving a boost in the own rate in the direct link [s:016][s:017].
9. **Characterize generalized degrees of freedom.** With $\alpha = \log\text{INR}/\log\text{SNR}$, the symmetric capacity is asymptotically tight in five regimes, and the new bound gives $R_{UB}^{\text{new}}/C_{\text{awgn}} \approx \max\{\alpha, 1-\alpha\}$ [s:015][s:018][s:022].

## 5. Concrete Walkthrough / Core Equation

Let's verify the one-bit gap inequality from equation (14) of the paper. In parameter range $B_1$ (where $\text{INR} \geq 1$), the authors show $R_{UB} - R_{HK_1} \leq 1$ by bounding $\frac{1}{2}\log\frac{1+\text{SNR}}{2\text{INR}+\text{SNR}} + 1 \leq 1$, which holds because $\frac{1+\text{SNR}}{2\text{INR}+\text{SNR}} \leq 1$ whenever $\text{INR} \geq 1$ [s:012]. We also verify the new upper bound formula from equation (19), $R_{UB}^{\text{new}} = \log\frac{1+\text{INR}+\text{SNR}}{1+\text{INR}}$, and its asymptotic ratio $\max\{\alpha, 1-\alpha\}$ from equation (20) [s:015]. Finally we check the regime-1 gap expression $\log\left(1 + \frac{\text{INR}^2}{\text{SNR}}\right)$ from equation (30), which vanishes as $\text{SNR} \to \infty$ [s:020].

```python
# [d:toy_check]
import numpy as np

# (1) One-bit gap inequality, eq. (14): needs (1+SNR)/(2*INR+SNR) <= 1 for INR >= 1
for SNR in [10, 100, 1000]:
    for INR in [1, 2, 5, 10]:
        assert INR >= 1
        assert (1 + SNR) / (2 * INR + SNR) <= 1.0

# (2) New upper bound, eq. (19): R_UB_new = log2((1+INR+SNR)/(1+INR))
SNR, INR = 100, 10
R_UB_new = np.log2((1 + INR + SNR) / (1 + INR))
alpha = np.log(INR) / np.log(SNR)
assert abs(R_UB_new - np.log2(SNR) * max(alpha, 1 - alpha)) < 0.5  # eq. (20) approx

# (3) Regime-1 gap, eq. (30): log2(1 + INR^2/SNR) -> 0 as SNR -> infinity
for SNR in [1e6, 1e8, 1e10]:
    INR_val = 10  # fixed alpha < 1/2 regime
    gap = np.log2(1 + INR_val**2 / SNR)
    assert gap < 0.01

# (4) INR < 1 gap, eq. (22): log(1+SNR) - log((1+SNR)/(1+INR)) <= log(2) = 1 bit
for SNR in [1, 10, 1000]:
    for INR in [0.1, 0.5, 0.9]:
        assert INR < 1
        gap = np.log2(1 + SNR) - np.log2((1 + SNR) / (1 + INR))
        assert gap <= 1.0

print("All checks passed.")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The one-bit gap result is verified for all parameter ranges: for $\text{INR} \geq 1$ via the new genie-aided bound of Theorem 1, and for $\text{INR} < 1$ by setting $\text{INR}_p = \text{INR}$ and using the single-user capacity as a symmetric rate upper bound [s:016]. The generalized degrees of freedom characterization is asymptotically tight in the sense that the difference between $C_{\text{sym}}$ and the approximation goes to zero as $\text{SNR}, \text{INR} \to \infty$ with $\alpha$ fixed, for $0 < \alpha < 1/2$, $1/2 < \alpha < 2/3$, and $\alpha > 1$ [s:022]. In regime 1 ($0 < \alpha < 1/2$) the interference is very weak and treating interference as noise is optimal, since the gap $\log(1 + \text{INR}^2/\text{SNR})$ implies $C_{\text{sym}} - R \to 0$ [s:019][s:020]. In regimes 2 and 3 the interference is not very weak and decoding it partially can significantly improve performance, and interestingly the capacity is not monotonically decreasing with INR in the weak interference regime [s:019]. The result does not give the exact capacity region — it gives capacity to within a single bit, which is a constant gap independent of SNR and INR [s:001][s:016]. The scheme is asymptotically optimal only at certain high-SNR regimes, and the very strong interference regime ($\text{INR} \geq \text{SNR}^2 + \text{SNR}$) was already known, with $C_{\text{sym}} = \log(1+\text{SNR}) \approx \log(\text{SNR})$ [s:003][s:018]. The authors also show the one-bit result extends from the symmetric channel to the whole capacity region of the general two-user Gaussian interference channel, not necessarily symmetric [s:022].
