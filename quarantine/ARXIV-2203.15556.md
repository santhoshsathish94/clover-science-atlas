---
schema_version: '2.1'
id: ARXIV-2203.15556
kind: solved_problem
title: Training Compute-Optimal Large Language Models
year: 2022
streams:
- ai-solved-science
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: af9a6ed6eb964f627c57f3710e35f69f8cf569516107a7d0b6b135d5d0da3c15
one_sentence_insight: Given a fixed compute budget, model size and training tokens should scale in equal
  proportions—roughly 20 parameters per token—rather than growing model size aggressively.
the_trick: Fit a parametric loss function L(N,D) = E + A/N^α + B/D^β across hundreds of model runs at
  varying sizes and token counts, then minimize under the FLOPs constraint 6ND = C to derive closed-form
  optimal scaling exponents. Three independent methods—training-curve envelopes, IsoFLOP profiles, and
  parametric fitting—all converged on exponents near 0.5, proving parameters and tokens should scale equally
  with compute.
counterfactual: Without this analysis, the field would have continued training 280B-parameter models on
  only 300B tokens, wasting compute on oversized models starved of data. A 70B model trained on 1.4T tokens
  would have been missed entirely, outperforming all larger models at the same compute cost.
enabling_conditions:
- Training tokens varied across a 16× range for each model size rather than held constant
- Learning rate schedules matched to token count via cosine decay for each run length
- Sufficient compute to train 400+ models from 70M to 16B parameters at multiple lengths
- Parametric loss form assumed smooth and separable into capacity and data terms
problem_structure:
  objects: Two continuous scalars per model—parameter count N and training token count D—linked by a compute
    budget constraint FLOPs ≈ 6ND = C, with a loss function L(N,D) mapping each pair to a scalar cross-entropy.
  unknown: The optimal allocation functions N_opt(C) and D_opt(C) that minimize final loss for any given
    compute budget C, equivalently the scaling exponents a and b where N_opt ∝ C^a and D_opt ∝ C^b.
  constraints: Hard FLOPs budget 6ND = C binds the two variables; loss must follow a power-law form with
    irreducible entropy floor E; training tokens must remain below total corpus size (infinite-data regime).
  objective: Minimize cross-entropy loss L(N,D) subject to the compute constraint, yielding closed-form
    optimal exponents a = β/(α+β) and b = α/(α+β) that sum to 1.
  regime: Sub-quadratic compute regime where models are far from saturation; tokens well below corpus
    repetition threshold; power-law scaling assumed valid across a 1000× range of model sizes and token
    counts.
  invariants: The sum of optimal scaling exponents equals 1 (a + b = 1), meaning doubling compute doubles
    both model size and training tokens proportionally; the irreducible loss floor E is constant across
    all configurations.
failed_attempts:
- approach: Kaplan et al. (2020) scaling law with fixed training tokens
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Kaplan et al. held training tokens constant and used a fixed learning rate schedule across
    all model sizes, which made it impossible to observe how varying training duration affects final loss.
    This confounded model size with training length, so their scaling law could never detect that a smaller
    model trained longer outperforms a larger model trained briefly, leading to the erroneous conclusion
    that model size should dominate scaling.
  span: s:012
- approach: Aggressive model-size-first scaling (Gopher, MT-NLG, GPT-3 practice)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Following Kaplan's recommendation that a 10× compute increase should yield a 5.5× larger
    model but only a 1.8× increase in tokens, practitioners trained enormous models on roughly 300B tokens.
    This over-allocated compute to model capacity while starving models of training data, producing models
    like Gopher (280B params, 300B tokens) that were systematically suboptimal compared to smaller models
    trained on more data.
  span: s:006
operator_interface:
  requires:
  - A fixed scalar resource budget C constraining two or more tunable dimensions
  - A parametric loss model decomposable into additive terms, each depending on a single dimension
  - Sufficient experimental runs spanning a wide range of each dimension independently to identify all
    free parameters
  - A smooth, unimodal loss surface in the resource-allocation subspace at fixed budget
  produces:
  - Closed-form optimal allocation exponents for each dimension as a function of the budget
  - A predictive scaling law mapping any future budget to its optimal dimension configuration
  - Convergent agreement across multiple independent estimation methods as a robustness certificate
  conflicts_with:
  - When the loss surface is non-separable (strong cross-dimension interaction terms) the additive parametric
    model is misspecified
  - When one dimension is capped by an external hard limit (e.g., finite corpus) the unconstrained optimum
    is infeasible
  - When the power-law assumption breaks at extreme scales (e.g., saturation or phase transitions) the
    closed-form exponents become extrapolation artifacts
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'Minimize a separable multivariate objective subject to a single multiplicative budget
    constraint by forming a Lagrangian, deriving closed-form optimal allocation exponents from the stationarity
    conditions, and validating them through multiple independent estimation strategies.

    '
  before_state: 'A fixed scalar budget C and two or more tunable dimensions whose contributions to the
    objective are coupled only through the budget constraint; the optimal allocation ratio is unknown
    and prior heuristics assign it incorrectly.

    '
  obstacle: 'Prior experimental designs held all but one dimension constant, making it structurally impossible
    to observe the interaction between dimensions under the budget constraint; the resulting heuristic
    allocation is confounded and systematically biased.

    '
  transformation: '(1) Fit an additive parametric loss model with one term per dimension to a diverse
    grid of runs spanning all dimensions independently. (2) Form the Lagrangian of the loss under the
    multiplicative budget constraint. (3) Solve the stationarity conditions to obtain closed-form optimal
    allocation exponents as rational functions of the fitted per-dimension decay rates. (4) Cross-validate
    the exponents via at least two independent non-parametric estimation methods (e.g., envelope extraction,
    iso-budget profiling).

    '
  invariant_exploited: 'Additive separability of the objective in the log-space of each dimension combined
    with a multiplicative (product) budget constraint yields a Lagrangian whose stationarity conditions
    produce closed-form power-law exponents that necessarily sum to one, enforcing proportional allocation.

    '
  cost_paid: 'Requires O(M × K) experimental runs (M model sizes × K training lengths) to populate the
    loss surface grid; assumes power-law form (no curvature or phase transitions); valid only in the regime
    where all dimensions are unconstrained by external hard limits.

    '
  preconditions:
  - The objective decomposes additively into per-dimension terms with no significant cross-dimension interaction
  - Each dimension's contribution follows a power-law decay with a well-defined exponent in the explored
    range
  - The budget constraint is multiplicative (product of dimensions) and scalar (one constraint)
  - All dimensions are freely tunable within the explored range (no hard external cap on any dimension)
  failure_modes:
  - Non-separable loss surfaces with strong cross-dimension interaction terms violate the additive model
    assumption
  - Power-law breakdown at extreme scales (saturation, phase transitions, or finite-data repetition effects)
    invalidates extrapolation
  - Hard external caps on any dimension render the unconstrained optimum infeasible, requiring a constrained
    re-derivation
  - Insufficient grid coverage (too few dimension values or too narrow a range) leads to poorly identified
    decay exponents and unstable optimal allocations
sources:
- id: ARXIV-2203.15556
  title: Training Compute-Optimal Large Language Models
  url: https://arxiv.org/abs/2203.15556
solves:
- P-training-compute-optimal-large-language-models
uses:
- constrained-resource-allocation-under-budget
- parametric-loss-surface-fitting
- multi-method-convergent-validation
breaks_obstacle:
- fixed-dimension-blind-to-interaction
- confounded-experimental-design-hides-interaction
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 56.03
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Given a fixed compute budget, model size and training tokens should be scaled in equal proportions—roughly 20 parameters per training token—rather than predominantly growing model size as previously believed [s:003][s:016].
- **The Trick:** Fit a parametric loss function $\hat{L}(N,D) = E + A/N^\alpha + B/D^\beta$ across hundreds of model runs at varying sizes and token counts, then minimize under the FLOPs constraint $6ND = C$ to derive closed-form optimal scaling exponents [s:023][s:025].
- **Counterfactual:** Without this analysis, the field would have continued training 280B-parameter models on only 300B tokens, wasting compute on oversized models starved of data, and missing the discovery that a 70B model trained on 1.4T tokens outperforms all of them [s:006][s:010].

## 1. What Was the Problem?

Training large language models costs enormous compute, and the budget is typically fixed in advance by available accelerators and time [s:002]. The critical question is: given a fixed FLOPs budget, how should one trade off model size $N$ against the number of training tokens $D$? [s:007] The field had been following Kaplan et al. (2020), which recommended scaling model size aggressively while keeping training tokens nearly constant—suggesting that a $10\times$ compute increase should yield a $5.5\times$ larger model but only a $1.8\times$ increase in tokens [s:003]. This led practitioners to train models like Gopher (280B parameters) on only 300B tokens, MT-NLG (530B) on 270B tokens, and GPT-3 (175B) on 300B tokens [s:006]. The problem was that nobody had systematically varied both model size and training tokens together across enough configurations to determine the true optimal allocation [s:009][s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Kaplan et al. (2020) used a fixed number of training tokens and a fixed learning rate schedule for all model sizes, which prevented them from capturing how varying training duration affects final loss [s:012]. This methodological flaw meant their scaling law could not see that training a smaller model longer yields better results than training a larger model briefly [s:003]. Their recommendation—that model size should grow $5.5\times$ for every $10\times$ compute increase while tokens grow only $1.8\times$—was baked into practice, leading every major lab to train enormous models on roughly 300B tokens [s:004][s:006]. The bottleneck was not a lack of compute or data awareness but a flawed experimental design: by holding training tokens constant across model sizes, the prior work could never discover that data quantity matters as much as model capacity [s:012].

## 3. What Solution Worked

The team trained over 400 models ranging from 70M to 16B parameters, each at multiple training lengths, and used three independent approaches to find the optimal scaling law [s:009][s:016]. **Approach 1** extracted the envelope of minimum loss per FLOP from training curves, finding $a = 0.50$ and $b = 0.50$ [s:019][s:027]. **Approach 2** used IsoFLOP profiles—fixing compute and varying model size to find a clear loss valley—yielding $a = 0.49$ and $b = 0.51$ [s:021][s:027]. **Approach 3** fit the parametric loss $\hat{L}(N,D) = E + A/N^\alpha + B/D^\beta$ via Huber loss minimization, giving $a = 0.46$ and $b = 0.54$ [s:023][s:025]. All three methods converged on the same conclusion: parameters and tokens should scale equally with compute [s:027]. They then trained Chinchilla (70B parameters, 1.4T tokens) at the same FLOPs as Gopher (280B, 300B tokens) and found it outperformed Gopher on virtually every benchmark [s:010][s:038][s:039].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the optimization:** Minimize $L(N,D)$ subject to $\text{FLOPs}(N,D) = C$, where $\text{FLOPs} \approx 6ND$ [s:007][s:008][s:025].
2. **Train a diverse grid of models:** Vary model size from 70M to 16B and training tokens across a $16\times$ range for each size, with cosine learning rate schedules matched to token count [s:017][s:019].
3. **Approach 1 — Training curve envelope:** For each FLOP count, find which run achieves the lowest loss by smoothing and interpolating training curves; fit power laws $N_{opt} \propto C^{0.50}$, $D_{opt} \propto C^{0.50}$ [s:019][s:027].
4. **Approach 2 — IsoFLOP profiles:** Fix 9 FLOP budgets, vary model size, observe a clear parabolic valley in loss vs. parameters; fit parabolas to find optimal $N$ at each budget, yielding $a=0.49$, $b=0.51$ [s:020][s:021].
5. **Approach 3 — Parametric fit:** Fit $\hat{L}(N,D) = E + A/N^\alpha + B/D^\beta$ to all final losses using Huber loss ($\delta=10^{-3}$) and L-BFGS; derive closed-form $N_{opt}(C)$ and $D_{opt}(C)$ with $a=0.46$, $b=0.54$ [s:023][s:024][s:025].
6. **Predict and validate:** For Gopher's compute budget ($5.76 \times 10^{23}$ FLOPs), predict optimal model is ~4× smaller; train Chinchilla at 70B on 1.4T tokens and confirm it beats Gopher (280B) on MMLU (67.6% vs. 60.0%), LAMBADA (77.4% vs. 74.5%), and RACE-h (82.3% vs. 71.6%) [s:010][s:039][s:041][s:042].

## 5. Concrete Walkthrough / Core Equation

The core equation from Approach 3 decomposes loss into three terms: irreducible entropy $E$, a model-capacity term $A/N^\alpha$, and a data-limitation term $B/D^\beta$ [s:023]. Minimizing under $\text{FLOPs} = 6ND = C$ yields closed-form optimal exponents $a = \beta/(\alpha+\beta)$ and $b = \alpha/(\alpha+\beta)$ [s:025]. Let us verify with a toy instantiation: suppose $\alpha = 0.34$ and $\beta = 0.28$ (values consistent with the paper's reported $a=0.46$, $b=0.54$), then $a = 0.28/(0.34+0.28) \approx 0.451$ and $b = 0.34/(0.34+0.28) \approx 0.549$, which sum to 1.0—confirming equal-proportion scaling [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy parameters consistent with paper's reported exponents [s:025]
alpha = 0.34
beta = 0.28

# Closed-form optimal scaling exponents
a = beta / (alpha + beta)
b = alpha / (alpha + beta)

# Verify exponents sum to 1 (equal-proportion scaling)
assert abs(a + b - 1.0) < 1e-10, "Exponents must sum to 1"

# Verify a ≈ 0.45 and b ≈ 0.55 (close to paper's 0.46/0.54) [s:025]
assert abs(a - 0.451) < 0.01, f"a={a} should be ~0.45"
assert abs(b - 0.549) < 0.01, f"b={b} should be ~0.55"

# Verify: for C=6e23, optimal N and D satisfy 6*N*D = C
C = 6e23
G = (alpha * 1.0 / (beta * 1.0)) ** (1.0 / (alpha + beta))  # toy A=B=1
N_opt = G * (C / 6) ** a
D_opt = (1/G) * (C / 6) ** b
assert abs(6 * N_opt * D_opt - C) / C < 1e-10, "FLOPs constraint violated"
print(f"N_opt={N_opt:.3e}, D_opt={D_opt:.3e}, 6*N*D={6*N_opt*D_opt:.3e}")
```

## 6. Verification & Where It Breaks

Chinchilla (70B, 1.4T tokens) was validated against Gopher (280B, 300B tokens) at the same FLOPs budget, outperforming it on all Pile evaluation subsets, achieving 67.6% on MMLU vs. Gopher's 60.0%, and improving BigBench average by 10.7% (65.1% vs. 54.4%) [s:038][s:039][s:042]. The IsoFLOP analysis was reproduced on two additional datasets (C4 and GitHub code), reaching the same equal-proportion scaling conclusion [s:030]. However, the parametric fit assumes a power-law relationship with no curvature at large model sizes, which the authors acknowledge may break down [s:016]. The analysis also holds training tokens below the total corpus size (infinite-data regime), so it does not account for data-constrained repetition effects [s:007]. The approach focuses only on model size and token count, leaving other hyperparameters like learning rate schedule, batch size, and width-to-depth ratio to existing heuristics [s:014]. Finally, mixture-of-expert architectures and retrieval-augmented models represent orthogonal scaling axes not captured by this $N$-$D$ framework [s:015].
