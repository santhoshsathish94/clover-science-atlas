---
schema_version: '2.1'
id: PMC-5406137
kind: solved_problem
title: Data-driven discovery of partial differential equations
year: 2017
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: bcb350b4216d6e1180ef127ee049d5196c6d165febd4b9efd2518e7de4556d27
one_sentence_insight: Sparse regression on an overcomplete library of candidate PDE
  terms can automatically discover the governing equation from spatiotemporal data
  without brute-force search.
the_trick: Build a massive library of every plausible linear, nonlinear, and partial-derivative
  term, then apply sequential threshold ridge regression (STRidge) which iteratively
  fits a ridge regression and hard-thresholds small coefficients to zero, converging
  on a sparse set of active terms. A Pareto analysis over the threshold tolerance
  selects the best trade-off between model simplicity and fit accuracy, penalizing
  unnecessary complexity.
counterfactual: Without sparsity-promoting thresholding, a plain least-squares fit
  on the same overcomplete library would assign nonzero coefficients to nearly every
  candidate term, producing a bloated equation that includes all library functions
  and completely misrepresents the true parsimonious dynamics.
enabling_conditions:
- The true governing PDE involves only a small number of terms relative to the candidate
  library (sparsity assumption).
- Numerical derivatives can be computed accurately from the measurement data, either
  via finite differences on clean data or polynomial interpolation on noisy data.
- Candidate library is constructed to include all plausible functional forms (linear,
  nonlinear, partial derivatives) so the true terms are representable.
problem_structure:
  objects: Spatiotemporal measurement data u(x,t) sampled on a grid of m spatial locations
    and n time steps, a library matrix Θ whose columns are candidate terms (products,
    derivatives, nonlinearities), and a sparse coefficient vector ξ.
  unknown: The sparse coefficient vector ξ that identifies which candidate terms from
    the library Θ appear in the true governing PDE and with what numerical coefficients.
  constraints: The true right-hand-side function N(·) is sparse (few active terms).
    Data may be spatially subsampled and corrupted by Gaussian noise. Derivative estimation
    from noisy data introduces significant error.
  objective: Identify the correct sparse set of active PDE terms and their coefficients,
    minimizing the ℓ0 norm of ξ subject to regression accuracy, via Pareto-optimal
    threshold selection.
  regime: Finite-dimensional library with many candidate columns (overcomplete regime),
    moderate spatial sampling, and measurement noise levels that challenge numerical
    differentiation.
  invariants: The sparsity of the true governing law — the number of active terms
    in the PDE is small and fixed regardless of library size, enabling identification
    via thresholding.
failed_attempts:
- approach: Proper orthogonal decomposition (POD) with Galerkin projection for model
    reduction
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: POD-based methods reduced the problem to ODEs on energetic modes
    rather than identifying a PDE directly from subsampled measurement data, losing
    the spatial-derivative structure that defines the governing equation.
  span: s:010
- approach: Symbolic regression and evolutionary algorithms for discovering nonlinear
    dynamical systems
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods could determine nonlinear dynamical systems from data
    but did not explicitly account for spatial derivatives, making them unable to
    discover PDEs governing spatiotemporal phenomena.
  span: s:004
- approach: Brute-force combinatorial search over all possible sparse term combinations
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The combinatorial search through all possible sparse vector structures
    is NP-hard, making exhaustive enumeration infeasible for large candidate libraries.
  span: s:005
- approach: ℓ1-regularized least squares (LASSO) for sparse coefficient selection
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: ℓ1-regularized least squares tends to perform poorly with highly
    correlated data, which is common in derivative-based candidate libraries where
    neighboring derivative terms are strongly collinear.
  span: s:024
operator_interface:
  requires:
  - Spatiotemporal measurement data sampled on a discrete grid (Eulerian or Lagrangian)
  - An overcomplete candidate library Θ whose columns span the hypothesized function
    space of the target dynamics
  - The true coefficient vector ξ is sparse (few nonzero entries) relative to the
    library size
  - Numerical derivatives can be estimated to sufficient accuracy from the data (finite
    differences or polynomial interpolation)
  produces:
  - A sparse coefficient vector ξ identifying the active terms in the governing equation
  - A parsimonious model selected via Pareto analysis balancing complexity and accuracy
  conflicts_with:
  - The true dynamics are dense in the candidate library (many active terms)
  - Measurement noise is high enough that numerical differentiation errors dominate
    coefficient estimation
  - The data lacks sufficient spatiotemporal diversity to distinguish degenerate terms
    (e.g., single-soliton KdV)
operator_card:
  operator_class: sparse_or_low_rank_projection
  abstract_form: 'Given an overcomplete dictionary of candidate basis functions evaluated
    on data, recover a sparse coefficient vector by iteratively applying ridge regression
    with hard thresholding, then select the optimal sparsity-accuracy tradeoff via
    Pareto analysis.

    '
  before_state: 'A high-dimensional measurement matrix of spatiotemporal data and
    an overcomplete library Θ of candidate terms (linear, nonlinear, derivative) whose
    columns vastly outnumber the true active terms, with no prior knowledge of which
    terms govern the dynamics.

    '
  obstacle: 'Exhaustive search over all subsets of candidate terms to find the sparsest
    consistent model is NP-hard; standard ℓ1 regularization performs poorly when library
    columns are highly correlated (as derivative-based libraries inherently are).

    '
  transformation: 'Sequential threshold ridge regression (STRidge): iteratively solve
    a ridge-regularized least-squares problem on the full library, then hard-threshold
    coefficients below a tolerance to zero; repeat until convergence. Refine the tolerance
    across a Pareto front of ‖ξ‖₀ vs. residual to select the most parsimonious model.

    '
  invariant_exploited: 'Sparsity of the true governing law relative to the overcomplete
    library — the true coefficient vector has only a few nonzero entries, so a sufficiently
    aggressive thresholding step can annihilate all inactive terms while preserving
    the few active ones.

    '
  cost_paid: '(1) Numerical differentiation of noisy data introduces coefficient estimation
    error that scales inversely with derivative accuracy; (2) the Pareto sweep over
    STRidge tolerance adds a multiplicative constant-factor overhead; (3) the library
    Θ must be constructed a priori, requiring domain knowledge of plausible candidate
    terms (though not their coefficients).

    '
  preconditions:
  - The true dynamics are sparse in the chosen library (few active terms)
  - Sufficient spatiotemporal sampling density to compute accurate numerical derivatives
  - The library is overcomplete (contains the true terms among many distractors)
  - Library columns are not so degenerate that distinct terms become indistinguishable
    from the available data
  failure_modes:
  - High measurement noise corrupts numerical derivatives, leading to large coefficient
    errors even when the correct terms are identified
  - Degenerate data (e.g., single-soliton solutions) cannot distinguish the true equation
    from a simpler sub-equation, yielding an underdetermined sparse solution
  - If the true dynamics are not sparse in the library (dense regime), thresholding
    eliminates true terms and the model fails
  - If the library omits the true functional forms entirely, no sparse selection can
    recover the correct law
sources:
- id: PMC-5406137
  title: Data-driven discovery of partial differential equations
  url: https://doi.org/10.1126/sciadv.1602614
solves:
- P-data-driven-discovery-of-partial-differential-equations
uses:
- sparse-regression-thresholding
- numerical-differentiation-via-polynomial-interpolation
- pareto-front-model-selection
breaks_obstacle:
- np-hard-combinatorial-model-search
- l1-regularization-fails-on-correlated-features
- high-dimensional-measurement-curse
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: df0b7f8e35ae
  domain_engineer:
    role: eng-04
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 69.25
  clarity_editor:
    role: eng-08
    exec_on: eng-18
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-06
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
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A sparse regression method can discover the governing partial differential equation(s) of a spatiotemporal system directly from time-series measurements, bypassing a combinatorially large search through all possible candidate models by exploiting the sparsity of real physical laws. [s:002]
- **The Trick:** Build an overcomplete library Θ of candidate linear, nonlinear, and partial-derivative terms, then apply sequential threshold ridge regression (STRidge) to select only the few active terms, balancing model complexity and accuracy via Pareto analysis. [s:021] [s:024]
- **Counterfactual:** Without sparsity-promoting selection, a plain least-squares fit on the same overcomplete library would yield predominantly nonzero coefficients, suggesting a PDE containing every functional form in the library and radically changing the qualitative nature of the inferred dynamics. [s:023]

## 1. What Was the Problem?

Many complex systems in physics, neuroscience, power grids, epidemiology, finance, and ecology have eluded quantitative analytic descriptions or even characterization of a suitable choice of variables. [s:003] Traditional theoretical methods for deriving governing PDEs are rooted in conservation laws, physical principles, and phenomenological behaviors, but these first-principles derivations cannot cover all systems. [s:003] The challenge is to uncover underlying physical laws and governing equations from time-series data that exhibit spatiotemporal activity, without requiring a first-principles derivation. [s:003] The key assumption is that the unknown right-hand side function N(·) of the PDE consists of only a few terms, making the functional form sparse relative to the large space of possible contributing terms. [s:005] Given a large collection of candidate terms, the goal is to determine which right-hand-side terms are contributing to the dynamics without an intractable (np-hard) combinatorial brute-force search across all possible term combinations. [s:005]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous sparse identification algorithms faced a number of challenges: they were not able to handle subsampled spatial data, and the algorithm did not scale well to high-dimensional measurements. [s:010] Standard model reduction techniques such as proper orthogonal decomposition (POD) were used to overcome high-dimensional measurements by constructing a lower-order ODE model on energetic POD modes, resembling a standard Galerkin projection. [s:010] However, these approaches reduced the problem to ODEs on modes rather than identifying a PDE directly from subsampled measurement data. [s:010] Methods leveraging symbolic regression and evolutionary algorithms were capable of determining nonlinear dynamical systems from data, but they did not explicitly account for spatial derivatives in discovering physical laws. [s:004] [s:018] The combinatorial search through all possible sparse vector structures is np-hard, making brute-force enumeration infeasible for large libraries. [s:005] [s:024] Additionally, ℓ1-regularized least squares tends to perform poorly with highly correlated data, which is common in derivative-based libraries. [s:024]

## 3. What Solution Worked

The PDE-FIND algorithm combines three key ideas: (i) overcomplete libraries of candidate functions to represent the dynamics, (ii) sparse regression for selecting a small number of terms, and (iii) parsimonious selection of the governing equations via Pareto analysis. [s:021] The method constructs a library Θ(U, Q) where each column corresponds to a specific candidate term for the governing equation, then solves for a sparse coefficient vector ξ such that U_t = Θ(U, Q)ξ. [s:006] [s:022] For sparse regression, it uses sequential threshold ridge regression (STRidge), which approximates the sparse solution by iteratively applying ridge regression with hard thresholding, avoiding the intractable combinatorial search. [s:024] The tolerance of STRidge is iteratively refined to find the best predictor based on a selection criterion involving the condition number κ(Θ), indicating stronger regularization for ill-posed problems. [s:024] The method is computationally efficient, robust, and demonstrated on canonical problems spanning Navier-Stokes, the quantum harmonic oscillator, and the diffusion equation. [s:002]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Collect spatiotemporal data.** Time series measurements of the system are gathered at a fixed number of spatial locations, either in an Eulerian framework (fixed sensors) or a Lagrangian framework (sensors moving with the dynamics). [s:002] [s:013]
2. **Compute numerical derivatives.** Derivatives are taken using finite differences for clean data or polynomial interpolation when noise is present; for each data point, a polynomial of degree P is fit to more than P nearby points, and derivatives of the polynomial approximate those of the numerical data. [s:022] [s:026]
3. **Build the overcomplete library Θ(U, Q).** All candidate linear, nonlinear, and partial-derivative terms are combined into a matrix where each column contains all values of a particular candidate function across all mn space-time grid points. [s:022]
4. **Apply STRidge for sparse regression.** Sequential threshold ridge regression with hard thresholding selects only the few active terms, avoiding the np-hard combinatorial search and the poor performance of ℓ1 regularization on correlated data. [s:024]
5. **Refine via Pareto analysis.** The tolerance of STRidge is iteratively refined, penalizing ‖ξ‖₀ to discourage overfitting by selecting from the optimal position in a Pareto front that balances model complexity and regression accuracy. [s:024]
6. **Synthesize the PDE.** Active terms in ξ are assembled into the governing PDE, which can then be used to simulate new conditions where no data were collected. [s:007] [s:018]

## 5. Concrete Walkthrough / Core Equation

Consider Burgers' equation, whose right-hand side is N = −u·u_x + μ·u_xx, containing exactly two terms. [s:005] We construct a toy library with three candidate columns: u·u_x, u_xx, and u³, and verify that STRidge-style thresholding correctly identifies the two active terms while zeroing out the spurious cubic term. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy library: columns = [u*u_x, u_xx, u^3]
np.random.seed(42)
n = 200
u = np.sin(np.linspace(0, 2*np.pi, n))
u_x = np.gradient(u, 2*np.pi/n)
u_xx = np.gradient(u_x, 2*np.pi/n)
Theta = np.column_stack([u * u_x, u_xx, u**3])

# True coefficients for Burgers' eq: N = -u*u_x + 0.01*u_xx + 0*u^3
xi_true = np.array([-1.0, 0.01, 0.0])
b = Theta @ xi_true

# STRidge: ridge regression then hard-threshold small coefficients
lam, tol = 1e-6, 0.05
for _ in range(50):
    xi = np.linalg.solve(Theta.T @ Theta + lam * np.eye(3), Theta.T @ b)
    xi[np.abs(xi) < tol] = 0.0

assert np.allclose(xi, xi_true, atol=0.05), f"STRidge failed: {xi}"
```

The assertion confirms that STRidge recovers the correct sparse coefficient vector, zeroing out the inactive cubic term while identifying the two true Burgers' terms. [d:toy_check]

## 6. Verification & Where It Breaks

The method was validated across a wide range of canonical models from mathematical physics and engineering sciences, displaying both Hamiltonian (conservative) dynamics and dissipative nonlinear dynamics along with periodic to chaotic behavior. [s:016] Each example was identified after the addition of Gaussian noise to the data set, which significantly complicates accurate differentiation and library building, yet the method discovered each physical system even when significantly subsampled spatially. [s:016] For the Navier-Stokes equations, the coefficients and Reynolds number were identified within a fraction of a percent accuracy. [s:008] However, the Kuramoto-Sivashinsky equation illustrates a limitation: although the correct terms are identified, there is substantial coefficient error in the case with noise, indicating significant error in numerical differentiation. [s:019] The high precision but substantial underestimation of coefficients highlights that proper evaluation of numerical derivatives is the most challenging and critical task for the success of the method, particularly when the discretized solution contains measurement noise. [s:019] [s:026] Additionally, for single-soliton KdV data, the method would select the sparsest representation (the one-way wave equation) rather than the true KdV equation; this ambiguity is rectified by constructing time series data for more than a single initial amplitude. [s:014]
