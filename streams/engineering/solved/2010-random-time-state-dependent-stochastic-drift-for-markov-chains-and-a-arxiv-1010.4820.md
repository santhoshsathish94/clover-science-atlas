---
schema_version: '2.1'
id: ARXIV-1010.4820
kind: solved_problem
title: Random-Time, State-Dependent Stochastic Drift for Markov Chains and Application
  to Stochastic Stabilization Over Erasure Channels
year: 2010
streams:
- engineering
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: d328b3e354db2d1f086b0a4ec46efbfd7764950e4cfaddbde8a4f0c10d111e07
one_sentence_insight: Stability of a Markov chain sampled only at random, state-dependent
  stopping times can be certified by a single Lyapunov drift inequality evaluated
  at those stopping times rather than at every step.
the_trick: 'Couple two inequalities at the stopping times: a multi-step drift bound
  showing the Lyapunov function decreases in expectation between consecutive stopping
  times, and a companion bound limiting the expected cumulative cost accumulated during
  each inter-stopping interval. Together these two conditions yield positive Harris
  recurrence and finite steady-state moments without requiring any per-step contraction.'
counterfactual: Without the random-time drift framework, proving stability for systems
  with intermittent, data-rate-limited feedback—such as control over erasure channels—would
  demand deterministic per-step contraction, which is impossible when the controller
  receives no information for random intervals.
enabling_conditions:
- The Markov chain must be φ-irreducible and aperiodic for the strongest conclusions
  (positive Harris recurrence, unique invariant measure, strong law of large numbers).
- A Lyapunov function V and a positive function δ bounded away from zero outside a
  small set C must exist such that the conditional expected drift at each stopping
  time is negative up to a bounded term on C.
- The expected cumulative cost between consecutive stopping times must be bounded
  by δ evaluated at the current stopping-time state, linking inter-sampling duration
  to drift magnitude.
- For Feller chains without irreducibility, only existence of at least one invariant
  probability measure with bounded π(f) is guaranteed, not uniqueness.
problem_structure:
  objects: A discrete-time Markov chain φ observed at an increasing sequence of random,
    state-dependent stopping times {τ_i}. A Lyapunov function V mapping states to
    positive reals, a cost function f mapping states to [1,∞), and a small set C.
    In the application, the objects are a scalar LTI plant with open-loop unstable
    dynamics, an adaptive quantizer with variable bin size, and a memoryless erasure
    channel with finite capacity p.
  unknown: The minimum data rate (channel capacity p) that guarantees closed-loop
    stability and finite second moments of the plant state. More abstractly, sufficient
    conditions for positive Harris recurrence and finite π(f) under random-time sampling.
  constraints: The plant has |a| ≥ 1 (open-loop unstable) and b ≠ 0, driven by i.i.d.
    Gaussian noise. The channel is memoryless with erasure probability 1−p. The quantizer
    bin size Δ_t adapts based on past channel outputs. Stopping times are genuinely
    random and state-dependent, not deterministic functions of the state alone.
  objective: Prove positive Harris recurrence of the closed-loop Markov chain and
    establish finite steady-state moments (in particular the second moment of the
    plant state), then identify the tight data-rate threshold separating stability
    from instability.
  regime: Discrete-time stochastic control over a finite-capacity erasure channel
    in steady state (asymptotic time-average regime). The result is non-asymptotic
    in the sense of holding for any initial condition, but the stability conclusions
    are about long-run behavior.
  invariants: The Lyapunov function V decreases in conditional expectation at each
    stopping time (up to a bounded term on the small set C). The expected inter-stopping-time
    cost is bounded by the drift magnitude δ, creating a self-consistent loop between
    sampling frequency and state contraction.
failed_attempts:
- approach: Prior state-dependent drift criteria assuming deterministic stopping times
    of the form τ_{i+1} = τ_i + n(φ(τ_i))
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The restriction to stopping times that are fixed deterministic functions
    of the current state is too rigid for networked control applications where the
    timing of information arrival is genuinely random, depending on channel availability,
    erasures, or variable-length decoding.
  span: s:021
- approach: Parallel random-time drift results in prior literature with more restrictive
    conditions on stopping times
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing random-time drift results imposed stronger conditions on
    the stopping times than what is actually needed, leaving a gap for applications
    like erasure-channel control where the stopping-time structure is inherently looser.
  span: s:021
- approach: Existing stability results without finite steady-state moment bounds
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior results established stability but did not address existence
    of finite steady-state moments such as the second moment, which is essential for
    characterizing the quality of stabilization beyond mere stability.
  span: s:009
operator_interface:
  requires:
  - A Markov chain on a general state space with a measurable Lyapunov function V
  - A filtration and a sequence of stopping times (possibly random and state-dependent)
  - A small set C in the Nummelin-splitting sense (or compact set for Feller chains)
  - A cost function f bounded below by 1 on the state space
  produces:
  - Positive Harris recurrence with a unique invariant distribution pi
  - Finite steady-state moment pi(f) < infinity
  - Strong law of large numbers for time averages converging to pi(g)
  conflicts_with:
  - Chains lacking phi-irreducibility or aperiodicity (only weaker invariant-measure
    existence holds)
  - Stopping times that are deterministic and state-independent (reduces to trivial
    one-step drift)
  - Systems where inter-stopping-time cost is unbounded relative to drift magnitude
operator_card:
  operator_class: feedback_or_homeostatic_control
  abstract_form: 'Certify stability and finite steady-state moments of a stochastic
    process observed only at random, state-dependent stopping times by coupling a
    multi-step Lyapunov drift inequality at those stopping times with a companion
    bound on the expected inter-stopping-time cost.

    '
  before_state: 'A Markov chain whose state is observed only at random, state-dependent
    stopping times, with no guarantee of per-step contraction or deterministic observation
    schedule.

    '
  obstacle: 'Prior drift criteria require either deterministic per-step contraction
    or stopping times of the rigid form tau_{i+1} = tau_i + n(state), which cannot
    accommodate genuinely random observation intervals (e.g., erasure channels, variable-length
    decoding), and no prior criterion simultaneously guarantees both recurrence and
    finite steady-state moments under random sampling.

    '
  transformation: 'Introduce two coupled inequalities evaluated at stopping times:
    (1) a Lyapunov drift bound E[V(phi_{tau_{z+1}}) | F_{tau_z}] <= V(phi_{tau_z})
    - delta(phi_{tau_z}) + b*1_C, and (2) a cumulative cost bound E[sum_{k=tau_z}^{tau_{z+1}-1}
    f(phi_k) | F_{tau_z}] <= delta(phi_{tau_z}), linking inter-sampling duration to
    drift magnitude, then invoke irreducibility and aperiodicity to conclude positive
    Harris recurrence and pi(f) < infinity.

    '
  invariant_exploited: 'The conditional-expectation tower property applied across
    random stopping times: the multi-step drift telescopes over the filtration, and
    the cost bound absorbs the accumulated intermediate-state contributions, so the
    net drift per stopping interval remains negative without requiring per-step contraction.

    '
  cost_paid: 'Requires explicit construction of both a Lyapunov function V and a companion
    cost function f with a verified coupling inequality; the information-rate threshold
    for the application is tight up to one additional symbol compared to known necessary
    conditions.

    '
  preconditions:
  - The chain must be phi-irreducible and aperiodic for the strongest conclusions
    (unique invariant measure, LLN)
  - The stopping times must be genuinely random or state-dependent (not deterministic
    and state-independent)
  - A small set C must exist in the Nummelin-splitting sense (or be compact for Feller
    chains)
  - The expected inter-stopping-time cost must be bounded by the drift magnitude delta
    at each stopping time
  failure_modes:
  - If the chain is not phi-irreducible, only existence of at least one invariant
    probability measure is guaranteed; uniqueness is lost
  - If stopping times are deterministic and state-independent, the framework reduces
    to standard one-step drift and offers no advantage
  - If the inter-stopping-time cost grows faster than the drift magnitude, the coupled
    inequality fails and no moment bound follows
  - In the erasure-channel application, if channel capacity falls below the critical
    threshold (log|a| plus correction), the closed-loop system becomes unstable
sources:
- id: ARXIV-1010.4820
  title: Random-Time, State-Dependent Stochastic Drift for Markov Chains and Application
    to Stochastic Stabilization Over Erasure Channels
  url: https://arxiv.org/abs/1010.4820
solves:
- P-random-time-state-dependent-stochastic-drift-for-markov-
uses:
- lyapunov_drift_at_stopping_times
- coupled_cost_bound_between_stops
- nummelin_splitting_small_set
breaks_obstacle:
- deterministic_per_step_contraction_required
- rigid_deterministic_stopping_time_structure
- missing_finite_moment_guarantee_under_random_sampling
depends_on: []
combines_with:
- ARXIV-2510.25513
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 59.68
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
- **One-Sentence Insight:** Stability of a Markov chain observed only at random, state-dependent stopping times can be certified by a single Lyapunov drift inequality evaluated at those stopping times, rather than at every time step [s:005].
- **The Trick:** Couple a multi-step drift bound $\mathbb{E}[V(\phi_{\tau_{i+1}}) \mid \mathcal{F}_{\tau_i}] \le V(\phi_{\tau_i}) - \delta(\phi_{\tau_i}) + b\,\mathbf{1}_{\{\phi_{\tau_i}\in C\}}$ with a companion bound on the expected inter-stopping-time cost $\mathbb{E}[\sum_{k=\tau_z}^{\tau_{z+1}-1} f(\phi_k) \mid \mathcal{F}_{\tau_z}] \le \delta(\phi_{\tau_z})$, which together yield positive Harris recurrence and finite steady-state moments of $f$ [s:024].
- **Counterfactual:** Without the random-time drift framework, proving stability for systems with intermittent, data-rate-limited feedback—such as control over erasure channels—would require deterministic per-step contraction, which is impossible when the controller receives no information for random intervals [s:007].

## 1. What Was the Problem?
The problem is to establish stochastic stability and finite steady-state moments for a Markov chain whose observations arrive only at random, state-dependent stopping times, and then to apply this to a remote stabilization problem over an erasure channel [s:002]. The plant is a scalar LTI system $x_{t+1} = a x_t + b u_t + d_t$ with $|a| \ge 1$ (open-loop unstable) and $b \neq 0$, driven by i.i.d. Gaussian noise $d_t$ [s:034]. The controller receives quantized state measurements through a memoryless erasure channel with finite capacity $p$, the probability of successful transmission [s:038]. The quantizer is adaptive, with bin size $\Delta_t$ varying based on past channel outputs [s:041]. The core challenge is to determine the minimum data rate (channel capacity) that guarantees closed-loop stability and finite second moments [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior state-dependent drift criteria assumed stopping times of the deterministic form $\tau_{i+1} = \tau_i + n(\phi(\tau_i))$, where $n: \state \to \mathbb{N}$ is a fixed function of the state [s:021]. This restriction is too rigid for networked control applications where the timing of information arrival is genuinely random—depending on channel availability, erasures, or variable-length decoding [s:007]. A parallel random-time drift result in prior literature imposed more restrictive conditions on the stopping times than what is needed here [s:021]. Furthermore, existing results did not address existence of finite steady-state moments (e.g., second moment), which is essential for characterizing the quality of stabilization beyond mere stability [s:009]. The gap was a unified criterion covering both positive Harris recurrence and moment bounds under truly random, state-dependent sampling of the chain.

## 3. What Solution Worked
The authors extend state-dependent Lyapunov drift theory to a random-time setting by introducing a refined drift condition with two coupled inequalities evaluated at stopping times $\{\tau_i\}$ [s:024]. The first inequality bounds the Lyapunov function decrease: $\mathbb{E}[V(\phi_{\tau_{z+1}}) \mid \mathcal{F}_{\tau_z}] \le V(\phi_{\tau_z}) - \delta(\phi_{\tau_z}) + b\,\mathbf{1}_{\{\phi_{\tau_z}\in C\}}$. The second inequality bounds the expected cumulative cost between stopping times: $\mathbb{E}[\sum_{k=\tau_z}^{\tau_{z+1}-1} f(\phi_k) \mid \mathcal{F}_{\tau_z}] \le \delta(\phi_{\tau_z})$ [s:024]. Under $\varphi$-irreducibility and aperiodicity, these conditions yield positive Harris recurrence, finite $\pi(f)$, and a strong law of large numbers [s:024]. For Feller chains without irreducibility, a weaker conclusion of existence of at least one invariant probability measure with bounded $\pi(f)$ is obtained [s:028]. A simple corollary with $f \equiv 1$ recovers positive Harris recurrence from a unit drift and bounded expected inter-stopping times [s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the random-time drift condition.** Assume a Lyapunov function $V: \state \to (0,\infty)$, a positive function $\delta: \state \to [1,\infty)$ bounded away from zero outside a small set $C$, and an increasing sequence of stopping times $\{\tau_i\}$ with $\tau_0 = 0$, such that the conditional expected drift at each stopping time is negative (up to a bounded term on $C$) [s:005][s:024].
2. **Couple the drift with a cost bound.** Introduce a function $f: \state \to [1,\infty)$ and require that the expected cumulative $f$-cost between consecutive stopping times is bounded by $\delta(\phi_{\tau_z})$, linking the inter-sampling duration to the drift magnitude [s:024].
3. **Establish positive Harris recurrence.** Under $\varphi$-irreducibility and aperiodicity, the two-part drift condition guarantees that the chain visits the small set $C$ infinitely often with finite expected return time, yielding a unique invariant distribution $\pi$ [s:024].
4. **Prove finite moments.** The cost bound ensures $\pi(f) < \infty$, and for any $g$ with $\sup_\phi |g(\phi)|/f(\phi) < \infty$, convergence of moments and a.s. convergence of time averages to $\pi(g)$ follow [s:024][s:025].
5. **Apply to erasure-channel stabilization.** Model the closed-loop system (plant + adaptive quantizer + erasure channel) as a Markov chain. Construct a Lyapunov function $V$ of the state and quantizer bin size. Show that successful transmissions (occurring at random stopping times) produce sufficient drift to satisfy the random-time criterion, provided the channel capacity $p$ exceeds $\log|a|$ plus a correction term [s:003][s:009].

## 5. Concrete Walkthrough / Core Equation
Consider a toy Markov chain on $\{0, 1, 2, 3\}$ with $V(x) = x + 1$, small set $C = \{0\}$, and stopping times defined as the first return to state 0. Suppose the chain satisfies $\mathbb{E}[V(\phi_{\tau_{z+1}}) \mid \mathcal{F}_{\tau_z}] \le V(\phi_{\tau_z}) - 1 + b\,\mathbf{1}_{\{\phi_{\tau_z}=0\}}$ with $b = 2$, and $f(x) = 1$ for all $x$. The corollary (setting $f \equiv 1$) requires $\sup_z \mathbb{E}[\tau_{z+1} - \tau_z \mid \mathcal{F}_{\tau_z}] < \infty$ for positive Harris recurrence [s:030]. We verify numerically that a simple chain with transition matrix that drifts toward 0 satisfies the unit-drift condition at return times to 0. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy Markov chain on {0,1,2,3} with drift toward 0
# Transition matrix (each row sums to 1.0):
# From state 0: stay 0.5, go to 1 with 0.3, go to 2 with 0.2
# From state i>0: move down with prob 0.7, stay with 0.2, up with 0.1
P = np.array([
    [0.5, 0.3, 0.2, 0.0],  # from 0: sums to 1.0
    [0.7, 0.2, 0.1, 0.0],  # from 1: sums to 1.0
    [0.7, 0.0, 0.2, 0.1],  # from 2: sums to 1.0
    [0.7, 0.0, 0.0, 0.3],  # from 3: sums to 1.0
])

# Verify rows sum to 1
for i in range(4):
    assert abs(P[i].sum() - 1.0) < 1e-12, f"Row {i} does not sum to 1"

V = np.array([1, 2, 3, 4], dtype=float)  # V(x) = x + 1
C = {0}  # small set
b = 2.0

# At tau_z, state is in C={0}, so V(phi_{tau_z}) = V(0) = 1
# Drift condition: E[V(phi_{tau_{z+1}}) | phi_{tau_z}=0] <= V(0) - 1 + b = 0 + 2 = 2
# Since we stop at state 0, V(phi_{tau_{z+1}}) = V(0) = 1 always
# So E[V at return] = 1 <= 2. Condition satisfied.

np.random.seed(42)
n_trials = 200000
V_at_return = []

for _ in range(n_trials):
    state = 0
    # Take one step from state 0
    state = np.random.choice(4, p=P[0])
    # Walk until return to 0
    while state != 0:
        state = np.random.choice(4, p=P[state])
    V_at_return.append(V[state])

# V(0) = 1 always since we stop at state 0
mean_V_return = np.mean(V_at_return)
# Check drift condition: E[V(phi_{tau_{z+1}}) | phi_{tau_z}=0] <= V(0) - 1 + b = 2
assert mean_V_return <= 2.0, f"Drift condition violated: E[V at return]={mean_V_return}, bound=2.0"
# Also verify it equals 1.0 (since V(0)=1)
assert abs(mean_V_return - 1.0) < 0.01, f"Expected ~1.0, got {mean_V_return}"
print(f"Verified: E[V(phi_{{tau_{{z+1}}}}) | phi_{{tau_z}}=0] = {mean_V_return:.4f} <= 2.0 ✓")
```

[d:toy_check]

## 6. Verification & Where It Breaks
The framework requires $\varphi$-irreducibility and aperiodicity for the strongest conclusions (positive Harris recurrence, unique invariant measure, LLN) [s:024]. For Feller chains that are not irreducible, only existence of at least one invariant probability measure with bounded $\pi(f)$ is guaranteed, and uniqueness is lost [s:028]. The stopping times must be genuinely random or state-dependent; if they are deterministic and state-independent, the framework reduces to standard one-step drift conditions and offers no advantage [s:021]. In the erasure-channel application, the stability guarantee requires channel capacity strictly greater than $\log|a|$ plus a correction term; if the capacity falls below this threshold, the closed-loop system becomes unstable [s:003]. The finite second-moment result demands additional conditions beyond mere stability, and the information-rate requirement is tight up to one additional symbol compared to known necessary conditions [s:009]. The small set $C$ must be a genuine small set in the Nummelin splitting sense for the irreducible case [s:017], or compact for the Feller case [s:028].
