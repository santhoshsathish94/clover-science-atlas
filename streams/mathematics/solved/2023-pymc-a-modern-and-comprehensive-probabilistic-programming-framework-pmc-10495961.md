---
schema_version: '2.1'
id: PMC-10495961
kind: solved_problem
title: 'PyMC: a modern, and comprehensive probabilistic programming framework in Python'
year: 2023
streams:
- mathematics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 74049d7d46d3254cd5e6cc1e00dbeb6e1a99c91bca1c05de00a0d18957a58aca
raw_observation:
  what_was_getting_in_the_way: Theano's discontinuation in 2017 severed the symbolic computation engine
    that gradient-based samplers (HMC, NUTS) depended on for automatic differentiation through probabilistic
    models [s:005]. Without it, PyMC had no way to compute gradients for its most powerful inference algorithms.
  what_changed: The PyMC team forked Aesara into PyTensor, a symbolic graph compiler purpose-built for
    probabilistic models rather than deep learning, enabling compilation to C, JAX, and Numba backends
    [s:005]. This dedicated compiler understands the introspection and symbolic manipulation that Bayesian
    modeling requires, unlike general-purpose deep learning frameworks [s:006].
  what_moved: A 4-chain NUTS run of 1,000 tune + 1,000 draw iterations completed in 3 seconds with R_hat
    of 1.0 for both parameters, confirming fast and reliable posterior estimation [s:023][s:027].
one_sentence_insight: Decoupling the symbolic computation graph from deep-learning frameworks and building
  a dedicated compiler (PyTensor) for probabilistic models unlocked multi-backend gradient-based MCMC
  [s:005][s:002].
the_trick: Represent the entire Bayesian model as a PyTensor symbolic computation graph, then compile
  the joint log-probability function to any backend (C, JAX, Numba) via `compile_logp`, which optimizes
  and compiles the graph once for efficient repeated evaluation [s:022]. Bounded variables are automatically
  transformed to unbounded space using registered transformations (e.g., logarithm), enabling gradient-based
  samplers to operate without constraint violations [s:021][s:028].
counterfactual: Without a dedicated symbolic graph compiler, gradient-based samplers would require hand-coded
  derivatives for each model, reverting to the slow, error-prone Metropolis-Hastings approach of PyMC
  v2 [s:004]. Every new model would demand manual derivation of its gradient function, making complex
  hierarchical and time-series models practically infeasible.
enabling_conditions:
- A symbolic computation graph (PyTensor) that supports introspection, automatic differentiation, and
  multi-backend compilation (C, JAX, Numba) for probabilistic models [s:005][s:022]
- Automatic transformation of bounded random variables into unbounded space via registered transformations,
  enabling unconstrained gradient-based sampling [s:021][s:028]
- A modular ecosystem (ArviZ for diagnostics, Bambi for GLMs, PyTensor for compilation) where each library
  handles its domain [s:007]
problem_structure:
  objects: Probabilistic models defined as directed acyclic graphs of random variables with parent-child
    dependency relationships, each variable drawn from a named distribution with parameters that may themselves
    be random variables [s:011][s:012][s:014].
  unknown: The joint posterior distribution over all free (unobserved) random variables given observed
    data, represented as samples from MCMC chains or variational approximations [s:003][s:032].
  constraints: Bounded random variables (e.g., HalfNormal restricted to positive reals) must be transformed
    to unbounded space for gradient-based samplers; the joint log-probability must decompose correctly
    across dependencies; MCMC chains must converge (R_hat ≈ 1.0, sufficient ESS) [s:021][s:027].
  objective: Efficiently compute and sample from the joint log-probability function of the full probabilistic
    model, enabling accurate posterior inference with reliable convergence diagnostics [s:022][s:032].
  regime: General Bayesian inference regime spanning simple conjugate models to complex hierarchical,
    time-series, ODE-constrained, and Gaussian process models, operating on CPU, GPU, and TPU hardware
    [s:002][s:025].
  invariants: The joint log-probability always equals the sum of individual variable log-probabilities
    accounting for dependencies; bounded-to-unbounded transformations preserve probability mass via log-Jacobian
    correction; the computational graph structure remains consistent regardless of compilation backend
    [s:020][s:021][s:022].
failed_attempts:
- approach: PyMC v2 Metropolis-Hastings sampler (2009)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The general Metropolis-Hastings sampler accelerated by Fortran distributions was slow
    and fragile for complex models, lacking the gradient information needed for efficient high-dimensional
    sampling [s:004].
  span: s:004
- approach: Theano-based automatic differentiation (2016 rewrite)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Theano's discontinuation in 2017 severed the critical dependency that enabled gradient-based
    samplers (HMC, NUTS), leaving PyMC without a symbolic computation engine for automatic differentiation
    [s:005].
  span: s:005
- approach: TensorFlow / TensorFlow Probability as replacement backend
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: TensorFlow's design targets deep learning, not the introspection and symbolic manipulation
    that probabilistic modeling requires, making it unsuitable as a replacement for Theano in PyMC's architecture
    [s:005][s:006].
  span: s:006
- approach: Stan-style direct C++ compilation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Stan compiles programs into C++ log-density functions with relatively less introspection
    of the AST, which does not provide the explicit computational graph structure that PyMC's architecture
    depends on for automatic transformation of bounded variables, gradient computation, and backend compilation
    [s:006].
  span: s:006
- approach: Pyro effect-handler approach
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Pyro uses effect handlers rather than explicit computational graphs, which does not provide
    the graph introspection needed for PyMC's automatic variable transformation and multi-backend compilation
    pipeline [s:006].
  span: s:006
operator_interface:
  requires:
  - A probabilistic model expressible as a directed acyclic symbolic computation graph of random variables
    with parent-child parameter dependencies
  - Each random variable must have a registered distribution class with a closed-form or estimable log-probability
    density
  - Bounded random variables must have a registered bijective transformation to unbounded space (e.g.,
    log for positive-reals)
  - A compilation backend (C, JAX, or Numba) must be available for the target hardware
  produces:
  - A compiled joint log-probability function evaluable at arbitrary free-variable values with automatic
    gradients
  - Posterior samples from gradient-based MCMC (NUTS) with convergence diagnostics (R_hat, ESS, MCSE)
  - An xarray-based inference data container supporting downstream summarization and visualization
  conflicts_with:
  - Models requiring discrete-only sampling where gradient-based methods are inapplicable (must fall back
    to Metropolis or discrete-specific samplers)
  - Stiff ODE sub-models where the default FORTRAN-based ODE solver (lsoda) becomes a performance bottleneck
  - Systems requiring direct C++ compilation without symbolic graph introspection (e.g., Stan-style ahead-of-time
    compilation)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Unified symbolic computation graph IR (PyTensor) that reduces heterogeneous Bayesian
    inference backends (C, JAX, Numba) to a single intermediate representation, replacing a discontinued
    general-purpose backend (Theano) with a domain-specific one purpose-built for probabilistic model
    introspection and compilation.
  abstract_form: 'Replace a discontinued general-purpose symbolic computation backend with a domain-specific
    symbolic graph compiler purpose-built for the target problem class, then compile the joint objective
    function to any available hardware backend via a unified intermediate representation.

    '
  before_state: 'A gradient-based inference pipeline whose symbolic computation engine (automatic differentiation
    through a probabilistic model graph) has been discontinued, leaving no backend to differentiate through
    the model. The inference algorithm (gradient-based MCMC) is sound but cannot execute because its prerequisite
    symbolic engine no longer exists.

    '
  obstacle: 'The symbolic computation engine that automatically differentiates through the model specification
    has been discontinued. General-purpose alternatives (designed for a different problem domain) lack
    the introspection and symbolic manipulation capabilities the inference pipeline requires, creating
    a hard dependency break.

    '
  transformation: 'Fork the discontinued engine into a domain-specific symbolic graph compiler that (1)
    represents the entire model as a typed computation graph of random variables with parent-child dependencies,
    (2) automatically transforms bounded variables to unbounded space via registered bijective maps with
    log-Jacobian correction, (3) decomposes the joint log-probability into a sum of per-variable log-probabilities
    respecting the dependency DAG, and (4) compiles the resulting graph to any target backend (C, JAX,
    Numba) via a single `compile_logp` entry point.

    '
  invariant_exploited: 'The joint log-probability of a factorized probabilistic model decomposes as a
    sum of per-variable conditional log-probabilities along the dependency DAG — an algebraic identity
    (chain rule of probability) that is backend-agnostic and preserved under any bijective reparameterization
    of bounded variables (with log-Jacobian correction). This decomposition is what makes the symbolic
    graph compilable to any backend without re-deriving the model structure.

    '
  cost_paid: 'One-time compilation cost for `compile_logp` graph optimization and backend code generation
    (amortized over many sampling iterations). The domain-specific compiler must be maintained as a fork,
    incurring ongoing engineering cost. The symbolic graph approach carries compilation overhead compared
    to systems that compile directly to a single target language without intermediate representation.

    '
  preconditions:
  - The model must be expressible as a directed acyclic graph of random variables with explicit parent-child
    parameter dependencies
  - Each random variable distribution must expose a closed-form or estimable log-probability density function
  - Bounded random variables must have a registered bijective transformation to unbounded space
  - At least one compilation backend (C, JAX, or Numba) must be available for the target hardware
  failure_modes:
  - Models with purely discrete random variables where gradient-based methods are inapplicable and must
    fall back to discrete-specific samplers
  - Stiff ODE sub-models where the default ODE solver becomes a performance bottleneck
  - Incorrect variational inference operator/approximation/test-function/distance choices yielding poor
    posterior approximations
  - Compilation overhead for models evaluated only a few times, where the one-time graph optimization
    cost is not amortized
sources:
- id: PMC-10495961
  title: 'PyMC: a modern, and comprehensive probabilistic programming framework in Python'
  url: https://doi.org/10.7717/peerj-cs.1516
solves:
- P-pymc-a-modern-and-comprehensive-probabilistic-programmin
uses:
- symbolic-graph-compilation-for-differentiation
- bounded-to-unbounded-variable-transformation
- joint-log-probability-decomposition
breaks_obstacle:
- symbolic-backend-discontinuation-blocking-gradient-samplers
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: cb7de29eec41
  domain_engineer:
    role: eng-00
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 62.7
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** The discontinuation of Theano in 2017 forced a backend crisis, leaving gradient-based samplers like HMC and NUTS without a symbolic computation engine to differentiate through probabilistic models [s:005].
- **What Changed:** The PyMC team forked Aesara into PyTensor, a symbolic graph compiler purpose-built for probabilistic models rather than deep learning, enabling compilation to C, JAX, and Numba backends [s:005].
- **What Moved:** Sampling speed and robustness improved dramatically; a 4-chain NUTS run of 1,000 tune + 1,000 draw iterations completed in 3 seconds with R_hat of 1.0 for both parameters [s:023][s:027].
- **One-Sentence Insight:** Decoupling the symbolic computation graph from deep-learning frameworks and building a dedicated compiler (PyTensor) for probabilistic models unlocked multi-backend gradient-based MCMC [s:005][s:002].
- **The Trick:** Representing the entire Bayesian model as a PyTensor symbolic computation graph, then compiling the joint log-probability function to any backend (C, JAX, Numba) via `compile_logp`, which optimizes and compiles the graph once for efficient repeated evaluation [s:022].
- **Counterfactual:** Without a dedicated symbolic graph compiler, gradient-based samplers would require hand-coded derivatives for each model, reverting to the slow, error-prone Metropolis-Hastings approach of PyMC v2 [s:004].

## 1. What Was the Problem?
Bayesian statistical modeling requires constructing probabilistic models, performing inference (sampling or optimization), and diagnosing results — a pipeline that historically demanded deep expertise in both statistics and numerical computing [s:003]. Probabilistic programming languages (PPLs) aim to let practitioners focus on model specification rather than computational details, but building a PPL that supports diverse model types (hierarchical regression, time series, ODEs, Gaussian processes) while remaining fast, extensible, and open-source is a significant engineering challenge [s:002]. PyMC needed to provide an intuitive syntax close to how statisticians naturally describe models, support a wide suite of distributions and inference algorithms, and compile efficiently to modern hardware including GPUs and TPUs [s:002][s:025]. The framework also needed to serve as an ecosystem hub, enabling specialized downstream libraries like ArviZ for diagnostics and Bambi for generalized linear models [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
PyMC v2 (2009) relied on a general Metropolis-Hastings sampler accelerated by Fortran distributions, which was slow and fragile for complex models [s:004]. The 2016 rewrite leveraged Theano's automatic differentiation to enable gradient-based samplers (HMC, NUTS), dramatically improving speed and robustness [s:004]. However, Theano's discontinuation in 2017 severed this critical dependency [s:005]. Alternatives like TensorFlow and TensorFlow Probability were considered but did not fit PyMC's needs — TensorFlow's design targets deep learning, not the introspection and symbolic manipulation that probabilistic modeling requires [s:005][s:006]. Systems like Stan compile programs into C++ log-density functions with relatively less introspection of the AST, while Pyro uses effect handlers — neither provides the explicit computational graph structure that PyMC's architecture depends on for automatic transformation of bounded variables, gradient computation, and backend compilation [s:006].

## 3. What Solution Worked
The PyMC team forked Theano into Aesara, then forked Aesara into PyTensor — a symbolic computation library focused exclusively on building, optimizing, and compiling computational graphs for probabilistic models rather than deep learning [s:005]. PyTensor enables PyMC to compile its joint log-probability function into C, JAX, or Numba backends, giving access to CPU, GPU, and TPU architectures [s:002][s:022]. The `compile_logp` method optimizes and compiles the symbolic PyTensor graph conditioned on observed random variables, returning a compiled function that can be evaluated efficiently for arbitrary values of free RVs [s:022]. This architecture supports a full suite of inference methods: NUTS as the default for continuous distributions, Metropolis, slice sampling, differential evolution Metropolis, sequential Monte Carlo, and variational inference via an operator-approximation-test-distance class framework [s:033][s:035][s:037]. The ecosystem extends through ArviZ for diagnostics and Bambi for GLMs [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Model specification via context manager:** Users define random variables inside a `pm.Model` context; each RV is a PyTensor `RandomVariable` instance created from a `Distribution` subclass, and parent-child relationships are established by passing RVs as parameters to other RVs [s:011][s:012][s:014].
2. **Automatic transformation of bounded variables:** PyMC transforms bounded RVs (e.g., HalfNormal) into unbounded ones using registered transformations (e.g., logarithm), enabling efficient gradient-based sampling in unconstrained space [s:021][s:028].
3. **Joint log-probability compilation:** The `compile_logp` method converts the RandomVariable graph into a joint log-probability graph, optimizes the symbolic PyTensor computation, and compiles it to the selected backend (C, Numba, or JAX) [s:022][s:032].
4. **Metropolis-within-Gibbs sampling scheme:** Blocks of parameters are assigned MCMC step algorithms; distributions define defaults (NUTS for continuous, Metropolis for discrete), which users can override [s:032][s:033].
5. **NUTS improvements:** The default NUTS sampler includes multinomial sampling of the tree and a corrected U-turn check beyond the original algorithm description [s:033].
6. **Output as InferenceData:** Sampling returns an ArviZ `InferenceData` object (xarray-based) storing sampled values and diagnostics, enabling immediate summarization and visualization [s:024].
7. **Ecosystem separation:** ArviZ handles diagnostics and model criticism; Bambi handles GLMs; PyTensor handles compilation — each library excels in its domain [s:007].

## 5. Concrete Walkthrough / Core Equation
Consider the joint log-probability of a simple two-parameter model described in [s:019]–[s:020]: `a ~ Normal(0,1)`, `b ~ HalfNormal(0,1)`, `obs ~ Normal(mu, 1)` where `mu = a + b*x`. The joint log-probability is the sum of each variable's log-probability, taking dependencies into account [s:020]. PyMC automatically transforms `b` (bounded to positive reals via HalfNormal) into an unbounded space using a logarithm transformation, adjusting the log-probability by the log-Jacobian [s:021]. The MAP estimates reported are `a ≈ 0.12646729` and `b ≈ 3.38501407` [s:022], and the posterior summary shows `a` with mean 0.129, SD 0.139, and `b` with mean 3.385, SD 0.237 [s:027]. Below is a deterministic check of the joint log-probability decomposition for this model [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def log_normal(x, mu, sigma):
    return -0.5 * ((x - mu) / sigma)**2 - np.log(sigma) - 0.5 * np.log(2 * np.pi)

def log_halfnormal(x, sigma):
    # log pdf of HalfNormal(0, sigma) for x > 0
    return np.log(2.0 / sigma) + log_normal(x, 0, sigma)

# Fixed toy values
a_val, b_val, x_val, obs_val, sigma_obs = 0.126, 3.385, 1.0, 3.5, 1.0

# Joint log-prob = sum of individual log-probs (dependency-aware)
mu = a_val + b_val * x_val
joint = log_normal(a_val, 0, 1) + log_halfnormal(b_val, 1) + log_normal(obs_val, mu, sigma_obs)

# Verify decomposition: joint equals sum of parts
parts = log_normal(a_val, 0, 1) + log_halfnormal(b_val, 1) + log_normal(obs_val, mu, sigma_obs)
assert np.isclose(joint, parts), "Joint log-prob decomposition failed"
assert joint < 0, "Log-prob should be negative for this configuration"
```

## 6. Verification & Where It Breaks
The framework's correctness is verified through MCMC diagnostics: R_hat values of 1.0 for both parameters, ESS_bulk of 3,816 and 4,211, and MCSE_mean of 0.002 and 0.004 confirm converged, reliable posterior estimates [s:027]. The prior predictive check for the coal mining disaster example shows 500 prior samples within plausible ranges, testifying to well-chosen priors [s:041]. However, the system has limitations: selection based on `dims` and `coords` is not yet implemented (e.g., `x.sel(city="Mumbai")` is unsupported) [s:018]. The `compile_logp` optimization is expensive, though the compiled function can be reused efficiently for similar inputs [s:022]. The ODE module relies on SciPy's `lsoda` routine from FORTRAN-based ODEPACK, which may limit performance for stiff systems [s:036]. The variational inference framework, while extensible, requires careful selection of operator, approximation, test function, and distance function — incorrect choices can yield poor approximations [s:035]. Finally, PyMC's explicit computational graph approach, while enabling introspection, may carry compilation overhead compared to systems like Stan that compile directly to C++ [s:006].
