---
schema_version: '2.1'
id: PMC-3116962
kind: solved_problem
title: Mapping the moral domain
year: 2011
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 48a4a5a1c5002573409e9320be3760698a9e6d87ee65600ec3ab98f99a0d1076
one_sentence_insight: Morality spans five evolutionarily grounded foundations—harm,
  fairness, loyalty, authority, purity—measured by a validated 30-item scale across
  34,476 people.
the_trick: Instead of defining morality by specific content (justice, rights), the
  authors defined it by function—interlocking psychological mechanisms that suppress
  selfishness and enable cooperative social life—then identified five evolutionarily
  plausible foundations common across cultures. They built a dual-format questionnaire
  (relevance and judgment items) validated through exhaustive combinatorial item selection
  against external criteria, and confirmed a five-factor structure via comparative
  structural equation modeling across 11 world regions.
counterfactual: Without the functionalist redefinition, moral psychology would have
  remained confined to harm and fairness dilemmas, missing the binding foundations
  that predict political ideology, intergroup attitudes, and prejudice with an average
  incremental ΔR² = 8% beyond broad values scales. Without the dual-format item design
  and combinatorial selection, the scale would have suffered from item redundancy
  inflating internal consistency at the cost of conceptual breadth.
enabling_conditions:
- Function-based definition of morality decoupled from Enlightenment content restrictions
- Evolutionary psychology and anthropology providing candidate universal foundations
- Large heterogeneous web-based samples (up to 34,476) enabling robust factor analysis
- Novel combinatorial item selection criterion maximizing external validity over internal
  consistency
- Dual response formats (relevance and judgment) reducing response-set variance
- Comparative structural equation modeling framework for model selection
problem_structure:
  objects: Moral intuitions as evolved psychological mechanisms; questionnaire items
    as observable indicators; latent moral foundations as unobservable constructs;
    criterion scales as external validity anchors.
  unknown: The number, content, and cross-cultural stability of latent moral foundations,
    plus a reliable measurement instrument capturing the full moral domain.
  constraints: Items must cover each foundation's full conceptual scope without redundancy;
    the scale must distinguish moral values from general values; factor structure
    must hold across diverse cultural and political populations; internal consistency
    is deliberately traded for breadth.
  objective: Identify a parsimonious yet comprehensive factor structure of moral concerns
    and validate it through convergent, discriminant, incremental, and cross-cultural
    predictive validity.
  regime: Large-sample psychometric regime (N > 30,000) with cross-cultural generalization;
    web-based convenience sampling with demographic skew toward U.S., white, male,
    educated participants.
  invariants: Five intercorrelated but separable moral foundations; same-foundation
    correlations substantially exceed different-foundation correlations (ratio ≈ 3.4);
    five-factor model outperforms one-, two-, and three-factor alternatives across
    all tested regions.
failed_attempts:
- approach: Kohlberg and Turiel stage-based moral reasoning frameworks restricting
    the moral domain to justice, rights, and welfare
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These frameworks treated group-level concerns like authority, loyalty,
    and tradition as immature "law and order" thinking (Stage 4) that mature reasoners
    should transcend, making them structurally unable to capture moral concerns about
    purity, hierarchy, and group binding that large populations actually consider
    moral.
  span: s:004
- approach: Enlightenment-derived operationalization of morality as harm, fairness,
    rights, and welfare (Kant through Mill to Rawls)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: This philosophical tradition privileged individual autonomy and worked
    well among educated, politically liberal Westerners but failed to capture moral
    concerns about spiritual purity, hierarchical role fulfillment, and group loyalty
    found cross-culturally and among conservatives.
  span: s:003
- approach: Broad values inventories such as the Schwartz Values Scale
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These inventories covered broader ground but mixed moral values with
    non-moral ones like hedonism and achievement, and were not grounded in an evolutionary
    theory explaining why certain moral intuitions exist, making it impossible to
    distinguish which values were specifically moral versus general guiding principles.
  span: s:011
operator_interface:
  requires:
  - A domain previously defined only by a narrow philosophical tradition with no functional
    criterion for membership
  - A candidate set of sub-dimensions grounded in an independent theoretical framework
    (e.g., evolutionary or functional)
  - Large heterogeneous samples sufficient for stable factor-analytic model comparison
    and item-combination search
  produces:
  - A validated multi-factor measurement instrument whose factors are empirically
    distinguishable (same-factor >> different-factor correlations) and incrementally
    predictive beyond existing broad measures
  - A revised domain definition that is function-based rather than content-based,
    admitting previously excluded phenomena
  conflicts_with:
  - Populations for whom the identified sub-dimensions do not map onto culturally
    salient domain boundaries
  - Domains where sub-dimensions are genuinely unidimensional (five-factor model offers
    no fit improvement over one-factor)
  - Sampling frames with severe demographic skew that inflate cross-context generalizability
    claims
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: functional_redefinition_with_empirical_factor_decomposition
  abstract_form: 'Replace a content-based domain definition with a function-based
    definition, then discover the latent factor structure of that function empirically
    via comparative model fitting and exhaustive item-combination optimization against
    external criteria.

    '
  before_state: 'A domain is circumscribed by a philosophical tradition that privileges
    a narrow subset of phenomena (e.g., justice, rights, welfare). Existing instruments
    measure only this subset, systematically excluding phenomena that large populations
    treat as within-domain. No criterion exists for deciding which candidate values
    or norms belong to the domain versus outside it.

    '
  obstacle: 'The inherited domain definition is circular: it defines the domain by
    its content, then uses the domain to validate which content is in-scope, creating
    a closed loop that excludes alternative phenomena by fiat rather than evidence.
    Broad measures (e.g., general values inventories) capture the excluded phenomena
    but conflate them with non-domain constructs, offering no principled boundary.

    '
  transformation: '(1) Redefine the domain functionally—as whatever set of mechanisms
    serves a specified adaptive function—thereby admitting all candidate phenomena.
    (2) Survey an independent theoretical framework to generate a candidate set of
    sub-dimensions. (3) Build measurement items for each candidate sub-dimension in
    multiple response formats. (4) Select items by exhaustively testing every combination
    against external criteria to maximize convergent + discriminant validity rather
    than internal consistency alone. (5) Compare factor-analytic models (1-factor
    through k-factor) via structural equation modeling to identify the empirically
    optimal number of intercorrelated sub-dimensions. (6) Validate incremental predictive
    power beyond existing broad measures.

    '
  invariant_exploited: 'The discriminant-validity identity: if two measurement formats
    targeting the same latent sub-dimension correlate substantially more strongly
    with each other than formats targeting different sub-dimensions (same-factor r
    >> different-factor r), then the sub-dimensions are empirically separable regardless
    of their philosophical provenance. This ratio-based separability criterion is
    invariant to the content of the sub-dimensions.

    '
  cost_paid: 'Deliberately lower internal consistency (Cronbach''s alpha) per sub-dimension
    because items are chosen for conceptual breadth rather than redundancy; larger
    sample sizes required for stable factor comparison and exhaustive item-combination
    search; cross-context validation requires demographically diverse samples that
    may be unavailable.

    '
  preconditions:
  - A candidate set of sub-dimensions can be generated from an independent theoretical
    framework (not circularly from the domain itself)
  - Each candidate sub-dimension is measurable via multiple response formats (abstract
    and contextualized)
  - Sample size is large enough for stable structural equation model comparison across
    competing factor solutions
  - External criterion scales exist (or can be constructed) to validate each sub-dimension
    beyond internal consistency
  failure_modes:
  - If the functional definition is too broad, the domain becomes incoherent (everything
    is in-domain, nothing is distinctive)
  - If the candidate sub-dimensions are not empirically separable (same-factor r ≈
    different-factor r), the factor structure collapses toward fewer factors, losing
    granularity
  - If the sampling frame is demographically skewed, cross-context generalizability
    of the factor structure is overstated
  - If external criteria are themselves contaminated by the narrow inherited definition,
    incremental validity is underestimated
sources:
- id: PMC-3116962
  title: Mapping the moral domain
  url: https://doi.org/10.1037/a0021847
solves:
- P-mapping-the-moral-domain
uses:
- comparative-confirmatory-factor-model-selection
- exhaustive-item-combination-criterion-optimization
breaks_obstacle:
- narrow-domain-definition-blind-spot
- construct-conflation-in-broad-measures
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 2378ba650344
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 56.86
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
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
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The moral domain is far broader than the empathy and justice concerns captured by existing measures, and a five-factor structure (Harm/care, Fairness/reciprocity, Ingroup/loyalty, Authority/respect, Purity/sanctity) provides empirically justified measurement of the full range of moral concerns [s:001].
- **The Trick:** Rather than defining morality by specific content areas like justice, rights, and welfare, the authors defined moral systems by their *function*—interlocking sets of values, virtues, norms, and evolved psychological mechanisms that regulate selfishness and make social life possible—then built a questionnaire grounded in five evolutionarily plausible foundations validated across 34,476 participants [s:009] [s:026].
- **Counterfactual:** Without this functionalist, foundation-based approach, moral psychology would have remained confined to harm and fairness dilemmas (trolley problems, economic games), missing the binding foundations that predict attitudes toward social groups, political ideology, and prejudice with an average incremental ΔR² = 8% beyond broad values scales [s:005] [s:039].

## 1. What Was the Problem?

Moral psychology had long operationalized morality narrowly as concerns about harm, fairness, rights, and welfare—reflecting an Enlightenment philosophical tradition running from Kant through Mill to Rawls that privileged individual autonomy [s:003] [s:006]. Existing scales measured stages of moral reasoning, moral identity, empathy, or psychopathy, but all shared the assumption that the moral domain was limited to how individuals treat other individuals [s:003]. Cross-cultural research revealed that this narrow definition worked well among educated, politically liberal Westerners but failed to capture moral concerns about spiritual purity, hierarchical role fulfillment, and group loyalty found in India, Brazil, the U.S., and among conservatives [s:008]. There was no reliable, theoretically grounded instrument for measuring the full range of moral concerns that people actually use when making moral judgments [s:001] [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was a philosophical one inherited from Enlightenment ethics: Kohlberg and Turiel circumscribed the moral domain around justice, rights, and welfare, treating group-level concerns like authority, loyalty, and tradition as immature "law and order" thinking (Stage 4) that mature reasoners should transcend [s:004] [s:006]. This left moral psychology scales unable to capture what large populations actually consider moral—conservatives could reason at Kohlberg's "higher stage" but chose not to because they had different moral priorities [s:004]. Values inventories (e.g., Schwartz) covered broader ground but risked including non-moral values like hedonism and achievement alongside moral ones, and were not grounded in an evolutionary theory of why certain moral intuitions exist [s:011] [s:012]. No existing framework could distinguish which values were *moral* values versus general guiding principles, and no scale had been validated across large, heterogeneous, cross-cultural samples [s:017] [s:041].

## 3. What Solution Worked

The authors created Moral Foundations Theory (MFT) and the Moral Foundations Questionnaire (MFQ), grounded in five evolutionarily plausible foundations identified by surveying evolutionary psychology and anthropology for virtues common across cultures with clear evolutionary counterparts [s:012] [s:013]. The MFQ went through four versions, with pilot testing on over 28,000 participants for version 3 and 34,476 adults for the final version [s:019] [s:026]. The scale used two item formats—relevance ratings (abstract) and judgment endorsements (contextualized)—for each of five foundations, yielding 30 items total [s:016] [s:024]. Item selection employed a novel method maximizing both internal consistency and external validity by testing every item combination against three criterion scales per subscale, deliberately avoiding item redundancy to ensure comprehensive coverage of each foundation's scope [s:020] [s:022]. Comparative confirmatory factor analyses demonstrated that a five-factor model provided significantly better fit than one-factor, two-factor, or three-factor alternatives, and the five-factor structure held across 11 world regions [s:032] [s:033] [s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Functional definition of morality:** Instead of listing moral content (justice, rights), morality was defined by function—interlocking sets of values, norms, and evolved mechanisms that suppress selfishness and enable social life—allowing recognition of moral systems across diverse cultures [s:009] [s:010].
2. **Evolutionary foundation identification:** Cross-disciplinary review of evolutionary psychology and anthropology yielded five candidate foundations: Harm/care (reciprocal altruism), Fairness/reciprocity (reciprocal altruism), Ingroup/loyalty, Authority/respect, and Purity/sanctity (disgust) [s:012] [s:013].
3. **Iterative item development with large samples:** Four versions of the MFQ were tested on progressively larger samples (up to 34,476), with problematic items replaced based on factor loadings and cross-foundation correlations [s:017] [s:018] [s:019].
4. **Novel item selection criterion:** Every combination of items was tested against three criterion scales (same-foundation alternative format, taboo-tradeoff questionnaire, and external validity scale), selecting 3-item aggregates that maximized combined validity rather than internal consistency alone [s:020] [s:021].
5. **Dual response formats:** Relevance items captured explicit theories about moral relevance; judgment items captured actual moral endorsement without requiring self-awareness of the underlying basis, reducing response-set variance [s:024].
6. **Comparative model fitting:** Structural equation models compared one-factor, two-factor, three-factor, and five-factor solutions; the five intercorrelated factors provided the best fit weighing both fit and parsimony, confirmed separately for relevance and judgments subscales [s:032] [s:033].
7. **External and incremental predictive validity:** The MFQ predicted foundation-relevant outcomes (empathy, psychopathy, social dominance orientation, group attitudes) and added average ΔR² = 8% beyond the Schwartz Values Scale, compared to only 2% for the Big Five [s:034] [s:039].
8. **Cross-cultural robustness:** The five-factor model fit reasonably or well across all 11 world regions tested (all εa < .06, all CFI > .7), supporting universality of the foundation structure [s:041].

## 5. Concrete Walkthrough / Core Equation

The key empirical claim is that same-foundation correlations between the two response formats (relevance and judgments) are substantially larger than different-foundation correlations, demonstrating convergent and discriminant validity [s:028]. The paper reports average same-foundation r = .48 and average different-foundation r = .14 [s:028]. We can verify this discriminant validity ratio as a deterministic algebraic identity: the ratio of average same-foundation to average different-foundation correlation quantifies how much more strongly two formats tap the same construct versus different constructs [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Reported average correlations from [s:028]
avg_same_foundation_r = 0.48
avg_different_foundation_r = 0.14

# Discriminant validity ratio: same-foundation / different-foundation
discriminant_ratio = avg_same_foundation_r / avg_different_foundation_r

# Expected ratio: 0.48 / 0.14 ≈ 3.428571...
expected_ratio = 0.48 / 0.14

# Verify the ratio matches the exact division of reported values
assert np.isclose(discriminant_ratio, expected_ratio, atol=1e-10), \
    f"Discriminant ratio mismatch: {discriminant_ratio} vs {expected_ratio}"

# Verify same-foundation correlations are strictly greater than different-foundation
assert avg_same_foundation_r > avg_different_foundation_r, \
    "Same-foundation r must exceed different-foundation r for discriminant validity"

# Verify the ratio exceeds 3 (strong discriminant validity threshold)
assert discriminant_ratio > 3.0, \
    f"Discriminant ratio {discriminant_ratio} too low"
```

## 6. Verification & Where It Breaks

The MFQ's validity was verified through multiple converging lines of evidence: internal consistency (alphas reported in Table 2), test-retest reliability over a mean interval of 37.4 days (Pearson r = .71 for Harm, .68 for Fairness, .69 for Ingroup, .71 for Authority, .82 for Purity, all p < .001), convergent/discriminant validity across response formats, external criterion validity against empathy, psychopathy, social dominance, and values scales, and incremental predictive validity beyond the Schwartz Values Scale [s:029] [s:028] [s:034] [s:039]. The five-factor structure replicated across 11 world regions, though the sample was disproportionately U.S. (80%), white (87%), male (63%), and educated [s:041] [s:040]. The scale's alphas were noted as "not as high as many other scales," reflecting the deliberate design choice to maximize conceptual breadth rather than internal consistency through item redundancy [s:027] [s:022]. The approach could break down if applied to populations for whom the five foundations do not map onto culturally salient moral dimensions, or if the web-based sampling (ProjectImplicit.org, YourMorals.org) introduces systematic selection bias that inflates cross-cultural generalizability beyond what the demographic skew supports [s:040].
