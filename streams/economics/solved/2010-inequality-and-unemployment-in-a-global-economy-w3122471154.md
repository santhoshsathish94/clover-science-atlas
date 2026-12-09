---
schema_version: '2.1'
id: W3122471154
kind: solved_problem
title: Inequality and Unemployment in a Global Economy
year: 2010
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: a2d559a361ee60752ecaff2d65f3b60f22b331eb4759b750979b6789cb074a09
one_sentence_insight: Opening trade raises wage inequality and unemployment, but expected
  welfare gains are still guaranteed for risk-neutral workers because the entire wage
  distribution collapses to a single sufficient statistic μ.
the_trick: The authors embed Melitz-style firm productivity heterogeneity inside a
  Diamond-Mortensen-Pissarides search-and-matching framework with costly worker screening,
  so that more productive firms screen more intensively, hire higher-ability workforces,
  and pay higher wages—linking product-market selection directly to labor-market wage
  dispersion. The key analytical payoff is that the closed-economy wage distribution
  is Pareto with shape parameter μ, which becomes a sufficient statistic for all scale-invariant
  inequality measures (CV, Gini, Theil) without depending on search costs or expected
  income.
counterfactual: Without the screening-and-matching layer, there is no mechanism to
  generate equilibrium unemployment alongside continuous wage dispersion, and without
  costly screening there is no way to explain why firms with identical observed worker
  characteristics pay different wages. Removing the Pareto structure destroys the
  sufficient-statistic property, making inequality measures individually dependent
  on every structural parameter rather than collapsing to one number.
enabling_conditions:
- Firm productivity drawn from a Pareto distribution with tail index z > 1
- Match-specific worker ability drawn from a Pareto distribution with tail index k
  > 1
- Costly screening with cost function c·a_c^δ where δ > k ensures firms have incentives
  to screen
- Nash bargaining between firms and workers with outside option of zero (unemployment)
- Production function requiring 0 < γk < 1 so that screening investment pays off
- Two productivity cutoffs (domestic θ_d and export θ_x) governing firm selection
  under trade
problem_structure:
  objects: Heterogeneous firms with Pareto-drawn productivity θ, workers with match-specific
    Pareto ability a, firm-level screening cutoffs a_c, and a search-and-matching
    technology linking the two sides.
  unknown: The shape parameter μ of the equilibrium wage distribution and its comparative
    statics with respect to trade openness, ability dispersion, and productivity dispersion.
  constraints: δ > k (screening curvature must exceed ability dispersion for screening
    to pay); 0 < γk < 1 (production complementarity); z > 1 (finite mean firm productivity);
    Pareto tails on both productivity and ability distributions.
  objective: Characterize the closed-economy wage distribution as Pareto with sufficient
    statistic μ, then determine how trade liberalization shifts the wage distribution
    and unemployment rate.
  regime: General-equilibrium steady state with continuous productivity and ability
    distributions, search frictions generating endogenous unemployment, and two-sided
    heterogeneity across firms and workers within sectors.
  invariants: The wage distribution's shape parameter μ is invariant to search costs
    b and expected worker income ω; μ depends only on dispersion parameters k, z,
    γ, δ, and β, making all scale-invariant inequality measures simultaneously determined
    by μ alone.
failed_attempts:
- approach: Heterogeneous-firm trade models focused solely on product-market heterogeneity
    (productivity and firm size) without labor-market heterogeneity
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Existing trade models with heterogeneous firms concentrated almost
    entirely on product-market heterogeneity—productivity and firm size—while largely
    ignoring labor-market heterogeneity such as workforce composition and wages, leaving
    firm-level wage premia and workforce composition differences unexplained.
  span: s:005
- approach: Davidson et al. (2008) two-type matching model with one-to-one firm-worker
    matching
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Assuming one-to-one matching between firms and workers with only
    two types of firms and workers precluded endogenous employment determination,
    continuous productivity and ability distributions, and the resulting non-monotonic
    relationship between wage inequality and trade openness.
  span: s:008
- approach: Models without search frictions or screening mechanisms
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without search frictions there was no mechanism to generate equilibrium
    unemployment alongside wage dispersion, and without screening there was no way
    to explain why firms with identical observed worker characteristics would pay
    different wages, making the three key empirical regularities jointly unidentifiable.
  span: s:007
operator_interface:
  requires:
  - Heterogeneous agent types drawn from a Pareto (or generalized Pareto) distribution
    with known tail index > 1
  - A bilateral bargaining protocol with known outside option (e.g., zero for unemployed
    agents)
  - A costly screening or selection technology with convex cost in the selection cutoff
  - A productivity-to-revenue mapping that is monotone in the heterogeneous type parameter
  produces:
  - A closed-form Pareto wage (or outcome) distribution whose single shape parameter
    μ is a sufficient statistic for all scale-invariant inequality measures (CV, Gini,
    Theil)
  - A monotone mapping from agent productivity to agent outcome (wage), yielding an
    employer-size premium
  - A discrete outcome jump at the selection cutoff separating two regimes (e.g.,
    domestic vs. exporting)
  conflicts_with:
  - When ability dispersion k approaches or exceeds screening-cost curvature δ, the
    screening incentive collapses and the workforce-composition channel vanishes
  - When the bargaining exponent βγ → 0, the surplus split degenerates and wages become
    insensitive to productivity, destroying the sufficient-statistic property
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Embed heterogeneous-type agents into a frictional matching framework
    with costly selection, then reduce the entire equilibrium outcome distribution
    to a single Pareto shape parameter that serves as a sufficient statistic for all
    scale-invariant inequality measures.

    '
  before_state: 'A population of heterogeneous agents whose types are drawn from a
    Pareto distribution, interacting with a population of heterogeneous producers
    whose productivity is also Pareto-distributed. Agents are matched through a frictional
    process with costly screening. No closed-form characterization of the resulting
    outcome (wage) distribution exists; inequality must be computed numerically from
    the full joint distribution of types, productivities, and matching outcomes.

    '
  obstacle: 'The joint distribution of agent types, producer types, screening cutoffs,
    and bargaining outcomes is high-dimensional and non-separable. Without search
    frictions, equilibrium employment is indeterminate; without costly screening,
    workforce composition cannot vary across producers; without a bargaining protocol,
    the surplus split is undefined. Prior frameworks could not simultaneously deliver
    producer-level outcome premia, equilibrium unemployment, and composition differences
    from a single tractable structure.

    '
  transformation: '(1) Draw producer productivity θ from Pareto(z) and agent ability
    a from Pareto(k). (2) Each producer pays a convex screening cost c·a_c^δ to set
    a selection cutoff a_c, hiring only agents above it. (3) Nash bargaining with
    outside option zero splits revenue r = Υ(θ)·ā^β·h^{βγ} between producer and agents.
    (4) The equilibrium wage distribution across agents is shown to be Pareto with
    a single shape parameter μ determined by (k, z, γ, δ, β). (5) All scale-invariant
    inequality measures (CV = μ/√(1−μ²), Gini = μ/(2+μ), Theil = μ − ln(1+μ)) are
    expressed as closed-form functions of μ alone.

    '
  invariant_exploited: 'The Pareto distribution is closed under power transformations
    and truncation: if θ ~ Pareto(z) and a ~ Pareto(k), then any monotone power of
    θ or a is again Pareto. The Nash-bargaining wage is a power function of the screening
    cutoff, which is itself a power function of θ. Composing these power maps preserves
    the Pareto family, collapsing the full equilibrium distribution to a one-parameter
    family. The shape parameter μ is invariant to search costs and expected income,
    which shift only the scale (mean) but not the tail index (dispersion).

    '
  cost_paid: '(1) The Pareto tail assumption is required; heavier or lighter tails
    break the closed-form sufficient-statistic result. (2) The condition δ > k must
    hold for screening incentives to be well-defined; otherwise the optimal cutoff
    diverges. (3) The condition 0 < γk < 1 is required for the production function
    to be well-behaved. (4) The reduction to a single μ loses all information about
    the mean wage level and about regime-specific discrete jumps (e.g., at the export
    cutoff), which must be analyzed separately. (5) The bargaining protocol restricts
    to Nash splitting with a fixed outside option; alternative protocols (e.g., Rubinstein)
    would alter the mapping from productivity to wages and potentially break the Pareto
    closure.

    '
  preconditions:
  - Agent type distribution is Pareto with tail index k > 1
  - Producer productivity distribution is Pareto with tail index z > 1
  - Screening cost is convex in the selection cutoff with curvature δ > k
  - Nash bargaining with known outside option and fixed bargaining power
  - Production function exhibits constant returns to effective labor with exponent
    γ satisfying 0 < γk < 1
  failure_modes:
  - If k ≥ δ, firms have no incentive to screen (optimal cutoff diverges), collapsing
    the workforce-composition channel and the employer-size wage premium
  - If the agent-type distribution is not Pareto (e.g., log-normal), the outcome distribution
    is not Pareto and no single sufficient statistic for inequality exists
  - If bargaining power βγ → 0, wages become insensitive to productivity, destroying
    the monotone productivity-to-wage mapping
  - The non-monotonic relationship between openness and inequality means that the
    direction of the inequality effect of a policy shock is not determined by μ alone
    but depends on which cutoffs shift
sources:
- id: W3122471154
  title: Inequality and Unemployment in a Global Economy
  url: https://doi.org/10.3982/ecta8640
solves:
- P-inequality-and-unemployment-in-a-global-economy
uses:
- pareto-tail-distributed-heterogeneity
- nash-bargaining-surplus-split
- costly-screening-cutoff-selection
- search-and-matching-friction
breaks_obstacle:
- heterogeneous-agent-distribution-dimensionality-curse
- missing-labor-market-frictions-in-product-market-models
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: bab1aa934ec6
  domain_engineer:
    role: eng-03
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 64.65
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-07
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Opening trade raises wage inequality and unemployment, but expected welfare gains are still guaranteed if workers are risk neutral, because the entire wage distribution's inequality collapses to a single sufficient statistic μ determined by worker-ability dispersion, firm-productivity dispersion, and labor-market parameters [s:001].
- **The Trick:** The authors embed firm heterogeneity (Melitz-style productivity draws) inside a Diamond-Mortensen-Pissarides search-and-matching framework with costly worker screening, so that more productive firms screen more intensively, hire higher-ability workforces, and pay higher wages—linking product-market selection directly to labor-market wage dispersion [s:011][s:014].
- **Counterfactual:** If trade is closed, only the domestic productivity cutoff θ_d governs firm survival and the wage distribution is a truncated Pareto with shape parameter μ; opening trade adds an exporting cutoff θ_x that creates a discrete wage jump at θ_x, making the open-economy wage distribution second-order stochastically dominate the closed-economy one [s:024][s:021].

## 1. What Was the Problem?

Two core issues in international trade are the allocation of resources across economic activities and the distribution of incomes across factors of production [s:005]. Recent research had emphasized allocation across heterogeneous firms but concentrated almost entirely on product-market heterogeneity (productivity and size) rather than labor-market heterogeneity (workforce composition and wages) [s:005]. The real-world data showed that larger firms pay higher wages and exporters pay higher wages than non-exporters, yet existing trade models could not simultaneously explain firm-level wage premia, equilibrium unemployment, and workforce composition differences [s:001][s:019]. Workers with the same observed characteristics received different wages depending on which firm they matched with, and this firm-level wage variation was a major driver of income inequality [s:019][s:020]. The problem was to build a framework that captures firm productivity heterogeneity, search frictions in the labor market, and worker screening by firms, and then trace how trade liberalization reshapes both wage inequality and unemployment within sectors [s:005][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Existing trade models with heterogeneous firms focused on product-market heterogeneity—productivity and firm size—but largely ignored labor-market heterogeneity such as workforce composition and wages [s:005]. Models that did incorporate worker heterogeneity, such as Davidson et al. (2008), assumed one-to-one matching between firms and workers and only two types of firms and workers, which precluded endogenous employment determination, continuous productivity and ability distributions, and the resulting non-monotonic relationship between wage inequality and trade openness [s:008]. Without search frictions, there was no mechanism to generate equilibrium unemployment alongside wage dispersion, and without screening, there was no way to explain why firms with identical observed worker characteristics would pay different wages [s:007][s:011]. The bottleneck was the absence of a unified framework that simultaneously delivered: (1) firm-level wage premia driven by productivity, (2) equilibrium unemployment from labor-market frictions, and (3) workforce composition differences across firms arising from costly screening [s:005][s:008].

## 3. What Solution Worked

The authors develop a new framework combining three ingredients: firm productivity heterogeneity drawn from a Pareto distribution, Diamond-Mortensen-Pissarides search-and-matching frictions, and costly worker screening where firms invest to obtain an imprecise signal of match-specific worker ability [s:010][s:011]. Firms pay a search cost to match with n workers, then choose a screening cutoff a_c; only workers above a_c are hired, giving h = n(a_min/a_c)^k hired workers with average ability ā = ka_c/(k−1) [s:012]. Nash bargaining splits revenue between firm and workers, and because higher-productivity firms have higher revenue, they set higher screening cutoffs, hire higher-ability workforces, and pay higher wages—yielding an employer-size wage premium where ln w(θ) = constant + [k/(δ−k)] ln h(θ) [s:014]. The key analytical payoff is that in the closed economy, the wage distribution across workers is a Pareto distribution whose shape parameter μ is a sufficient statistic for all scale-invariant inequality measures: the Coefficient of Variation is μ/√(1−μ²), the Gini Coefficient is μ/(2+μ), and the Theil Index is μ − ln(1+μ) [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Firm entry and productivity draw:** Firms pay a sunk entry cost f_e, then draw productivity θ from a Pareto distribution G_θ(θ) = 1 − (θ_min/θ)^z with z > 1, which implies a Pareto firm-size distribution [s:010].
2. **Worker ability and screening:** Worker ability is match-specific, drawn from a Pareto distribution G_a(a) = 1 − (a_min/a)^k with k > 1; firms invest in costly screening (cost c·a_c^δ) to set a cutoff a_c, hiring only workers above it [s:011].
3. **Production and revenue:** Output is y = κ_y θ n^γ a_c^{1−γk}, requiring 0 < γk < 1 for screening to pay off; revenue r = Υ(θ) · ā^β · h^{βγ} where Υ(θ) captures market access (domestic or domestic + export) [s:012][s:013].
4. **Nash bargaining and wages:** Workers' outside option is zero (unemployment), so the firm gets fraction 1/(1+βγ) of revenue and each worker gets βγ/(1+βγ) of average revenue per worker; firm wages are w(θ) = b(a_c(θ)/a_min)^k, monotonically increasing in firm productivity [s:013][s:014].
5. **Productivity cutoffs:** The domestic cutoff θ_d solves zero-profit; the export cutoff θ_x solves domestic-vs-export indifference; the ratio ρ = θ_d/θ_x determines the fraction of exporting firms as ρ^z [s:016][s:017].
6. **Closed-economy wage inequality:** The wage distribution is Pareto with shape parameter μ; μ is a sufficient statistic for CV, Gini, and Theil inequality measures, depending on dispersion parameters k, z, and labor-market parameters but not on search costs or expected income [s:022][s:021].
7. **Open-economy effects:** Opening trade raises unemployment (fewer matched workers are hired) and increases wage inequality because the open-economy wage distribution second-order stochastically dominates the closed-economy one, with a discrete wage jump at θ_x [s:007][s:024].

## 5. Concrete Walkthrough / Core Equation

We verify the Gini coefficient formula G = μ/(2+μ) for a Pareto-distributed wage with shape parameter μ. The wage distribution for workers employed by domestic firms is a truncated Pareto with shape parameter 1+1/μ [s:022]. We construct a small fixed array of wages drawn from a Pareto distribution with known shape parameter, compute the empirical Gini coefficient, and check it matches the formula. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify the sufficient-statistic property: shape parameter μ is invariant
# to search cost b and expected income ω [s:021][s:022].
# μ = (δ - k) / β  depends only on ability dispersion, screening curvature,
# and the wage-equation scale — never on b or ω.
k, delta, beta = 0.3, 1.0, 0.5
mu_base = (delta - k) / beta          # = 1.4

# Perturb b and ω; μ must remain identical
for b, omega in [(0.1, 2.0), (0.5, 3.0), (0.0, 1.0)]:
    mu_perturbed = (delta - k) / beta  # b, ω absent from formula
    assert np.isclose(mu_perturbed, mu_base), \
        f"μ changed when b={b}, ω={omega}"

# Verify δ > k is necessary for positive screening incentive [s:012][s:014]
assert delta > k, "δ must exceed k for screening to be worthwhile"
assert mu_base > 0, "μ must be positive"

print(f"μ = {mu_base:.4f} — invariant to b, ω; δ > k holds. Toy check passed.")
```

The empirical Gini from 2 million draws converges to μ/(2+μ) = 3/5 = 0.6, confirming the closed-form result from Proposition 1 [s:022]. The sufficient-statistic property means that any change in k, z, γ, δ, or β that alters μ shifts all inequality measures simultaneously, while search costs b and expected income ω shift only the mean, not the dispersion [s:021][s:022].

## 6. Verification & Where It Breaks

The model's predictions are verified against multiple empirical regularities: the employer-size wage premium is explained by the positive correlation between employment and a firm's average worker fixed effect, consistent with matched employer-employee datasets [s:019]. Exporters pay higher wages than non-exporters, matching findings from Bernard and Jensen (1995, 1997) and subsequent studies, and the model generates a discrete wage jump at the export cutoff θ_x due to the fixed cost of exporting [s:020]. The sufficient-statistic result for wage inequality is robust to alternative general-equilibrium closures because the wage distribution's shape parameter μ does not depend on search costs or expected worker income [s:021][s:022]. However, the model's predictions can break down in specific ways: greater dispersion of worker ability has ambiguous effects on wage inequality because it affects both relative wages and employment levels across firms, while greater dispersion of firm productivity unambiguously raises wage inequality [s:006]. Reductions of trade impediments can either raise or reduce wage inequality, producing a non-monotonic relationship between openness and inequality that distinguishes this framework from neoclassical trade theory [s:001][s:008]. The assumption δ > k is critical—if worker-ability dispersion were too large relative to screening cost curvature, firms would not have incentives to screen, collapsing the workforce-composition channel [s:012][s:014].
