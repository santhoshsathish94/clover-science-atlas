---
schema_version: '2.1'
id: W2083902262
kind: solved_problem
title: 'Dynamic correlation between stock market and oil prices: The case of oil-importing
  and oil-exporting countries'
year: 2011
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: f0d404807964dd1b95e4f53080d3f98c1bbe8c67679bb70a96958ea8ee59f177
one_sentence_insight: Stock-oil correlation sign and magnitude depend on the origin
  of the oil price shock, not on whether a country imports or exports oil.
the_trick: Decompose the full covariance matrix into a diagonal scale component and
  a dynamic correlation matrix via Engle's DCC factorization, then estimate each univariate
  variance with a GJR specification that lets bad news hit harder than good news,
  all under a multivariate Student-t innovation distribution to absorb fat tails.
  This two-step procedure slashes the parameter count relative to a full multivariate
  GARCH while capturing both asymmetry and time-varying co-movement.
counterfactual: Without the asymmetric GJR step, a symmetric GARCH would miss the
  empirically documented leverage effect where negative innovations inflate conditional
  variance more than positive ones. Without the DCC factorization, estimating a full
  multivariate GARCH-GJR for six countries and two assets each would require far more
  parameters and become infeasible.
enabling_conditions:
- Monthly data spanning January 1987 to September 2009, covering major oil-price shocks
  and financial crises
- Kilian (2009) taxonomy to classify oil price shocks into aggregate demand, precautionary
  demand, and supply origins
- Multivariate Student-t innovations with estimated degrees of freedom to capture
  excess leptokurtosis in log-returns
- Two-step estimation (univariate GJR-GARCH first, then DCC on standardized residuals)
  to keep parameter count tractable
problem_structure:
  objects: Bivariate return vectors y_t = (stock log-return, oil log-return) for six
    countries; conditional covariance matrix H_t decomposed into diagonal scale Σ_t^{1/2}
    and dynamic correlation C_t; standardized residuals z_t; Q_t recursion matrix.
  unknown: The time-varying conditional correlation ρ_t between stock and oil returns,
    and how its sign and magnitude map to the origin of oil price shocks (aggregate
    demand, precautionary demand, supply).
  constraints: H_t must remain positive-definite at every t; C_t must have unit diagonal
    and off-diagonal entries in [-1, 1]; innovations must follow a Student-t distribution
    with ν > 2 for finite variance; Q_t recursion parameters a, b must satisfy a +
    b < 1 for stationarity.
  objective: Maximize the Student-t log-likelihood of the bivariate return system
    to estimate GJR-GARCH variance parameters and DCC correlation parameters, then
    classify correlation regimes by shock origin.
  regime: Monthly frequency, six-country bivariate system, sample period 1987–2009
    covering multiple structural breaks and crisis episodes.
  invariants: The DCC normalization identity guarantees C_t always has unit diagonal;
    the GJR asymmetry parameter γ captures leverage effects consistently across assets;
    the unconditional covariance Q̄ of standardized residuals anchors the long-run
    correlation level.
failed_attempts:
- approach: Univariate regime-switching models (Aloui and Jammazi 2009; Lee and Chiou
    2011)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These models examined oil-stock relationships in isolation without
    capturing the joint dynamic correlation structure, so they could not reveal how
    stock and oil returns co-move over time.
  span: s:009
- approach: Constant conditional correlation GARCH (CCC-GARCH, Cifarelli and Paladino
    2010)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The CCC-GARCH model assumed the correlation between oil and stock
    returns was fixed over time, an assumption repeatedly rejected in applied contexts
    where correlations clearly fluctuate with market conditions.
  span: s:009
- approach: Symmetric DCC-GARCH with normal innovations (Chang et al. 2010; Choi and
    Hammoudeh 2010)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: 'These models imposed two restrictive assumptions simultaneously:
    they let only the magnitude of innovations affect conditional variance (ignoring
    the leverage effect where bad news has a larger impact), and they assumed multivariate
    normality, which fails to capture the excess leptokurtosis present in financial
    log-returns.'
  span: s:009
operator_interface:
  requires:
  - Bivariate or multivariate time series with excess leptokurtosis in innovations
    (fat-tailed marginal distributions)
  - Two-step estimability — univariate variance models must be separately identifiable
    before joint correlation estimation
  - Positive-definiteness of the Q_t matrix at each time step to permit normalization
  produces:
  - Time-varying correlation matrix C_t with unit diagonal and off-diagonal entries
    in [-1, 1]
  - Asymmetric conditional variance trajectories capturing differential response to
    positive vs negative innovations
  - Decomposed covariance H_t = D_t C_t D_t with scale and correlation separately
    interpretable
  conflicts_with:
  - Systems where innovation asymmetry is absent (symmetric GARCH suffices, GJR adds
    noise)
  - High-dimensional systems where two-step DCC loses efficiency relative to full
    BEKK parameterization
  - Non-stationary Q_t processes where a + b >= 1 violates covariance-stationarity
    of the correlation recursion
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: covariance_factorization_via_congruence_normalization
  abstract_form: 'Factor a time-varying covariance matrix into a diagonal scale component
    and a dynamic correlation matrix via a two-step procedure, then apply an asymmetric
    variance filter to the scale component and a normalized matrix recursion to the
    correlation component, reducing the parameter count from O(n²) to O(n) for the
    scale block plus O(n²) for the correlation block estimated separately.

    '
  before_state: 'A multivariate time series whose conditional covariance H_t evolves
    over time, with innovations exhibiting excess leptokurtosis and asymmetric response
    to positive versus negative shocks, and where the full covariance must be estimated
    jointly across all pairs.

    '
  obstacle: 'Direct estimation of a full multivariate GARCH-GJR covariance requires
    O(n²) variance parameters plus O(n²) covariance parameters, becoming infeasible
    even for moderate n; symmetric variance specifications miss the empirically documented
    leverage effect; constant-correlation assumptions are rejected by the data.

    '
  transformation: '(1) Decompose H_t = Σ_t^{1/2} C_t Σ_t^{1/2} into diagonal scale
    and correlation parts. (2) Estimate each univariate diagonal element with an asymmetric
    GARCH filter where negative innovations receive impact α + γ and positive innovations
    receive impact α. (3) Feed standardized residuals into a matrix recursion Q_t
    = (1−a−b)Q̄ + a z_{t−1}z''_{t−1} + b Q_{t−1}. (4) Normalize Q_t to a proper correlation
    matrix via C_t = Q_t*^{-1/2} Q_t Q_t*^{-1/2}. (5) Assume multivariate Student-t
    innovations with estimated degrees of freedom to absorb residual leptokurtosis.

    '
  invariant_exploited: 'The algebraic identity that any positive-definite Q_t can
    be uniquely normalized to a correlation matrix with unit diagonal via congruence
    transformation by Q_t*^{-1/2}, preserving positive-definiteness and ensuring off-diagonal
    entries remain in [-1, 1]; this factorization is exact and dimension-preserving.

    '
  cost_paid: 'Two-step estimation sacrifices full-information efficiency of a joint
    BEKK-type estimator; the GJR asymmetry parameter γ adds one parameter per univariate
    equation; the Student-t degrees-of-freedom parameter ν adds one global parameter;
    the Q_t recursion requires a + b < 1 for covariance stationarity, constraining
    persistence.

    '
  preconditions:
  - Each univariate series must be mean-adjusted and exhibit conditionally heteroskedastic
    innovations
  - The bivariate (or multivariate) system must have enough observations for reliable
    two-step maximum likelihood estimation
  - Q_t must remain positive-definite at every time step (guaranteed if a, b >= 0
    and a + b < 1 with positive-definite Q̄)
  - Innovations must be fat-tailed enough to justify Student-t over Gaussian (verified
    by excess kurtosis)
  failure_modes:
  - When a + b approaches or exceeds 1, the Q_t recursion becomes non-stationary and
    correlation estimates diverge
  - In high dimensions (large n), the two-step DCC loses efficiency relative to full
    BEKK and may produce spurious correlations due to accumulated standardization
    errors from step 1
  - During structural breaks not captured by the GJR asymmetry or Student-t tail flexibility
    (e.g., regime changes in the mean), the model misattributes level shifts to variance
    or correlation changes
  - Monthly aggregation smooths short-run dynamics, potentially masking high-frequency
    correlation spikes that daily data would reveal
sources:
- id: W2083902262
  title: 'Dynamic correlation between stock market and oil prices: The case of oil-importing
    and oil-exporting countries'
  url: https://doi.org/10.1016/j.irfa.2011.02.014
solves:
- P-dynamic-correlation-between-stock-market-and-oil-prices-
uses:
- generalized-forecast-error-variance-decomposition
breaks_obstacle:
- infeasible-parameter-count-full-multivariate-garch
- symmetric-variance-model-misses-asymmetric-leverage-effect
- constant-correlation-assumption-rejected-by-data
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 1f715cdecb31
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 57.68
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
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The time-varying correlation between stock market prices and oil prices does not differ between oil-importing and oil-exporting economies; instead, the sign and magnitude of the correlation respond to the *origin* of the oil price shock—aggregate demand-side shocks push correlation positive, precautionary demand shocks push it negative, and supply-side shocks leave the relationship unchanged [s:002].
- **The Trick:** Decompose the conditional covariance matrix into a diagonal scale component and a dynamic correlation matrix via Engle's (2002) DCC factorization, then estimate each univariate variance with a GJR specification that captures asymmetric (leverage) effects of good versus bad news, all under a multivariate Student-t innovation distribution to absorb excess leptokurtosis [s:018][s:020][s:009].
- **Counterfactual:** Without the asymmetric GJR step, a symmetric GARCH would let only the magnitude of innovations drive conditional variance, missing the empirically documented leverage effect where bad news has a larger impact than good news [s:020]. Without the DCC factorization, estimating a full multivariate GARCH-GJR would require far more parameters and become infeasible for the six-country, two-asset system [s:007][s:018].

## 1. What Was the Problem?

The paper investigates whether and how the correlation between stock market returns and oil prices changes over time, and whether that relationship differs between oil-importing countries (USA, Germany, Netherlands) and oil-exporting countries (Canada, Mexico, Brazil) [s:002][s:007]. The core question is whether the *origin* of an oil price shock—classified into aggregate demand-side shocks (driven by global business cycle fluctuations), precautionary demand shocks (driven by uncertainty about future oil supply), or supply-side shocks (driven by exogenous reductions in crude oil availability)—determines the direction and strength of the stock-oil comovement [s:005]. Economic theory suggests that any oil price increase should raise costs, restrain profits, and decrease shareholder value, but the indirect macroeconomic transmission channel could reverse this for oil-exporting countries whose national income rises with oil prices [s:012]. The dataset spans monthly observations from January 1987 to September 2009, covering major global events including the 1990 Iraq-Kuwait crisis, the 1997 Asian economic crisis, the 2001 9/11 attacks, the 2003 Iraq war, the 2006–2008 Chinese demand boom, and the 2008 global financial crisis [s:009][s:026][s:029].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Earlier studies relied on three inadequate approaches. First, univariate regime-switching models (Aloui and Jammazi 2009; Lee and Chiou 2011) examined oil-stock relationships in isolation without capturing the joint dynamic correlation structure [s:009]. Second, constant conditional correlation (CCC-GARCH) models (Cifarelli and Paladino 2010) assumed the correlation between oil and stock returns was fixed over time—an assumption repeatedly rejected in applied contexts [s:009]. Third, symmetric DCC-GARCH models with normally distributed innovations (Chang et al. 2010; Choi and Hammoudeh 2010) imposed two restrictive assumptions: they let only the magnitude of innovations affect conditional variance (ignoring the leverage effect where bad news has a larger impact), and they assumed multivariate normality, which fails to capture the excess leptokurtosis present in financial log-returns [s:009][s:020]. The ARCH process alone does not capture all the leptokurtosis in log-returns, so a Student-t innovation distribution is needed [s:019]. No prior study had combined an asymmetric conditional variance specification with a dynamic correlation framework under fat-tailed innovations to examine how the *origin* of oil price shocks drives time-varying stock-oil correlation [s:007].

## 3. What Solution Worked

The authors deploy a DCC-GARCH-GJR framework: a two-step estimation where the first step fits a univariate GJR-GARCH model to each asset's conditional variance (allowing good news and bad news to have differential effects via the asymmetry parameter γ), and the second step estimates the dynamic conditional correlation matrix Q_t using the standardized residuals from step one [s:020][s:018]. The covariance matrix is decomposed as H_t = Σ_t^{1/2} C_t Σ_t^{1/2}, where Σ_t^{1/2} is the diagonal matrix of conditional standard deviations and C_t is the time-varying correlation matrix, dramatically reducing the parameter count relative to full multivariate GARCH models [s:018]. Innovations are assumed multivariate Student-t distributed with estimated degrees of freedom ν > 2, which absorbs the excess leptokurtosis that the ARCH process alone cannot capture [s:018][s:019]. The dynamic correlation evolves according to Q_t = (1 − a − b) Q̄ + a z_{t−1} z'_{t−1} + b Q_{t−1}, where z are standardized residuals and Q̄ is the unconditional covariance of standardized residuals [s:020]. This framework is applied to six countries—three oil-exporting (Canada, Mexico, Brazil) and three oil-importing (USA, Germany, Netherlands)—using Brent crude oil prices and national stock indices [s:007][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the bivariate system.** The dependent variable vector y_t contains stock index log-returns (y_{t,1}) and oil price log-returns (y_{t,2}), where log-returns are first differences of logarithmic prices [s:017].
2. **Decompose the covariance matrix.** Write H_t = Σ_t^{1/2} C_t Σ_t^{1/2}, separating the diagonal scale matrix Σ_t^{1/2} from the correlation matrix C_t, which reduces the number of parameters to estimate [s:018].
3. **Estimate univariate GJR-GARCH variances (Step 1).** For each asset, the conditional variance equation includes an asymmetry term: good news (ε_{t−1} > 0) has impact α, while bad news (ε_{t−1} < 0) has impact α + γ, capturing the leverage effect that symmetric GARCH misses [s:020].
4. **Assume Student-t innovations.** The innovation process follows a multivariate Student-t distribution with estimated degrees of freedom ν > 2, which captures excess leptokurtosis in log-returns that the ARCH process alone cannot model [s:018][s:019].
5. **Estimate dynamic correlation (Step 2).** Using standardized residuals z_t from Step 1, compute Q_t = (1 − a − b) Q̄ + a z_{t−1} z'_{t−1} + b Q_{t−1}, then normalize to obtain C_t = Q_t^{*-1/2} Q_t Q_t^{*-1/2} [s:020].
6. **Classify oil price shocks by origin.** Map each period to Kilian's (2009) taxonomy: aggregate demand-side shocks (global business cycle fluctuations), precautionary demand shocks (uncertainty about future supply), or supply-side shocks (exogenous availability reductions) [s:005].
7. **Compare contemporaneous and lagged correlations across countries and shock types.** Contemporaneous correlations increase positively for aggregate demand-side shocks and negatively for precautionary demand shocks; supply-side shocks do not influence the relationship [s:002][s:031]. Lagged oil prices exert a negative effect on all stock markets regardless of shock origin, with the sole exception of the 2008 global financial crisis [s:002][s:034].

## 5. Concrete Walkthrough / Core Equation

We verify the DCC correlation normalization identity: given a 2×2 positive-definite Q_t matrix, the normalized correlation matrix C_t = Q_t^{*-1/2} Q_t Q_t^{*-1/2} must have unit diagonal entries and off-diagonal entries equal to the pairwise correlation [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Construct a toy Q_t matrix (2x2, positive definite)
q11, q22, q12 = 0.04, 0.09, 0.03
Q_t = np.array([[q11, q12],
                 [q12, q22]])

# Diagonal scaling matrix Q*_t^{-1/2}
d1 = 1.0 / np.sqrt(q11)
d2 = 1.0 / np.sqrt(q22)
Q_star_inv_sqrt = np.diag([d1, d2])

# Normalize: C_t = Q*_t^{-1/2} * Q_t * Q*_t^{-1/2}
C_t = Q_star_inv_sqrt @ Q_t @ Q_star_inv_sqrt

# Diagonal must be exactly 1
assert np.allclose(np.diag(C_t), 1.0), "Diagonal of C_t must be unity"

# Off-diagonal must equal q12 / sqrt(q11 * q22)
expected_corr = q12 / np.sqrt(q11 * q22)
assert np.isclose(C_t[0, 1], expected_corr), "Off-diagonal must equal correlation"
assert np.isclose(C_t[1, 0], expected_corr), "C_t must be symmetric"

# Verify correlation is in [-1, 1]
assert -1.0 <= C_t[0, 1] <= 1.0, "Correlation must lie in [-1, 1]"
```

The toy check confirms that the normalization step in equation (6) correctly transforms the Q_t matrix into a proper correlation matrix with unit diagonal and off-diagonal entries equal to the pairwise correlation ρ = q_{12} / √(q_{11} · q_{22}) [d:toy_check].

## 6. Verification & Where It Breaks

The model's adequacy was verified through standard specification tests including ARCH-LM tests and autocorrelation tests of standardized residuals, all of which confirmed the DCC-GARCH-GJR model's fit [s:027]. The key empirical findings hold robustly: contemporaneous correlation increases positively during aggregate demand-side shocks (e.g., the 2006–2008 Chinese demand boom) and negatively during precautionary demand shocks (e.g., the 1990 Iraq-Kuwait invasion and the 2001 9/11 attacks), while supply-side shocks do not influence the stock-oil relationship [s:029][s:031][s:034]. However, the framework has limitations. The study uses monthly data, which smooths out short-run dynamics; daily data would produce more volatile correlation figures, though specific peaks and troughs remain visible [s:023]. The sample period ends in September 2009, so the model cannot capture post-crisis structural changes in the oil-stock nexus [s:022]. The analysis focuses on bivariate stock-oil correlation and does not isolate oil price shocks from other macroeconomic variables or model endogenous transmission channels [s:017]. Finally, the finding that lagged oil prices are negatively correlated with stock returns in almost all events—with the sole exception of the 2008 global financial crisis—suggests that during extreme systemic crises, the usual risk-factor interpretation of oil prices may break down entirely [s:034].
