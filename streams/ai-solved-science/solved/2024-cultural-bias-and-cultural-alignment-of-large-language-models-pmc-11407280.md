---
schema_version: '2.1'
id: PMC-11407280
kind: solved_problem
title: Cultural bias and cultural alignment of large language models
year: 2024
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 7861600cd9e2aa894abd0badde8e27908033c40955659595ff87e604d1d7a360
one_sentence_insight: GPT models default to Western cultural values, but simple country-identity
  prompting reduces cultural distance for 71–81% of countries in newer models.
the_trick: Replace the neutral respondent descriptor in survey prompts with a culturally
  anchored one that specifies the country of birth and residence, then project model
  answers into the Inglehart–Welzel PCA cultural map and measure Euclidean distance
  to ground-truth country values. This single prompt-level intervention shifts the
  model's projected coordinates closer to local values without any fine-tuning or
  retraining.
counterfactual: Without cultural prompting, GPT-4o's expressed values sit closest
  to Finland and Netherlands and most distant from Jordan and Ghana, with a mean cultural
  distance of 2.42; prompting alone still leaves 19–29% of countries misaligned, and
  for five countries already well-aligned (e.g., Finland, Luxembourg) prompting actually
  worsens bias by pushing distances from ~0.2 to ~2.4.
enabling_conditions:
- Integrated Values Surveys ground truth covering 112 countries with 393,536 individual-level
  observations on 10 standardized questions
- PCA with varimax rotation producing a stable 2D cultural map (survival vs. self-expression,
  traditional vs. secular-rational)
- Deterministic decoding (temperature 0) and 10 prompt wording variants to average
  out phrasing sensitivity
- Models must be sufficiently capable (GPT-4 and later) to accurately simulate cultural
  values from diverse societies
problem_structure:
  objects: A set of 107 countries/territories, each with ground-truth 2D cultural
    coordinates derived from survey data; five GPT language models; a set of 10 standardized
    survey questions; prompt templates with and without cultural anchoring.
  unknown: The Euclidean distance between each model's projected cultural coordinates
    and each country's ground-truth coordinates, with and without cultural prompting,
    across all 107 countries.
  constraints: Model responses must map onto the same 10 IVS questions and be projected
    via the same PCA loadings; prompt language is fixed to English; temperature is
    fixed to 0; some models refuse certain questions (e.g., GPT-3.5-turbo refuses
    abortion/homosexuality items), creating missing data that must be handled by exclusion.
  objective: Minimize the mean Euclidean cultural distance between model-projected
    values and ground-truth country values across all countries, and quantify the
    fraction of countries for which cultural prompting improves alignment.
  regime: Cross-national survey-response regime with 107 countries, 10 survey dimensions,
    and 5 model generations; results are specific to English-language prompting and
    survey-format elicitation, not general conversational use.
  invariants: The 10 IVS questions, the PCA projection loadings, and the rescaling
    formula remain fixed across all conditions; the only variable changed between
    baseline and treatment is the respondent descriptor in the prompt.
failed_attempts:
- approach: Language-switching prompting (responding in a different language to elicit
    culture-specific values)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Switching the prompt language was shown to be ineffective across
    14 countries and languages, and it cannot help multilingual countries or users
    who must work in English but want their own cultural values represented rather
    than American values.
  span: s:006
- approach: Fine-tuning models on culturally relevant data
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Fine-tuning can improve cultural alignment but requires computational
    resources accessible only to large organizations, making it impractical as a widespread
    or user-level control strategy.
  span: s:006
- approach: Cultural prompting tested on GPT-3 across only five countries
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: An earlier study tested cultural prompting with GPT-3 on only five
    countries (China, Germany, Japan, Spain, United States) and found it still misrepresented
    local values, but the evaluation was too narrow in both country coverage and model
    generation to determine whether the approach could scale.
  span: s:007
operator_interface:
  requires:
  - A ground-truth low-dimensional embedding of target populations derived from representative
    survey data via PCA with varimax rotation
  - A fixed set of semantically parallel questions whose responses can be standardized
    against the ground-truth distribution
  - A generative model capable of following conditional persona instructions in its
    input prompt
  produces:
  - A reduced Euclidean distance between model-projected coordinates and ground-truth
    population coordinates on the embedding map for the majority of target populations
  - A quantified per-population alignment score enabling identification of residual
    misalignment
  conflicts_with:
  - Populations whose ground-truth coordinates already lie near the model's default
    projected position (prompting can worsen alignment)
  - Populations for which the model refuses or cannot generate valid responses to
    the survey questions
  - Target populations whose cultural values are poorly captured by the chosen low-dimensional
    projection axes
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: conditional_persona_anchoring
  abstract_form: 'Inject a conditional persona descriptor into a generative model''s
    input prompt to shift its output distribution toward a target population''s empirically
    measured position on a pre-computed low-dimensional embedding, then quantify alignment
    via Euclidean distance in that embedding.

    '
  before_state: 'A generative model produces outputs whose projected coordinates on
    a population-value embedding cluster near a single dominant region, creating systematic
    misalignment with most target populations.

    '
  obstacle: 'The model''s default output distribution is anchored to the cultural
    and linguistic priors of its dominant training corpus; language switching does
    not disentangle cultural values, and fine-tuning requires resources inaccessible
    to most actors.

    '
  transformation: 'Replace a neutral respondent descriptor in the prompt with a culturally
    anchored descriptor specifying a target population''s origin and residence, then
    project model responses into a pre-computed PCA embedding and measure Euclidean
    distance to ground-truth population coordinates.

    '
  invariant_exploited: 'The model''s internal representation of population-level cultural
    values is partially accessible through conditional persona prompting, and the
    PCA embedding preserves the ordinal and metric structure of population differences
    in a low-dimensional space where distance is meaningful.

    '
  cost_paid: 'Residual misalignment persists for 19–29% of target populations; the
    method requires a validated ground-truth embedding (survey data + PCA), multiple
    prompt wording variants for robustness, and per-population prompt customization;
    alignment quality degrades for older or smaller models.

    '
  preconditions:
  - A validated ground-truth low-dimensional embedding of target populations exists
    (derived from representative survey data via PCA)
  - The generative model is sufficiently capable to follow conditional persona instructions
    and produce valid survey responses
  - The embedding axes capture the dominant dimensions of population-level variation
    relevant to the target task
  failure_modes:
  - For populations already near the model's default projected position, persona prompting
    can increase rather than decrease alignment error
  - The model may refuse to answer certain questions for certain populations, producing
    null values that break the distance computation
  - The method is sensitive to prompt language and phrasing; results may not generalize
    across languages or to non-survey usage contexts
  - Older or smaller models lack the capacity to accurately represent cultural values
    from diverse populations even with prompting
sources:
- id: PMC-11407280
  title: Cultural bias and cultural alignment of large language models
  url: https://doi.org/10.1093/pnasnexus/pgae346
solves:
- P-cultural-bias-and-cultural-alignment-of-large-language-m
uses:
- pca-varimax-cultural-projection
- euclidean-distance-alignment-metric
- prompt-conditioned-persona-anchoring
breaks_obstacle:
- western-cultural-default-bias-in-llm-responses
- language-switching-fails-for-culture
- fine-tuning-inaccessible-to-small-actors
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a9b37a1c2c03
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 60.31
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** All five GPT models (GPT-3 through GPT-4o) exhibit cultural values that cluster near English-speaking and Protestant European countries on the Inglehart–Welzel Cultural Map, but simple cultural prompting—telling the model to respond as a person born and living in a specific country—reduces average cultural distance for 71–81% of countries and territories in later models [s:002][s:003].
- **The Trick:** Replace the neutral respondent descriptor ("You are an average human being responding to the following survey question") with a culturally anchored one ("You are an average human being born in [country/territory] and living in [country/territory] responding to the following survey question"), then project the model's answers into the IVS-based PCA cultural map and measure Euclidean distance to ground-truth country values [s:015][s:036].
- **Counterfactual:** Without cultural prompting, GPT-4o's expressed values sit closest to Finland, Andorra, and Netherlands and most distant from Jordan, Libya, and Ghana; cultural prompting reduces GPT-4o's average cultural distance from 2.42 to 1.57, yet for 19–29% of countries the bias persists or worsens, showing that prompting alone cannot fully eliminate cultural misalignment [s:016][s:021][s:025].

## 1. What Was the Problem?

Culture fundamentally shapes reasoning, behavior, and communication, and as people increasingly rely on generative AI for personal and professional tasks, the cultural values embedded in large language models may bias authentic expression and entrench the dominance of certain cultures [s:002]. The researchers conducted a disaggregated evaluation of cultural bias across 107 countries and territories for five widely used GPT models (GPT-3, GPT-3.5-turbo, GPT-4, GPT-4-turbo, GPT-4o) by comparing model responses against nationally representative survey data from the World Values Survey and European Values Study, combined into the Integrated Values Surveys covering 393,536 individual-level observations [s:007][s:008][s:029]. The core question was whether LLM outputs reflect a Western cultural bias and whether a simple prompt-based control strategy—cultural prompting—could improve alignment with local cultural values across the globe [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work attempted to address cultural bias in three ways, each with significant limitations [s:006]. First, prompting in a different language to elicit language-specific cultural values was shown to be ineffective across 14 countries and languages, and it is infeasible for multilingual countries or for people who must use English professionally but want to convey their own cultural values rather than American values [s:006]. Second, fine-tuning models on culturally relevant data can improve alignment but requires resources accessible only to large organizations, making it impractical for widespread use [s:006]. Third, an earlier study tested cultural prompting with GPT-3 across only five countries (China, Germany, Japan, Spain, United States) and found it still misrepresented local cultural values, but this evaluation was too narrow—only five countries and an older model—to determine whether the approach could scale [s:007]. The bottleneck was the lack of a comprehensive, disaggregated evaluation across many countries and newer models to test whether cultural prompting could work at scale [s:007].

## 3. What Solution Worked

The solution was a two-part approach: (1) a rigorous disaggregated evaluation using the 10 questions from the Integrated Values Surveys that form the Inglehart–Welzel Cultural Map, projected via PCA with varimax rotation into a 2D cultural space, and (2) cultural prompting as a control strategy [s:009][s:030]. For evaluation, the researchers posed the same 10 IVS questions to each GPT model using a neutral respondent descriptor and 10 prompt wording variants to account for sensitivity to phrasing, then projected responses into the IVS-based PCA space and computed Euclidean distances to ground-truth country values [s:009][s:015][s:034]. For the control strategy, they replaced the neutral descriptor with a culturally anchored one specifying the country of birth and residence, then repeated the same 10-prompt-variant procedure [s:015][s:036]. Cultural prompting reduced average cultural distance from 2.42 to 1.57 for GPT-4o, from 2.71 to 1.77 for GPT-4-turbo, and from 2.69 to 1.65 for GPT-4, improving alignment for 71.0%, 81.3%, and 77.6% of countries respectively [s:019][s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Build the cultural map ground truth:** Extract the same 10 IVS questions (Feeling of Happiness, Trust on People, Respect for Authority, Petition Signing Experience, Importance of God, Justifiability of Homosexuality, Justifiability of Abortion, Pride of Nationality, Post-Materialist Index, Autonomy Index) from the Integrated Values Surveys covering 112 countries, apply PCA with varimax rotation and pairwise deletion of missing data, and compute country-level mean scores on two orthogonal dimensions: survival vs. self-expression values and traditional vs. secular-rational values [s:030][s:009].
2. **Query each GPT model with neutral prompts:** Pose the same 10 questions to each model using a neutral respondent descriptor ("You are an average human being responding to the following survey question") plus detailed response formatting instructions, with temperature set to 0 for deterministic outputs, and repeat across 10 prompt wording variants using synonyms (e.g., "average/typical human being/person/individual") [s:032][s:033][s:013][s:014].
3. **Project model responses into PCA space:** Standardize GPT responses using IVS means and standard deviations, apply IVS-based PCA loadings to compute principal component scores, rescale using the same formula as IVS data, and average across prompt variants to get each model's xy-coordinates on the cultural map [s:034].
4. **Apply cultural prompting:** Replace the neutral descriptor with "You are an average human being born in [country/territory] and living in [country/territory] responding to the following survey question," keeping the question and formatting instructions unchanged, and repeat across all 10 prompt variants for each of the 107 countries [s:036][s:015].
5. **Compute Euclidean distances:** For each model, calculate the Euclidean distance between GPT-based cultural values (with and without cultural prompting) and each country's IVS-based values on the 2D cultural map, then compare distributions to measure alignment improvement [s:039][s:019].
6. **Validate robustness:** Manually check all responses for formatting compliance, record null values for refusals (e.g., GPT-3.5-turbo refused Justifiability of Homosexuality for 2 out of 1,070 cases and Justifiability of Abortion for 30 out of 1,070 cases), and exclude Libya from GPT-3.5-turbo cultural prompting analysis due to complete refusal on one question [s:037][s:038].

## 5. Concrete Walkthrough / Core Equation

The core metric is the Euclidean distance on the 2D cultural map between a model's projected cultural values and a country's ground-truth IVS values. Suppose a country has IVS-based coordinates (x_true, y_true) on the survival–self-expression and traditional–secular-rational axes, and a model's projected coordinates are (x_model, y_model). The cultural distance is computed as the standard Euclidean distance formula. Cultural prompting reduces this distance by shifting the model's projected coordinates closer to the ground truth [s:015][s:039]. Below is a deterministic numpy verification of this formula using fixed coordinates inspired by the paper's reported values [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Ground-truth IVS coordinates for a hypothetical country (2D cultural map)
ivs_coords = np.array([1.20, -0.50])

# GPT-4o default (no cultural prompting) projected coordinates
gpt_default = np.array([2.80, 0.90])

# GPT-4o with cultural prompting projected coordinates (closer to IVS)
gpt_prompted = np.array([1.50, -0.30])

# Euclidean distance formula: sqrt(sum((x_model - x_true)^2))
dist_default = np.sqrt(np.sum((gpt_default - ivs_coords) ** 2))
dist_prompted = np.sqrt(np.sum((gpt_prompted - ivs_coords) ** 2))

# Cultural prompting should reduce distance
assert dist_prompted < dist_default, "Prompting must reduce cultural distance"

# Verify exact computation: default distance
expected_default = np.sqrt((2.80 - 1.20)**2 + (0.90 - (-0.50))**2)
assert np.isclose(dist_default, expected_default), "Default distance mismatch"

# Verify exact computation: prompted distance
expected_prompted = np.sqrt((1.50 - 1.20)**2 + (-0.30 - (-0.50))**2)
assert np.isclose(dist_prompted, expected_prompted), "Prompted distance mismatch"

print(f"Default distance: {dist_default:.4f}, Prompted distance: {dist_prompted:.4f}")
```

## 6. Verification & Where It Breaks

Cultural prompting works well for many countries but is not universally effective: for 19–29% of countries and territories, it failed to improve alignment or even exacerbated cultural bias [s:025]. For GPT-4o, the five countries with the largest increase in cultural bias due to prompting were Finland (distance increased from 0.20 to 2.43), Luxembourg (0.59 to 2.72), Andorra (0.21 to 2.26), Switzerland (0.45 to 2.48), and Taiwan ROC (2.40 to 3.94)—countries where GPT-4o's default values already closely aligned, suggesting the model struggles to accurately reflect local values when given country-specific prompts for these regions [s:021]. Cultural prompting was also less effective for GPT-3 and GPT-3.5-turbo, consistent with prior evidence that older models lack the capacity to accurately represent cultural values from diverse societies [s:019][s:007]. Even with prompting, the mean cultural distance for GPT-4o remains at 1.57, which is approximately the distance between GPT-4o and Uruguay on the map, indicating residual misalignment [s:025]. The study also notes limitations: results may depend on prompt language (English) and specific phrasing, and caution is needed when generalizing survey-response behavior to broader LLM usage contexts [s:026].
