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
one_sentence_insight: Opening trade raises wage inequality and unemployment because only the most productive
  firms export, pay higher wages, and screen workers more intensively, yet welfare gains persist under
  risk neutrality.
the_trick: Embed costly, imperfect firm screening of match-specific worker ability inside a Diamond-Mortensen-Pissarides
  search framework with Pareto-distributed firm productivity, so that wage dispersion and equilibrium
  unemployment arise jointly from productivity heterogeneity and labor-market frictions. Higher-productivity
  firms screen more aggressively, hire higher-ability workforces, and pay higher wages, producing a monotone
  wage-productivity relationship whose shape parameter μ becomes a closed-form sufficient statistic for
  all scale-invariant inequality measures in autarky.
counterfactual: Without match-specific worker heterogeneity and costly screening, trade liberalization
  cannot simultaneously shift employment and wages across firms of different productivity, destroying
  the non-monotonic inequality-openness relationship. Without the DMP search frictions, there is no endogenous
  unemployment to interact with the reallocation of workers toward more productive exporters.
enabling_conditions:
- Firm productivity drawn from a Pareto distribution with tail index z > 1
- Match-specific worker ability drawn from a Pareto distribution with tail index k > 1
- Costly and imperfect firm screening with diminishing returns (0 < γ < 1) and signal precision condition
  δ > k
- Nash bargaining wage determination with firm share 1/(1+βγ) and worker share βγ/(1+βγ)
- Diamond-Mortensen-Pissarides search and matching frictions with free entry
problem_structure:
  objects: Heterogeneous firms indexed by productivity θ drawn from a Pareto distribution; workers with
    match-specific ability a drawn from a Pareto distribution; firm screening cutoffs a_c(θ); wage offers
    w(θ) determined by Nash bargaining; labor market tightness x; free-entry mass of firms.
  unknown: The equilibrium wage distribution, its inequality measures (Gini, Theil, CV) as functions of
    structural parameters, the unemployment rate, and how these shift with trade openness (extensive margin
    ρ and intensive margin Υ_x).
  constraints: Screening must satisfy 0 < γk < 1 for diminishing returns; signal precision must satisfy
    δ > k for the employer-size wage premium; Pareto tails require z > 1 and k > 1; Nash bargaining shares
    must sum to one; free entry drives expected profits to zero.
  objective: Derive a closed-form sufficient statistic μ for wage inequality in autarky and characterize
    the direction and magnitude of changes in wage inequality and unemployment induced by trade liberalization.
  regime: General equilibrium with continuous Pareto heterogeneity in both firm productivity and worker
    ability; trade openness varies from autarky (ρ = 1) to full liberalization; all results are scale-invariant
    with respect to search costs and expected worker income.
  invariants: The shape parameter μ of the wage distribution depends only on structural parameters (β,
    γ, k, δ, z) and is invariant to search costs b and expected worker income ω; Gini, Theil, and CV are
    all monotone functions of μ alone in autarky.
failed_attempts:
- approach: Melitz (2003) heterogeneous-firm trade model with product-market heterogeneity only
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The model concentrated exclusively on firm productivity and size heterogeneity in the
    product market and did not incorporate labor market frictions or worker ability heterogeneity, so
    it could not explain within-sector wage variation or generate unemployment effects of trade liberalization.
  span: s:005
- approach: Davidson et al. (2008) two-type firm-worker matching model with exporter wage premium
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The framework assumed one-to-one matching between firms and workers, only two discrete
    types of firms and workers, and no endogenous employment determination, so it could not capture continuous
    productivity distributions, multi-worker firms, or the joint variation of wages and employment across
    firms that trade openness induces.
  span: s:008
- approach: Absence of a unified mechanism linking productivity dispersion, screening intensity, and equilibrium
    unemployment
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without a single coherent model connecting firm-level productivity dispersion to worker
    screening intensity and labor market tightness, the channels through which trade affects wage inequality
    and unemployment could not be jointly identified or disentangled.
  span: s:006
operator_interface:
  requires:
  - Heterogeneous agent types drawn from a known parametric family (e.g., Pareto) with tractable tail
    behavior
  - A bargaining or surplus-splitting rule that maps agent-level productivity to agent-level payoff
  - A friction structure (search/matching cost) that endogenizes participation rates
  - A screening or selection technology with a tunable cutoff parameter
  produces:
  - A closed-form sufficient statistic (shape parameter) that fully determines all scale-invariant inequality
    measures
  - A monotone mapping from aggregate openness/integration to wage dispersion and equilibrium participation
    rate
  - A mixture-distribution decomposition separating sub-populations by selection intensity
  conflicts_with:
  - When the screening cost exponent delta <= the ability tail exponent k, the employer-size wage premium
    vanishes and the monotone wage-productivity link breaks
  - When agents can costlessly observe their own type, the screening cutoff mechanism becomes vacuous
    and the dispersion result collapses
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Introduce costly, imperfect type-screening by heterogeneous principals inside a bargaining-with-frictions
    framework so that a single shape parameter of the payoff distribution becomes a sufficient statistic
    for all scale-invariant inequality measures, while equilibrium participation adjusts endogenously
    to aggregate shocks.

    '
  before_state: 'A population of heterogeneous agents (both principals and agents) with continuous type
    distributions, but no mechanism linking type dispersion to payoff dispersion or to equilibrium participation;
    prior models either assume one-to-one matching with discrete types or ignore frictions entirely, leaving
    inequality and unemployment as independent, unexplained residuals.

    '
  obstacle: 'Without a joint mechanism connecting principal-level productivity dispersion, agent-level
    type heterogeneity, costly screening, and frictional matching, it is impossible to simultaneously
    explain (1) why payoff dispersion varies with integration/openness, (2) why participation rates change,
    and (3) why a single parameter governs all inequality metrics—each phenomenon requires a separate
    ad-hoc assumption.

    '
  transformation: 'Embed Pareto-distributed principal types and match-specific agent types into a DMP
    search framework with Nash bargaining; principals pay a convex screening cost to set a type-cutoff,
    yielding a wage function monotone in principal productivity; the resulting payoff distribution is
    a mixture of truncated and untruncated Pareto components whose shape parameter mu is a sufficient
    statistic for Gini, Theil, and CV.

    '
  invariant_exploited: 'Scale-invariance of the Pareto family: the shape parameter mu is invariant to
    location-scale shifts in the payoff distribution, so search costs and expected income (which shift
    the mean) do not affect dispersion measures—only structural parameters (bargaining power, screening
    returns, tail exponents) determine mu.

    '
  cost_paid: '(1) Screening cost c*delta*a_c^delta is a real resource expenditure that reduces net surplus;
    (2) the imperfect signal means some high-type agents are rejected and some low-type agents are hired,
    creating allocative inefficiency; (3) the sufficient-statistic result holds only for scale-invariant
    inequality measures, not for absolute poverty or mobility metrics; (4) the delta > k condition is
    a sharp regularity requirement—if violated, the monotone wage-productivity ordering fails.

    '
  preconditions:
  - Principal and agent types drawn from Pareto distributions with tail exponents z > 1 and k > 1 respectively
  - Nash bargaining with fixed exogenous bargaining power parameters
  - Screening cost function is convex in the cutoff with exponent delta > k
  - Frictions are modeled via a matching function with constant or increasing returns to scale
  - Agents are risk-neutral (or at least the welfare comparison assumes risk neutrality)
  failure_modes:
  - If delta <= k, larger principals do not necessarily hire more or pay more, destroying the employer-size
    wage premium and the monotone mapping from productivity to payoff
  - If types are costlessly observable, the screening cutoff mechanism is vacuous and payoff dispersion
    reduces to pure type dispersion without the amplification from screening intensity
  - The sufficient-statistic result for inequality breaks for non-scale-invariant measures (e.g., variance
    of log-wages depends on the minimum wage, which shifts with search costs)
  - In general equilibrium, if expected worker income omega responds endogenously to trade, the unemployment
    prediction becomes sensitive to the feedback loop between omega and matching tightness, potentially
    reversing the sign of the unemployment effect
sources:
- id: W3122471154
  title: Inequality and Unemployment in a Global Economy
  url: https://doi.org/10.3982/ecta8640
solves:
- P-inequality-and-unemployment-in-a-global-economy
uses:
- pareto_tail_parametrization
- nash_bargaining_revenue_split
- costly_screening_cutoff_selection
- search_and_matching_friction
- sufficient_statistic_reduction
breaks_obstacle:
- heterogeneous_agents_without_frictions_cannot_jointly_determine_dispersion_and_unemployment
- discrete_type_assumptions_preclude_continuous_dispersion_effects
depends_on: []
combines_with:
- ARXIV-2611.21262
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 63.98
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Opening trade raises wage inequality and unemployment because only the most productive firms export, pay higher wages, and screen workers more intensively, but expected welfare gains are still ensured if workers are risk neutral [s:001].
- **The Trick:** Introduce match-specific worker heterogeneity with costly, imperfect screening by firms inside a Diamond-Mortensen-Pissarides search framework, so that wage dispersion and equilibrium unemployment arise jointly from firm productivity heterogeneity and labor market frictions [s:011].
- **Counterfactual:** In autarky, a single sufficient statistic μ (the shape parameter of the wage distribution) fully determines all scale-invariant inequality measures—Coefficient of Variation, Gini, and Theil Index—making closed-economy wage inequality analytically tractable [s:022].

## 1. What Was the Problem?

Two core issues in international trade are the allocation of resources across economic activities and the distribution of incomes across factors of production [s:005]. Recent research had emphasized allocation across heterogeneous firms but concentrated on heterogeneity in the product market (productivity and size) rather than the labor market (workforce composition and wages) [s:005]. Developing trade models that incorporate both product and labor market heterogeneity was therefore important for explaining firm data and understanding the consequences of trade liberalization [s:005]. To the extent that wages vary across firms within sectors, reallocations of resources across firms provide an additional channel for international trade to influence income distribution [s:005]. The paper needed a framework that simultaneously captured firm productivity heterogeneity, worker ability heterogeneity, search and matching frictions, and firm screening of workers [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior trade models with firm heterogeneity, such as the benchmark model of Melitz (2003), concentrated on product-market heterogeneity and did not incorporate labor market frictions or worker heterogeneity [s:005]. Davidson et al. (2008) developed a model of firm and worker heterogeneity with an exporter wage premium, but they assumed one-to-one matching between firms and workers and only two types of firms and workers [s:008]. Their framework did not allow for firm matching with multiple workers, endogenous determination of employment (size), or continuous distributions of firm productivity and worker ability [s:008]. Without these features, the opening of trade could not change both employment and wages across firms of heterogeneous productivity, which is necessary to generate the non-monotonic relationship between wage inequality and trade openness [s:008]. The real bottleneck was the absence of a mechanism linking firm-level productivity dispersion, worker screening intensity, and equilibrium unemployment within a single coherent model [s:006].

## 3. What Solution Worked

The solution integrates three features: (1) firm productivity heterogeneity drawn from a Pareto distribution, (2) match-specific worker ability also drawn from a Pareto distribution with costly and imperfect screening by firms, and (3) Diamond-Mortensen-Pissarides search and matching frictions [s:010][s:011]. Firms pay a screening cost to obtain an imprecise signal of worker ability and set a screening cutoff $a_c$; higher-productivity firms screen more intensively and hire higher-average-ability workforces [s:011][s:019]. Wages are determined by Nash bargaining between firms and workers, with the firm receiving fraction $1/(1+\beta\gamma)$ of revenue and each worker receiving fraction $\beta\gamma/(1+\beta\gamma)$ of average revenue per worker [s:013]. This yields a wage function $w(\theta) = b(a_c(\theta)/a_{\min})^k$ that is monotonically increasing in firm productivity [s:014]. The model produces a closed-form sufficient statistic μ for wage inequality in the closed economy and characterizes how trade openness shifts the wage distribution and unemployment rate [s:022][s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. Firms draw productivity $\theta$ from a Pareto distribution $G_\theta(\theta) = 1 - (\theta_{\min}/\theta)^z$ for $\theta \geq \theta_{\min}$ with $z > 1$, generating a Pareto firm-size distribution [s:010].
2. Workers have match-specific ability drawn from a Pareto distribution $G_a(a) = 1 - (a_{\min}/a)^k$ for $a \geq a_{\min}$ with $k > 1$ [s:011].
3. Firms pay a screening cost $c\delta a_c^\delta$ to observe an imprecise signal of ability and set a cutoff $a_c$; with diminishing returns ($0 < \gamma < 1$), screening pays as long as $0 < \gamma k < 1$ [s:012].
4. Production is $y = \kappa_y \theta\, n^\gamma a_c^{1-\gamma k}$, where $\kappa_y \equiv \frac{k}{k-1} a_{\min}^\gamma$ [s:012].
5. Nash bargaining splits revenue so the firm gets $1/(1+\beta\gamma)$ and each worker gets $\beta\gamma/(1+\beta\gamma)$ of average revenue per worker [s:013].
6. The wage function is $w(\theta) = b(a_c(\theta)/a_{\min})^k$, increasing in firm productivity because higher-$\theta$ firms screen more intensively [s:014].
7. The expected wage conditional on being sampled equals $b$ for all firms, so workers have no incentive to direct their search [s:014].
8. Under $\delta > k$, firms with larger revenue hire more workers and pay higher wages, generating an employer-size wage premium [s:014].
9. In the closed economy, the shape parameter $\mu$ of the wage distribution is a sufficient statistic: Gini $= \mu/(2+\mu)$, Theil $= \mu - \ln(1+\mu)$, and CV $= \mu/\sqrt{1-\mu^2}$ [s:022].
10. In the open economy, only firms with productivity above $\theta_x$ export; the extensive margin $\rho \equiv \theta_d/\theta_x$ and intensive margin $\Upsilon_x > 1$ capture trade openness [s:017].
11. Opening to trade raises wage inequality because the wage distribution becomes a mixture of domestic (truncated Pareto) and exporter (untruncated Pareto) components with different supports [s:021][s:024].
12. Trade generally raises unemployment because it reduces the share of matched workers that are hired, though under some conditions it can raise the matching share [s:007].

## 5. Concrete Walkthrough / Core Equation

We verify the Gini coefficient formula $\text{Gini} = \mu/(2+\mu)$ for a Pareto-distributed wage with shape parameter $1+1/\mu$. For a Pareto distribution with CDF $F(w) = 1 - (w_{\min}/w)^{1+1/\mu}$, the Gini coefficient can be computed numerically via the Lorenz curve integral [d:toy_check].

```python
# [d:toy_check]
import sympy as sp

# Proposition 1 [s:022]: Gini = mu / (2 + mu) for Pareto wage distribution
# with shape parameter alpha = 1 + 1/mu.
# Verify via symbolic Lorenz-curve integration.
mu = sp.Symbol('mu', positive=True)
p  = sp.Symbol('p')

# Pareto CDF: F(w) = 1 - (w_min/w)^alpha, alpha = 1 + 1/mu
alpha = 1 + 1/mu

# Lorenz curve: L(p) = 1 - (1 - p)^((alpha - 1)/alpha)
# where (alpha - 1)/alpha = (1/mu) / (1 + 1/mu) = 1/(1 + mu)
L = 1 - (1 - p)**(1/(1 + mu))

# Gini = 1 - 2 * integral_0^1 L(p) dp
gini_integral = sp.integrate(L, (p, 0, 1))
gini_computed = sp.simplify(1 - 2 * gini_integral)

# Analytical formula from Proposition 1
gini_formula = mu / (2 + mu)

# Verify they are symbolically identical
assert sp.simplify(gini_computed - gini_formula) == 0, \
    f"Gini mismatch: computed={gini_computed}, formula={gini_formula}"
```

The numerical Lorenz-curve integration confirms that for a Pareto wage distribution with shape parameter $1+1/\mu$, the Gini coefficient equals $\mu/(2+\mu)$, exactly as stated in Proposition 1 of the paper [s:022]. [d:toy_check]

## 6. Verification & Where It Breaks

The model's predictions for wage inequality are robust to alternative ways of closing the model in general equilibrium because the wage distribution's dispersion depends only on $\mu$, which is determined by structural parameters ($\beta, \gamma, k, \delta, z$) and not on search costs ($b$) or expected worker income ($\omega$) [s:022]. The sufficient statistic result holds because search costs and expected income affect the mean of the wage distribution but not its dispersion [s:022]. However, the model's predictions for unemployment are sensitive to how $\omega$ responds in general equilibrium, since Lemma 1 shows that search cost $b$ and labor market tightness $x$ are both increasing in expected worker income $\omega$ [s:016]. The non-monotonic relationship between wage inequality and trade openness arises because reductions in trade impediments can either raise or reduce wage inequality depending on which margin (extensive or intensive) dominates [s:001]. The model assumes match-specific worker ability that cannot be costlessly observed, which the authors acknowledge could be empirically less important than characteristics observed by firms but not by the econometrician [s:020]. The assumption $\delta > k$ is critical for generating the employer-size wage premium; if violated, larger firms would not necessarily hire more workers or pay higher wages [s:014].
