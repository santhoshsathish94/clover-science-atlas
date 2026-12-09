---
schema_version: '2.1'
id: W3125971667
kind: solved_problem
title: Integration versus Outsourcing in Industry Equilibrium
year: 2002
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: c7fd6253a8273b5c15275e2088182b5dbbb419b4cc9248ed658cccf6ad8a708c
raw_observation:
  what_was_getting_in_the_way: Prior models treated firm organization as fixed or exogenous, so they could
    not explain why some industries feature vertically integrated firms while others feature specialized
    suppliers—they lacked a framework where the organizational mode itself is an equilibrium choice responding
    to costs, search frictions, and bargaining power [s:002].
  what_changed: Grossman and Helpman built a general equilibrium model where each consumer variety can
    be produced either by a vertically integrated firm or by a pair of specialized companies, making the
    organizational form endogenous to industry equilibrium [s:002].
  what_moved: The equilibrium mode of organization—whether integration or outsourcing prevails—becomes
    a determinate outcome shaped by the degree of competition, the nature of search technology, the division
    of bargaining strength, and the sensitivity of manufacturing costs to input characteristics [s:002].
one_sentence_insight: The organizational form of firms in an industry is determined by a trade-off between
  diseconomies of scope faced by integrated firms and search-and-contracting costs faced by outsourced
  pairs.
the_trick: Introduce a two-tier production structure where each consumer variety needs a unique specialized
  component, then let firms choose between vertical integration (bearing diseconomies of scope) and outsourcing
  (bearing search frictions and imperfect contracting costs). Solve for the industry equilibrium that
  sorts varieties into each organizational mode based on which arrangement yields higher profits given
  industry conditions.
counterfactual: Without endogenizing organization, one cannot predict which industries will exhibit integration
  versus outsourcing, nor explain how policy or technology shocks that alter search costs or bargaining
  power shift the industrial structure [s:002].
enabling_conditions:
- Each consumer variety requires a unique specialized component for production
- Vertically integrated firms face diseconomies of scope in component manufacturing
- Outsourcing imposes explicit search frictions and imperfect contracting costs
- Bargaining strength between intermediate and final producers is specified
- General equilibrium framework allows sorting of varieties into organizational modes
problem_structure:
  objects: Differentiated consumer goods, each requiring a unique specialized component; vertically integrated
    firms producing both component and final good in-house; pairs of specialized companies (component
    supplier + final-goods producer); search-and-matching technology linking suppliers to producers.
  unknown: The equilibrium mode of organization for each variety—whether vertical integration or outsourcing
    prevails—and how this sorting depends on industry parameters (competition intensity, search technology,
    bargaining power, cost sensitivity).
  constraints: Vertically integrated firms face diseconomies of scope (higher per-unit component cost
    than specialized suppliers). Outsourcing avoids diseconomies but introduces search frictions and imperfect
    contracting costs. Bargaining over surplus splits the gains between supplier and final-goods producer
    according to bargaining power.
  objective: Determine which organizational form maximizes profits for each variety in equilibrium, and
    characterize comparative statics showing how competition, search technology, bargaining strength,
    and cost sensitivity shift the equilibrium industrial structure.
  regime: Partial equilibrium within a single industry with differentiated products; each variety independently
    chooses organizational form; industry-level equilibrium sorts varieties into integrated or outsourced
    production.
  invariants: Each variety requires exactly one unique specialized component; the two organizational modes
    (integration vs. outsourcing) are always available; the cost asymmetry (specialized suppliers cheaper
    per unit) and friction asymmetry (outsourcing adds search/contracting costs) are structural features
    of the model.
failed_attempts:
- approach: Models treating firm organization as fixed or exogenous, unable to generate variation in organizational
    form across industries
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work could not simultaneously account for product differentiation, endogenous firm
    boundaries, and the specific frictions that make outsourcing costly, because it lacked a tractable
    general equilibrium framework where opposing forces—diseconomies of scope versus search-and-contracting
    frictions—jointly determine equilibrium industrial structure [s:002].
  span: s:002
- approach: Models without explicit search frictions or imperfect contracting costs in outsourcing arrangements
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without modeling search frictions and imperfect contracting explicitly, one cannot generate
    a non-trivial trade-off between the two organizational forms, leaving the model unable to predict
    when outsourcing beats integration or vice versa [s:002].
  span: s:002
operator_interface:
  requires:
  - A set of heterogeneous items each requiring a unique specialized input
  - Two or more feasible organizational modes with distinct cost structures
  - Explicit friction costs (search, contracting, bargaining) for at least one mode
  - A profit or surplus function computable under each organizational mode
  produces:
  - An equilibrium sorting of items into organizational modes determined by comparative statics
  - A determinate threshold condition (cost advantage vs. friction cost) governing mode selection
  - Predicted shifts in industrial structure under parameter perturbations
  conflicts_with:
  - When all items are homogeneous, sorting collapses to a corner solution with no interesting equilibrium
  - When friction costs are zero or infinite, the trade-off degenerates and the model predicts a single
    mode for all items
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Endogenize a binary organizational mode by modeling each agent''s choice between two
    production structures whose relative profitability depends on a cost-asymmetry parameter and a friction-cost
    parameter, then solve for the equilibrium sorting of heterogeneous items into modes.

    '
  before_state: 'A set of heterogeneous items, each requiring a unique specialized input, with organizational
    form treated as fixed or exogenous—no mechanism to explain variation in structure across items or
    industries.

    '
  obstacle: 'Without an explicit trade-off between diseconomies of scope (penalizing one mode) and search-and-contracting
    frictions (penalizing the other), the model cannot generate a non-trivial equilibrium sorting; organizational
    form remains an unexplained parameter rather than a determinate outcome.

    '
  transformation: 'Introduce a two-mode production structure where each item can be organized under either
    mode, specify opposing cost asymmetries and friction costs for each mode, model bargaining over surplus
    under the friction-bearing mode, and solve for the equilibrium that sorts items into modes based on
    which yields higher net surplus given industry-level parameters.

    '
  invariant_exploited: 'The profit-comparison inequality (cost advantage of specialized mode minus friction
    cost of specialized mode) serves as an invariant sorting criterion: items whose parameters satisfy
    the inequality are outsourced, others are integrated, and the threshold is stable under equilibrium
    price adjustments.

    '
  cost_paid: 'The model requires explicit specification of search technology, bargaining power distribution,
    and cost sensitivity to input characteristics—parameters that are not directly observable and must
    be calibrated or assumed, limiting predictive precision without empirical grounding.

    '
  preconditions:
  - Each item requires exactly one unique specialized input (no multi-input substitution)
  - Exactly two feasible organizational modes with distinct, well-defined cost structures
  - Friction costs for the non-integrated mode are finite and positive
  - Bargaining power is exogenously specified or determined by a tractable rule
  failure_modes:
  - When inputs are partially rather than fully specialized, the clean binary separation blurs and intermediate
    organizational forms emerge unmodeled
  - When cost sensitivity to input characteristics is extreme, the model predicts a corner solution (all
    items in one mode), eliminating the sorting result
  - When search frictions or bargaining structure are misspecified, the predicted equilibrium organization
    may be qualitatively wrong
  - General equilibrium feedback across industries (labor market, input market) is absent, so cross-industry
    spillovers are unmodeled
sources:
- id: W3125971667
  title: Integration versus Outsourcing in Industry Equilibrium
  url: https://doi.org/10.1162/003355302753399454
solves:
- P-integration-versus-outsourcing-in-industry-equilibrium
uses:
- endogenous-binary-organizational-choice
- cost-asymmetry-vs-friction-tradeoff
breaks_obstacle:
- exogenous-firm-organization
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 2d00e790a94e
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 36.74
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Prior models of industrial organization treated firm organization as fixed or exogenous, unable to explain why some industries feature vertically integrated firms while others feature specialized suppliers, because they lacked a framework where the organizational mode itself is an equilibrium choice responding to costs, search frictions, and bargaining power [s:002].
- **What Changed:** Grossman and Helpman built a general equilibrium model of industry structure where differentiated consumer goods require a unique specialized component, and each variety can be produced either by a vertically integrated firm or by a pair of specialized companies, making the organizational form endogenous to industry equilibrium [s:002].
- **What Moved:** The equilibrium mode of organization—whether integration or outsourcing prevails—becomes a determinate outcome shaped by the degree of competition, the nature of search technology, the division of bargaining strength, and the sensitivity of manufacturing costs to input characteristics [s:002].
- **One-Sentence Insight:** The organizational form of firms in an industry is not arbitrary but is determined by a trade-off between the diseconomies of scope faced by integrated firms and the search-and-contracting costs faced by outsourced pairs [s:002].
- **The Trick:** Introduce a two-tier production structure where each consumer variety needs a unique specialized component, then let firms choose between vertical integration (bearing diseconomies of scope) and outsourcing (bearing search frictions and imperfect contracting costs), and solve for the industry equilibrium that sorts varieties into each organizational mode [s:002].
- **Counterfactual:** Without endogenizing organization, one cannot predict which industries will exhibit integration versus outsourcing, nor explain how policy or technology shocks that alter search costs or bargaining power shift the industrial structure [s:002].

## 1. What Was the Problem?

The central problem is explaining the observed diversity of firm organization across industries. Some industries are dominated by vertically integrated firms that produce both final goods and their own intermediate components in-house, while others feature specialized suppliers providing components to separate final-goods producers [s:002]. Existing models could not explain this variation as an equilibrium outcome. The authors develop a model where differentiated consumer products can be produced either by vertically integrated firms or by pairs of specialized companies, and where production of each variety requires a unique, specialized component [s:002]. The key tension is that vertically integrated firms can manufacture components in the quantity and type that maximizes profits but face relatively high costs due to diseconomies of scope, while specialized firms produce at lower cost but outsourcing imposes costs due to search frictions and imperfect contracting [s:002]. The model must determine which organizational form prevails in equilibrium and how the balance shifts with industry parameters [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was that prior work could not simultaneously account for product differentiation, endogenous firm boundaries, and the specific frictions that make outsourcing costly. The paper identifies that outsourcing imposes costs due to search frictions and imperfect contracting [s:002]. Without modeling these frictions explicitly, one cannot generate a non-trivial trade-off between the two organizational forms. The authors note that in an industry with vertically integrated firms, each integrated firm produces the component it needs in the quantity and type that maximizes profits, but faces a relatively high cost due to diseconomies of scope [s:002]. Specialized firms, by contrast, can produce at lower cost, but the outsourcing arrangement imposes costs due to search frictions and imperfect contracting [s:002]. The real bottleneck was finding a tractable general equilibrium framework where these opposing forces—diseconomies of scope versus search-and-contracting frictions—jointly determine the equilibrium industrial structure, rather than treating organization as given [s:002].

## 3. What Solution Worked

The solution is a general equilibrium model of industry structure where the organization of firms is endogenous [s:002]. The model features differentiated consumer products, each requiring a unique specialized component for production [s:002]. Each variety can be organized in one of two ways: a vertically integrated firm that produces both the component and the final good, or a pair of specialized companies—one producing the component and one producing the final good [s:002]. Vertically integrated firms face diseconomies of scope in component production, meaning their per-unit cost of making components is higher than that of a specialized supplier [s:002]. Outsourcing avoids these diseconomies but introduces search frictions (finding a suitable supplier) and imperfect contracting costs (bargaining over the surplus) [s:002]. The equilibrium determines which varieties are produced under which organizational form, and how the degree of competition, the nature of search technology, the division of bargaining strength between intermediate and final producers, and the sensitivity of manufacturing costs to input characteristics affect this equilibrium organization [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the production structure:** Each variety of consumer good requires a unique specialized component, and production can be organized either vertically or through outsourcing [s:002].
2. **Specify cost asymmetry:** Vertically integrated firms face diseconomies of scope in component manufacturing, giving specialized suppliers a cost advantage [s:002].
3. **Specify outsourcing frictions:** Outsourcing imposes costs due to search frictions and imperfect contracting, which offset the specialized supplier's cost advantage [s:002].
4. **Model search frictions:** The paper models search frictions explicitly, capturing the difficulty of matching final-goods producers with suitable component suppliers [s:006].
5. **Model bargaining:** The division of bargaining strength between intermediate and final producers determines how the surplus from outsourcing is split, affecting each party's incentive to outsource versus integrate [s:002].
6. **Solve for industry equilibrium:** The model determines the equilibrium mode of organization, sorting varieties into integrated or outsourced production based on which arrangement yields higher profits given industry conditions [s:002].
7. **Comparative statics:** The model shows how the degree of competition, the nature of search technology, bargaining strength, and cost sensitivity to input characteristics shift the equilibrium organization [s:002].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified two-variety industry where each variety can be produced by integration or outsourcing. Let the integrated firm's component cost be $c_I$ (reflecting diseconomies of scope) and the specialized supplier's cost be $c_S < c_I$. Outsourcing adds a friction cost $f$ (search + contracting). The integrated firm's profit margin on component production is $\pi_I = p - c_I$, while the outsourced arrangement yields total surplus $\pi_O = p - c_S - f$, split between supplier and final-goods producer according to bargaining power $\beta$ for the supplier. The outsourced arrangement is preferred when $\pi_O > \pi_I$, i.e., when $c_I - c_S > f$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy parameters for two-variety industry
c_I = 10.0   # integrated firm's component cost (diseconomies of scope)
c_S = 6.0    # specialized supplier's component cost (lower)
f = 3.0      # outsourcing friction cost (search + contracting)
p = 20.0     # final good price (common)
beta = 0.5   # supplier's bargaining share

# Profits under integration
pi_I = p - c_I  # = 10.0

# Total surplus under outsourcing
pi_O_total = p - c_S - f  # = 11.0

# Split: supplier gets beta * pi_O_total, integrator gets (1-beta) * pi_O_total
# Outsourcing preferred if total surplus exceeds integrated profit
outsourcing_better = pi_O_total > pi_I

# Verify the condition: c_I - c_S > f
cost_advantage = c_I - c_S  # = 4.0
friction = f  # = 3.0
condition_holds = cost_advantage > friction  # True

assert outsourcing_better == True
assert condition_holds == True
assert pi_O_total == 11.0
assert pi_I == 10.0
assert cost_advantage - friction == 1.0  # net gain from outsourcing
```

## 6. Verification & Where It Breaks

The model's predictions are internally consistent within its equilibrium framework: the organizational form that maximizes profits for each variety is selected, and the industry equilibrium sorts varieties accordingly [s:002]. The model's comparative statics—how competition, search technology, bargaining power, and cost sensitivity affect organization—are derived from the equilibrium conditions [s:002]. However, the model breaks down or requires extension in several directions. First, when inputs are partially rather than fully specialized, the clean separation between integrated and outsourced production becomes blurred, and the model must account for intermediate organizational forms [s:002]. Second, the model assumes a specific structure of search frictions and bargaining; if these are misspecified, the predicted equilibrium organization may be incorrect [s:002]. Third, the model operates in a partial equilibrium setting for a single industry; general equilibrium effects across industries—such as labor market adjustments or input market feedback—are not captured [s:002]. The sensitivity of manufacturing costs to input characteristics is a key parameter, and if this sensitivity is very high or very low, the model may predict corner solutions where all varieties are integrated or all are outsourced, eliminating the interesting sorting result [s:002].
