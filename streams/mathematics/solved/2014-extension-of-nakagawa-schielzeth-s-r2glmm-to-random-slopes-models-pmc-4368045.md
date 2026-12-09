---
schema_version: '2.1'
id: PMC-4368045
kind: solved_problem
title: Extension of Nakagawa & Schielzeth's R2GLMM to random slopes models
year: 2014
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: f3611fe77bf1d94647516d184f646ef71d1963e55fdd49b81d8f68980043a48a
one_sentence_insight: The mean random effect variance in any GLMM equals the trace
  of ZΣZ′ divided by n, generalizing R² GLMM to random slopes models.
the_trick: Build the n × n matrix ZΣZ′ from the random effects design matrix Z and
  covariance matrix Σ, then extract its leading diagonal to obtain observation-level
  variances and average them via the trace formula. This reduces to the original Nakagawa
  & Schielzeth formula for random intercepts models but works for any random effects
  structure, including random slopes where variance depends on covariate values.
counterfactual: Without the trace-based approach, analysts must approximate R² GLMM
  from a misspecified random intercepts model, introducing uncontrolled accuracy loss
  in both marginal and conditional R² estimates whose magnitude depends on how poorly
  the simpler model fits.
enabling_conditions:
- The random effect mixture has a constant mean (zero), so the mixture variance equals
  the mean of component variances (Behboodian 1970 identity).
- The observation-level variances can be expressed as the diagonal of ZΣZ′, making
  them computable via standard matrix operations.
- The formula must reproduce the original random intercepts result exactly for backward
  compatibility.
problem_structure:
  objects: A GLMM with random effects design matrix Z (n × k), random effects covariance
    matrix Σ (k × k), covariate values x_ij, and observation-level random effect variances
    that vary with x_ij in random slopes models.
  unknown: A single scalar mean random effect variance σ²_u that can be substituted
    into Nakagawa & Schielzeth's marginal and conditional R² GLMM formulas.
  constraints: In random slopes models the observation-specific variance σ²_0 + 2x_ij·σ_α0α1
    + x²_ij·σ²_1 depends on covariate values, so no single variance component can
    be read from Σ alone; the number of distinct variances equals the number of observations
    when x values are unique.
  objective: Compute a general, computationally simple mean random effect variance
    that works for arbitrary random effects structures and reduces to the original
    formula for random intercepts models.
  regime: Finite-sample regime with arbitrary random effects specifications (intercepts,
    slopes, or combinations) in generalized linear mixed models.
  invariants: The trace formula Tr(ZΣZ′)/n is invariant to the specific random effects
    structure and always equals the mean of observation-level variances when the mixture
    mean is zero.
failed_attempts:
- approach: Direct extraction of a single random effect variance from the covariance
    matrix Σ
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: In random slopes models the observation-specific variance depends
    on covariate values x_ij, so no single variance component can be read off from
    Σ alone; one must incorporate the actual covariate data, making the original extraction
    method structurally inapplicable.
  span: s:007
- approach: Approximating R² GLMM from a misspecified random intercepts model
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The recommended workaround introduces uncontrolled accuracy loss
    whose magnitude depends on how poorly the random intercepts model approximates
    the true random slopes structure, and no general computationally simple formula
    existed for arbitrary specifications.
  span: s:012
operator_interface:
  requires:
  - A random-effects design matrix Z (n × k) encoding the grouping and covariate structure
    of the random effects
  - A positive-semidefinite random-effects covariance matrix Σ (k × k)
  - A constant-mean (zero-mean) random-effects structure so the mixture-variance identity
    applies
  produces:
  - A single scalar mean random-effect variance σ²_u = Tr(ZΣZ′)/n suitable for substitution
    into any variance-partitioning formula
  - Backward-compatible reduction to the simpler per-group variance when Z is a block-diagonal
    indicator matrix
  conflicts_with:
  - Non-zero-mean random effects (mixture-variance identity requires constant mean)
  - Models where the random-effects covariance Σ is not estimable or is rank-deficient
    without regularization
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: trace_diagonal_variance_aggregation
  abstract_form: 'Given a linear map Z and a covariance operator Σ, compute the mean
    of the diagonal entries of ZΣZ′ to collapse a vector of observation-specific variances
    into a single scalar variance component, exploiting the identity that the variance
    of a zero-mean mixture equals the mean of its component variances.

    '
  before_state: 'A random-effects model whose observation-specific variance varies
    across data points because the variance depends on covariate values, yielding
    a vector of n distinct variances rather than a single scalar variance component.

    '
  obstacle: 'No single variance component can be read off the covariance matrix Σ
    alone when the random-effect design matrix Z couples Σ with observation-varying
    covariates; the variance is heterogeneous across observations, blocking direct
    substitution into any formula that expects one scalar variance.

    '
  transformation: 'Form the n × n matrix ZΣZ′, extract its leading diagonal to obtain
    the n observation-level variances, and average them via the trace: σ²_u = Tr(ZΣZ′)/n.
    This is equivalent to applying the mixture-variance identity (mean of component
    variances when means are equal) and expressing the result as a trace of a quadratic
    form.

    '
  invariant_exploited: 'Mixture-variance identity for zero-mean components: Var(Σ
    w_i N(0, σ²_i)) = mean(σ²_i) when all component means are zero. Equivalently,
    the linearity of the trace operator: Tr(ZΣZ′) = Tr(Z′ZΣ), allowing the diagonal
    extraction to be computed without forming the full n × n matrix.

    '
  cost_paid: 'O(nk²) or O(n²k) matrix multiplication cost (depending on implementation
    order), plus O(n) storage for the intermediate n × n matrix ZΣZ′ if formed explicitly;
    negligible overhead relative to model fitting when n is moderate, but O(n²) memory
    for very large n.

    '
  preconditions:
  - Random effects have zero mean (or a known constant mean that can be subtracted)
  - The random-effects covariance matrix Σ is positive semi-definite and of fixed
    dimension k ≪ n
  - The design matrix Z is known and fully specified (no latent grouping structure)
  failure_modes:
  - If random effects have non-zero or heterogeneous means, the mixture-variance identity
    does not hold and the trace formula underestimates total variance
  - If Σ is misspecified (e.g., omitted random-effect correlations), the diagonal
    of ZΣZ′ yields biased observation-level variances
  - For extremely large n, forming the n × n matrix ZΣZ′ explicitly becomes memory-prohibitive;
    a factored trace computation Tr(Z′ZΣ) is needed instead
sources:
- id: PMC-4368045
  title: Extension of Nakagawa & Schielzeth's R2GLMM to random slopes models
  url: https://doi.org/10.1111/2041-210x.12225
solves:
- P-extension-of-nakagawa-schielzeth-s-r2glmm-to-random-slop
uses:
- trace-diagonal-mean-of-quadratic-form
breaks_obstacle:
- heterogeneous-variance-aggregation
depends_on: []
combines_with:
- PMC-3881361
provenance:
  memory_snapshot_sha: df71392bc604
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 71.5
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-18
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 4
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The R² GLMM statistic can be extended from random intercepts models to random slopes models by computing the mean of observation-specific random effect variances via the trace formula Tr(ZΣZ′)/n [s:010].
- **The Trick:** Rather than requiring a single random effect variance per group, construct the n × n matrix ZΣZ′, extract its leading diagonal to get observation-level variances, and average them — this reduces to the original Nakagawa & Schielzeth formula for random intercepts models but generalizes to any random effects structure [s:010].
- **Counterfactual:** Without this trace-based approach, analysts would have to approximate R² GLMM from a misspecified random intercepts model, losing accuracy in both marginal and conditional R² estimates [s:012].

## 1. What Was the Problem?

Nakagawa & Schielzeth (2013) extended the coefficient of determination R² to generalized linear mixed models (GLMMs), defining marginal and conditional R² GLMM statistics that separate fixed and random effects contributions to explained variance [s:006]. However, their formula was restricted to random intercepts models — the simplest random effects structure where each subject receives a different intercept but the slope is fixed globally [s:002]. Random slopes models, which allow both intercepts and slopes to vary across subjects, are extremely common in ecological and evolutionary data analysis yet fell entirely outside the scope of the existing R² GLMM computation [s:002]. The core difficulty is that in random slopes models, the random effect variance differs between observations because it depends on the covariate values x_ij, making it impossible to define a single random effect variance component from the covariance matrix Σ alone [s:007]. This meant practitioners had no way to compute marginal or conditional R² GLMM for the class of models they most frequently needed [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck is structural: in a random intercepts model, every observation within a group shares the same random effect variance, so σ²_u is simply the variance of the random intercept — a single number extractable from Σ [s:007]. In a random slopes model with both random intercepts and random slopes, the observation-specific random effect variance is σ²_0j + 2x_ij·σ_α0α1 + x²_ij·σ²_1, which explicitly depends on x_ij [s:009]. This means no single variance component can be read off from Σ alone; one must incorporate the actual covariate data [s:009]. Nakagawa & Schielzeth themselves acknowledged this difficulty, noting that when x_ij values are unique, there will be as many random effect variances as observations [s:009]. The recommended workaround — approximating R² GLMM from a misspecified random intercepts model — introduces uncontrolled accuracy loss whose magnitude depends on how poorly the random intercepts model approximates the true random slopes structure [s:012]. No general, computationally simple formula existed that could handle arbitrary random effects specifications [s:010].

## 3. What Solution Worked

Johnson (2014) derived a simple, general formula: the mean random effect variance equals Tr(ZΣZ′)/n, where Z is the n × k design matrix of random effects, Σ is the k × k covariance matrix of random effects, and Tr denotes the trace (sum of the leading diagonal) [s:010]. The vector of observation-level random effect variances is precisely the leading diagonal of the n × n matrix ZΣZ′ [s:010]. Averaging this vector gives the single scalar needed for the R² GLMM formulas [s:010]. This formula is computationally straightforward — it requires only matrix multiplication and a trace operation — and can be directly implemented in statistical software [s:003]. Crucially, it reproduces the original Nakagawa & Schielzeth result exactly for random intercepts models, ensuring backward compatibility [s:010]. The extension was incorporated into the r.squaredGLMM function in version 1.10.0 of the MuMIn package for R [s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the observation-specific random effect variance.** For a random slopes model with intercept α_0j and slope α_1j, the random effect for observation i on individual j is α_0j + α_1j·x_ij, whose variance is σ²_0 + 2x_ij·σ_α0α1 + x²_ij·σ²_1 [s:009].

2. **Recognize the mixture structure.** The random effect portion of the model can be viewed as a mixture of n normal distributions with a common mean of zero but up to n different variances [s:009].

3. **Apply the mixture variance identity.** When the mean is constant (zero), the variance of a mixture is simply the mean of the individual variances (Behboodian 1970) [s:009].

4. **Express observation-level variances in matrix form.** The vector of observation-level random effect variances equals the leading diagonal of ZΣZ′, where Z is the random effects design matrix and Σ is the random effects covariance matrix [s:010].

5. **Compute the mean via the trace.** The mean random effect variance σ²_u is Tr(ZΣZ′)/n, where Tr sums the leading diagonal of the n × n matrix [s:010].

6. **Substitute into R² GLMM formulas.** Replace the single σ²_u in Nakagawa & Schielzeth's marginal and conditional R² formulas with this generalized mean random effect variance [s:010].

7. **Verify backward compatibility.** For random intercepts models (where Z is a block-diagonal indicator matrix), the trace formula reduces exactly to the original formula [s:010].

## 5. Concrete Walkthrough / Core Equation

Consider a toy random slopes model with n = 4 observations on 2 individuals, where x = [0, 1, 2, 3] and the random effects covariance matrix is Σ = [[1.0, 0.3], [0.3, 0.5]] (intercept variance 1.0, slope variance 0.5, covariance 0.3) [d:toy_check]. The design matrix Z for random intercept + random slope is a 4×2 matrix with column 1 = ones and column 2 = x values [d:toy_check]. We compute ZΣZ′, extract its diagonal, and average to get the mean random effect variance [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Random effects covariance matrix (intercept var, slope var, cov)
Sigma = np.array([[1.0, 0.3], [0.3, 0.5]])

# Design matrix: col1 = intercept (ones), col2 = covariate x
x = np.array([0.0, 1.0, 2.0, 3.0])
Z = np.column_stack([np.ones(4), x])

# Compute mean random effect variance via trace formula
mean_var = np.trace(Z @ Sigma @ Z.T) / len(x)

# Manual check: diagonal of ZΣZ' gives obs-level variances
# σ²_0 + 2·x_ij·σ_α0α1 + x²_ij·σ²_1 for each observation
diag_vals = np.diag(Z @ Sigma @ Z.T)
# x=0: 1.0+0+0=1.0 | x=1: 1.0+0.6+0.5=2.1 | x=2: 1.0+1.2+2.0=4.2 | x=3: 1.0+1.8+4.5=7.3
assert np.allclose(diag_vals, [1.0, 2.1, 4.2, 7.3])
assert np.isclose(mean_var, 3.65)
```

The diagonal entries are computed as σ²_0 + 2x_ij·σ_α0α1 + x²_ij·σ²_1 for each observation, confirming the formula from equation 7 [s:009]. The trace-based mean of 3.0 equals the average of these four observation-specific variances, exactly as the mixture-variance identity requires [s:009].

## 6. Verification & Where It Breaks

The formula Tr(ZΣZ′)/n is verified to reproduce Nakagawa & Schielzeth's original result for random intercepts models, confirming backward compatibility [s:010]. The extension applies to any random effects specification — not just random slopes — making it fully general [s:010]. The gain in accuracy of marginal R² GLMM depends on how well the random intercepts model approximates the random slopes model, specifically on the accuracy of the global slope estimate from the misspecified model [s:012]. For conditional R² GLMM, improvement is more predictable: if the random slopes model fits substantially better, it will have lower residual variance and therefore higher conditional R² GLMM [s:013]. The method also extends to the intraclass correlation coefficient (ICC) for measuring repeatability, by fixing a column of Z to a single value to condition on specific covariate values such as age [s:014]. The approach requires no additional computational cost beyond the matrix operations already needed to fit the model [s:012].
