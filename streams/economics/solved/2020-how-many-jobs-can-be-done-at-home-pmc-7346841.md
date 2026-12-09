---
schema_version: '2.1'
id: PMC-7346841
kind: solved_problem
title: How many jobs can be done at home?
year: 2020
streams:
- economics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 09f2f5554172dc0a22633610389618bf5ca7ec3ca144ede3a1f2b75d4963e8ac
one_sentence_insight: 37% of US jobs can be done entirely from home, accounting for 46% of wages, with
  lower-income countries having far less remote-capable work.
the_trick: 'The authors exploit two pre-existing O*NET survey instruments—Work Context and Generalized
  Work Activities—that already describe physical and social characteristics of nearly 1,000 occupations,
  then apply a deterministic rule-based classifier: if any single condition (e.g., "performing general
  physical activities is very important") is flagged, the occupation is coded as unable to be done at
  home. This converts a fuzzy real-world question into a reproducible binary classification grounded in
  task-level descriptors rather than observed behavior.'
counterfactual: Without the O*NET task-level survey infrastructure, one would need to run new large-scale
  surveys or rely on ad-hoc expert judgment for each occupation, which is noisier and less reproducible
  than the deterministic algorithm. Existing offshorability indices also fail because they conflate geographic
  mobility with home feasibility.
enabling_conditions:
- O*NET database with hundreds of occupation-specific descriptors for nearly 1,000 occupations, each rated
  by a median of 25-26 respondents
- Pre-existing Work Context and Generalized Work Activities questionnaires capturing physical and social
  factors at the task level
- BLS Occupational Employment Statistics providing employment and wage data at the 6-digit SOC level for
  aggregation
- BLS-to-ILO SOC-to-ISCO crosswalk enabling cross-country extension to 85 other economies
problem_structure:
  objects: A set of approximately 1,000 occupations, each described by a vector of task-level physical
    and social characteristics from O*NET survey instruments, plus employment and wage weights from BLS
    data.
  unknown: A binary indicator per occupation (can or cannot be performed at home) and the aggregate employment-
    and wage-weighted share of work-from-home-feasible jobs across occupations, cities, industries, and
    countries.
  constraints: The classification must be deterministic and rule-based, grounded in pre-existing task
    descriptors rather than observed behavior. An occupation is excluded if ANY of eight Work Context
    conditions or ANY of eight Generalized Work Activities conditions is flagged as very important or
    meeting a threshold frequency. The measure is explicitly an upper bound—it captures only clear disqualifiers,
    not difficulties.
  objective: Produce a reproducible, occupation-level binary classification of work-from-home feasibility,
    then aggregate to employment and wage shares at multiple geographic and sectoral levels.
  regime: Cross-sectional labor-market analysis at the national level, extended to 85 countries via ISCO
    crosswalk; the regime spans economies from high-GDP to low-GDP with structurally different occupational
    compositions.
  invariants: The O*NET task descriptors are invariant to the pandemic—they describe inherent job characteristics,
    not observed behavior. The binary classification rule is deterministic and identical across all occupations
    and countries. Employment and wage weights are fixed at the 2018 BLS baseline.
failed_attempts:
- approach: Surveys of actual work-from-home arrangements (formal policies or recent behavior)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Surveys of actual remote-work arrangements captured only formal policies or recent behavior,
    not underlying task feasibility; less than 13% of US jobs had a formal work-from-home arrangement,
    yet twice that many workers often worked from home informally, and the median worker reported only
    6% of their job could feasibly be done from home, severely understating feasibility for entire occupations.
  span: s:030
- approach: Offshorability indices such as Blinder's
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Existing offshorability indices could not be repurposed because the feasibility of working
    from home is conceptually distinct from offshorability—for instance, textile manufacturing is offshorable
    but not home-performable, so the two constructs are confounded and cannot substitute for one another.
  span: s:029
- approach: Ad-hoc expert judgment or new large-scale surveys per occupation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Without pre-existing task-level survey infrastructure, classifying all occupations would
    require new large-scale surveys or ad-hoc expert judgment, which is noisier and less reproducible
    than the O*NET-derived deterministic algorithm, and no existing dataset provided a systematic occupation-by-occupation
    classification grounded in physical and social requirements.
  span: s:011
operator_interface:
  requires:
  - A pre-existing structured descriptor database that characterizes each element of a partitioned set
    along multiple independent dimensions
  - A set of exclusion rules expressible as deterministic boolean predicates on those descriptors
  - A crosswalk or mapping from the descriptor taxonomy to the target aggregation taxonomy
  produces:
  - A binary feasibility classification for each element of the set
  - Employment-weighted (or value-weighted) aggregate shares at arbitrary grouping levels
  - An upper-bound estimate whose tightness depends on the restrictiveness of exclusion rules
  conflicts_with:
  - When the target concept is NOT a necessary-condition filter but a sufficiency or optimization criterion
  - When the descriptor database does not partition the element space cleanly (overlapping or missing
    descriptors)
  - When the aggregation target requires continuous rather than binary classification
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: deterministic_exclusion_filter_on_pre_existing_descriptor_database
  abstract_form: 'Apply a set of deterministic boolean exclusion predicates to a pre-existing multi-dimensional
    descriptor database to produce a binary feasibility classification, then aggregate via weighted sums
    over a partitioned element set.

    '
  before_state: 'A partitioned set of elements (occupations, tasks, processes) for which a pre-existing
    structured database records values along multiple independent dimensions, but no direct measurement
    of a specific binary feasibility property exists.

    '
  obstacle: 'The target binary property cannot be measured directly at scale; existing proxy measures
    conflate the target with a related but distinct concept; ad-hoc expert judgment is noisy and non-reproducible
    across the full element set.

    '
  transformation: 'For each element, evaluate a conjunction of boolean exclusion predicates (each predicate
    tests whether any single descriptor dimension exceeds a threshold). If any predicate fires, the element
    is classified infeasible; otherwise feasible. Aggregate by computing employment-weighted (or value-weighted)
    sums of the binary indicator across elements, then map to arbitrary grouping levels via a crosswalk.

    '
  invariant_exploited: 'The pre-existing descriptor database already encodes the necessary-condition structure
    of the target property: if a necessary condition for feasibility is violated, the element is infeasible
    regardless of all other dimensions. This monotone exclusion structure allows a simple OR-of-ANDs rule
    to replace a full multivariate model.

    '
  cost_paid: 'The classification is an upper bound (necessary conditions only, not sufficient conditions),
    so it overestimates feasibility. The crosswalk to other taxonomies assumes semantic equivalence of
    categories across systems. The binary threshold on each descriptor dimension is a design choice validated
    only against noisy manual coding (~85% agreement).

    '
  preconditions:
  - A pre-existing structured descriptor database covering nearly all elements of the target set with
    multiple independent dimensions
  - The target feasibility property admits a necessary-condition characterization expressible as boolean
    exclusion rules on those dimensions
  - A crosswalk exists (or can be constructed) between the descriptor taxonomy and the target aggregation
    taxonomy
  failure_modes:
  - When the target property requires modeling complementarities or interactions between elements, the
    independent per-element binary classification fails
  - When the descriptor database has systematic bias (e.g., US-centric descriptions applied cross-nationally),
    the crosswalk introduces uncontrolled error
  - When the exclusion rules are too permissive (missing necessary conditions), the upper bound becomes
    uninformative; when too restrictive, it collapses to near-zero
  - When the target concept is continuous or probabilistic rather than binary, the hard threshold loses
    information
sources:
- id: PMC-7346841
  title: How many jobs can be done at home?
  url: https://doi.org/10.1016/j.jpubeco.2020.104235
solves:
- P-how-many-jobs-can-be-done-at-home
uses:
- pre-existing-task-level-descriptor-database
- deterministic-rule-based-binary-classifier
- employment-weighted-aggregation
breaks_obstacle:
- no-direct-measurement-of-task-feasibility
- existing-proxy-measures-conflate-distinct-concepts
- ad-hoc-expert-judgment-not-reproducible-at-scale
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 58c0d16aeff6
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 58.81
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
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** 37% of US jobs can be performed entirely at home, these jobs account for 46% of all US wages, and lower-income economies worldwide have a substantially lower share of work-from-home-feasible jobs [s:001].
- **The Trick:** Rather than surveying actual remote-work behavior, the authors exploit two large O\*NET survey instruments (Work Context and Generalized Work Activities) that already describe the physical and social characteristics of nearly 1,000 occupations, then apply a deterministic rule-based classifier: if any single condition (e.g., "performing general physical activities is very important") is flagged, the occupation is coded as unable to be done at home [s:006] [s:008] [s:009].
- **Counterfactual:** Without this pre-existing task-level survey infrastructure, one would have needed to run new large-scale surveys or rely on ad-hoc expert judgment for each occupation; the authors' manual coding exercise found that two researchers' assessments agreed in about 85% of cases, with disagreements rarely greater than 0.5, and the manual scores were highly correlated with the O\*NET-derived classification [s:011].

## 1. What Was the Problem?

Evaluating the economic impact of social-distancing measures during the onset of the pandemic required answering a fundamental question about the modern economy: how many jobs can actually be performed at home? [s:001] This was not merely an academic curiosity—policymakers needed to identify which sectors could safely operate without spreading the virus, which workers faced greater economic and health risks, and how the capacity for remote work varied across cities, industries, and countries [s:004]. The problem was complicated by the fact that "work from home" feasibility is distinct from "offshorability" or past remote-work arrangements; for example, textile manufacturing jobs are offshorable but cannot be performed at home using current production technologies [s:029]. The authors needed a systematic, reproducible classification of all occupations—not just a survey of who happened to be working from home during the crisis [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior measures of remote-work feasibility suffered from key limitations. First, surveys of actual work-from-home arrangements captured only formal policies or recent behavior, not underlying task feasibility: less than 13% of full- and part-time US jobs had a formal "work-from-home" arrangement, yet twice that amount of workers often worked from home informally [s:030]. Second, the "median worker reports that only 6 percent of their job could be feasibly done from home," which understates the feasibility for entire occupations in computer, mathematical, and business/financial fields [s:030]. Third, existing offshorability indices like Blinder's could not be repurposed because the feasibility of working from home is conceptually distinct from offshorability—for instance, textile manufacturing is offshorable but not home-performable [s:029]. The authors turned to O\*NET survey data as a systematic task-level source, noting that related work also used O\*NET data to construct measures of which occupations cannot be done at home or will be affected by social distancing [s:006] [s:032].

## 3. What Solution Worked

The authors constructed a deterministic, rule-based classifier using two O\*NET survey instruments: the Work Context Questionnaire (capturing physical and social factors) and the Generalized Work Activities Questionnaire (capturing general job behaviors) [s:006]. An occupation is coded as unable to be performed at home if any of eight Work Context conditions or any of eight Generalized Work Activities conditions are flagged as "very important" or meeting a threshold frequency [s:008] [s:009]. This binary classification is then merged with BLS employment and wage data at the 6-digit SOC level to produce aggregate shares for occupations, cities, industries, and—via a SOC-to-ISCO crosswalk—85 other countries [s:005] [s:025]. The result is an upper-bound estimate: 37% of US jobs can plausibly be performed at home, accounting for 46% of all US wages [s:012] [s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Source task descriptors.** The O\*NET database contains hundreds of occupation-specific descriptors for almost 1,000 occupations, with a median of 26 respondents per Work Context question and 25 per Generalized Work Activities question [s:006].
2. **Apply exclusion rules.** If any of eight Work Context conditions (e.g., "performing general physical activities is very important," "operating vehicles/mechanized devices is very important") or Generalized Work Activities conditions are flagged, the occupation is coded as unable to be done at home [s:008] [s:009].
3. **Identify binding constraints.** "Majority of time walking or running" and "majority of time wearing protective or safety equipment" are the two conditions that are satisfied most frequently; "performing for or working directly with the public" is the sole condition most commonly responsible for exclusion, accounting for 0.086 of employment on its own [s:010] [s:036].
4. **Validate against manual coding.** Two researchers manually assigned 0, 0.5, or 1 to each 5-digit SOC code; their assessments agreed in about 85% of cases and were highly correlated with the O\*NET-derived classification, though the manual approach assigned slightly fewer occupations as work-from-home-capable [s:011].
5. **Aggregate to employment shares.** Merging the binary classification with BLS 2018 Occupational Employment Statistics yields 37% of US jobs performable at home, with large variation: Computer and Mathematical Occupations at 1.00, Production Occupations at 0.01 [s:012] [s:013].
6. **Extend cross-country.** Mapping 6-digit SOCs to 2-digit ISCO codes using a BLS crosswalk and country-specific ILO employment weights reveals a clear positive relationship between GDP per capita and the share of jobs that can be done at home [s:025] [s:028].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified toy example with three occupations and their employment weights to verify the core aggregation identity: the total share of jobs that can be done at home equals the sum of employment-weighted indicators for work-from-home-feasible occupations divided by total employment [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Three toy occupations: (1=can work from home, 0=cannot)
# Occupation A: Computer Programmer (feasible)
# Occupation B: Construction Worker (not feasible)
# Occupation C: Teacher (feasible)
feasible = np.array([1, 0, 1])

# Employment counts (in thousands) from a hypothetical labor market
employment = np.array([50, 30, 20])

# Core identity: share of jobs that can be done at home
total_employment = employment.sum()
share_at_home = (feasible * employment).sum() / total_employment

# Verify: (1*50 + 0*30 + 1*20) / (50+30+20) = 70/100 = 0.70
assert total_employment == 100
assert share_at_home == 0.70

# Wage-weighted variant: share of wages paid to work-from-home jobs
median_wages = np.array([80, 25, 45])  # hourly wages in dollars
wage_weighted_share = (feasible * employment * median_wages).sum() / (employment * median_wages).sum()

# Verify: (1*50*80 + 0*30*25 + 1*20*45) / (50*80 + 30*25 + 20*45)
# = (4000 + 0 + 900) / (4000 + 750 + 900) = 4900 / 5650 ≈ 0.8673
assert abs(wage_weighted_share - 4900 / 5650) < 1e-10
```

The unweighted share is 70%, but the wage-weighted share rises to approximately 86.7%, illustrating the paper's finding that work-from-home-feasible jobs typically pay more, so their share of total wages (46% in the full US data) exceeds their share of employment (37%) [s:017] [d:toy_check].

## 6. Verification & Where It Breaks

The authors validated their O\*NET-derived classification against manual expert coding, finding approximately 85% agreement, though notable disagreements exist—for example, the algorithm classifies Preschool and Kindergarten Teachers as fully work-from-home-capable (1.00) while manual coders assign 0.00, and Librarians and Photographers show similar divergence [s:011] [s:039]. The measure is explicitly an upper bound: it uses job characteristics that clearly rule out working from home but neglects characteristics that would merely make it difficult, and it greatly exceeds the share of jobs actually performed entirely at home in recent years—less than a quarter of full-time US workers worked at all from home on an average day according to the 2018 American Time Use Survey [s:012]. The cross-country extension relies on mapping US-based O\*NET task descriptions to ISCO codes, which assumes the nature of an occupation is similar across economies with different income levels—a caveat the authors acknowledge [s:028]. Finally, the measure cannot straightforwardly estimate output under stay-at-home policies because individual productivity may differ at home and there are likely important complementarities between jobs that can and cannot be performed remotely [s:034].
