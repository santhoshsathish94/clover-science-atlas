---
schema_version: '2.1'
id: PMC-3935878
kind: solved_problem
title: Automatic Detection of Key Innovations, Rate Shifts, and Diversity-Dependence on Phylogenetic Trees
year: 2014
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 000d24f2bf984da58ff8e1f7f81135c187ff26acc2ffb73cf58bff395a6e9ac1
one_sentence_insight: Reversible-jump MCMC lets the data itself determine how many diversification processes
  shaped a phylogeny, where they begin, and what their rates are.
the_trick: Model the number of regime transitions as a Poisson-distributed random variable and use transdimensional
  MCMC to jump between model subspaces of different dimensionality, so the number of processes is discovered
  rather than pre-specified. Seven move types — adding, deleting, repositioning transitions, and updating
  rate parameters — allow the chain to explore models M₀ through Mₖ in proportion to their posterior probabilities.
  Each regime carries its own exponentially time-varying speciation rate, constant extinction rate, and
  rate-change parameter, giving per-branch resolution of diversification dynamics.
counterfactual: Without transdimensional MCMC, analysts must either assume a single constant-rate process
  — missing real rate shifts entirely — or pre-specify the number and location of shifts, which biases
  parameter estimation and leads to flawed interpretations of what regulates species richness.
enabling_conditions:
- Bifurcating phylogenetic tree of extant species with known branch lengths
- Compound Poisson process framework allowing regime transitions at random tree locations
- Exponential speciation-rate change function λ(t) = λ₀·e^(zt) within each regime
- Discretized birth-death probability computation with step size 1.0 time units for branch likelihoods
- Prior on Poisson rate parameter γ that controls model complexity but shows robust results at γ = 1
problem_structure:
  objects: A bifurcating phylogenetic tree with branch lengths; a set of diversification regimes each
    parameterized by speciation rate λ, extinction rate μ, and exponential rate-change parameter z; regime
    transitions placed at internal branches; a Poisson rate Λ governing transition frequency.
  unknown: The number of distinct diversification processes k, their locations on the tree, and their
    per-regime parameters (λ₀, z, μ), plus the transition rate Λ — all treated as random variables to
    be jointly inferred.
  constraints: Speciation rates vary exponentially within each regime; extinction is constant within regime;
    each transition affects all descendant lineages until the next downstream transition; the tree is
    bifurcating and extant-only; missing taxa are assumed missing-at-random.
  objective: Sample the joint posterior over model dimensionality k, transition locations, and rate parameters
    via reversible-jump MCMC, so that model selection and parameter estimation emerge automatically from
    the data.
  regime: Finite phylogenies (tens to thousands of tips) with heterogeneous diversification histories;
    validated on simulated datasets of 50–200 tips across six scenarios with 500 replicates each.
  invariants: At tips, D₀ = 1.0 and E₀ = 0.0 (boundary conditions for the birth-death likelihood recursion);
    each regime's parameters remain constant within that regime's clade; the Jacobian of dimension-changing
    jumps reduces to the identity because new parameters are drawn from their priors.
failed_attempts:
- approach: MEDUSA — maximum-likelihood stepwise AIC method for detecting rate shifts
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: MEDUSA assumes speciation and extinction rates are constant in time within each rate
    class, an assumption rejected by evidence across taxonomic scales; because it cannot model time-varying
    rates within regimes, it systematically underestimates the number of true processes, recovering the
    correct model only when the time-constant assumption was relaxed in simulations.
  span: s:035
- approach: Single constant-rate birth-death model applied to entire clades
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Assuming a single constant-rate process across an entire phylogeny misses real rate shifts
    and diversity-dependent slowdowns, leading to profoundly biased parameter estimates and conceptually
    flawed interpretations of what regulates species richness.
  span: s:005
- approach: Pre-specified incremental stepwise information-theoretic model search
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Earlier methods relied on incremental stepwise approaches that cannot efficiently search
    across models differing in both the number and placement of regime shifts, making the vast model space
    intractable to explore algorithmically.
  span: s:009
operator_interface:
  requires:
  - A bifurcating phylogenetic tree of extant taxa with known branch lengths in absolute time
  - A prior distribution on the Poisson rate parameter governing the expected number of regime transitions
  - Discretization step size fine enough relative to branch lengths and rate-change rates
  produces:
  - Posterior distribution over the number of diversification regimes (model dimension k)
  - Branch-specific marginal distributions of speciation, extinction, and rate-change parameters
  - Posterior probabilities for each candidate model M_0, M_1, ..., M_K
  conflicts_with:
  - Non-bifurcating trees (polytomies) or trees including fossil taxa violate the birth-death likelihood
    propagation
  - Strongly non-random incomplete taxon sampling violates the missing-at-random assumption in likelihood
    correction
  - Very rapid rate changes relative to discretization step size cause numerical inaccuracy in branch
    likelihoods
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: transdimensional_regime_discovery
  abstract_form: 'A transdimensional stochastic search over a space of piecewise-heterogeneous models,
    where the number and placement of regime boundaries are themselves unknown random variables sampled
    via dimension-jumping MCMC, allowing the data to determine model complexity without pre-specification.

    '
  before_state: 'A structured object (tree, sequence, or graph) whose generating process is believed to
    consist of an unknown number of distinct regimes, each with its own parameters, but the number, location,
    and parameters of these regimes are all unknown.

    '
  obstacle: 'The model dimension (number of regime transitions) is itself unknown, so the parameter space
    is a union of subspaces of different dimensionality; standard fixed-dimensional inference cannot explore
    this union, and pre-specifying the dimension biases parameter estimates and model selection.

    '
  transformation: 'Embed all candidate models M_0, M_1, ..., M_K into a single transdimensional state
    space and apply reversible-jump MCMC moves (add, delete, reposition regime boundaries; update regime
    parameters) with acceptance probabilities computed via Jacobian determinants, prior ratios, and proposal
    ratios, so the Markov chain samples each model in proportion to its posterior probability.

    '
  invariant_exploited: 'The compound Poisson process structure ensures that regime transitions are independent
    events on the tree, so the Jacobian of dimension-changing moves reduces to the identity (determinant
    = 1) when new parameters are drawn from their priors, making the acceptance ratio computationally
    tractable without explicit Jacobian evaluation.

    '
  cost_paid: 'Computational cost scales with the number of MCMC iterations needed to explore model space
    of varying dimension; discretization of continuous-time rates into fixed step sizes introduces approximation
    error; the prior on the Poisson rate parameter influences model complexity selection, requiring sensitivity
    analysis.

    '
  preconditions:
  - The generating process is piecewise-heterogeneous with a finite (or Poisson-bounded) number of regimes
  - Regime boundaries are identifiable from the structure (e.g., tree topology with branch lengths)
  - Per-regime likelihood can be computed analytically or via efficient numerical propagation
  - Dimension-changing moves can be proposed with computable acceptance ratios (tractable Jacobian or
    prior-drawn parameters)
  failure_modes:
  - When the true number of regimes is very large, the transdimensional chain may mix poorly between high-dimensional
    subspaces
  - When regime boundaries are not identifiable from the structure (e.g., very short branches), posterior
    over transition locations becomes diffuse
  - When the prior on the Poisson rate is poorly chosen, the method systematically over- or under-selects
    model complexity
  - When per-regime rates change faster than the discretization step size, numerical likelihood propagation
    becomes inaccurate
sources:
- id: PMC-3935878
  title: Automatic Detection of Key Innovations, Rate Shifts, and Diversity-Dependence on Phylogenetic
    Trees
  url: https://doi.org/10.1371/journal.pone.0089543
solves:
- P-automatic-detection-of-key-innovations-rate-shifts-and-d
uses:
- transdimensional-mcmc-reversible-jump
- compound-poisson-regime-switching
- analytical-birth-death-likelihood-propagation
- discretized-time-rate-integration
breaks_obstacle:
- unknown-model-dimensionality
- pre-specified-regime-count-bias
- time-constant-rate-assumption-underestimation
depends_on: []
combines_with:
- PMC-3329765
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 59.44
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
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
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Phylogenetic trees are shaped by heterogeneous mixtures of distinct diversification processes, and reversible-jump MCMC can automatically discover how many such processes exist, where they begin, and what their parameters are — without specifying any of this in advance [s:002][s:008].
- **The Trick:** Model the number of regime transitions as a Poisson-distributed random variable and use transdimensional MCMC to jump between model subspaces of different dimensionality, so the data itself determines the complexity of the diversification model [s:008][s:014].
- **Counterfactual:** Without this, analysts are forced to either assume a single constant-rate process (missing real rate shifts) or pre-specify the number and location of shifts, which biases parameter estimation and leads to conceptually flawed interpretations of what regulates species richness [s:005][s:009].

## 1. What Was the Problem?

Biological diversity varies enormously across space, time, and among clades — some groups like teleosts contain 30,000+ species while their sister clades like holosteian fishes have fewer than 10 [s:003]. Understanding why requires knowing how speciation and extinction rates change through time and among lineages, but most existing methods assumed rates were constant within clades [s:005]. Real phylogenies are shaped by mixtures of processes — some lineages diversify at constant rates, others undergo diversity-dependent slowdowns, and others shift to new adaptive zones — yet no general framework existed to delineate and quantify these heterogeneous mixtures within a single phylogeny [s:002][s:006]. The challenge was compounded by the fact that failing to account for both temporal and among-lineage rate variation simultaneously can lead to profoundly biased parameter estimates [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The dominant alternative was MEDUSA, a maximum-likelihood method that uses stepwise AIC to incrementally add rate shifts to trees [s:035]. MEDUSA assumes that speciation and extinction rates are constant in time within each rate class — an assumption rejected by evidence across taxonomic scales from species-level phylogenies to tree-of-life compilations [s:035]. Earlier methods also could not algorithmically explore as great a number of candidate models as a Bayesian approach permits, because they relied on incremental stepwise information-theoretic approaches [s:009]. The bottleneck was fundamentally a dimensionality problem: the number and location of processes are themselves unknown random quantities, requiring a method that can move between model subspaces of different dimensionality [s:008][s:014].

## 3. What Solution Worked

The solution — implemented in the program BAMM (Bayesian Analysis of Macroevolutionary Mixtures) — treats the phylogenetic tree as shaped by a compound Poisson process where transitions between distinct diversification regimes occur at random locations on the tree [s:008][s:011]. Each regime Φ carries its own speciation rate λ, rate-change parameter z, and extinction rate μ, with speciation rates allowed to vary exponentially through time within each regime [s:013]. The key innovation is using reversible-jump MCMC to move between models M₀, M₁, M₂, … Mₖ that differ in the number of transitions k, sampling each model in proportion to its posterior probability [s:014]. This means model selection emerges automatically from the analysis rather than requiring pre-specification [s:009]. The method provides marginal distributions of speciation and extinction rates for every branch in the tree, enabling branch-level inference about diversification dynamics [s:009][s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the compound Poisson process model.** Transitions between regimes occur under a Poisson process with rate Λ; each transition ξᵢ maps to a specific branch location, and all descendant lineages inherit the new regime Φᵢ until a terminal branch or the next downstream transition [s:011].
2. **Specify the per-regime diversification model.** Each regime has an exponential speciation change function λ(t) = λ₀·e^(zt), which approximates linear diversity-dependent change, plus a constant extinction rate μ [s:013].
3. **Implement transdimensional MCMC moves.** Seven move types allow the chain to add transitions, delete transitions, reposition transitions, and update Λ, λ₀, z, and μ — enabling exploration of models with different numbers of processes [s:015].
4. **Compute acceptance probabilities for dimension-changing jumps.** The Jacobian reduces to the identity (determinant = 1) because new parameters are drawn directly from their priors; the prior ratio is the ratio of Poisson densities; the proposal ratio accounts for asymmetry when k = 0 or k = 1 [s:017][s:018][s:019].
5. **Compute branch likelihoods via discretized birth-death probabilities.** Each branch is broken into segments of step size 1.0 time units; within each segment, rates are held constant at the mean value, and D(t) and E(t) are propagated rootward from tips using analytical solutions [s:024][s:025][s:026].
6. **Validate against simulations.** Under constant-rate models (M₀), BAMM correctly identified the true model with high posterior probability even under different priors on γ; under multi-process models (DD2–DD5), BAMM recovered the true number of transitions only when the time-varying speciation assumption was relaxed [s:029][s:039][s:041].

## 5. Concrete Walkthrough / Core Equation

The core likelihood computation uses the analytical solution for the probability D(t) that a lineage at time t evolves into a clade matching the observed descendants. Given initial conditions D₀ and E₀ at the start of a branch segment of duration Δt, with constant speciation rate λ and extinction rate μ, the paper derives a closed-form expression (equation 12) that can be propagated rootward through the tree [s:025]. At the tips of the tree, D₀ is set to 1.0 and E₀ to 0.0 (or adjusted for incomplete sampling) [s:027]. The proportional error metric used to quantify estimation bias across branches is defined as the weighted average of proportional rate differences, where a value of 2 implies estimated rates are on average twice the true rate [s:034]. Below we verify this metric identity with a concrete example. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify the proportional error metric from [s:034]:
# "A value of 2 would imply that estimated rates are, on average,
#  equal to twice the true rate in the generating model."
# The metric is the weighted average of proportional rate differences.

rTRUE = np.array([0.1, 0.2, 0.3, 0.05])
rEST = 2.0 * rTRUE  # estimated rates are exactly 2x true rates

# Proportional error = mean(rEST / rTRUE) should equal 2.0
prop_error = np.mean(rEST / rTRUE)
assert np.isclose(prop_error, 2.0), f"Expected 2.0, got {prop_error}"

# Verify boundary: if estimates equal truth, error = 1.0
prop_error_exact = np.mean(rTRUE / rTRUE)
assert np.isclose(prop_error_exact, 1.0), f"Expected 1.0, got {prop_error_exact}"

# Verify with mixed estimates: half correct, half double
rEST_mixed = np.array([0.1, 0.4, 0.3, 0.1])
prop_error_mixed = np.mean(rEST_mixed / rTRUE)
# = mean(1.0, 2.0, 1.0, 2.0) = 1.5
assert np.isclose(prop_error_mixed, 1.5), f"Expected 1.5, got {prop_error_mixed}"
```

## 6. Verification & Where It Breaks

BAMM was validated on 3,000 simulated datasets across six diversification scenarios (constant-rate, exponential-change, and four diversity-dependent multi-process models), with 500 simulations each [s:029][s:030]. Under constant-rate models, BAMM's MAP model was biased toward M₁ (two processes) with increasing prior γ, but the true model M₀ retained posterior probability much greater than 0.05, indicating only weak overfitting tendency [s:039]. The method correctly recovered the true number of transitions in multi-process simulations only when the time-varying speciation assumption was included — constraining rates to be time-constant caused systematic underestimation of process count [s:041]. The method breaks down or requires caution in several scenarios: (1) when phylogenies have incomplete taxon sampling that is non-random, the correction assuming missing-at-random may be invalid [s:027]; (2) the discretization step size of 1.0 time units may lose accuracy for very short branches or very rapid rate changes [s:026]; (3) the method assumes bifurcating trees of extant species only, excluding polytomies and fossil taxa [s:028]. The prior on the Poisson rate parameter γ matters — larger γ values push toward more complex models, though the paper shows results are robust for γ = 1 [s:039].
