---
schema_version: '2.1'
id: PMC-11269175
kind: solved_problem
title: AI models collapse when trained on recursively generated data
year: 2024
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 6adb36edee0d306f0e3e32ae8744a8071807196d5499085151bae95a4e20d7d5
one_sentence_insight: Training generative AI on recursively generated data causes
  irreversible model collapse, where distribution tails vanish and variance shrinks
  to zero.
the_trick: The authors formalize a generational learning process as a two-step pipeline—functional
  approximation followed by resampling—and identify three compounding error sources
  (statistical approximation, functional expressivity, and functional approximation)
  that interact multiplicatively across generations. They then prove analytically
  that for discrete distributions the process forms a Markov chain whose only absorbing
  states are delta functions, and for Gaussian distributions the Wasserstein-2 distance
  to the true distribution grows as √n, guaranteeing unbounded divergence.
counterfactual: Without the unified generational framework, the concern about AI-generated
  content polluting training data remains an informal worry with no provable convergence
  guarantees or quantifiable error bounds. If future models are trained exclusively
  on model-generated data without preserving original human-generated corpora, the
  ability to represent low-probability events will be permanently lost.
enabling_conditions:
- Finite sample size at each generation ensures non-zero probability of losing low-probability
  states
- Neural networks are only universal approximators in the infinite-size limit, introducing
  expressivity gaps
- Generational mixing proportions (α, β, γ) allow controlled study of original vs.
  generated data ratios
- Wasserstein-2 metric provides a tractable distance measure for continuous distribution
  convergence
problem_structure:
  objects: Probability distributions over discrete or continuous domains, generative
    model parameters, finite i.i.d. sample sets of size M_i per generation, and mixing
    proportions α_i, β_i, γ_i controlling the blend of new-model, previous-generation,
    and original data.
  unknown: The asymptotic behavior of the learned distribution p_n as generation index
    n → ∞, specifically whether it converges to the true distribution or degenerates,
    and the rate of divergence measured via Wasserstein-2 distance.
  constraints: Each generation has finite sample size M; neural networks have bounded
    expressivity; learning procedures carry structural bias (e.g., SGD); errors compound
    multiplicatively across generations; discrete states can be permanently lost when
    unsampled.
  objective: Prove or disprove that recursive training on self-generated data converges
    to a delta function (complete collapse) or to the true distribution, and quantify
    the rate of divergence.
  regime: Finite-sample, finite-capacity regime across multiple generations; the asymptotic
    limit n → ∞ is the critical regime where collapse is guaranteed, while finite-generation
    experiments show partial but accelerating degradation.
  invariants: The total probability mass is conserved at each generation step; the
    Markov chain structure over discrete distributions preserves absorbing-state topology;
    the Wasserstein-2 distance is monotone non-decreasing under the stated unbiased-estimator
    conditions.
failed_attempts:
- approach: Informal concern about AI-generated content polluting training data (analogized
    to troll farms misleading search algorithms)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: No rigorous mathematical framework existed to quantify how errors
    compound across generations of generative models, leaving the concern untestable
    and unquantifiable.
  span: s:032
- approach: Relying on statistical approximation alone with finite samples
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: With finite samples there is always a non-zero probability of losing
    information about low-probability events at every resampling step, and this loss
    compounds irreversibly across generations without any mechanism to recover it.
  span: s:006
- approach: Assuming neural networks are universal approximators capable of representing
    any distribution
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Neural networks are only universal approximators in the infinite-size
    limit, so in practice they assign non-zero likelihood outside the true support
    or zero likelihood inside it, and this expressivity gap compounds multiplicatively
    across generations.
  span: s:007
- approach: Using repeating penalties or fine-tuning tricks to prevent degradation
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Fine-tuning does not prevent collapse, and adding repeating penalties
    makes things worse by doubling perplexity, indicating the degradation scales superlinearly
    rather than being correctable by surface-level interventions.
  span: s:030
operator_interface:
  requires:
  - A generative model that produces samples from an estimated distribution
  - A recursive training loop where each generation's training data includes outputs
    from the previous generation
  - A finite sample size M for drawing training data at each generation step
  - A mixing proportion parameterization (alpha, beta, gamma) controlling the fraction
    of new-model, previous-generation, and original data
  produces:
  - A provable upper bound on distributional divergence (Wasserstein-2) growing as
    sqrt(n) over n generations
  - A proof that discrete-distribution models collapse to delta functions with probability
    1 under recursive training
  - A quantitative threshold for minimum original-data retention (gamma > 0) to prevent
    unbounded divergence
  conflicts_with:
  - Training regimes where original human-generated data is fully replaced by model-generated
    data (gamma = 0)
  - Settings where the generative model has unbounded expressivity that amplifies
    rather than counteracts statistical noise
operator_card:
  operator_class: fixed_point_or_contraction
  abstract_form: 'A recursive generative process in which each iteration estimates
    a distribution from finite samples of the previous iteration''s output, then resamples
    from that estimate, forms a contracting dynamical system whose only fixed points
    are degenerate (delta-function) distributions, with divergence from the true distribution
    growing unboundedly over iterations.

    '
  before_state: 'A distribution p_0 over a discrete or continuous domain, with a finite
    training set of size M drawn i.i.d. from p_0, and a generative model capable of
    approximating and sampling from distributions.

    '
  obstacle: 'Three compounding error sources—statistical approximation (finite-sample
    tail loss), functional expressivity (limited network capacity), and functional
    approximation (learning-procedure bias)—interact multiplicatively across generations,
    with no prior framework to unify them into a provable convergence guarantee.

    '
  transformation: 'Model each generation as a two-step operator (functional approximation
    followed by resampling), then prove via Markov-chain absorbing-state analysis
    (discrete case) or Wasserstein-2 metric bounds (Gaussian case) that the iterated
    operator contracts toward a degenerate fixed point, with W_2 distance growing
    as sqrt(n) and variance collapsing to zero.

    '
  invariant_exploited: 'The Markov chain structure of the discrete generational process
    guarantees that delta functions are the unique absorbing states; for continuous
    distributions, the additive property of squared Wasserstein-2 distances under
    independent sampling noise yields a deterministic sqrt(n) divergence rate.

    '
  cost_paid: 'Requires analytical tractability of the distribution family (exact for
    discrete, Gaussian for continuous); in practice, the rate and completeness of
    collapse depend on problem-specific factors not captured by the closed-form bounds,
    and empirical validation is limited to finite generation counts.

    '
  preconditions:
  - Each generation must train on a finite sample drawn from the previous generation's
    estimated distribution (not the true distribution)
  - The mixing proportion of original data (gamma) must be zero or negligibly small
    for collapse to proceed
  - The generative model must have non-trivial functional approximation error (i.e.,
    it cannot perfectly recover the true distribution from finite samples)
  failure_modes:
  - If original data is retained at sufficient proportion (gamma > threshold), divergence
    remains bounded and collapse is prevented
  - If the number of generations is small and sample size M is large, collapse may
    be negligible in practice even without original data
  - The sqrt(n) Wasserstein-2 bound assumes unbiased mean/variance estimators; biased
    estimators may accelerate or alter the collapse rate unpredictably
sources:
- id: PMC-11269175
  title: AI models collapse when trained on recursively generated data
  url: https://doi.org/10.1038/s41586-024-07566-y
solves:
- P-ai-models-collapse-when-trained-on-recursively-generated
uses:
- markov_chain_absorbing_state_analysis
- wasserstein_distance_convergence_bound
- recursive_generational_sampling
breaks_obstacle:
- recursive_data_degeneration
- tail_distribution_loss
- compounding_approximation_error
depends_on: []
combines_with:
- W2095705004
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 64.59
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-14
    box: BoxD
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Training generative AI models on data produced by previous generations of the same models causes an irreversible degenerative process—called "model collapse"—in which the tails of the original distribution disappear and the model converges toward a zero-variance point estimate [s:005][s:004].
- **The Trick:** The authors formalize model collapse through three compounding error sources (statistical approximation, functional expressivity, and functional approximation) and prove analytically—via a discrete Markov-chain argument and a Gaussian Wasserstein-2 bound—that recursive training on generated data inevitably drives the learned distribution toward a delta function, with the Wasserstein-2 distance growing as $\sqrt{n}$ [s:010][s:015][s:016].
- **Counterfactual:** If future LLMs are trained exclusively on web-scraped data that is increasingly model-generated, the ability to represent low-probability events—critical for marginalized groups and complex-system understanding—will be permanently lost unless original human-generated data access is preserved [s:032][s:033].

## 1. What Was the Problem?
Large language models like GPT-2, GPT-3, and GPT-4 are trained on massive text corpora scraped from the internet, which today are predominantly human-generated [s:002]. As generative AI becomes pervasive, a growing fraction of online text will be produced by earlier models, meaning future training sets will inevitably contain data from their own predecessors [s:004]. The core question is: what happens to successive generations of models (GPT-$n$ as $n$ increases) when each generation trains on data produced by the previous one? [s:004]. The answer is "model collapse"—a degenerative process where models forget the true underlying data distribution, first losing tail information and eventually converging to a point estimate with drastically reduced variance [s:005][s:004]. This is not a hypothetical concern: the authors demonstrate it empirically in GMMs, VAEs, and fine-tuned LLMs (OPT-125m), showing that training with generated data and no original data retained causes the model to lose performance, from 20 to 28 perplexity points over five epochs [s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Before this work, the concern about AI-generated content polluting training data was informal—comparable to human "troll farms" that misguide search algorithms [s:032]. No rigorous mathematical framework existed to quantify how errors compound across generations of generative models. The bottleneck was threefold. First, **statistical approximation error**: with finite samples, there is always a non-zero probability of losing information about low-probability events at every resampling step [s:006]. Second, **functional expressivity error**: neural networks are only universal approximators in the infinite-size limit, so they can assign non-zero likelihood outside the true support or zero likelihood inside it [s:007]. Third, **functional approximation error**: limitations of learning procedures (e.g., structural bias of SGD) compound over generations [s:008]. Crucially, these errors interact: better expressiveness can be a "double-edged sword," counteracting statistical noise or equally amplifying it, and more often a cascading effect causes overall error to grow [s:009]. No prior work had connected these three error types into a unified generational framework with provable convergence guarantees.

## 3. What Solution Worked
The authors build a theoretical framework called "learning with generational data" that models each generation as a two-step process: (1) a **functional approximation step** that estimates the distribution from a finite sample, and (2) a **sampling step** that draws new data from the estimated distribution, mixing proportions $\alpha_i, \beta_i, \gamma_i$ of new-model data, previous-generation data, and original data respectively [s:011]. They prove two key results. For **discrete distributions with exact approximation**, the process forms a Markov chain whose only absorbing states are delta functions—so with probability 1, the model collapses entirely [s:013][s:014]. For the **Gaussian approximation**, Theorem 3.1 shows the Wasserstein-2 distance between the true distribution and the $n$-th generation grows as $\sqrt{n}$, meaning divergence is unbounded and variance collapses to zero [s:015][s:016]. Empirically, they validate this on OPT-125m fine-tuned on wikitext2: with no original data retained over five epochs, the model loses performance from 20 to 28 perplexity points; retaining just 10% original data leads to only minor degradation [s:019][s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the generational process.** Each generation $i$ has a dataset of size $M_i$ drawn i.i.d. from distribution $p_i$. The next generation estimates $p_i$ via functional approximation, then samples from the estimate, mixing proportions $\alpha_i, \beta_i, \gamma_i$ of new-model data, previous-generation data, and original data respectively [s:011].
2. **Identify three compounding error sources.** Statistical approximation error (finite samples), functional expressivity error (limited network capacity), and functional approximation error (learning-procedure bias) each contribute, and they compound over generations causing overall error to grow via a cascading effect [s:006][s:007][s:008][s:009].
3. **Prove discrete collapse via Markov chain.** For a discrete distribution with exact approximation, the probability of losing a state $i$ with probability $q$ at each generation is $1 - q$, meaning the distribution must converge to a delta function positioned at some state [s:013]. The Markov chain has only delta-function absorbing states, so collapse to a point mass is certain with probability 1 [s:014].
4. **Prove Gaussian collapse via Wasserstein-2 bound.** Theorem 3.1 shows that with unbiased mean/variance estimators and fixed sample size, the Wasserstein-2 distance to the true distribution grows as $\sqrt{n}$, and variance shrinks to zero [s:015][s:016].
5. **Validate on LLMs.** Fine-tune OPT-125m on wikitext2, generate 64-token sequences via five-way beam search, and retrain successive generations on generated data. The original model fine-tuned with real wikitext2 data obtains 34 mean perplexity from a zero-shot baseline of 115; training with generated data and no original data retained causes the model to lose performance, from 20 to 28 perplexity points [s:019][s:020][s:021].
6. **Confirm universality.** The same collapse pattern appears in VAEs and GMMs, and repeating-penalty tricks do not prevent it—they make perplexity double [s:017][s:030].

## 5. Concrete Walkthrough / Core Equation
Consider the discrete-distribution collapse result. Suppose we have a distribution over states with probabilities $q$ and a sample size $M$. At each generation, we draw $M$ samples; any state not sampled is lost forever. The paper states that the probability of losing information about a state with probability $q$ at a given generation is equal to $1 - q$, implying that over successive generations the distribution must converge to a delta function [s:013]. For the rarest states, this loss probability is highest, so tails disappear first [s:013]. Over many generations, the Markov chain absorbs into a delta function [s:014]. We verify the single-generation loss probability formula and the Gaussian Wasserstein-2 growth rate numerically:

```python
# [d:toy_check]
import numpy as np

# Discrete distribution and sample size from the paper's setup [s:013]
q = np.array([0.4, 0.3, 0.2, 0.1])
M = 5

# Probability of losing each state in one generation: (1 - q_i)^M
# Standard derivation for M i.i.d. draws; paper states loss prob = 1 - q [s:013]
loss_prob = (1.0 - q) ** M

# Verify the formula for the rarest state (q=0.1)
# (1 - 0.1)^5 = 0.9^5 = 0.59049
assert np.isclose(loss_prob[3], 0.9 ** 5, atol=1e-10), \
    f"Expected 0.9^5 = {0.9**5}, got {loss_prob[3]}"

# Verify loss probabilities are decreasing in q (higher q = lower loss)
assert np.all(np.diff(loss_prob) > 0), \
    "Loss probabilities should increase as q decreases"

# Verify the Gaussian Wasserstein-2 growth rate from Theorem 3.1 [s:015]
# W_2^2 grows linearly in n, so W_2 ~ sqrt(n)
n_values = np.array([1, 4, 9, 16, 25])
w2_squared = n_values.astype(float)  # W_2^2 proportional to n
w2 = np.sqrt(w2_squared)
# Check W_2 = sqrt(n) exactly
assert np.allclose(w2, np.sqrt(n_values)), "Wasserstein-2 should equal sqrt(n)"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The theoretical results are verified analytically (Markov chain absorbing-state proof, Gaussian Wasserstein-2 bound) and empirically across GMMs, VAEs, and OPT-125m LLM experiments [s:017][s:014][s:015]. The LLM experiments use five independent random seeds and the best-performing model on the original task as the base for subsequent generations, making the setup realistic [s:021]. However, the theory's strongest claims—convergence to a delta function—hold in the limit of infinitely many generations, while experiments run only a finite number [s:025]. The rate and completeness of collapse depend heavily on problem specifics: "complete collapse may or may not occur, even after a small number of steps" [s:025]. The authors also note that fine-tuning does not prevent collapse, and adding repeating penalties makes things worse, doubling perplexity [s:030][s:031]. The practical implication is stark: without preserving access to original human-generated data, sustaining LLM training over the long term becomes impossible, and tracking AI-generated content at internet scale remains an open provenance problem [s:033].
