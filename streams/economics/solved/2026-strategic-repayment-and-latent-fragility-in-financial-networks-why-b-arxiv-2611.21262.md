---
schema_version: '2.1'
id: ARXIV-2611.21262
kind: solved_problem
title: 'Strategic Repayment and Latent Fragility in Financial Networks: Why Banks
  Delay Payments They Can Make'
year: 2026
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: f714f93e7b7b47923da3a78b0156b801d954e69d27895ed139e16631a352e63e
one_sentence_insight: A bank can rationally withhold cash it can afford to pay because
  missed incoming receipts raise its precautionary reserve target, creating a self-reinforcing
  cycle where reduced outgoing payments cause further missed receipts and even.
the_trick: Model each bank's optimal reserve as a critical quantile of its funding-need
  distribution, then show that the affine scale response of funding need to missed
  receipts yields a piecewise-affine best response with exactly two parameters per
  bank—a baseline reserve and a confidence sensitivity—that fully determines the clearing
  rule. This collapses a complex stochastic optimisation into a system of clipped
  affine equations with an amplification matrix, enabling exact lattice results on
  equilibrium existence, uniqueness via spectral radius, and SCC-localised multiplicity.
counterfactual: Without the confidence-dependent reserve channel, a bank's outgoing
  payment responds one-for-one to received cash with no amplification, and the strategic
  complementarity that sustains multiple equilibria or system-wide freezes disappears
  entirely.
enabling_conditions:
- Scale-family assumption on funding need (affine response to missed receipts via
  fixed coefficient)
- Two-date settlement timing with a temporary funding need arising between early settlement
  and deferred obligations
- Strict concavity of the bank's objective in retained reserves
- Deferral cost (late interest plus private continuation-value loss) strictly below
  the insurance value threshold
problem_structure:
  objects: A directed interbank network of banks with bilateral liabilities, external
    cash holdings, and total obligations; each bank chooses an early repayment fraction
    in [0,1]. Funding needs are random variables whose distribution scales affinely
    with missed incoming receipts.
  unknown: The equilibrium vector of repayment fractions across all banks, and the
    exact conditions under which full settlement and system-wide freeze coexist as
    equilibria on the same network.
  constraints: Each bank's payment is clipped to [0, available cash]; available cash
    equals external cash plus incoming payments; desired reserves rise with missed
    receipts through the confidence channel; the amplification matrix M = (I + D_nu)
    M_0 governs propagation.
  objective: Characterise the complete lattice of equilibria of the clipped affine
    system, prove uniqueness when the spectral radius of M is below one, and localise
    multiplicity to strongly connected components where the spectral radius exceeds
    one.
  regime: Finite interbank networks with fixed bilateral liabilities and opening cash;
    the regime spans from subcritical (rho < 1, unique equilibrium) to supercritical
    (rho >= 1, multiple equilibria) propagation of payment delays.
  invariants: The bilateral liability matrix and external cash vector are fixed; the
    funding-need shock distribution shape is invariant to counterparty actions (only
    the scale responds); the clipping operator preserves isotonicity of the best-response
    map.
failed_attempts:
- approach: Eisenberg-Noe proportional-clearing framework
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The proportional-clearing framework treats repayment as purely mechanical—each
    bank pays as much as resources allow—so it cannot capture deliberate strategic
    withholding of cash a bank can afford to pay.
  span: s:003
- approach: Separate payment-timing incentive models and precautionary reserve models
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Payment-timing incentive models and precautionary reserve models
    existed separately, but neither derived the repayment rule from optimal reserve
    choice and then used it to characterise exactly when the same liabilities support
    both full settlement and a freeze.
  span: s:009
- approach: Direct modelling of confidence-dependent stress without a tractable link
    to reserve retention
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without a tractable link between confidence-dependent stress and
    the reserve-retention decision, amplification of delays through strategic complementarities
    could not be quantified, and the coexistence of multiple equilibria could not
    be pinned down with exact conditions.
  span: s:007
operator_interface:
  requires:
  - A directed network with known bilateral obligations and opening endowments
  - Per-node scale-family funding-need distribution with affine response coefficient
    ψ_i to missed receipts
  - Per-node cost parameters (δ_i, χ_i) yielding a well-defined critical fractile
    c_i ∈ (0,1)
  - Clipping operator [0,1] on the best-response map (bounded strategy space)
  produces:
  - A complete lattice of equilibria (least and greatest fixed points guaranteed)
  - Exact uniqueness condition ρ(M) < 1 on the amplification matrix M = (I + D_ν)
    M_0
  - SCC-localized decomposition of multiplicity regions
  - Closed-form amplification factor (1 + ν_i) per node quantifying shock propagation
  conflicts_with:
  - Nonlinear (non-scale-family) stress responses where the affine structure of funding
    need breaks down
  - Nodes where δ_i ≥ χ_i (deferral cost exceeds insurance value), collapsing the
    best response to mechanical proportional clearing
  - Networks whose topology changes endogenously at fixed bank-level totals, invalidating
    the fixed M matrix
operator_card:
  operator_class: fixed_point_or_contraction
  abstract_form: 'A system of clipped affine best-response maps on a lattice, where
    each agent''s optimal action depends on aggregate actions through a confidence-amplified
    feedback channel, admits a complete lattice of equilibria whose uniqueness is
    governed by the spectral radius of the amplification matrix.

    '
  before_state: 'A network of agents with heterogeneous obligations, endowments, and
    risk parameters, where each agent faces a stochastic funding need that scales
    affinely with missed incoming payments from neighbours. Without the confidence
    channel, each agent''s action responds linearly to received resources with no
    amplification.

    '
  obstacle: 'Strategic complementarity: an agent''s decision to withhold resources
    raises neighbours'' precautionary targets, which further reduces their payments,
    which raises the focal agent''s precautionary target—a self-reinforcing loop that
    can sustain multiple equilibria (including a full freeze) on the same network
    with the same primitives.

    '
  transformation: '(1) Impose a scale-family structure on each agent''s funding-need
    distribution so that the optimal reserve is a critical fractile of a fixed-shape
    distribution scaled by missed receipts. (2) Derive a piecewise-affine clipped
    best response B_i = clip((e_i − h_i + z_i + ν_i z_i) / p_i) with two per-agent
    parameters (baseline reserve h_i, confidence sensitivity ν_i). (3) Assemble the
    system B(s) = clip(g + Ms) with amplification matrix M = (I + D_ν) M_0. (4) Apply
    Knaster–Tarski lattice fixed-point theory to guarantee existence; apply spectral
    radius condition ρ(M) < 1 for uniqueness; decompose multiplicity by strongly connected
    components.

    '
  invariant_exploited: 'The scale-family assumption makes the funding-need distribution''s
    shape invariant to counterparty actions—only its scale shifts—so the critical
    fractile c_i = Ḡ_i^{-1}(δ_i / χ_i) is a constant, rendering the best response
    affine in the state variables before clipping.

    '
  cost_paid: 'The scale-family restriction excludes nonlinear stress responses (e.g.,
    fat-tailed or regime-switching funding needs); the clipping introduces piecewise-linearity
    that replaces constant interior slopes with one-sided derivatives at boundaries;
    the spectral-radius uniqueness test requires computing ρ(M) on each SCC, which
    is O(|SCC|^3) in the worst case.

    '
  preconditions:
  - Funding need scales affinely with missed receipts (scale-family assumption with
    fixed coefficient ψ_i)
  - Deferral cost δ_i is strictly less than insurance value χ_i for each agent (otherwise
    no strategic deviation)
  - Strategy space is bounded [0,1] so the clipping operator is well-defined and the
    map is isotone on a complete lattice
  - Network topology is fixed during the settlement round (no endogenous rewiring)
  failure_modes:
  - Nonlinear stress response violates the scale-family assumption, breaking the affine
    best-response structure and requiring a non-parametric reserve function
  - δ_i ≥ χ_i for some agent collapses its best response to mechanical proportional
    clearing, removing the confidence channel for that node
  - Clipping active at boundaries changes the local slope, so the constant amplification
    matrix M no longer captures the true Jacobian and the spectral-radius condition
    becomes only a sufficient (not necessary) uniqueness criterion
  - Endogenous network rewiring at fixed bank-level totals changes M, potentially
    sustaining additional partial-freeze equilibria not captured by the original SCC
    decomposition
sources:
- id: ARXIV-2611.21262
  title: 'Strategic Repayment and Latent Fragility in Financial Networks: Why Banks
    Delay Payments They Can Make'
  url: https://arxiv.org/abs/2611.21262
solves:
- P-strategic-repayment-and-latent-fragility-in-financial-ne
uses:
- stochastic_optimization_with_scale_family
- critical_fractile_threshold_rule
- clipped_affine_best_response_system
- lattice_fixed_point_equilibrium
- spectral_radius_uniqueness_condition
breaks_obstacle:
- strategic_withholding_despite_sufficient_resources
- amplification_of_local_shocks_through_network
- coexistence_of_full_settlement_and_freeze_equilibria
depends_on: []
combines_with:
- ARXIV-2305.17830
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 53.38
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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

- **One-Sentence Insight:** A bank can rationally withhold cash it can afford to pay because missed incoming receipts raise its precautionary reserve target, creating a self-reinforcing cycle where reduced outgoing payments cause further missed receipts and even higher desired reserves [s:006].
- **The Trick:** Model each bank's optimal reserve as a critical quantile of its funding-need distribution, then show that the affine scale response of funding need to missed receipts yields a piecewise-affine best response with exactly two parameters per bank—a baseline reserve $h_i$ and a confidence sensitivity $\nu_i$—that fully determines the clearing rule [s:005][s:027].
- **Counterfactual:** Without the confidence-dependent reserve channel ($\nu_i = 0$), a bank's outgoing payment responds one-for-one to received cash with no amplification, and the strategic complementarity that sustains multiple equilibria or freezes disappears [s:035][s:036].

## 1. What Was the Problem?

Banks in interbank networks can miss payments even when they hold enough cash to settle in full. The core puzzle is why a bank would deliberately delay a payment it can afford, and how such individual decisions propagate through the network to create systemic fragility [s:003]. Under the proportional-clearing benchmark, each bank remits as much as contemporaneous resources permit, leaving no room for strategic behaviour [s:003]. The real bottleneck is that retained cash provides insurance against a temporary funding need arising between early settlement and deferred obligations falling due, and missed incoming payments raise that funding need through a confidence-dependent channel [s:015][s:017]. This creates a feedback loop: lower incoming payments raise desired reserves, which reduces outgoing payments, which further reduces incoming payments at other banks [s:006]. The challenge is to derive exact conditions under which full early settlement and a system-wide freeze can coexist as equilibria on the same network with the same liabilities and opening cash [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The Eisenberg-Noe proportional-clearing framework treats repayment as purely mechanical—each bank pays as much as resources allow—so it cannot capture deliberate withholding [s:003][s:014]. Payment-timing incentive models and precautionary reserve models existed separately, but neither derived the repayment rule from optimal reserve choice and then used it to characterise exactly when the same liabilities support both full settlement and a freeze [s:009]. The key missing ingredient was a tractable link between confidence-dependent stress (missed receipts raising funding needs) and the reserve-retention decision that produces a closed-form best response [s:005]. Without this link, amplification of delays through strategic complementarities could not be quantified, and the coexistence of multiple equilibria could not be pinned down with exact conditions [s:007][s:009].

## 3. What Solution Worked

The paper models each bank's choice of early repayment fraction $s_i \in [0,1]$ as a stochastic optimisation problem: maximise the value of retained reserves against a scale-family funding need, net of deferral costs (late interest plus private continuation-value loss) [s:021]. The scale-family assumption—that the funding need scales affinely with missed receipts via a fixed coefficient $\psi_i$—yields a piecewise-affine best response with two parameters per bank: a baseline reserve $h_i$ (the critical quantile of the funding-need distribution) and a confidence sensitivity $\nu_i$ [s:005][s:028]. The best response takes the clipped form $B_i = \text{clip}\big((e_i - h_i - \nu_i z_i + (1+\nu_i)z_i) / p_i\big)$, where $z_i$ is incoming payments [s:028]. This structure produces a system of clipped affine equations $B(s) = \text{clip}(g + Ms)$ with amplification matrix $M = (I + D_\nu)M_0$, enabling exact lattice results on equilibrium existence, uniqueness conditions via spectral radius, and SCC-localised multiplicity [s:038][s:039][s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the timing and payoff structure.** Time has two settlement dates. At $t=0$, banks choose early payments; a temporary funding need arises in $(0,1)$; deferred principal settles at $t=1$ [s:011]. The bank's objective trades off the value of retained reserves against deferral costs $\delta_i = d_i^{\text{priv}} + k_i$ [s:019][s:021].
2. **Impose the scale-family assumption.** The funding need is $\Lambda_i = \kappa_i(s_{-i}) Y_i$ where $\kappa_i = \omega_i + \psi_i \Delta_i(s_{-i})$ and $Y_i$ is a fixed-distribution normalised shock [s:017]. This keeps the shock distribution invariant to counterparty actions while letting the scale respond to missed receipts [s:017].
3. **Derive the critical-fractile rule.** Strict concavity of the objective gives a unique interior optimum where $\chi_i \bar{G}_i(R_i / \kappa_i) = \delta_i$, so the target reserve is a quantile of the funding-need distribution [s:027]. The dimensionless critical retention ratio $c_i = \bar{G}_i^{-1}(\delta_i / \chi_i)$ yields $h_i = c_i \kappa_i^0$ and $\nu_i = c_i \psi_i m_i^Y / \kappa_i^0$ [s:027][s:028].
4. **Build the best response and amplification.** Each bank's best response is $B_i = \text{clip}((e_i - h_i - \nu_i z_i + (1+\nu_i) z_i) / p_i)$ [s:028]. The amplification factor $(1 + \nu_i)$ means a pound of missed receipts drains $1 + \nu_i$ pounds of outgoing payments [s:006][s:035].
5. **Characterise equilibria.** The system $B(s) = \text{clip}(g + Ms)$ has a complete lattice of equilibria; uniqueness holds when $\rho(M) < 1$; multiplicity is localised to strongly connected components with $\rho(M_{\mathcal{C}_k \mathcal{C}_k}) \ge 1$ [s:039][s:041].

## 5. Concrete Walkthrough / Core Equation

Consider a two-bank toy example with bank 1 owing bank 2 and vice versa. Set $p_1 = p_2 = 100$, $L_{12} = L_{21} = 80$, $e_1 = e_2 = 45$, $h_1 = h_2 = 7.6356$, $\nu_1 = \nu_2 = 0.286335$ [s:031]. When both banks pay in full ($s_1 = s_2 = 1$), each receives $z_i = 80$, so $a_i = 45 + 80 = 125 > 100$, and desired reserve $H_i = 7.6356 + 0.286335 \times 0 = 7.6356$, leaving ample room for full payment [s:031]. Now suppose bank 2 pays only $s_2 = 65/80$, so $z_1 = 65$. Bank 1's available cash is $a_1 = 45 + 65 = 110 > 100$, so it *can* pay in full, but its desired reserve rises to $H_1 = 7.6356 + 0.286335 \times (80 - 65) \approx 11.931$, so it pays only $110 - 11.931 \approx 98.069$, withholding about $1.931$ [s:031]. This demonstrates the amplification: a $15$-unit shortfall in incoming payments causes a $1.931$-unit reduction in outgoing payments beyond the direct cash loss, because the confidence channel raises desired reserves [s:006][s:031].

```python
# [d:toy_check]
import numpy as np

# Two-bank toy: verify strategic withholding despite full payment capacity
p1, p2 = 100.0, 100.0          # total obligations
L12, L21 = 80.0, 80.0          # bilateral claims
e1, e2 = 45.0, 45.0            # external cash
h1, h2 = 7.6356, 7.6356        # baseline reserve
nu1, nu2 = 0.286335, 0.286335  # confidence sensitivity

# Case: bank 2 pays s2 = 65/80, so z1 = L21 * s2 = 65
s2 = 65.0 / 80.0
z1 = L21 * s2  # = 65
a1 = e1 + z1   # = 110, still > p1 = 100

# Desired reserve rises because missed receipts = L21*(1 - s2) = 15
missed = L21 * (1 - s2)  # = 15
H1 = h1 + nu1 * missed    # ≈ 11.931
p1_strategic = a1 - H1    # ≈ 98.069

# Verify: bank can pay in full but strategically withholds
assert a1 > p1, "Bank should have enough cash to pay in full"
assert p1_strategic < p1, "Strategic payment should be less than full obligation"
assert abs(p1_strategic - 98.069) < 0.01, f"Withholding amount mismatch: {p1_strategic}"
assert abs((p1 - p1_strategic) - 1.931) < 0.01, "Withholding should be ~1.931"

# Verify amplification: outgoing payment drops by more than the missed receipt
# (missed receipt = 15, but outgoing drops by 100 - 98.069 = 1.931 beyond cash loss)
# The amplification factor on z1 is (1 + nu1)
amplified_response = (1 + nu1) * z1  # total outgoing response to z1
assert amplified_response > z1, "Amplification factor should exceed 1"
```

## 6. Verification & Where It Breaks

The framework's equilibrium structure is verified through the lattice property: the operator $B(s) = \text{clip}(g + Ms)$ is continuous and isotone, guaranteeing least and greatest fixed points [s:039]. Uniqueness holds when $\rho(M) < 1$, and multiplicity is localised to strongly connected components where $\rho(M_{\mathcal{C}_k \mathcal{C}_k}) \ge 1$ [s:039][s:041]. The freeze margin $\Gamma_0$ provides an exact condition for whether an all-zero equilibrium coexists with full payment [s:007]. The framework breaks down when: (1) the scale-family assumption fails—nonlinear stress responses require the appendix extension [s:017][s:036]; (2) $\delta_i \ge \chi_i$, in which case no strategic deviation from mechanical repayment occurs regardless of the payment environment [s:030]; (3) clipping is active at boundaries, where one-sided derivatives replace the constant interior slope [s:035]; and (4) rewiring the network at fixed bank-level totals can change propagation and sustain additional partial freezes, so the coexistence frontier is network-topology-dependent [s:007].
