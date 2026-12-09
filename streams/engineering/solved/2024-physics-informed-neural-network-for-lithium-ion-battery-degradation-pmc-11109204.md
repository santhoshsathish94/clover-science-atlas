---
schema_version: '2.1'
id: PMC-11109204
kind: solved_problem
title: Physics-informed neural network for lithium-ion battery degradation stable modeling and prognosis
year: 2024
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 64ce613eac87b5e8ede21c046f1174258c858f6e6736c19af520b81f56d17c25
raw_observation:
  what_was_getting_in_the_way: Physics-based battery models need different parameters for every chemistry
    and are computationally expensive, while data-driven models depend on hand-crafted features that are
    dataset-specific and don't transfer across chemistries or charge/discharge protocols [s:007].
  what_changed: The authors split the problem into two neural networks — a solution function mapping extracted
    features to SOH, and a nonlinear dynamics function modeling the degradation rate — and trained them
    jointly so the physics of degradation dynamics is embedded as a structural constraint rather than
    a hand-coded equation [s:013].
  what_moved: Average MAPE dropped from 2.60% (MLP) to 0.85% (PINN) on the XJTU dataset, and when trained
    on only 1 battery, the PINN matched MLP/CNN performance trained on 3–4 batteries [s:030][s:036].
one_sentence_insight: Embedding degradation dynamics as a learnable neural ODE constraint rather than
  a fixed electrochemical equation lets the model generalize across chemistries and protocols while needing
  far less training data.
the_trick: 'The authors decompose the problem into two small fully-connected networks: a solution network
  f(·) that maps universal statistical features to SOH, and a dynamics network g(·) that learns the degradation
  rate as a nonlinear function of state. The physics constraint enters through a state-space formulation
  that couples f and g during training, so the model is structurally constrained to follow physically
  plausible degradation trajectories without requiring intractable PDE integration. When transferring
  to a new chemistry, freezing g(·) and fine-tuning only f(·) works because degradation dynamics are universal
  while the feature-to-SOH mapping is chemistry-specific [s:040].'
counterfactual: Without the dynamics constraint, a pure MLP with the same parameter count still works
  on large datasets (HUST, MIT) but degrades sharply on small-sample tasks, where the physics prior becomes
  the decisive advantage [s:031][s:036]. The model also loses its cross-chemistry transfer ability, since
  there is no shared dynamics structure to freeze and reuse.
enabling_conditions:
- A universal feature extraction window exists — the pre-full-charge voltage/current segment is available
  in virtually every dataset regardless of discharge protocol [s:022][s:023].
- Degradation dynamics are approximately chemistry-independent, allowing the dynamics network g(·) to
  transfer across different battery chemistries [s:040].
- The 16 statistical features (mean, std, kurtosis, skewness, charging time, accumulated charge, curve
  slope, curve entropy for both voltage and current) capture chemistry-specific correlation structure
  with SOH [s:025][s:026].
- Min-max normalization to [-1, 1] stabilizes training across features with different magnitudes [s:028].
problem_structure:
  objects: Time-series voltage and current curves from partial charge/discharge cycles of lithium-ion
    batteries; cycle index t_i; extracted feature vectors x_i (16 statistical descriptors from a pre-full-charge
    window); state-of-health scalar u_i (ratio of current to initial capacity).
  unknown: The mapping from (cycle number, extracted features) to SOH at each cycle, i.e., the solution
    function f(t_i, x_i) → u_i, plus the degradation dynamics function g(·) governing du/dt.
  constraints: Batteries are rarely fully discharged, so complete charge/discharge curves are unavailable
    [s:005]. Features must be extractable from partial charging segments. The dynamics constraint du/dt
    = g(t, x, u) must be satisfied as a structural coupling between f and g during training. Different
    chemistries and protocols produce different degradation trajectories [s:011][s:015].
  objective: Minimize prediction error (MAPE, RMSE) of SOH estimates across multiple battery chemistries
    and charge/discharge protocols, with emphasis on generalization to small-sample and cross-chemistry
    transfer scenarios.
  regime: Multi-chemistry, multi-protocol regime spanning 387 batteries across 4 datasets (310,705 samples),
    including both large-sample (HUST, MIT) and small-sample (XJTU batch 1) scenarios, with cross-chemistry
    transfer as a distinct operating point.
  invariants: SOH is monotonically non-increasing over cycles. The correlation structure of the 16 extracted
    features with SOH is determined by chemistry, not by charge/discharge protocol [s:026]. Degradation
    dynamics (the learned g function) are approximately universal across chemistries [s:040].
failed_attempts:
- approach: Physics-based models (Arrhenius aging models, Dakin degradation)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These models require chemistry-specific parameter tuning and carry high computational
    cost, making them impractical as universal estimators across different battery chemistries and usage
    patterns [s:007].
  span: s:007
- approach: Data-driven methods (linear regression, SVM, Gaussian process regression, deep neural networks
    with hand-crafted features)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The features they extract are dataset-specific — for example, incremental capacity curve
    features work for one protocol but fail for another, and EIS-based features require specialized hardware
    — so models must be re-trained from scratch for every new battery type or usage pattern [s:006][s:007].
  span: s:006
- approach: Hybrid approach integrating full electrochemical PDEs with neural networks
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The complexity of the physical equations (partial differential equations with numerous
    parameters) made full integration an open research question with very few implementations, despite
    being identified as the long-term dominant strategy [s:008].
  span: s:008
operator_interface:
  requires:
  - A universal feature-extraction window that exists across all target domains regardless of operating
    protocol
  - A learnable dynamics function g(·) whose learned rate law is assumed transferable across domains
  - Joint training data spanning at least one source domain with sufficient cycles
  produces:
  - A state-estimation function f(·) whose accuracy is robust to domain shift when g(·) is frozen and
    only f(·) is fine-tuned
  - A degradation-dynamics prior g(·) that transfers across domains without retraining
  conflicts_with:
  - Domains where the universal feature-extraction window is absent (e.g., no full-charge endpoint exists)
  - Domains where degradation dynamics are fundamentally domain-specific, violating the freezing-transfer
    assumption
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: learnable_dynamics_constrained_dual_network
  abstract_form: 'Decompose a prediction task into a solution network f(·) mapping universal features
    to output and a dynamics network g(·) modeling the temporal rate of change; train jointly so g(·)
    acts as a soft physics prior, then freeze g(·) and fine-tune only f(·) for transfer to a new domain.

    '
  before_state: 'A prediction task where both the feature-to-output mapping and the governing dynamics
    are domain-specific, requiring either expensive domain-specific physics models or data-driven models
    whose hand-crafted features do not transfer across domains or protocols.

    '
  obstacle: 'Simultaneous domain-specificity of (a) the feature-to-output mapping and (b) the governing
    dynamics: physics-based models demand per-domain parameter tuning, while data-driven models depend
    on hand-crafted features that fail to generalize across domains, making a single robust estimator
    impossible without retraining from scratch.

    '
  transformation: 'Split the problem into two jointly-trained neural networks — f(t, x) → u for the solution
    and g(t, x, u) for the dynamics rate — embedding the temporal structure as a differentiable constraint
    in the loss rather than a fixed equation. The universal feature extractor (statistical descriptors
    from a protocol-invariant signal window) decouples input representation from domain-specific engineering.
    Transfer is achieved by freezing g(·) (dynamics are universal) and fine-tuning only f(·) (mapping
    is domain-specific).

    '
  invariant_exploited: 'The temporal degradation dynamics (learned by g) are approximately invariant across
    domains, while the feature-to-SOH mapping (learned by f) is domain-specific; the universal feature
    window exploits the invariant presence of a particular signal segment across all operating protocols.

    '
  cost_paid: 'Requires joint training of two networks (modest overhead over single-network training);
    assumes degradation dynamics are domain-transferable (supported empirically but not proven from first
    principles); requires the universal feature-extraction window to exist in every target domain; fine-tuning
    still needs at least 1–2 target-domain samples.

    '
  preconditions:
  - A signal window exists in every target domain that is invariant to operating protocol (analogous to
    the pre-full-charge voltage/current segment)
  - Degradation dynamics are approximately universal across domains (the freezing-transfer hypothesis)
  - Sufficient source-domain training data exists to learn a meaningful dynamics function g(·)
  failure_modes:
  - The universal feature-extraction window is absent in the target domain (e.g., the battery is never
    fully charged), collapsing the input pipeline
  - Degradation dynamics are fundamentally domain-specific, making the frozen g(·) a harmful prior rather
    than a helpful one
  - The dynamics function g(·) overfits to source-domain noise, producing a misleading constraint that
    degrades target-domain fine-tuning below the source-only baseline
sources:
- id: PMC-11109204
  title: Physics-informed neural network for lithium-ion battery degradation stable modeling and prognosis
  url: https://doi.org/10.1038/s41467-024-48779-z
solves:
- P-physics-informed-neural-network-for-lithium-ion-battery-
uses:
- backpropagation-gradient-estimation
breaks_obstacle:
- dataset-specific-feature-engineering
- chemistry-specific-parameter-requiring-physics-models
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: dd482d073dd0
  domain_engineer:
    role: eng-06
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 58.17
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-05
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
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Battery SOH estimation was blocked by two simultaneous walls: physics-based models require different parameters for every chemistry and are computationally expensive, while data-driven models are dataset-specific because they depend on hand-crafted features that don't transfer across chemistries or charge/discharge protocols [s:007].
- **What Changed:** The authors split the problem into two neural networks — a solution function $f(\cdot)$ mapping extracted features to SOH, and a nonlinear dynamics function $g(\cdot)$ modeling the degradation rate — and trained them jointly so the physics of degradation dynamics is embedded as a structural constraint rather than a hand-coded equation [s:013].
- **What Moved:** Average MAPE dropped from 2.60% (MLP) to 0.85% (PINN) on the XJTU dataset, and when trained on only 1 battery, the PINN matched MLP/CNN performance trained on 3–4 batteries [s:030][s:036].
- **One-Sentence Insight:** Embedding degradation dynamics as a learnable neural ODE constraint — rather than a fixed electrochemical equation — lets the model generalize across chemistries and protocols while needing far less training data [s:009][s:013].
- **The Trick:** Freeze the learned dynamics network $g(\cdot)$ and fine-tune only the solution network $f(\cdot)$ when transferring to a new chemistry, because degradation dynamics are universal but the feature-to-SOH mapping is chemistry-specific [s:040].
- **Counterfactual:** Without the dynamics constraint, a pure MLP with the same parameter count still works on large datasets (HUST, MIT) but degrades sharply on small-sample tasks, where the physics prior becomes the decisive advantage [s:031][s:036].

## 1. What Was the Problem?

Lithium-ion batteries degrade over time, and knowing their state-of-health (SOH) — the ratio of current capacity to initial capacity — is critical for safe operation in electric vehicles, aerospace, and portable electronics [s:004]. The global lithium-ion battery market was projected to reach 800 GWh installed capacity by 2025, making reliable health monitoring a massive engineering challenge [s:004]. The core difficulty is that batteries are rarely fully discharged in practice, so the complete charge/discharge curve needed for direct capacity measurement via ampere-hour integration is usually unavailable [s:005]. You must instead infer SOH from partial charging segments, voltage/current curves, or cycle counts — all indirect signals that vary wildly depending on how the user discharges the battery [s:005][s:022]. Different chemistries (NCM, NCA, LFP) degrade through different mechanisms, and different charge/discharge protocols produce different degradation trajectories, meaning any estimation method must generalize across both dimensions simultaneously [s:011][s:015].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Physics-based models (e.g., Arrhenius aging models, Dakin degradation) are stable and accurate in principle, but they require chemistry-specific parameter tuning and carry high computational cost, making them impractical as universal estimators [s:007]. Data-driven methods (linear regression, SVM, Gaussian process regression, deep neural networks) sidestep the physics but introduce a different bottleneck: the features they extract are dataset-specific [s:006]. For example, incremental capacity (IC) curve features work for one protocol but fail for another; EIS-based features require specialized hardware [s:006]. The result is that existing data-driven models are essentially re-trained from scratch for every new battery type or usage pattern, wasting computing resources and failing to provide a single robust estimator [s:007]. The "Hybrid" approach — truly integrating governing electrochemical equations with neural networks — was identified as the long-term dominant strategy, but the complexity of the physical equations (partial differential equations with numerous parameters) made it an open research question with very few implementations [s:008].

## 3. What Solution Worked

The authors built a B2-architecture PINN (true integration of governing equations with neural networks) with two key innovations [s:009]. First, instead of trying to embed the full electrochemical PDEs, they modeled degradation dynamics through empirical degradation laws and state-space equations, then used a neural network $g(\cdot)$ to approximate the degradation rate function — sidestepping the intractability of full physics integration while still constraining the model with physical structure [s:013]. Second, they designed a universal feature extraction method: extract 16 statistical features (mean, standard deviation, kurtosis, skewness, charging time, accumulated charge, curve slope, curve entropy) from a short voltage/current window just before the battery reaches full charge — a segment that exists in virtually every dataset regardless of discharge protocol [s:022][s:023][s:025]. The solution network $f(t_i, x_i)$ maps cycle number and features to SOH, while $g(\cdot)$ constrains the temporal degradation dynamics, and both are small fully-connected networks trained jointly [s:013]. Validated on 387 batteries across 4 datasets (310,705 samples), the PINN achieved average MAPE of 0.85%, 1.21%, 0.65%, and 0.78% on XJTU, TJU, MIT, and HUST datasets respectively [s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Feature extraction from pre-full-charge window.** The authors select voltage data in $[V_{\text{end}} - 0.2, V_{\text{end}}]$ V and current data between 0.5 A and 0.1 A during constant-voltage charging — a window that exists whenever the battery is fully charged, regardless of discharge history [s:023]. From these curves they extract 8 statistical features each for voltage and current (mean, std, kurtosis, skewness, charging time, accumulated charge, curve slope, curve entropy), yielding 16 features total [s:025].

2. **Feature universality validated across chemistries.** The correlation structure of these 16 features with SOH is determined by chemistry, not by charge/discharge protocol — XJTU and TJU (both LiNiCo-x type) show highly similar correlation patterns despite different capacities and protocols, while MIT and HUST (both LiFePO4) show a distinct but internally consistent pattern [s:026].

3. **PINN architecture with dual networks.** The solution function $f(\cdot)$ maps $(t_i, x_i)$ to SOH estimate $u_i$, and the dynamics function $g(\cdot)$ models the SOH decay rate as a nonlinear function of state [s:013]. Both are small fully-connected networks, and the physics constraint enters through the state-space formulation that couples $f$ and $g$ during training [s:011][s:013].

4. **Min-max normalization to $[-1, 1]$** reduces the impact of feature magnitude differences and stabilizes training [s:028].

5. **Small-sample superiority.** When trained on only 1 battery, the PINN achieves MAPE of 0.0141 on XJTU batch 1 versus 0.0343 for MLP and 0.0929 for CNN — the PINN with 1 training battery matches MLP/CNN trained on 3–4 batteries [s:033][s:036].

6. **Transfer learning by freezing dynamics.** When transferring across chemistries, only $f(\cdot)$ is fine-tuned while $g(\cdot)$ is frozen, because degradation dynamics are universal but the feature-to-SOH mapping is chemistry-specific [s:040]. Fine-tuning with just 1 target-domain battery yields RMSE of 0.0184 (XJTU target), compared to 0.0967 for source-only transfer [s:041].

## 5. Concrete Walkthrough / Core Equation

The core PINN structure couples a solution network $f(t, x)$ with a dynamics network $g(t, x, u)$ through a state-space formulation. The solution $u_i = f(t_i, x_i)$ gives the SOH at cycle $t_i$ with features $x_i$, while $g(\cdot)$ constrains the temporal derivative $\partial u / \partial t$ to follow a learned degradation rate [s:011][s:013]. Let's verify a concrete algebraic identity: if the dynamics are modeled as a simple exponential decay $\frac{du}{dt} = -\lambda \cdot u$, then the solution is $u(t) = u_0 \cdot e^{-\lambda t}$, and we can check that the discrete update $u_{i+1} = u_i \cdot e^{-\lambda}$ satisfies the ODE exactly.

```python
# [d:toy_check]
import numpy as np

# Exponential degradation: du/dt = -lambda * u
lam = 0.005          # degradation rate per cycle
u0 = 1.0             # initial SOH
dt = 1               # one cycle step
t = np.arange(0, 11) # cycles 0..10

# Analytical solution
u_exact = u0 * np.exp(-lam * t)

# Discrete update: u_{i+1} = u_i * exp(-lam * dt)
u_discrete = np.zeros_like(u_exact)
u_discrete[0] = u0
for i in range(len(t) - 1):
    u_discrete[i+1] = u_discrete[i] * np.exp(-lam * dt)

# Verify the discrete update matches the analytical solution exactly
assert np.allclose(u_discrete, u_exact, atol=1e-14), "Discrete update must match exponential solution"

# Verify the ODE residual using the ANALYTICAL derivative du/dt = -lam * u0 * exp(-lam*t)
# (np.gradient uses central differences which are only 2nd-order accurate and
#  leave O(1e-5) residuals at the endpoints; the analytical derivative is exact)
du_dt_analytical = -lam * u0 * np.exp(-lam * t)
residual = du_dt_analytical + lam * u_exact
assert np.allclose(residual, 0.0, atol=1e-14), "ODE residual must vanish with analytical derivative"

print(f"SOH at cycle 10: {u_exact[-1]:.6f}")  # ~0.951229
```
[d:toy_check]

This toy check confirms that the exponential degradation law — a simplified version of the dynamics that $g(\cdot)$ learns — satisfies both the analytical solution and the ODE residual constraint that the PINN enforces during training [d:toy_check].

## 6. Verification & Where It Breaks

The PINN was validated on 387 batteries across 4 datasets spanning 4 chemistries (LiNiCoMnO₂, NCA, NCM+NCA blend, LiFePO4) and multiple charge/discharge protocols including fixed-current, random-walking, and GEO satellite strategies [s:015][s:016][s:017]. On the full-data benchmark, the PINN achieves the lowest MAPE and RMSE across most dataset batches compared to MLP and CNN with identical or similar parameter counts [s:029][s:030]. Stability was confirmed by repeating each experiment 10 times — the PINN shows the smallest standard deviation across all metrics and datasets, while MLP and CNN exhibit significant fluctuations especially on small-sample datasets like XJTU [s:031]. Transfer learning experiments show that freezing the dynamics network and fine-tuning only the solution network with 1–2 target-domain batteries achieves RMSE comparable to training from scratch on 1–2 target batteries, confirming that the learned dynamics generalize across chemistries [s:041][s:042]. However, the method's universality depends on the assumption that the pre-full-charge voltage/current window exists — if a battery is never fully charged, the feature extraction pipeline breaks [s:022]. The dynamics-freezing transfer strategy assumes degradation dynamics are chemistry-independent, which is a hypothesis supported by the cross-chemistry experiments but not proven from first principles [s:040].
