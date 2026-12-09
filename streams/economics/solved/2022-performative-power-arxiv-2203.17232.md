---
schema_version: '2.1'
id: ARXIV-2203.17232
kind: solved_problem
title: Performative Power
year: 2022
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: f796223e54720ede7eeb086870ed19f4ee5b62fa0b8c7f5057823f8c8b250afb
one_sentence_insight: A firm's ability to steer participant behavior can be measured
  as a causal quantity without knowing market internals, products, or prices.
the_trick: Reframe performativity — previously treated as a nuisance in machine learning
  — as a measurable power relationship by defining performative power as the supremum
  over firm actions of the average expected distance between participants' data before
  and after the firm acts. This converts an abstract economic concept into a causal
  statistical estimand that requires no equilibrium assumptions or full market specification.
counterfactual: Without this reframing, antitrust regulators remain stuck defining
  markets for multisided digital platforms, a task acknowledged as "another hurdle
  to effective enforcement." No existing concept cleanly captures a platform's steering
  ability in a way that is measurable without full market knowledge.
enabling_conditions:
- A well-defined population of participants with observable data points before and
  after firm intervention
- A metric (distance function) over participant data to quantify behavioral change
- A known or bounded action set for the firm
- Lipschitz continuity of the loss function with respect to the data variable
- Causal identification of the effect of algorithmic actions on participant data
problem_structure:
  objects: A population U of participants, each with data z(u); a firm action set
    F mapping to classifiers or algorithms; a metric dist over data points; a loss
    function ℓ that is L_z-Lipschitz in z.
  unknown: The performative power PP — the supremum over all firm actions of the average
    expected distance between observed and counterfactual participant data — and its
    relationship to the gap between ex-ante and ex-post optimization performance.
  constraints: No knowledge of market structure, prices, products, or equilibrium
    is required or assumed. In strategic classification, participants best-respond
    by adjusting features at a known cost function with fixed labels. The loss must
    be Lipschitz in the data variable for the bound to hold.
  objective: Prove that the gain of ex-post optimization over ex-ante (supervised)
    learning is bounded by 4·L_z·PP, and characterize how PP varies with competition,
    personalization, and outside options.
  regime: Finite-population causal inference regime with a single firm or C competing
    firms; as C→∞ with uniform mixture, individual PP vanishes recovering a static
    economy.
  invariants: The causal structure of participant data under firm intervention is
    invariant to market specification; PP is identifiable from observational causal
    inference alone; any single firm action provides a valid lower bound on PP.
failed_attempts:
- approach: Traditional antitrust market definition and market-share analysis
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Traditional antitrust relies on defining relevant markets, computing
    market shares, and identifying market power relative to a competitive equilibrium,
    but for multisided digital platforms this requires precisely modeling interactions
    between participants, products, and prices — a task acknowledged as extremely
    difficult even by authoritative reports, making market definition "another hurdle
    to effective enforcement."
  span: s:003
- approach: Performative prediction as an optimization challenge (Perdomo et al.,
    2020)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The performative prediction literature treated performativity purely
    as an optimization challenge for the learning algorithm, studying how to find
    better predictors under distribution shift, but no one connected performativity
    to the economic concept of power or proposed a measurable causal quantity capturing
    a firm's steering ability without equilibrium assumptions or full market knowledge.
  span: s:014
- approach: Strategic classification with individual best-responding agents
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The strategic classification literature studied individual best-responding
    agents but focused on single-firm settings without competition or outside options,
    leaving it unable to capture how multiple firms' strategic interactions shape
    participant behavior in realistic multi-platform markets.
  span: s:015
operator_interface:
  requires:
  - A well-defined population U with a metric space on participant data points
  - A specified action set F over which the supremum is taken
  - A loss function that is L-Lipschitz in the data variable with respect to the chosen
    metric
  - A causal model (or at minimum an observational design) enabling counterfactual
    data comparison
  produces:
  - A scalar PP in [0, ∞) quantifying maximum average causal steering effect
  - A Lipschitz-scaled upper bound on the gap between ex-ante and ex-post optimization
    strategies
  - A lower bound on PP from observational display-position effects (via DDD)
  conflicts_with:
  - When the loss function is highly non-smooth or the metric is poorly chosen, the
    Lipschitz bound becomes vacuous
  - When participants can manipulate labels (not just features), the strategic-classification
    instantiation breaks
  - When firms have heterogeneous objectives or asymmetric information, the Nash equilibrium
    analysis does not apply
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Define a scalar causal estimand as the supremum over an action set
    of the average expected distance between observed and counterfactual outcomes,
    then use a Lipschitz-scaled bound on this estimand to certify when a simpler non-steering
    strategy is near-optimal.

    '
  before_state: 'A population of agents whose data distribution is influenced by an
    actor''s decisions, with no formal quantity capturing the actor''s ability to
    shift that distribution; the actor faces a choice between passive prediction and
    active steering but lacks a criterion for when steering matters.

    '
  obstacle: 'The actor''s steering ability is entangled with unknown structural details
    of the environment (market internals, equilibrium, product interactions), making
    it impossible to measure or bound without full specification of the system.

    '
  transformation: 'Reframe the abstract notion of influence as a well-defined causal
    statistical estimand — the supremum over all feasible actions of the average expected
    distance between pre-action and post-action data — requiring only a metric on
    data and a causal model, not equilibrium or structural knowledge. Decompose the
    resulting performative risk into a passive term and a steering term, then bound
    the steering gain by 4·L·PP via Lipschitz continuity of the loss.

    '
  invariant_exploited: 'The average treatment effect structure: PP is an average of
    individual-level causal distances, so it is identifiable from causal inference
    (counterfactual comparisons) without requiring equilibrium assumptions or full
    structural knowledge of the environment.

    '
  cost_paid: 'The supremum over the action set may be intractable in large or continuous
    action spaces; the Lipschitz bound requires a known Lipschitz constant and a well-chosen
    metric; the observational design (DDD) yields only a lower bound, so it cannot
    certify that PP is small.

    '
  preconditions:
  - A metric space on participant data points with a well-defined distance function
  - A specified action set F over which the supremum is taken
  - A loss function that is L-Lipschitz in the data variable with respect to the chosen
    metric
  - A causal model (or observational design) enabling counterfactual data comparison
    for each agent
  failure_modes:
  - When the loss is highly non-smooth or the metric is poorly chosen, the Lipschitz-scaled
    bound becomes vacuous and provides no useful guarantee
  - When agents can manipulate both features and labels (not just features), the strategic-classification
    instantiation of PP breaks down
  - When firms have heterogeneous objectives or asymmetric information, the multi-firm
    Nash equilibrium analysis does not extend
  - When the action space is very large, computing the exact supremum is intractable,
    though any single action gives a valid lower bound
  - The observational design provides only a lower bound on PP, so a firm with low
    observed effects might still have high PP through unobserved channels
sources:
- id: ARXIV-2203.17232
  title: Performative Power
  url: https://arxiv.org/abs/2203.17232
solves:
- P-performative-power
uses:
- causal-counterfactual-distance-averaging
- lipschitz-bounded-loss-decomposition
- supremum-over-action-set
- strategic-best-response-model
breaks_obstacle:
- market-definition-intractability-for-multisided-platforms
- performativity-as-unmeasurable-learning-nuisance
depends_on: []
combines_with:
- ARXIV-2410.12723
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 57.71
  clarity_editor:
    role: eng-08
    exec_on: eng-10
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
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
    exec_on: eng-04
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Performative power measures a firm's causal ability to steer a population of participants by changing its algorithmic actions, and this quantity is identifiable without knowing market internals, products, or prices [s:001].
- **The Trick:** Reframe performativity — usually seen as a learning nuisance — as a measurable power relationship: define performative power as the supremum over firm actions of the average expected distance between participants' data before and after the firm acts, turning an abstract economic concept into a causal statistical estimand [s:009][s:018].
- **Counterfactual:** Without this reframing, antitrust regulators would remain stuck defining markets for multisided digital platforms, a task that "can make market definition another hurdle to effective enforcement" [s:003].

## 1. What Was the Problem?

Digital platforms pose a well-recognized challenge for antitrust enforcement because traditional market definitions and notions of competition map poorly onto multisided digital economies [s:003]. A core difficulty is modeling the complex interactions between market participants, products, and prices — complexity that makes market definition "another hurdle to effective enforcement" [s:003]. The European Commission report calls for "less emphasis on analysis of market definition, and more emphasis on theories of harm and identification of anti-competitive strategies" [s:004]. Beyond market definition, there is a deeper conceptual gap: firms operating recommendation platforms can do more than predict — they can *steer* participants toward more profitable behavior, such as rewarding content creators for consistency or recommending addictive content to viewers [s:008]. No existing economic concept cleanly captures this steering ability in a way that is measurable without full market specification [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Traditional antitrust relies on defining relevant markets, computing market shares, and identifying market power relative to a competitive equilibrium benchmark [s:003]. For multisided digital platforms, this requires precisely modeling interactions between participants, products, and prices — a task acknowledged as extremely difficult even by authoritative reports [s:003]. The performative prediction literature (Perdomo et al., 2020) treated performativity purely as an optimization challenge for the learning algorithm, studying how to find better predictors under distribution shift [s:014]. No one had connected performativity to the economic concept of *power* — the ability of a firm to change participant behavior — nor proposed a measurable, causal quantity that captures it without requiring equilibrium assumptions or full market knowledge [s:009][s:014]. The strategic classification literature studied individual best-responding agents but focused on single-firm settings without competition or outside options [s:015].

## 3. What Solution Worked

The paper introduces **performative power** (PP), defined as $\text{PP} := \sup_{f \in \mathcal{F}} \frac{1}{|\mathcal{U}|} \sum_{u \in \mathcal{U}} \mathbb{E}[\text{dist}(z(u), z_f(u))]$, which measures the maximum average causal effect of any firm action on participant data [s:018]. This definition is purely causal-statistical: it requires no knowledge of market structure, prices, products, or equilibrium [s:020]. The paper then proves a key bound: the gain of ex-post optimization (steering) over ex-ante optimization (standard supervised learning) is at most $4 L_z \cdot \text{PP}$, where $L_z$ is the Lipschitz constant of the loss [s:036]. Low PP means a firm cannot beat standard learning; high PP means steering is valuable [s:037]. In a strategic classification model, PP is maximized under monopoly with personalization and decreases with competition and outside options [s:011]. An observational causal design called Discrete Display Design (DDD) provides a lower bound on PP from display-position effects [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the causal object.** Fix a population $\mathcal{U}$, an action set $\mathcal{F}$, and a metric $\text{dist}$ over data points. Performative power is the supremum over actions of the average expected distance between observed and counterfactual data [s:017][s:018]. This is an average treatment effect taken over the best action, making it identifiable from causal inference without market knowledge [s:019][s:020].

2. **Connect PP to optimization strategy.** Decompose performative risk into an ex-ante term (loss on historical data) and a steering term (distribution shift) [s:031]. Prove that $\text{PR}(\theta_{\text{SL}}) \leq \text{PR}(\theta_{\text{PO}}) + 4 L_z \cdot \text{PP}$, so low PP implies supervised learning is near-optimal [s:036][s:037].

3. **Analyze multi-firm equilibria.** In a Nash equilibrium of $C$ firms all doing ex-post optimization, suboptimality of each firm's predictor is bounded by its own PP [s:038]. As $C \to \infty$ with uniform mixture, individual PP vanishes, recovering a static economy — but collusion could still shift the distribution [s:039][s:040].

4. **Instantiate in strategic classification.** Participants best-respond to classifiers by adjusting features at cost $c(x_{\text{orig}}, x')$ [s:042]. Monopoly maximizes PP because participants are willing to incur costs up to their utility of using the service; personalization further increases PP; competition and outside options decrease it [s:011].

5. **Propose an empirical design.** The Discrete Display Design (DDD) constructs a hypothetical algorithmic action that aggregates causal effects of display position across the population, yielding a lower bound on PP from observational data [s:012][s:026].

## 5. Concrete Walkthrough / Core Equation

Consider a toy strategic classification setting with 4 participants whose original features are $x_{\text{orig}} = [0, 1, 2, 3]$ and binary labels $y = [1, 0, 1, 0]$ [d:toy_check]. A monopoly firm deploys a threshold classifier $f(x) = \mathbb{1}[x \geq 1.5]$. Each participant adjusts their feature at cost $c(x_{\text{orig}}, x') = |x' - x_{\text{orig}}|$ to maximize utility $f(x') - c(x_{\text{orig}}, x')$. Participants with $x_{\text{orig}} < 1.5$ will shift to $x' = 1.5$ if the gain $1 - |1.5 - x_{\text{orig}}| \geq 0$, i.e., if $x_{\text{orig}} \geq 0.5$. Participants at $x = 0$ won't shift (cost 1.5 > gain 1), while those at $x = 1$ will shift to 1.5 (cost 0.5 < gain 1). Participants at $x = 2, 3$ already satisfy $f = 1$ so they don't shift. The adjusted features are $x_f = [0, 1.5, 2, 3]$, giving distances $[0, 0.5, 0, 0]$. Performative power = mean distance = $0.5 / 4 = 0.125$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Original features and labels
x_orig = np.array([0.0, 1.0, 2.0, 3.0])
y = np.array([1, 0, 1, 0])

# Monopoly threshold classifier
threshold = 1.5
f = (x_orig >= threshold).astype(int)

# Strategic response: each participant minimizes cost - benefit
# cost = |x' - x_orig|, benefit = f(x') (want f(x')=1)
x_f = x_orig.copy()
for i in range(len(x_orig)):
    # Option 1: don't shift
    best_utility = f[i] - 0.0  # current classification, no cost
    best_x = x_orig[i]
    # Option 2: shift to threshold (cheapest way to get f=1)
    if f[i] == 0:  # currently classified as 0
        shift_to = threshold
        cost = abs(shift_to - x_orig[i])
        utility = 1 - cost  # gain classification=1, pay cost
        if utility > best_utility:
            best_utility = utility
            best_x = shift_to
    x_f[i] = best_x

# Compute performative power = mean distance
distances = np.abs(x_f - x_orig)
PP = np.mean(distances)

# Verify: participants at x=0 don't shift, x=1 shifts to 1.5, x=2,3 don't shift
assert np.allclose(x_f, [0.0, 1.5, 2.0, 3.0]), f"Unexpected x_f: {x_f}"
assert np.allclose(PP, 0.125), f"Unexpected PP: {PP}"
print(f"Adjusted features: {x_f}")
print(f"Distances: {distances}")
print(f"Performative Power: {PP}")
```

## 6. Verification & Where It Breaks

The core bound $\text{PR}(\theta_{\text{SL}}) \leq \text{PR}(\theta_{\text{PO}}) + 4 L_z \cdot \text{PP}$ holds under the assumption that the loss function $\ell$ is $L_z$-Lipschitz in the data variable $z$ with respect to the chosen metric $\text{dist}$ [s:036]. If the loss is highly non-smooth or the metric is poorly chosen, the bound becomes vacuous. The strategic classification instantiation assumes participants best-respond by adjusting features at a known cost function and that labels are fixed ($y_f(u) = y_{\text{orig}}(u)$) [s:042]. This breaks down when participants can also manipulate labels or when strategic responses are bounded-rational rather than fully optimizing. The multi-firm equilibrium result assumes all firms engage in ex-post optimization and share a common structure; heterogeneous objectives or asymmetric information across firms would require extending the Nash equilibrium analysis [s:038]. The DDD empirical design provides only a *lower bound* on PP, so it cannot certify that PP is small — a firm with low observed display-position effects might still have high PP through other channels [s:012][s:019]. Finally, the definition takes a supremum over all firm actions, which may be intractable to compute exactly in large action spaces, though any single action provides a valid lower bound [s:019].
