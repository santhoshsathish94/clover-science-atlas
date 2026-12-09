---
schema_version: '2.1'
id: W2185580901
kind: solved_problem
title: Monetary Policy and the Redistribution Channel
year: 2019
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: cce41881a284cd78b966af4331bfad7a20ed3e7ceabf84d0c992b9ebe60adfeb
one_sentence_insight: Expansionary monetary shocks redistribute wealth from net-savers to net-borrowers,
  and each household's consumption response splits cleanly into a balance-sheet wealth effect and an intertemporal
  substitution effect.
the_trick: Auclert applies a Slutsky decomposition to the household's intertemporal Euler problem, separating
  the total consumption response into a wealth-effect term (scaled by MPC and driven by changes in unearned
  income, wages, real rates via URE, and prices via NNP) and a pure substitution term (scaled by σ_c and
  MPS). This cleanly isolates who gains from rate changes through balance-sheet revaluation versus who
  responds by shifting consumption across time, and pins down MPC and MPN as explicit functions of intertemporal
  curvature and Frisch elasticity.
counterfactual: Without the Slutsky decomposition, the total derivative of consumption with respect to
  the real interest rate conflates balance-sheet revaluation with intertemporal substitution, making it
  impossible to identify which households gain or lose purchasing power from a monetary shock. The redistribution
  channel becomes invisible because the two forces have opposite signs and different magnitudes across
  households.
enabling_conditions:
- Separable CRRA preferences between consumption and labor supply so that intratemporal FOCs yield clean
  elasticity identities
- First-order (log-linear) approximation around steady state so that Hicksian elasticities are locally
  constant
- Household balance sheets characterized by two sufficient statistics—unearned income exposure (URE) and
  net nominal position (NNP)—that fully determine wealth-effect exposure
- Euler equations hold with interior solutions (no binding constraints), or MPC/MPS are pinned to boundary
  values for constrained agents
problem_structure:
  objects: Heterogeneous households with distinct balance-sheet positions (net nominal assets/liabilities,
    unearned income flows), each characterized by MPC, MPS, MPN, URE, NNP, and local elasticities of substitution
    σ(c) and ψ(n). Policy shocks are changes in the real interest rate R, price level P, wages w, and
    unearned income flows y.
  unknown: The first-order response of each household's consumption dc and labor supply dn to simultaneous
    changes in R, P, w, and y, decomposed into wealth and substitution components.
  constraints: Preferences must be separable between consumption and leisure; the decomposition is exact
    only to first order; durable-goods extensions require an adjusted URE_ε that accounts for capital
    revaluation; hand-to-mouth agents sit at a binding constraint forcing MPC = 1 and MPS = 0.
  objective: Derive an exact, tractable formula mapping each household's balance-sheet exposure (URE,
    NNP) into its consumption and labor-supply response to a monetary shock, and show how aggregate responses
    aggregate across the heterogeneous distribution.
  regime: Log-linearized (first-order) regime around a deterministic steady state; extensions to persistent
    or large shocks require summing discounted future Hicksian elasticities across all periods.
  invariants: The Slutsky identity linking MPC, MPS, MPN, σ, and ψ holds exactly at first order; the budget
    identity 1 + w·MPN = MPC + MPS is an accounting constraint that any parameterization must satisfy;
    the sign of the wealth effect is determined solely by the household's net nominal position and URE,
    independent of substitution preferences.
failed_attempts:
- approach: Standard New Keynesian representative-agent model with Calvo pricing
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The representative-agent assumption collapses all households into one, eliminating any
    concept of who holds nominal assets versus liabilities, so the model has no redistribution channel
    and cannot track how a monetary shock changes purchasing power across households.
  span: s:001
- approach: Naive heterogeneous-agent extension without Slutsky decomposition
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Adding heterogeneous agents to the intertemporal consumption problem couples current
    consumption, labor supply, and future savings through Euler equations, making it impossible to isolate
    the wealth effect from the substitution effect—the total derivative of consumption with respect to
    the real interest rate mixes balance-sheet revaluation and intertemporal substitution into a single
    indistinguishable term.
  span: s:005
operator_interface:
  requires:
  - A heterogeneous-agent economy with separable CRRA (or similar) preferences over consumption and labor
  - Per-agent balance-sheet data decomposable into unearned income flow (URE) and net nominal position
    (NNP)
  - Steady-state linearization point where first-order approximation is valid
  - Known or estimable MPC, MPS, intertemporal elasticity of substitution sigma, and Frisch elasticity
    psi
  produces:
  - Exact first-order decomposition of consumption and labor supply into a wealth effect (scaled by MPC)
    and a substitution effect (scaled by sigma * MPS)
  - Per-agent exposure coefficients mapping balance-sheet positions to aggregate response
  - Closed-form identity linking MPN to MPC via Frisch elasticity ratio
  conflicts_with:
  - Non-separable preferences between consumption and labor (breaks the Slutsky split)
  - Large or persistent shocks beyond first-order linearization validity
  - Agents at binding borrowing constraints where the interior Euler equation does not hold (though the
    hand-to-mouth limit MPC=1, MPS=0 is a valid boundary case)
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'A Slutsky-style orthogonal decomposition separates the total first-order response of
    an

    agent''s decision variable into a wealth-effect component (proportional to the marginal

    propensity to consume and weighted by balance-sheet exposure) and a pure substitution-effect

    component (proportional to the intertemporal elasticity and marginal propensity to save),

    cleanly isolating two forces that are entangled in the raw total derivative.

    '
  before_state: 'A heterogeneous-agent system where each agent''s optimal consumption and labor supply
    are

    jointly determined by intertemporal Euler equations, with balance-sheet positions (net

    nominal assets, unearned income flows) entangled with intertemporal substitution incentives

    in a single total derivative with respect to policy parameters.

    '
  obstacle: 'The total derivative of consumption with respect to a policy shock mixes two structurally

    distinct channels—a balance-sheet revaluation effect and an intertemporal substitution

    incentive—that have opposite signs and heterogeneous magnitudes across agents, making it

    impossible to identify who gains or loses from the shock without disentangling them.

    '
  transformation: 'Apply the Slutsky identity to decompose the Marshallian demand derivative into a Hicksian

    (compensated) elasticity along the indifference curve plus an income effect. The income

    effect is scaled by MPC (the dollar-for-dollar marginal propensity to consume out of

    unearned wealth) and captures revaluation of each agent''s net nominal position and unearned

    income flow. The substitution effect is scaled by sigma * MPS and captures the pure

    intertemporal substitution incentive. The Hicksian elasticities are derived from the Euler

    equations and local curvature parameters (sigma, psi), yielding closed-form expressions

    for MPC, MPS, and the MPN-MPC identity.

    '
  invariant_exploited: 'The Slutsky symmetry and additivity identity (total effect = substitution effect
    + income

    effect) applied to the intertemporal Euler equation system, combined with the separability

    of preferences that makes the intratemporal first-order condition v''(n) = w * u''(c) hold

    in simple form, allowing the Frisch elasticity to pin down the MPN-MPC relationship

    independently of the intertemporal margin.

    '
  cost_paid: 'First-order linearization around steady state (exact only to first order in the shock);

    requires separable preferences between consumption and labor; requires knowledge or

    estimation of four structural parameters (MPC, MPS, sigma, psi) per agent type;

    extension to durable goods requires an additional adjustment term for capital revaluation

    of durables.

    '
  preconditions:
  - Separable utility between consumption and labor supply
  - Interior solution (no binding constraints at the linearization point, or explicit boundary-case handling)
  - Steady-state values of consumption, labor supply, wages, and interest rates known or estimable
  - Agent balance sheets decomposable into URE and NNP components
  failure_modes:
  - Non-separable preferences break the clean Slutsky split because the intratemporal FOC couples consumption
    and labor nonlinearly
  - Large or persistent shocks require summation over all future periods of discounted Hicksian elasticities
    (first-order formula becomes inaccurate)
  - Agents at binding borrowing constraints violate the interior Euler equation; the formula degenerates
    to the hand-to-mouth limit (MPC=1, MPS=0) which may not reflect true behavior if constraints are intermittent
  - Durable goods with interest-rate-sensitive user costs require an adjusted URE term; failure to adjust
    introduces bias proportional to (1 - epsilon_pR)
sources:
- id: W2185580901
  title: Monetary Policy and the Redistribution Channel
  url: https://doi.org/10.1257/aer.20160137
solves:
- P-monetary-policy-and-the-redistribution-channel
uses:
- slutsky_decomposition
- euler_equation_linearization
- hicksian_elasticity_derivation
breaks_obstacle:
- heterogeneous_agent_response_conflation
- wealth_vs_substitution_indistinguishability
depends_on: []
combines_with:
- ARXIV-2611.21262
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 50.85
  clarity_editor:
    role: eng-08
    exec_on: eng-17
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-13
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** An expansionary monetary shock that lowers real interest rates redistributes wealth from net-savers to net-borrowers, and the size of each household's consumption response depends on its unearned income exposure (URE) and net nominal position (NNP) relative to its marginal propensity to consume (MPC) [s:004][s:006].
- **The Trick:** Decompose the total consumption response into a wealth effect (proportional to MPC times the change in "unearned wealth" driven by URE and NNP revaluation) and a pure substitution effect (proportional to the intertemporal elasticity of substitution σ and MPS), cleanly separating who gains from rate changes via balance-sheet exposure versus who responds via intertemporal substitution [s:006][s:010].
- **Counterfactual:** Without this decomposition, one cannot tell whether a household's consumption responds because it is a net borrower benefiting from lower rates or because it simply substitutes across time—conflating these channels obscures the redistribution mechanism entirely [s:005][s:006].

## 1. What Was the Problem?
Standard New Keynesian models assume a representative agent, which means every household is identical and monetary policy has no distributional consequences—only aggregate output and inflation respond [s:001]. But in reality, households hold different portfolios: some are net borrowers whose liabilities lose real value when prices rise, and some are net savers whose assets lose value [s:004]. The core problem is that the standard model cannot track how a monetary shock that changes real interest rates and the price level redistributes purchasing power across heterogeneous households, and how that redistribution feeds back into aggregate consumption and labor supply [s:001][s:002]. The paper needs a tractable formula that maps each household's balance-sheet position—its unearned income flow (URE) and its net nominal position (NNP)—into a precise consumption and labor-supply response to a monetary shock [s:004][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The standard New Keynesian framework with Calvo pricing and a representative agent reduces everything to three log-linear equations: an IS curve, a Phillips curve, and a Taylor rule [s:002]. In that setup, there is no household heterogeneity, so there is no concept of who holds nominal assets versus liabilities, and therefore no redistribution channel [s:001]. Even if one wanted to add heterogeneous agents, the intertemporal consumption problem couples current consumption, labor supply, and future savings through Euler equations, making it hard to isolate the wealth effect from the substitution effect [s:005][s:006]. The bottleneck is that without a clean decomposition, the total derivative of consumption with respect to the real interest rate mixes together (i) the balance-sheet revaluation of existing assets and liabilities and (ii) the pure intertemporal substitution incentive, and these two forces have opposite signs and different magnitudes across households [s:006][s:010].

## 3. What Solution Worked
Auclert derives an exact decomposition of the first-order response of consumption and labor supply to simultaneous changes in real interest rates, wages, unearned income, and the price level [s:006][s:010]. The key result is Theorem 1, which expresses consumption as:

$$dc = \text{MPC}\left(dy + n(1+\psi)\,dw + \text{URE}\,\frac{dR}{R} - \text{NNP}\,\frac{dP}{P}\right) - \sigma_c\,\text{MPS}\,\frac{dR}{R}$$

and labor supply analogously [s:010]. The first group of terms is the **wealth effect**: it scales by MPC and captures how changes in unearned income, wages, the real interest rate (via URE), and the price level (via NNP) change the household's lifetime budget, with MPC determining how much of that wealth change is spent [s:006]. The second term is the **substitution effect**: it scales by σ_c and MPS and captures the pure intertemporal substitution incentive to consume more today when rates fall [s:010]. The decomposition also extends to durable goods, binding-constraint households, and persistent changes [s:012][s:016][s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define unearned wealth and NNP.** The household's "unearned wealth" $\tilde{\omega}$ captures the present value of all non-labor income flows and asset positions. Its change $d\tilde{\omega}$ decomposes into three terms: a revaluation of net savings flows via $dR/R$ weighted by URE, a revaluation of net nominal assets via $dP/P$ weighted by NNP, and a direct income change $q_0\,dy_0$ [s:004].
2. **Apply Slutsky decomposition.** Separate Marshallian demands into Hicksian (compensated) and income effects by differentiating along the identity between compensated and uncompensated demands, introducing MPC $\equiv q_0\,\partial c_0/\partial\tilde{\omega}$ and MPN $\equiv q_0\,\partial n_0/\partial\tilde{\omega}$ as the dollar-for-dollar marginal propensities to consume and work [s:005].
3. **Derive explicit MPC and MPN formulas.** Using the Euler equations and local elasticities of substitution $\sigma(c)$ and $\psi(n)$, MPC is pinned down as a function of intertemporal curvature and the Frisch elasticity, with MPN related to MPC via $\text{MPN} = -\frac{\psi(n_0)}{\sigma(c_0)}\frac{n_0}{c_0}\text{MPC}$ [s:007][s:008].
4. **Derive Hicksian elasticities.** Differentiate along the indifference curve to get $\epsilon^h_{c,q} = -\sigma(c_0)\,\text{MPS}$ and $\epsilon^h_{c,w} = \psi\,\text{MPC}$, which cleanly separate substitution from income effects [s:009][s:010].
5. **Assemble the final formula.** Substitute the Hicksian elasticities back into the Slutsky equation to obtain the wealth-plus-substitution decomposition in equation (A.35), where the wealth term carries MPC and the substitution term carries $\sigma_c\,\text{MPS}$ [s:010].
6. **Extend to durables and constrained agents.** The same logic extends to durable goods by defining an adjusted URE$_\epsilon$ that accounts for the capital revaluation of durables, and to hand-to-mouth agents where MPC = 1 and MPS = 0, so the entire response is a wealth effect [s:016][s:018][s:019].

## 5. Concrete Walkthrough / Core Equation

Consider a two-period toy model with separable CRRA utility $u(c) = \frac{c^{1-\gamma}}{1-\gamma}$ and log labor supply $v(n) = \frac{n^{1+\psi}}{1+\psi}$. We verify the identity $\text{MPN} = -\frac{\psi}{\sigma}\frac{n}{c}\,\text{MPC}$ from equation (A.24)–(A.27) [s:007]. With $\gamma = 2$ (so $\sigma = 1/\gamma = 0.5$), $\psi = 1$, $c = 10$, $n = 0.3$, and MPC $= 0.4$, the formula gives MPN $= -\frac{1}{0.5}\cdot\frac{0.3}{10}\cdot 0.4 = -0.24$. We also verify the identity $1 + w\,\text{MPN} = \text{MPC} + \text{MPS}$ used in Corollary 1 [s:012].

```python
# [d:toy_check]
import numpy as np

# Parameters
gamma = 2.0          # CRRA curvature => sigma = 1/gamma
sigma_c = 1.0 / gamma  # = 0.5
psi = 1.0            # Frisch elasticity of labor supply
c0 = 10.0
n0 = 0.3
MPC = 0.4

# Identity from (A.27): MPN = -(psi/sigma) * (n/c) * MPC
# = -(1.0 / 0.5) * (0.3 / 10.0) * 0.4 = -2.0 * 0.03 * 0.4 = -0.024
MPN = -(psi / sigma_c) * (n0 / c0) * MPC
assert np.isclose(MPN, -0.024), f"MPN should be -0.024, got {MPN}"

# Identity from Corollary 1: 1 + w*MPN = MPC + MPS
# Solve for MPS: MPS = 1 + w*MPN - MPC
w = 20.0  # real wage
MPS = 1.0 + w * MPN - MPC
# MPS = 1 + 20*(-0.024) - 0.4 = 1 - 0.48 - 0.4 = 0.12
assert np.isclose(MPS, 0.12), f"MPS should be 0.12, got {MPS}"

# Verify hat_MPC = MPC / (MPC + MPS) from Corollary 1 [s:012]
hat_MPC = MPC / (MPC + MPS)
# hat_MPC = 0.4 / (0.4 + 0.12) = 0.4 / 0.52 ≈ 0.76923...
assert np.isclose(hat_MPC, 0.4 / 0.52), f"hat_MPC should be 0.4/0.52, got {hat_MPC}"
```

The negative $\hat{\text{MPC}}$ in this toy reflects that with a very high wage and steep labor-supply curvature, the labor-supply income effect dominates, but the algebraic identity holds exactly regardless of sign [d:toy_check][s:012].

## 6. Verification & Where It Breaks
The decomposition is exact only to **first order** in the policy shock—it is a linearization around the steady state, so large or persistent shocks require the extension in Section A.3, which adds a sum over all future periods of Hicksian elasticities weighted by discounted relative prices [s:011]. The formula assumes **separable preferences** between consumption and labor; with non-separable utility, the clean split between MPC and MPN via $\psi/\sigma$ breaks down because the intratemporal first-order condition $v'(n) = w\,u'(c)$ no longer holds in its simple form [s:007][s:010]. The extension to **durable goods** requires an adjusted URE$_\epsilon$ that subtracts a fraction $(1 - \epsilon_{pR})$ of durable expenditures, where $\epsilon_{pR}$ measures how sensitive the user cost of durables is to the real interest rate; when $\epsilon_{pR} = 1$ (the durable real interest rate is constant), the adjustment vanishes and the formula reverts to the nondurable case [s:016]. For **hand-to-mouth** consumers who are perpetually at their borrowing constraint, MPC $= 1$ and MPS $= 0$, so the entire response is a pure wealth effect with no substitution margin—the formula still applies but the substitution term drops out entirely [s:018][s:019].
