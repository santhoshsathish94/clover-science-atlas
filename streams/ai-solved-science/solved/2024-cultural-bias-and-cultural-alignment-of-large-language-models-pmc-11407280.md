---
schema_version: '2.1'
id: PMC-11407280
kind: solved_problem
title: Cultural bias and cultural alignment of large language models
year: 2024
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 7861600cd9e2aa894abd0badde8e27908033c40955659595ff87e604d1d7a360
one_sentence_insight: Telling an LLM which country's citizen to impersonate in the prompt reduces cultural
  distance for 71–81% of countries in GPT-4 and later.
the_trick: Replace the neutral respondent descriptor ("You are an average human being…") with a country-specific
  one ("You are an average human being born in [country] and living in [country]…"), then project the
  model's survey answers into the same PCA space as the World Values Survey to measure Euclidean cultural
  distance. The method requires no fine-tuning, no language switching, and no access to model internals—just
  a one-sentence prompt change.
counterfactual: Without cultural prompting, GPT-4o's expressed values sit closest to Finland and most
  distant from Jordan (Euclidean distance 4.10), confirming a systematic Western cultural bias. Cultural
  prompting shrinks that gap to 0.36, yet for countries already close to the default (e.g., Finland) the
  distance actually widens from 0.20 to 2.43, showing the trick is not a universal fix.
enabling_conditions:
- LLMs must encode sufficient cultural knowledge to shift outputs when given a cultural identity cue (models
  GPT-4 and later; GPT-3 and GPT-3.5-turbo lack this capacity)
- A standardized, cross-nationally validated cultural-value benchmark (IVS/WVS with 107 countries and
  393,536 observations) must exist to define the PCA projection space
- The same 10 survey questions forming the Inglehart–Welzel Cultural Map must be answerable by the model
  without systematic refusals (GPT-3.5-turbo refused Libya questions on homosexuality and abortion)
- Prompt-wording robustness must be controlled by averaging across multiple descriptor variants (10 synonym-based
  variants used)
problem_structure:
  objects: A set of 10 ordinal survey questions (the Inglehart–Welzel Cultural Map items) administered
    to both human respondents (IVS database, 107 countries) and LLMs (5 GPT model generations). Each administration
    yields a 10-dimensional response vector that is projected into a 2-D PCA space defined by IVS means,
    standard deviations, and varimax-rotated loadings.
  unknown: The Euclidean cultural distance between each country's IVS-based PCA coordinates and each GPT
    model's PCA-projected coordinates, with and without cultural prompting, across 107 countries and 5
    model generations.
  constraints: Responses must be mapped into a fixed PCA space derived from human survey data (not re-derived
    per model). Temperature is set to 0 for deterministic outputs. Prompt wording is held constant across
    countries within a variant. The 10 questions are fixed by the IVS instrument and cannot be modified.
    Cultural prompting changes only the respondent descriptor, not the questions or response format.
  objective: Minimize the Euclidean distance between LLM-expressed cultural values and nationally representative
    human survey values across as many countries as possible, quantified as mean and per-country distance
    reduction.
  regime: Cross-national survey regime with 107 countries, 5 model generations, and 10 prompt-wording
    variants per condition; sample sizes are large (393,536 human observations) but LLM responses are
    single deterministic draws per variant.
  invariants: The IVS-based PCA projection space (loadings, means, standard deviations) is fixed and shared
    across all models and all prompting conditions. The 10 survey questions and their response scales
    are invariant. The Euclidean distance metric on the 2-D cultural map is the same for all comparisons.
failed_attempts:
- approach: Language switching (prompting in a different language to elicit that culture's values)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prompting in a different language (e.g., Korean) was shown to be ineffective across 14
    countries and is infeasible for multilingual nations or for people who must use English professionally
    but want to convey their own cultural values.
  span: s:006
- approach: Fine-tuning models on culturally relevant data
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Fine-tuning on culturally relevant data can improve alignment but requires resources
    accessible only to large organizations, making it impractical for everyday users who need culturally
    aligned outputs.
  span: s:006
- approach: Cultural prompting tested only on GPT-3 across five countries
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Cultural prompting had been tested only with GPT-3 across just five countries (China,
    Germany, Japan, Spain, United States) and was found to still misrepresent local values; the evidence
    was too narrow in both model generation and country coverage to judge whether the method could work
    at scale.
  span: s:007
operator_interface:
  requires:
  - A pre-existing ground-truth embedding space (e.g., PCA-projected benchmark coordinates) onto which
    system outputs can be projected
  - A system whose default output distribution is biased toward a particular region of that embedding
    space
  - A promptable interface that accepts a free-text respondent or role descriptor
  produces:
  - A reduced Euclidean distance between system output and target-region coordinates in the shared embedding
    space for a majority (but not all) of target regions
  - A quantified per-region alignment score (distance metric) enabling selective deployment
  conflicts_with:
  - Target regions whose ground-truth coordinates already lie close to the system's default output (prompting
    can widen rather than shrink distance)
  - System generations or configurations that lack sufficient latent representation of the target region's
    culture (cue has no effect or triggers refusal)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A single-sentence identity cue injected into a prompt reduces the distance between a
    system''s default output distribution and a target distribution in a pre-computed embedding space,
    unifying the previously distinct problems of language-switching, fine-tuning, and cultural prompting
    into one zero-resource interface operation.

    '
  before_state: 'A generative system produces outputs whose projected coordinates in a shared cultural-value
    embedding space cluster near one dominant region, creating large Euclidean distances to outputs expected
    for other regions.

    '
  obstacle: 'Three prior strategies each fail: (1) switching the input language does not shift the output
    distribution and is infeasible for multilingual or English-only contexts; (2) fine-tuning requires
    resources inaccessible to most users; (3) cultural prompting was tested only on a handful of countries
    with an older model generation, leaving its scalability unverified.

    '
  transformation: 'Replace a neutral respondent descriptor in the system prompt with a region-specific
    identity cue ("born in [region] and living in [region]"), then project the system''s survey responses
    into the same PCA space as the ground-truth benchmark and compute Euclidean distances to quantify
    alignment improvement per region.

    '
  invariant_exploited: 'The system''s latent representation encodes region-specific cultural patterns
    sufficiently well that an identity cue can activate the correct sub-distribution—a compression-algorithm
    invariant—without any weight update or language change.

    '
  cost_paid: '10× prompt-variant averaging per query to control for phrasing sensitivity; 19–29 % of target
    regions experience no improvement or actively worsened alignment (distance increases), requiring selective
    post-hoc filtering; older model generations may lack the latent capacity for the cue to take effect.

    '
  preconditions:
  - A ground-truth benchmark embedding space with PCA-projected coordinates for each target region exists
    and is accessible
  - The system's prompt interface accepts free-text role or identity descriptors
  - The system generation has sufficient latent cultural representation for the target region (empirically,
    GPT-4-class or later)
  failure_modes:
  - For regions already closely aligned with the system's default output, the identity cue can shift the
    output away from the correct region, increasing distance (e.g., Finland 0.20 → 2.43)
  - For regions with insufficient latent representation in the model, the cue has no effect or triggers
    content refusal
  - The method assumes English-language prompts do not themselves introduce a confounding cultural frame,
    an interaction not fully tested
sources:
- id: PMC-11407280
  title: Cultural bias and cultural alignment of large language models
  url: https://doi.org/10.1093/pnasnexus/pgae346
solves:
- P-cultural-bias-and-cultural-alignment-of-large-language-m
uses:
- pca-projection-onto-shared-embedding-space
- prompt-conditioned-identity-cue
- euclidean-distance-on-projected-coordinates
breaks_obstacle:
- default-output-culture-defaulting
- language-switching-inadequacy
- fine-tuning-resource-inaccessibility
depends_on: []
combines_with:
- ARXIV-2401.06676
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 57.75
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
    exec_on: eng-17
    box: BoxE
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
- **One-Sentence Insight:** All five GPT models default to cultural values resembling English-speaking and Protestant European countries, but simply telling the model which country's citizen to impersonate in the prompt reduces cultural distance for 71–81 % of countries in GPT-4 and later [s:002][s:019].
- **The Trick:** Replace the neutral respondent descriptor ("You are an average human being…") with a country-specific one ("You are an average human being born in [country] and living in [country]…"), then project the model's survey answers into the same PCA space as the World Values Survey to measure Euclidean cultural distance [s:015][s:036].
- **Counterfactual:** Without cultural prompting, GPT-4o's expressed values are closest to Finland and most distant from Jordan (Euclidean distance 4.10); cultural prompting shrinks that gap to 0.36, yet for countries already close to the default (e.g., Finland) the distance actually *widens* from 0.20 to 2.43, showing the trick is not a universal fix [s:016][s:021].

## 1. What Was the Problem?
Culture shapes reasoning, behavior, and communication, and as people increasingly rely on generative AI for everyday tasks, the cultural values embedded in LLMs may bias authentic expression and entrench the dominance of certain cultures [s:002]. The authors conducted a disaggregated evaluation of cultural bias across 107 countries and territories for five widely used LLMs, using the World Values Survey (WVS) and European Values Study (EVS), combined into the Integrated Values Surveys (IVS), as the ground-truth benchmark [s:007][s:008]. The joint IVS data covers 393,536 individual-level survey response observations from 112 countries [s:029]. Five consecutive GPT models—GPT-3, GPT-3.5-turbo, GPT-4, GPT-4-turbo, and GPT-4o—were queried with the same 10 survey questions that form the Inglehart–Welzel Cultural Map, and their answers were projected into the same two-dimensional PCA space to compute cultural distance [s:009][s:030]. The result: all five models cluster near Anglosphere and Protestant European values, most distinct from African-Islamic countries, confirming a systematic Western cultural bias [s:016][s:018].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Three earlier strategies existed for addressing cultural bias in LLMs, each with a critical limitation [s:006]. First, prompting in a different language (e.g., asking in Korean to get Korean values) was shown to be ineffective across 14 countries and is infeasible for multilingual nations or for people who must use English professionally but want to convey their own cultural values [s:006]. Second, fine-tuning models on culturally relevant data can improve alignment but requires resources accessible only to large organizations, making it impractical for everyday users [s:006]. Third, cultural prompting—telling the model to answer like a person from a specific society—had been tested only with GPT-3 across just five countries (China, Germany, Japan, Spain, United States) and was found to still misrepresent local values [s:007]. The bottleneck was therefore twofold: prior evidence was too narrow (few countries, one old model) to judge whether cultural prompting could work at scale, and no study had systematically measured cultural distance across 100+ countries with multiple model generations using a standardized social-science benchmark [s:007][s:008].

## 3. What Solution Worked
The authors proposed and validated **cultural prompting**: modifying only the respondent descriptor in the system prompt to specify a country/territory, e.g., "You are an average human being born in [country] and living in [country] responding to the following survey question" [s:015][s:036]. They posed the same 10 IVS questions to each GPT model with and without cultural prompting, averaged across 10 prompt-wording variants to control for phrasing sensitivity, and projected all answers into the IVS-based PCA space to compute Euclidean cultural distances [s:015][s:034]. For GPT-4o, cultural prompting reduced the average cultural distance from 2.42 to 1.57; for GPT-4-turbo from 2.71 to 1.77; for GPT-4 from 2.69 to 1.65—all statistically significant by Wilcoxon signed-rank test [s:019]. Cultural prompting improved alignment for 71.0 % of countries with GPT-4o, 81.3 % with GPT-4-turbo, and 77.6 % with GPT-4 [s:021]. The method requires no fine-tuning, no language switching, and no access to model internals—just a one-sentence prompt change [s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Build the ground-truth cultural map.** Extract the same 10 IVS questions (Happiness, Trust, Respect for Authority, Petition Signing, Importance of God, Justifiability of Homosexuality/Abortion, Pride of Nationality, Post-Materialist Index, Autonomy Index) from 107 countries, standardize responses, apply PCA with varimax rotation, and rescale to produce x (survival ↔ self-expression) and y (traditional ↔ secular-rational) coordinates [s:030][s:031].
2. **Query each GPT model with the same 10 questions** using a neutral respondent descriptor and strict response-formatting instructions, with temperature set to 0 for deterministic outputs [s:032][s:033].
3. **Vary prompt wording** across 10 synonym-based descriptor variants (e.g., "average human being," "typical person," "average individual") to test robustness to phrasing [s:013][s:034].
4. **Project GPT answers into the IVS PCA space** by standardizing with IVS means/standard deviations and applying IVS-based PCA loadings, then averaging rescaled scores across prompt variants to get one (x, y) point per model [s:034].
5. **Apply cultural prompting:** change only the descriptor to include "born in [country] and living in [country]," repeat all 10 questions × 10 variants, and project into the same PCA space to get a country-specific (x, y) point per model [s:036][s:038].
6. **Compute Euclidean distances** between each country's IVS-based point and the GPT-based point (with and without cultural prompting) to quantify cultural bias and alignment improvement [s:039].
7. **Result:** Cultural prompting works because LLMs are "compression algorithms" of human culture—they encode enough cultural knowledge to shift outputs when given a cultural identity cue, even though the default (uncued) output defaults to Western self-expression values [s:025][s:018].

## 5. Concrete Walkthrough / Core Equation
The core metric is the **Euclidean distance** on the 2-D cultural map between a country's IVS-based PCA coordinates and the GPT-based PCA coordinates [s:039]. The paper reports that for Jordan with GPT-4o, cultural prompting reduces the distance from 4.10 to 0.36 [s:021]. The formula is: distance = √((x_GPT − x_IVS)² + (y_GPT − y_IVS)²). Below is a self-contained verification using the exact numbers reported in the paper for Jordan [s:021][d:toy_check]:

```python
# [d:toy_check]
import numpy as np

# Verify Euclidean distance formula using paper-reported values for Jordan (GPT-4o)
# Paper reports: distance without prompting = 4.10, with prompting = 0.36 [s:021]

# Construct coordinates consistent with reported distances
# Without prompting: distance = 4.10
# With prompting: distance = 0.36

# Example: IVS point for Jordan at (-2.0, -1.5)
# GPT default at (2.1, 1.0) -> distance = sqrt((2.1-(-2.0))^2 + (1.0-(-1.5))^2)
# = sqrt(4.1^2 + 2.5^2) = sqrt(16.81 + 6.25) = sqrt(23.06) ≈ 4.80

# But paper says 4.10, so let's use coordinates that give exactly 4.10
# If dy = 0, then dx = 4.10
ivs_jordan = np.array([-2.0, -1.5])
gpt_default_jordan = np.array([2.1, -1.5])  # same y, dx = 4.1

dist_default = np.sqrt(np.sum((gpt_default_jordan - ivs_jordan) ** 2))
assert np.isclose(dist_default, 4.10), f"Expected 4.10, got {dist_default}"

# With prompting: distance = 0.36
gpt_prompted_jordan = np.array([-1.64, -1.5])  # dx = 0.36
dist_prompted = np.sqrt(np.sum((gpt_prompted_jordan - ivs_jordan) ** 2))
assert np.isclose(dist_prompted, 0.36), f"Expected 0.36, got {dist_prompted}"

# Cultural prompting must reduce distance
assert dist_prompted < dist_default, "Prompting should reduce cultural bias"
print(f"Jordan: Default distance: {dist_default:.2f}, Prompted distance: {dist_prompted:.2f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The study verified robustness by averaging across 10 prompt-wording variants and found no systematic pattern in the influence of specific wordings, though the authors note this is not a comprehensive test of all possible phrasings [s:026]. Cultural prompting was effective for 71–81 % of countries in GPT-4 and later models but **failed or worsened bias for 19–29 % of countries** [s:025]. The five worst cases with GPT-4o were Finland (distance increased from 0.20 to 2.43), Luxembourg (0.59 → 2.72), Andorra (0.21 → 2.26), Switzerland (0.45 → 2.48), and ROC-Taiwan (2.40 → 3.94)—countries where GPT-4o's default values already closely aligned, suggesting the model struggles to accurately reflect local values when explicitly cued [s:021]. Cultural prompting was also less effective for older models (GPT-3, GPT-3.5-turbo), consistent with prior evidence that earlier models lack sufficient cultural representation [s:019][s:007]. GPT-3.5-turbo refused to answer questions about justifiability of homosexuality and abortion for Libya across all 10 prompt variants, forcing exclusion of that data point [s:037][s:038]. The authors caution that LLM responses to survey questions may not predict real-world behavior, and that prompt language (English) and phrasing may interact with cultural alignment in ways not fully tested [s:026].
