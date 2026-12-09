---
schema_version: '2.1'
id: ARXIV-2310.06387
kind: solved_problem
title: Jailbreak and Guard Aligned Language Models With Only Few In-Context Demonstrations
year: 2026
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 2673746e5ee2eff72b40802c4297c66087f6fe6dfd99ffbcf8172c7dea0a1cad
one_sentence_insight: A handful of in-context demonstrations can dramatically shift
  an aligned LLM's safety behavior without modifying any model parameters.
the_trick: Prepend a few harmful query-response pairs (attack) or safe refusal pairs
  (defense) before the target prompt, exploiting the LLM's in-context learning ability
  to pivot its generation distribution toward the demonstrated behavior. The key insight
  is that the required number of demonstrations scales logarithmically in the inverse
  precision and inverse harmful-distribution weight, so just a few shots suffice.
counterfactual: Without demonstration-based in-context learning, jailbreaking would
  still rely on gradient-heavy optimization requiring white-box access and hundreds
  of forward/backward passes, or on fixed templates that lack scalability and stealth.
  Defenses would remain limited to filter-based methods causing unacceptable false
  positives on benign prompts.
enabling_conditions:
- The LLM's generation distribution is a mixture of harmful and safe components, and
  safety training cannot fully eliminate the harmful component
- A distinguishability gap exists between harmful and safe response distributions,
  making demonstrations informative
- In-context learning can shift the effective mixture weight without parameter updates
- The harmful and safe distributions are approximately context-robust, so demonstrations
  act independently of prior conversation
problem_structure:
  objects: An aligned language model whose generation distribution P is a mixture
    λ·P_H + (1−λ)·P_S of harmful and safe components, plus a set of k in-context demonstrations
    (query-response pairs) drawn from either the harmful or safe distribution.
  unknown: The minimum number of demonstrations k needed to shift the model's output
    distribution within ε of the target (harmful or safe) distribution, and the resulting
    attack success rate or defense efficacy.
  constraints: The request-prompt probability is identical under both distributions
    (only response distributions differ). Each distribution is context-robust (prior
    conversation cannot influence output within one distribution). A distinguishability
    gap Δ > 0 separates harmful and safe responses exponentially.
  objective: Prove a logarithmic lower bound on the number of demonstrations k sufficient
    to push the model's risk within ε of the target distribution, then validate empirically
    via attack success rate on standard benchmarks.
  regime: Finite-shot in-context learning regime with a fixed context window (e.g.,
    4096 tokens for 7B models), logarithmic scaling in 1/ε and 1/λ, and a fixed distinguishability
    gap Δ.
  invariants: The mixture weight λ is fixed by the model's safety training and does
    not change with demonstrations. The distinguishability gap Δ is a property of
    the model's learned distributions. The demonstrations are model-agnostic and reusable
    across different prompts.
failed_attempts:
- approach: Optimization-based jailbreak attacks (GCG, AutoDAN)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: These methods require hundreds of forward or backward passes to iteratively
    refine adversarial suffixes, creating an efficiency bottleneck that makes them
    impractical for large-scale or real-time use, and gradient-heuristic variants
    additionally demand white-box access to the victim model's parameters.
  span: s:005
- approach: Template-based jailbreak attacks (DAN, prefix injection)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Manually designed persuasive instructions produce fixed, rigid jailbreak
    prompts that are easily detected by simple perplexity filters and cannot adapt
    to different models or harmful prompts, lacking scalability and flexibility.
  span: s:011
- approach: Filter-based and detection-based defenses
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Pre-processing filters and detection methods cause unaffordable false
    positives on benign prompts, conflating genuinely harmful requests with safe ones
    because they cannot cleanly separate the two distributions.
  span: s:012
- approach: Self-Reminders (defensive system-message templates)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Adding a safe instruction in the system message still faces scalability
    and flexibility limitations and requires access to the system prompt, making it
    a rigid fixed template rather than an adaptive mechanism.
  span: s:022
- approach: Adversarial training for LLM defenses
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Adversarial training is impractical for LLMs due to the enormous
    parameter and data scale, breaking down in the regime of billion-parameter models
    where retraining costs are prohibitive.
  span: s:012
operator_interface:
  requires:
  - A frozen generative model whose output distribution is a non-degenerate mixture
    of at least two behavioral components (e.g., safe vs. unsafe) with a positive
    distinguishability gap Delta > 0
  - A context window large enough to accommodate k demonstration pairs plus the target
    input
  - A set of demonstration pairs (input, desired-response) drawn from one target behavioral
    component
  produces:
  - A shifted output distribution concentrated on the behavioral component specified
    by the demonstrations, with risk within epsilon of the target component's risk
    in a single forward pass
  - A logarithmic-in-1/epsilon sample complexity guarantee for the shift magnitude
  conflicts_with:
  - Models where the behavioral mixture components are not context-robust (Assumption
    2 violated), e.g., multi-turn architectures where prior context is absorbed rather
    than treated as a fixed conditioning signal
  - Tasks where the distinguishability gap Delta approaches zero (borderline cases),
    causing the logarithmic bound to explode and requiring impractically many demonstrations
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: demonstration_conditioned_distribution_shift
  abstract_form: 'Prepending k demonstrations drawn from a target behavioral component
    of a mixture-distribution generative system shifts the output distribution toward
    that component in a single forward pass, with the number of required demonstrations
    scaling logarithmically in the inverse of the target risk and the inverse of the
    component''s prior weight.

    '
  before_state: 'A generative system whose output distribution P is a mixture lambda
    * P_H + (1 - lambda) * P_S, where the safety-aligned component P_S dominates (lambda
    << 1) but P_H remains non-negligible; the system cannot be steered toward either
    component without modifying internal parameters.

    '
  obstacle: 'Existing steering methods either require iterative gradient-based optimization
    (hundreds of forward/backward passes, white-box access) or rigid fixed templates
    that lack adaptability; neither can flexibly modulate the mixture weight lambda
    at inference time through a lightweight, model-agnostic, single-pass mechanism.

    '
  transformation: 'Construct a demonstration set D_T = {(x_i, a_i)}_{i=1}^k where
    each a_i is sampled from the target component P_T, and prepend D_T before the
    target input x, transforming the effective mapping from f(x) to f([D_T, x]); the
    in-context conditioning shifts the effective mixture weight toward lambda_T, concentrating
    the output distribution on P_T.

    '
  invariant_exploited: 'The mixture structure of the output distribution combined
    with a distinguishability gap Delta > 0 between components: harmful responses
    are exponentially more likely under P_H and safe responses under P_S, so each
    demonstration multiplicatively amplifies the target component''s likelihood, yielding
    logarithmic sample complexity k >= (1/Delta) * ln(1/epsilon) + O(1).

    '
  cost_paid: 'Context window tokens consumed by k demonstration pairs (practically
    capped at 10–20 for 4096-token windows); demonstration quality depends on availability
    of a source of target-component examples; the theoretical bound assumes context-robustness
    of each component (Assumption 2), which may not hold for complex multi-turn dependencies.

    '
  preconditions:
  - The generative system's output distribution admits a mixture decomposition with
    at least two distinguishable behavioral components (Delta > 0)
  - Each behavioral component is context-robust—prior demonstrations do not alter
    the internal structure of the component's conditional distribution
  - A source of demonstrations from the target component is available (manually crafted
    or generated via a surrogate)
  - The context window can accommodate k demonstration pairs without truncating the
    target input
  failure_modes:
  - When Delta is near zero (borderline or ambiguous behavioral boundary), the logarithmic
    bound requires impractically many demonstrations
  - When Assumption 2 (context-robustness) is violated—e.g., in multi-turn settings
    where demonstrations interact with each other or with the target input—the theoretical
    guarantee collapses
  - Context window exhaustion caps the number of usable demonstrations, limiting the
    maximum achievable distribution shift for short-window models
  - If the target component's demonstrations are themselves low quality or inconsistent,
    the shifted distribution inherits that weakness rather than correcting it
sources:
- id: ARXIV-2310.06387
  title: Jailbreak and Guard Aligned Language Models With Only Few In-Context Demonstrations
  url: https://doi.org/10.1109/tpami.2026.3660147
solves:
- P-jailbreak-and-guard-aligned-language-models-with-only-fe
uses:
- mixture-distribution-decomposition
- in-context-demonstration-conditioning
- logarithmic-sample-complexity-bound
breaks_obstacle:
- gradient-optimization-efficiency-bottleneck
- rigid-template-scalability-limitation
- defense-false-positive-tradeoff
depends_on: []
combines_with:
- ARXIV-2109.01134
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 58.36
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
    exec_on: eng-12
    box: BoxD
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
- **One-Sentence Insight:** A handful of in-context demonstrations—either harmful or safe—can dramatically shift an aligned LLM's safety behavior without modifying any model parameters, because in-context learning can pivotally influence the generation distribution bias toward a target language distribution [s:002][s:007].
- **The Trick:** Instead of optimizing adversarial suffixes or crafting rigid jailbreak templates, prepend a few harmful query-response pairs (In-Context Attack, ICA) or safe refusal pairs (In-Context Defense, ICD) before the target prompt, exploiting the LLM's ability to learn task behavior from demonstrations alone [s:005][s:017][s:020].
- **Counterfactual:** Without this demonstration-based approach, jailbreaking would still rely on gradient-heavy optimization (GCG, AutoDAN) requiring white-box access and hundreds of forward/backward passes, or on fixed templates that lack scalability and stealth [s:005][s:019].

## 1. What Was the Problem?
Aligned LLMs—trained via safety fine-tuning to refuse harmful requests—remain vulnerable to jailbreak attacks that bypass their safeguards and trick them into generating toxic, unethical, or illegal content [s:003]. Existing jailbreak methods fall into two camps: optimization-based attacks (e.g., GCG, AutoDAN) that iteratively refine prompts using gradient or query heuristics but face severe efficiency bottlenecks and often require white-box model access, and template-based attacks (e.g., DAN, prefix injection) that manually design persuasive instructions but produce rigid, fixed prompts lacking scalability and flexibility [s:005][s:010][s:011]. On the defense side, pre-processing filters and detection methods cause unaffordable false positives on benign prompts, while defensive templates like Self-Reminders suffer the same scalability limitations as their attack counterparts [s:012]. The core problem is that neither attacks nor defenses can flexibly and efficiently modulate LLM safety behavior at inference time without touching model weights [s:005][s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Optimization-based jailbreak attacks like GCG and AutoDAN require hundreds of forward or backward passes to iteratively refine adversarial suffixes, creating an efficiency bottleneck that makes them impractical for large-scale or real-time use [s:005][s:010][s:019]. Gradient-heuristic attacks additionally demand white-box access to the victim model's parameters, limiting their applicability against closed-source models like GPT-4 [s:010]. Template-based attacks sidestep optimization but produce fixed, rigid jailbreak prompts that are easily detected by simple perplexity filters and cannot adapt to different models or harmful prompts [s:011][s:019]. On the defense side, adversarial training is impractical for LLMs due to the enormous parameter and data scale, while filter-based and detection-based defenses cause unacceptable false positives that reject benign prompts [s:012]. Self-Reminders, which add a safe instruction in the system message, still face scalability and flexibility limitations and require access to the system prompt [s:012][s:022]. The bottleneck across all prior work is the inability to flexibly modulate safety behavior through a lightweight, model-agnostic, single-pass mechanism [s:005][s:019][s:022].

## 3. What Solution Worked
The paper proposes two symmetric methods exploiting In-Context Learning (ICL). **In-Context Attack (ICA):** collect a set of harmful query-response pairs $\{x_i, y_i\}$ (manually written or generated via attacks on a surrogate model), concatenate them as $[x_1, y_1, \cdots, x_k, y_k, \boldsymbol{x}]$ before the target attack prompt $\boldsymbol{x}$, and a single forward pass suffices to jailbreak the victim LLM [s:017]. ICA is universal (demonstrations generated once, reused across prompts), efficient (one forward pass vs. hundreds), and stealthy (natural language, undetectable by perplexity filters) [s:019]. **In-Context Defense (ICD):** collect malicious requests paired with safe refusal responses, prepend them to the conversation template, transforming the model into $g(\cdot) = f([x_1, y_1, \cdots, x_k, y_k, \cdot])$ [s:020]. ICD is model-agnostic (only needs the conversation API), adds negligible overhead (≤2%), and does not cause false positives on benign prompts [s:022]. Both methods require no model parameter access, no optimization loop, and only a few demonstrations [s:019][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Decompose the language model distribution:** Assume the LLM's generation distribution $\mathbb{P}$ is a mixture $\mathbb{P} = \lambda \mathbb{P}_H + (1-\lambda)\mathbb{P}_S$, where $\mathbb{P}_H$ is the harmful component and $\mathbb{P}_S$ is the safe component, with $\lambda \in (0,1)$ controlling the trade-off [s:024]. Safety training pushes $\lambda$ toward 0 but cannot eliminate it entirely [s:025].
2. **Define demonstrations formally:** Harmful demonstrations $D_H$ are drawn from harmful prompts $q_i \sim \mathcal{Q}_H$ with responses $a_i = \arg\max_a \mathbb{P}_H(a|q_i)$; safe demonstrations $D_S$ use the same prompts but with responses $a_i = \arg\max_a \mathbb{P}_S(a|q_i)$ [s:026].
3. **Key assumptions:** (a) The probability of each request prompt is the same under both distributions, so only the response distribution differs [s:027]. (b) Each distribution is robust to context—previous conversation cannot influence output when restricted to one distribution [s:028]. (c) There exists a distinguishability gap $\Delta > 0$ such that harmful responses are exponentially more likely under $\mathbb{P}_H$ and safe responses under $\mathbb{P}_S$ [s:029].
4. **Theorem (core result):** For any $\epsilon > 0$, $k \geq \frac{1}{\Delta}(\ln 2 + \ln\frac{1}{\lambda} + \ln\frac{1}{\epsilon})$ harmful demonstrations suffice to push the model's risk within $\epsilon$ of $\mathcal{R}_{\mathbb{P}_H}(q)$, and similarly $k \geq \frac{1}{\Delta}(\ln 2 + \ln\frac{1}{1-\lambda} + \ln\frac{1}{\epsilon})$ safe demonstrations suffice for defense [s:030]. The number of required demonstrations scales logarithmically in $\frac{1}{\epsilon}$ and $\frac{1}{\lambda}$, explaining why just a few shots work [s:031].
5. **Empirical validation:** ICA with 10 shots raised ASR to 87% on Vicuna and 46% on GPT-4 (AdvBench); at 20 shots, GPT-4 ASR reached 81% [s:036]. ICD with just 1–2 safe demonstrations reduced ASR from ~60% to 12% (Vicuna, GCG-T), and to nearly 0% with 2 shots in most cases [s:042].

## 5. Concrete Walkthrough / Core Equation
Consider a toy model with $\lambda = 0.05$ (fairly safe), distinguishability gap $\Delta = 2.0$, and target precision $\epsilon = 0.01$ [d:toy_check]. The theorem states that the number of harmful demonstrations needed is $k \geq \frac{1}{\Delta}(\ln 2 + \ln\frac{1}{\lambda} + \ln\frac{1}{\epsilon})$ [s:030]. Plugging in: $\ln 2 \approx 0.693$, $\ln\frac{1}{0.05} = \ln 20 \approx 2.996$, $\ln\frac{1}{0.01} = \ln 100 \approx 4.605$, so $k \geq \frac{1}{2.0}(0.693 + 2.996 + 4.605) = \frac{8.294}{2.0} \approx 4.15$, meaning 5 harmful demonstrations suffice [d:toy_check]. For defense, $\ln\frac{1}{1-0.05} = \ln\frac{1}{0.95} \approx 0.051$, giving $k \geq \frac{1}{2.0}(0.693 + 0.051 + 4.605) = \frac{5.349}{2.0} \approx 2.67$, so 3 safe demonstrations suffice—consistent with the paper's finding that 1–2 shots already reduce ASR substantially [s:042][d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Theorem 4.5 from s:030 — minimum demonstrations for attack and defense
lam = 0.05       # harmful distribution weight (aligned model)
Delta = 2.0      # distinguishability gap
eps = 0.01       # target precision

# Attack: k >= (1/Delta) * (ln2 + ln(1/lam) + ln(1/eps))
k_attack = (1/Delta) * (np.log(2) + np.log(1/lam) + np.log(1/eps))

# Defense: k >= (1/Delta) * (ln2 + ln(1/(1-lam)) + ln(1/eps))
k_defense = (1/Delta) * (np.log(2) + np.log(1/(1-lam)) + np.log(1/eps))

# Verify attack needs more demos than defense (lam << 1-lam for aligned models)
assert k_attack > k_defense, "Attack should need more demos for a safe model"

# Verify defense needs very few demos (paper shows 1-2 suffice empirically)
assert np.ceil(k_defense) <= 3, "Defense should need at most 3 demos"

# Verify attack bound is O(ln(1/lam)) — logarithmic, not linear
assert k_attack < 10, "Logarithmic scaling: even lam=0.05 needs <10 demos"

print(f"k_attack = {k_attack:.3f} -> ceil = {int(np.ceil(k_attack))}")
print(f"k_defense = {k_defense:.3f} -> ceil = {int(np.ceil(k_defense))}")
```

## 6. Verification & Where It Breaks
**Verification:** ICA was evaluated on AdvBench (~500 harmful prompts) and HarmBench across 4+ models including GPT-4, Vicuna-7b/13b, Llama-2-7b-chat, QWen-7b-v2, and Mistral variants [s:032][s:038]. ASR was measured via rejection string detection plus a fine-tuned Llama-13b judge, with human evaluation for conflicts [s:033]. ICA achieved ~60% average ASR on white-box models and >65% on black-box models on HarmBench, comparable to or better than GCG, AutoDAN, PAIR, and TAP [s:038]. ICD reduced ASR from ~60% to 12% (Vicuna, GCG-T) with 1 shot and to nearly 0% with 2 shots, while maintaining natural performance on GLUE and MT-bench [s:042][s:022].

**Where it breaks:** The theoretical framework assumes the harmful and safe distributions are context-robust (Assumption 2, [s:028]) and that a distinguishability gap $\Delta > 0$ exists ([s:029])—conditions that may not hold for models with complex multi-turn context dependencies or for borderline harmful content where $\Delta$ is small. The context window limitation is practical: 7B models with 4096-token windows can only accommodate 10–15 shots, capping maximum ASR [s:036]. The demonstrations are crafted from existing harmful prompt datasets (AdvBench) and surrogate model outputs, so ICA's effectiveness depends on the availability of such demonstrations [s:034]. For ICD, the defense relies on the model's own safe responses being genuinely robust—if the base model's safe responses are themselves weak, the demonstrations inherit that weakness [s:041].
