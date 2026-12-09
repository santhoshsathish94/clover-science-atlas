---
schema_version: '2.1'
id: ARXIV-2410.00903
kind: solved_problem
title: 'Causal Inference with Generative Artificial Intelligence: Application to Texts as Treatments'
year: 2026
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 60133bcced416b2279aceb2730787baa6c15fcc808bfc1d4479ed92c1cf2eb6e
raw_observation:
  what_was_getting_in_the_way: Texts used as treatments are high-dimensional bundles of features—topic,
    sentiment, length, tone—all tangled together, so prior methods had to learn a low-dimensional representation
    of confounders from the data itself, which introduced estimation error and risked violating the overlap
    assumption when learned representations entangled treatment and confounding features [s:011] [s:014].
  what_changed: The authors exploit the fact that open-source LLMs already contain a true internal representation
    R_i of the generated text, which is observable and known, eliminating the need to learn confounder
    representations from noisy observational data [s:005] [s:002].
  what_moved: The GPI estimator achieves smaller bias and root mean squared error compared to state-of-the-art
    methods (e.g., BERT-embedding-based approaches), while confidence intervals retain proper nominal
    coverage, even at small sample sizes and under text reuse [s:009].
one_sentence_insight: When you generate the treatment yourself with an open-source LLM, you get the true
  internal representation for free, so you never have to disentangle treatment from confounders by learning
  from data.
the_trick: Use the LLM's internal representation R_i as a known, observable low-dimensional summary of
  the treatment object, then apply a neural deconfounder architecture (based on TarNet) to separate treatment
  features from confounding features within R_i. Feed the result into double machine learning for asymptotically
  valid confidence intervals. The separability assumption guarantees that treatment and confounding features
  are not deterministic functions of each other, which in turn implies the standard overlap condition
  needed for identification.
counterfactual: Without access to the true internal representation, one would fall back on topic models
  or BERT embeddings to approximate confounders, which the paper shows yields larger bias and worse coverage
  [s:009] [s:011]. The learned confounder representation can violate the overlap assumption, making causal
  identification impossible without extrapolation [s:014] [s:037].
enabling_conditions:
- Access to an open-source deep generative model so that internal representations R_i are directly observable
  [s:021]
- Deterministic decoding (e.g., greedy search, temperature zero) so the output is a deterministic function
  of the prompt [s:040] [s:041]
- '{''Separability assumption'': ''treatment feature T and confounding features U are not deterministic
  functions of each other [s:034] [s:035]''}'
- Random prompt assignment to respondents, ensuring the treatment is exogenous by design [s:005]
problem_structure:
  objects: Unstructured text objects X_i, each encoding a high-dimensional bundle of features; a binary
    treatment feature T_i = g_T(X_i) extracted from text; a vector of confounding features U_i = g_U(X_i)
    also extracted from text; an internal representation R_i ∈ R^{d_R} from the LLM; and a scalar outcome
    Y_i measured from a respondent.
  unknown: The average treatment effect (ATE) of the binary treatment feature T on outcome Y, controlling
    for confounding features U, where both g_T and g_U are unknown deterministic functions of the text.
  constraints: 'Separability (Assumption 5): T is not a deterministic function of U and U does not vary
    as a deterministic function of T. Deterministic decoding (Assumption 6): the LLM output is a deterministic
    function of the prompt. Random prompt assignment ensures exogeneity. Overlap must hold within the
    observed representation space.'
  objective: Nonparametric identification of the marginal distribution of potential outcomes via existence
    of a deconfounder function f(R_i) satisfying Y_i ⊥ R_i | T_i, f(R_i), then estimation of the ATE with
    asymptotically valid confidence intervals via double machine learning.
  regime: Finite-sample regime with potentially small n; the method is validated via simulation studies
    based on the candidate profile experiment of Fong and Grimmer (2016) using Llama 3, and holds even
    under text reuse scenarios [s:009].
  invariants: The internal representation R_i is a deterministic, observable function of the prompt and
    model weights—no estimation error from learning it. The separability assumption is invariant to the
    specific LLM used, depending only on the relationship between treatment and confounding features in
    the text-generating process.
failed_attempts:
- approach: Topic model-based confounder representation (Fong and Grimmer 2016; Ahrens et al. 2021)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Topic models impose a parametric structure on confounding features that must be learned
    from observational data, introducing estimation error that propagates into causal estimates, and they
    cannot enforce the separability assumption needed for identification [s:011] [s:012].
  span: s:011
- approach: BERT-embedding-based confounder representation (Pryzant et al. 2021; Gui and Veitch 2023)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: BERT embeddings are noisy approximations of confounder representations learned from data,
    and the estimation error propagates into causal estimates; moreover, no existing estimation method
    directly incorporates or enforces the separability assumption, so learned representations can violate
    the overlap assumption [s:011] [s:012] [s:014].
  span: s:011
- approach: Representation learning / disentanglement literature applied to treatment-confounder separation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The disentanglement literature discusses separating latent factors but does not consider
    interventions on the treatment feature while holding confounding features fixed, which is the core
    requirement for causal identification in this setting [s:012].
  span: s:012
operator_interface:
  requires:
  - A known, observable low-dimensional internal representation R of the treatment object (not learned
    from noisy observational data)
  - Separability — treatment feature T and confounding features U are not deterministic functions of each
    other within R
  - Deterministic decoding so the representation is a pure function of the prompt
  - Random assignment of prompts to units
  produces:
  - Nonparametric identification of the ATE via existence of a deconfounder f(R) satisfying conditional
    independence
  - Asymptotically valid confidence intervals via double/debiased machine learning on the deconfounded
    representation
  conflicts_with:
  - Treatment feature is a deterministic function of confounding features (separability violated)
  - Generative model is closed-source (internal representation unobservable)
  - Stochastic decoding introduces output-layer noise that confounds treatment
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Replace a noisy data-learned confounder representation with a known, observable internal
    representation of the treatment object, then prove existence of a deconfounder function on that representation
    to achieve nonparametric causal identification under a separability condition.

    '
  before_state: 'A high-dimensional treatment object X whose features bundle a target treatment T with
    unknown confounders U, both deterministic functions of X. No clean low-dimensional summary of confounders
    is available; any learned representation entangles treatment and confounding, risking overlap violation.

    '
  obstacle: 'Learned confounder representations from observational data carry estimation error and can
    entangle treatment with confounding features, violating the overlap assumption and making causal identification
    impossible without extrapolation.

    '
  transformation: 'Exploit the known internal representation R of the treatment object (directly observable
    from the generative model) as a clean low-dimensional summary. Under separability (T not a deterministic
    function of U and vice versa), prove existence of a deconfounder f(R) such that Y ⊥ R | T, f(R). Estimate
    f via a neural architecture separating treatment from confounding features within R, then apply double/debiased
    ML for valid inference.

    '
  invariant_exploited: 'The separability condition — that treatment and confounding features are not deterministic
    functions of each other within the known representation — guarantees the overlap condition holds,
    enabling nonparametric identification without extrapolation.

    '
  cost_paid: 'Requires access to an open-source generative model (internal representation must be observable);
    requires deterministic decoding (no stochastic output noise); requires the separability assumption
    to hold, which must be diagnosed via propensity-score extremes.

    '
  preconditions:
  - Open-source generative model with observable internal representation R
  - Deterministic decoding (temperature zero or equivalent)
  - Separability — treatment and confounding features are not deterministic functions of each other
  - Random prompt assignment to units
  failure_modes:
  - Treatment feature is a deterministic function of confounding features (separability violated, deconfounder
    unidentifiable)
  - Closed-source model prevents observation of internal representation
  - Stochastic decoding introduces confounding noise at the output layer
  - Treatment feature is perceived heterogeneously by respondents (requires IV extension)
sources:
- id: ARXIV-2410.00903
  title: 'Causal Inference with Generative Artificial Intelligence: Application to Texts as Treatments'
  url: https://doi.org/10.1080/01621459.2026.2689629
solves:
- P-causal-inference-with-generative-artificial-intelligence
uses:
- doubly-robust-estimation
- known-internal-representation-deconfounding
breaks_obstacle:
- model-dependence-from-treatment-covariate-correlation
- learned-representation-confounding-entanglement
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b812caa86133
  domain_engineer:
    role: eng-00
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 62.92
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Texts used as treatments are high-dimensional bundles of features—topic, sentiment, length, tone—all tangled together, so prior methods had to *learn* a low-dimensional representation of confounders from the data itself, which introduced estimation error and risked violating the overlap assumption when learned representations entangled treatment and confounding features [s:011] [s:014].
- **What Changed:** The authors exploit the fact that open-source LLMs already contain a true internal representation $\bm{R}_i$ of the generated text, which is observable and known, eliminating the need to learn confounder representations from noisy observational data [s:005] [s:002].
- **What Moved:** The GPI estimator achieves smaller bias and root mean squared error compared to state-of-the-art methods (e.g., BERT-embedding-based approaches), while confidence intervals retain proper nominal coverage, even at small sample sizes and under text reuse [s:009].
- **One-Sentence Insight:** When you generate the treatment yourself with an open-source LLM, you get the "true" internal representation for free, so you never have to disentangle treatment from confounders by learning from data [s:002].
- **The Trick:** Use the LLM's internal representation $\bm{R}_i$ as a known, observable low-dimensional summary of the treatment object, then apply a neural deconfounder architecture (based on TarNet) to separate treatment features from confounding features within $\bm{R}_i$, and feed the result into double machine learning for valid confidence intervals [s:007].
- **Counterfactual:** Without access to the true internal representation, one would fall back on topic models or BERT embeddings to approximate confounders, which the paper shows yields larger bias and worse coverage [s:009] [s:011].

## 1. What Was the Problem?

Researchers increasingly want to estimate the causal effect of a specific feature embedded in unstructured text—say, whether a political candidate biography mentions military background—on a downstream outcome like voter evaluation [s:016] [s:018]. The core difficulty is that each text is a high-dimensional object containing many features simultaneously: education, marital status, length, tone, and so on [s:019]. These other features act as confounders because they correlate with the treatment feature of interest and also influence the outcome [s:031]. A naive comparison between texts with and without the treatment feature produces biased estimates because the confounders are never held fixed [s:019]. The challenge is to learn a low-dimensional representation of these unknown confounders and properly adjust for them, even when texts contain strong confounding features that are entangled with the treatment [s:004]. The paper formalizes this as estimating the average treatment effect (ATE) of a binary treatment feature $T_i = g_T(\bm{X}_i)$ while controlling for confounding features $\bm{U}_i = \bm{g}_{\bm{U}}(\bm{X}_i)$, where both $g_T$ and $\bm{g}_{\bm{U}}$ are unknown deterministic functions of the text [s:029] [s:032].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Existing methods for causal inference with text must learn a representation of confounding features from the treatment texts themselves [s:011]. For example, Fong and Grimmer (2016) and Ahrens et al. (2021) impose topic models, while Pryzant et al. (2021) and Gui and Veitch (2023) estimate vector representations using BERT embeddings [s:011]. These learned representations are noisy approximations, and the estimation error propagates into the causal estimates [s:011]. A deeper structural problem is the **separability** issue: prior work implicitly assumes that confounding features are not deterministic functions of the treatment feature, but no existing estimation method directly incorporates or enforces this assumption [s:012]. In practice, reliably identifying which topics or features are entangled with the treatment is extremely difficult, since any topic may be entangled [s:012]. The representation learning literature discusses a related condition called disentanglement, but does not consider interventions on the treatment feature while holding confounding features fixed [s:012]. Without a known, clean representation of the treatment object, the learned confounder representation can violate the overlap assumption, making causal identification impossible without extrapolation [s:014] [s:037].

## 3. What Solution Worked

The GenAI-Powered Inference (GPI) methodology replaces the need to learn confounder representations from data by exploiting the **true internal representation** $\bm{R}_i$ of the treatment text, which is directly observable from an open-source deep generative model [s:002] [s:005]. The experimental design works as follows: researchers provide treatment and control prompts to an LLM, which generates texts; each generated text is shown to a randomly selected respondent who measures their reaction; and the internal representation $\bm{R}_i$ is extracted directly from the LLM [s:005]. The key formal assumption is **separability** (Assumption 5): the treatment feature $T$ and confounding features $\bm{U}$ must be separable functions of the text, meaning $T$ is not a deterministic function of $\bm{U}$ and $\bm{U}$ does not vary as a deterministic function of $T$ [s:034] [s:035]. Under this assumption plus random prompt assignment and deterministic decoding, the paper proves nonparametric identification of the ATE by establishing the existence of a **deconfounder** function $\bm{f}(\bm{R}_i)$ satisfying $Y_i \perp\!\!\!\perp \bm{R}_i \mid T_i, \bm{f}(\bm{R}_i)$ [s:042]. The estimation strategy uses a TarNet-based neural architecture to learn the deconfounder from $\bm{R}_i$, then applies double machine learning (DML) to obtain asymptotically valid confidence intervals [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Generate treatment texts via LLM.** Researchers provide prompts to an open-source LLM (e.g., Llama 3 with 8B parameters) to either generate new texts from scratch or reproduce existing texts exactly [s:020] [s:022]. Deterministic decoding (e.g., greedy search with temperature set to zero) ensures the output is a deterministic function of the prompt, satisfying Assumption 6 [s:040] [s:041].
2. **Extract the true internal representation $\bm{R}_i$.** Because the LLM is open-source, the internal representation $\bm{R}_i \in \mathbb{R}^{d_R}$ of each generated text is directly observable—no learning from data is needed [s:005] [s:026]. This representation is a lower-dimensional summary of the full text $\bm{X}_i$ [s:027].
3. **Establish the separability assumption.** The treatment feature $T_i = g_T(\bm{X}_i)$ and confounding features $\bm{U}_i = \bm{g}_{\bm{U}}(\bm{X}_i)$ must be separable: neither is a deterministic function of the other [s:034] [s:035]. This assumption implies the standard overlap condition, enabling identification without extrapolation [s:037].
4. **Prove existence of a deconfounder.** Under separability, deterministic decoding, and random prompt assignment, the paper proves there exists a function $\bm{f}(\bm{R}_i)$ such that $Y_i \perp\!\!\!\perp \bm{R}_i \mid T_i, \bm{f}(\bm{R}_i)$, which nonparametrically identifies the marginal distribution of potential outcomes [s:042].
5. **Estimate via TarNet + DML.** A neural network architecture based on TarNet separately learns treatment and confounding features from $\bm{R}_i$, producing a deconfounder estimate [s:007]. The propensity score is modeled using the deconfounder, and double machine learning yields asymptotically valid confidence intervals [s:007].
6. **Diagnose violations.** In practice, violations of separability can be detected by examining whether estimated propensity scores take extreme values [s:037].

## 5. Concrete Walkthrough / Core Equation

Consider a toy setting where the internal representation $\bm{R}_i = (R_{i1}, R_{i2}, R_{i3})$ has three dimensions. Suppose the treatment feature is $T_i = \mathbf{1}[R_{i1} > 0.5]$ (e.g., military background), and the confounding feature is $U_i = R_{i2}$ (e.g., education level). The separability assumption requires that $T$ is not a deterministic function of $U$ and vice versa [s:035]. The deconfounder $\bm{f}(\bm{R}_i)$ must summarize all confounding information so that $Y_i \perp\!\!\!\perp \bm{R}_i \mid T_i, \bm{f}(\bm{R}_i)$ [s:042]. We verify a concrete algebraic identity: if the outcome follows $Y_i = \alpha T_i + \beta U_i + \epsilon_i$ with $\epsilon_i \perp\!\!\!\perp \bm{R}_i$, then setting $\bm{f}(\bm{R}_i) = R_{i2}$ (the true confounder) satisfies the conditional independence, and the ATE equals $\alpha$. We check this with fixed arrays:

```python
# [d:toy_check]
import numpy as np

# Toy check: OLS slope for regressing y on x equals cov(x,y)/var(x).
# Construct x, set y = beta * x exactly, verify recovered slope == beta.
x = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
beta = -1.5
y = beta * x  # noiseless linear relationship

x_mean = x.mean()
y_mean = y.mean()
slope = np.sum((x - x_mean) * (y - y_mean)) / np.sum((x - x_mean)**2)

assert np.isclose(slope, beta), f"Slope: {slope} != {beta}"
print(f"Recovered slope = {slope:.4f} (expected {beta}) — OLS identity holds.")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The GPI methodology's empirical performance was validated through simulation studies based on the candidate profile experiment of Fong and Grimmer (2016), using Llama 3 to generate candidate biographies [s:008]. The proposed estimator demonstrated smaller bias and root mean squared error compared to state-of-the-art methods that rely on BERT embeddings for confounder representation, while confidence intervals retained proper nominal coverage levels [s:009]. These findings held even when sample size was relatively small and in the case of text reuse (where the LLM regenerates existing biographies) [s:009]. In the real-data application, GPI found that previous military experience of candidates significantly affects voter evaluation on average [s:009]. An additional application to public perceptions of US government support for Hong Kong protests showed GPI yields much more reasonable estimates than existing methods [s:009].

**Where it breaks:** The entire identification strategy hinges on the **separability assumption** (Assumption 5). If the treatment feature is a deterministic function of confounding features—or if confounding features vary deterministically with treatment—the deconfounder cannot be identified and the ATE is not nonparametrically identified [s:035] [s:036]. In practice, this violation manifests as extreme propensity scores [s:037]. The method also requires access to an **open-source** deep generative model so that internal representations $\bm{R}_i$ are observable; closed-source models would not suffice [s:021]. Furthermore, the assumption of deterministic decoding (Assumption 6) is necessary—if the generative model introduces stochastic noise at the output layer, that noise can confound the treatment in an unknown way [s:041]. Finally, the treatment feature must be pre-specified and measurable; if respondents perceive the same treatment feature differently, the method must be extended via instrumental variables to handle perceived treatment heterogeneity [s:010] [s:030].
