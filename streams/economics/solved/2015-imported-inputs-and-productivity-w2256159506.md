---
schema_version: '2.1'
id: W2256159506
kind: solved_problem
title: Imported Inputs and Productivity
year: 2015
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: b74afaadb16b4bd1d5688911dd6128ceaa4db581800d407d06ba2b004a353d42
one_sentence_insight: Importing all input varieties would raise a firm's revenue productivity
  by about 22 percent, half of which stems from imperfect substitution between foreign
  and domestic inputs.
the_trick: The authors invert the monotone increasing investment function to construct
  a control function h(I, k, l, z) that captures unobserved productivity, then substitute
  it into the production function so that OLS yields consistent estimates of the per-product
  import gain. This Olley-Pakes correction breaks the endogeneity between a firm's
  import-variety choice and its true productivity, allowing clean recovery of the
  deep parameters θ and A from reduced-form estimates.
counterfactual: Without the Olley-Pakes control function, the correlation between
  observed productivity and import variety counts would bias all estimates, conflating
  selection of productive firms into importing with genuine causal productivity gains
  from imported inputs. The deep parameters governing substitution elasticity and
  quality advantage would be unrecoverable from the data.
enabling_conditions:
- Investment is a monotone increasing function of unobserved productivity conditional
  on observable state variables, satisfying the Olley-Pakes invertibility requirement.
- Hungarian manufacturing panel data (1992–2003) provides sufficient variation in
  import variety counts, investment, capital, labor, and material spending to identify
  the production function.
- A CES aggregator structure with a common elasticity of substitution θ and price-adjusted
  quality advantage A across tradeable goods within a group holds, enabling closed-form
  mapping from reduced-form to deep parameters.
- Balance-sheet data records total intermediate spending and import shares, permitting
  estimation of the material share γ* and import share S at the firm level.
problem_structure:
  objects: Firms indexed by j, each choosing a set of imported intermediate input
    varieties n_j from N_g tradeable goods, combined with domestic inputs and non-tradeable
    services via a CES aggregator with elasticity θ. Each firm has unobserved productivity
    ω_j, capital k, labor l, investment I, and observed material spending M.
  unknown: The per-product import gain a = δ*/γ*, the elasticity of substitution θ,
    and the price-adjusted quality advantage A, which together determine the counterfactual
    revenue productivity gain from full import adoption.
  constraints: Each imported variety incurs a fixed cost, making the variety choice
    a discrete extensive-margin decision rather than a smooth margin. Firms import
    the n products with the highest γ weight, so G(n) is a cumulative share function.
    The Olley-Pakes monotonicity of investment in productivity must hold for identification.
  objective: Identify the causal productivity effect of importing intermediate input
    varieties, free from selection bias, and recover structural parameters θ and A
    for counterfactual simulation of tariff changes.
  regime: Medium-transition economy (Hungary, 1992–2003) with rapidly growing imports
    (693% growth), heterogeneous firm productivity, and both domestic and foreign
    firms operating under a CES import demand structure.
  invariants: The material share γ* equals total material spending over total revenue
    across manufacturing. The function G(n) maps variety counts to cumulative γ-weight
    shares and is monotonically increasing. The CES structure implies that the elasticity
    θ and quality advantage A are constant within a firm-ownership group.
failed_attempts:
- approach: Naive OLS regression of firm revenue on import variety counts
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Firm productivity ω_obs is correlated with the number of imported
    varieties n_j, so a direct regression conflates the causal productivity gain from
    importing with the selection of already-more-productive firms into importing,
    producing biased and inconsistent estimates.
  span: s:018
- approach: Treating import variety choice as a smooth continuous margin without accounting
    for fixed costs
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The comparable magnitudes of margins for adding (5.9 pp) and shedding
    (3.1 pp) imported inputs indicate that per-period fixed costs matter, meaning
    firms face a discrete choice problem rather than a smooth margin, and ignoring
    this discreteness misrepresents the extensive-margin dynamics.
  span: s:010
- approach: Using product-level input data to directly observe domestic input purchases
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Balance sheets only measure total spending on intermediate goods,
    so there are no product-level data for domestic input purchases, and purchases
    from domestic wholesalers are entirely unobserved, making direct measurement of
    the domestic-versus-foreign input mix impossible.
  span: s:006
operator_interface:
  requires:
  - A state variable (investment or similar) that is strictly monotone in the unobserved
    latent quality, conditional on observed state variables
  - A structural model linking the observable extensive-margin choice (variety count)
    to a latent quality index via a known functional form (e.g., CES aggregator)
  - Observed state variables sufficient to condition the monotone-inversion step (no
    omitted confounders in the state vector)
  produces:
  - Consistent OLS estimates of structural production-function coefficients despite
    endogenous variety choice
  - Recovered deep parameters (elasticity of substitution, quality advantage) from
    reduced-form coefficients via closed-form algebraic inversion
  conflicts_with:
  - When the state variable is non-monotone in the latent quality (monotonicity assumption
    fails, control function is misspecified)
  - When the extensive-margin discrete choice involves large fixed costs that create
    non-convexity in the variety-selection problem, breaking the smooth G(n) parameterization
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Invert a known monotone function of an observable state variable
    to construct a control function that purges endogeneity from a latent quality
    term, then recover deep structural parameters via closed-form algebraic inversion
    of reduced-form estimates.

    '
  before_state: 'A production system where agents make an endogenous discrete choice
    over how many varieties to adopt from a larger set, and the unobserved quality
    (productivity) of each agent is correlated with both the variety count and other
    regressors, making direct regression inconsistent.

    '
  obstacle: 'The latent quality variable is unobserved and correlated with the endogenous
    variety-choice regressor; naive OLS conflates causal productivity gains from variety
    adoption with selection of higher-quality agents into adopting more varieties.

    '
  transformation: '(1) Exploit a strictly monotone relationship between an observable
    state variable (investment) and the latent quality to construct a control function
    via functional inversion. (2) Substitute the control function into the structural
    equation, converting the endogenous latent term into a function of observables,
    enabling consistent OLS. (3) Map reduced-form coefficients (per-unit gain, aggregate
    share) to deep structural parameters (elasticity, quality advantage) via closed-form
    algebraic inversion of the aggregator''s first-order conditions.

    '
  invariant_exploited: 'Monotonicity of the state variable in the latent quality:
    strict monotonicity guarantees a unique inverse, so the control function is well-defined
    and single-valued, ensuring the substitution step is a valid reparameterization
    rather than a lossy projection.

    '
  cost_paid: 'Requires a valid monotone state variable (investment) that is observed
    without measurement error; imposes a specific parametric form on the variety-importance
    function G(n); assumes a common quality advantage across all tradeable goods within
    a group, which is a simplifying restriction that may not hold at finer granularity.

    '
  preconditions:
  - Existence of an observable state variable strictly monotone in the latent quality,
    conditional on observed state variables
  - A structural aggregator (e.g., CES) with known functional form linking variety
    counts to a quality-weighted index
  - Sufficient variation in the extensive margin (variety counts) to identify the
    G(n) function separately from the productivity term
  failure_modes:
  - Monotonicity of the state variable in latent quality fails (e.g., investment is
    non-monotone due to lumpy capital adjustment), rendering the control function
    misspecified
  - The parametric form of G(n) is misspecified, biasing the recovered deep parameters
    even if the control function is correct
  - Heterogeneity in the quality advantage across agent groups creates correlation
    between the error term and the variety-count regressor in the share equation,
    reintroducing endogeneity
sources:
- id: W2256159506
  title: Imported Inputs and Productivity
  url: https://doi.org/10.1257/aer.20150443
solves:
- P-imported-inputs-and-productivity
uses:
- monotone-inversion-control-function
- ces-aggregation-deep-parameter-recovery
breaks_obstacle:
- endogeneity-of-choice-variable-with-unobserved-productivity
- discrete-variety-selection-confounds-continuous-marginal-effect
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d8d2ea4bc061
  domain_engineer:
    role: eng-03
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 60.56
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-17
    box: BoxE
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Importing all input varieties would increase a firm's revenue productivity by 22 percent, about half of which is due to imperfect substitution between foreign and domestic inputs [s:001].
- **The Trick:** The authors use an Olley-Pakes control function approach—substituting an invertible investment function for unobserved productivity—to break the endogeneity between a firm's choice of how many varieties to import and its true productivity [s:018].
- **Counterfactual:** Simulations show that the productivity gain from a tariff cut is larger when the economy has many importers and many foreign firms, revealing a complementarity between trade openness and foreign presence [s:004].

## 1. What Was the Problem?
The central challenge is understanding the link between international trade and aggregate productivity at the microeconomic level, specifically how imported intermediate inputs affect firm productivity [s:001]. The authors work with Hungarian manufacturing data covering 1992–2003, where imports grew by about 693 percent over the period, with the main component being imports by firms that did not exist in 1992 [s:010]. The key empirical difficulty is that imports are chosen endogenously by the firm—more productive firms may both import more and be more productive, making it impossible to simply regress productivity on import variety counts [s:002]. The data also has limitations: balance sheets only measure total spending on intermediate goods, so there are no product-level data for domestic input purchases, and purchases from domestic wholesalers are unobserved [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental identification problem is that firm productivity ω_obs is correlated with other right-hand-side variables in the production function, particularly the number of imported varieties n_j [s:018]. A naive regression of revenue on import variety counts would conflate causal productivity gains from imports with selection of more productive firms into importing. Additionally, the extensive margin plays a large role—new importers contribute 10.6 percentage points of import growth in 1993 alone—meaning the decision to enter import markets involves fixed costs that complicate measurement [s:009]. The comparable magnitudes of margins for adding (5.9 pp) and shedding (3.1 pp) imported inputs suggest per-period fixed costs matter, which means firms face a discrete choice problem rather than a smooth margin [s:010]. Without addressing both endogeneity and the discrete nature of variety choice, any estimate of the productivity effect would be biased.

## 3. What Solution Worked
The authors build a static industry equilibrium model where firms use differentiated domestic and foreign inputs with a CES aggregator parameterized by elasticity of substitution θ and price-adjusted quality advantage A [s:011]. They estimate three equations in sequence: (1) the import share equation to recover the G(n) function and import share S, (2) the material share to estimate γ*, and (3) an Olley-Pakes import-augmented production function to estimate the per-product import gain a = δ*/γ* [s:018]. The key identification move is inverting the monotone increasing investment function ξ to get a control function h(I, k, l, z) that captures unobserved productivity, which is then substituted into the production function so that OLS yields consistent estimates of δ* [s:018]. From the reduced-form parameters a and S, they recover the deep parameters θ and A using equations (17) and (18) [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Model setup:** Firms combine N_g tradeable goods and non-tradeable services via CES production with elasticity θ; foreign goods have price-adjusted quality advantage A = B · P_iH / P_iF [s:011].
2. **Fixed cost structure:** Each imported variety incurs a fixed cost; firms import the n products with highest γ weight, so G(n) = Σγ_i / γ captures the relative importance of imported inputs [s:013].
3. **Revenue production function:** Equation (10) expresses log revenue minus industry price as a function of capital, labor, materials, G(n_j), and productivity ω_j [s:014].
4. **Olley-Pakes correction:** The investment function ξ is inverted to recover ω_obs* = h(I, k, l, z), which is substituted into (10) to purge endogeneity, yielding equation (15) estimable by OLS [s:018].
5. **Estimate G(n) and S:** The parametric form G(n) = Ḡ(1 − [1 − (n/n̄)^λ]^(1/λ)) is fit to observed import shares as a function of variety counts [s:017].
6. **Estimate γ*:** Computed as the overall material share in manufacturing: γ* = ΣM / ΣR [s:019].
7. **Estimate a:** From OLS on equation (15), δ* is recovered and a = δ*/γ* gives the per-product import gain [s:020].
8. **Recover deep parameters:** θ = 1 − log(1−S)/a and log A = a[1 − log S / log(1−S)] yield the elasticity of substitution and quality advantage [s:021].
9. **Counterfactual:** The estimated model simulates tariff cuts, finding gains are larger with more importers and more foreign firms [s:004].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified economy with 3 tradeable goods (N_g = 3) and γ weights (0.5, 0.3, 0.2), so γ = 0.5 + 0.3 + 0.2 = 1.0. A firm imports n = 2 varieties, so G(2) = (0.5 + 0.3) / 1.0 = 0.8 [d:toy_check]. Suppose the estimated per-product import gain is a = 0.15 and the import share S = 0.27 (matching the data for importers [s:008]). Then the elasticity of substitution is θ = 1 − log(1 − 0.27) / 0.15, and the quality advantage is log A = 0.15 × [1 − log(0.27) / log(1 − 0.27)]. The revenue productivity contribution from imports is a · γ* · G(n), where γ* is the material share.

```python
# [d:toy_check]
import numpy as np

# Parameters
gamma_weights = np.array([0.5, 0.3, 0.2])
gamma = gamma_weights.sum()  # total weight = 1.0
n_imported = 2
G_n = gamma_weights[:n_imported].sum() / gamma  # G(2) = 0.8

# Reduced-form estimates
a = 0.15          # per-product import gain
S = 0.27          # import share (matches importer mean from Table 1)
gamma_star = 0.82 # material share in output (full sample mean)

# Recover deep parameters via equations (17) and (18)
theta = 1 - np.log(1 - S) / a
log_A = a * (1 - np.log(S) / np.log(1 - S))

# Revenue productivity contribution from imports
revenue_prod_imports = a * gamma_star * G_n

# Verify G(n) computation
assert np.isclose(G_n, 0.8), f"G(2) should be 0.8, got {G_n}"

# Verify theta is positive and > 1 (imperfect substitution)
assert theta > 1, f"theta should exceed 1, got {theta}"

# Verify revenue productivity contribution is positive
assert revenue_prod_imports > 0, "Import productivity gain must be positive"

# Verify log_A is negative (foreign inputs are cheaper per unit of quality)
assert log_A < 0, f"log A should be negative, got {log_A}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The authors verify their estimates through multiple channels: the estimated import share S of 0.27 for importers matches the data in Table 1 [s:008], and the decomposition shows about half the 22 percent productivity gain comes from imperfect substitution while the other half comes from quality advantage [s:001]. Foreign firms use imports more effectively and pay lower fixed import costs, with the fixed cost schedule depending on ownership status via parameters κ_F and κ_D [s:022]. The identification relies critically on the Olley-Pakes assumption that investment is a monotone function of productivity conditional on state variables—if this monotonicity fails, the control function h(I, k, l, z) is misspecified [s:018]. The authors acknowledge that heterogeneity in A across firm groups can create correlation between the error term and G(n) in the import share equation, which they partially address by allowing group-specific parameters [s:021]. The model also assumes a common quality advantage A across all tradeable goods within a group, which simplifies but may not capture product-level quality variation [s:011].
