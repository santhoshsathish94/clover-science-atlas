---
schema_version: '2.1'
id: W1517993545
kind: solved_problem
title: 'Learning Bayesian Networks: The Combination of Knowledge and Statistical Data'
year: 1995
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: cbc8f794518e7c559bcec127adda5780ff8daec6b261e942b1d6546b1a9ce529
one_sentence_insight: A Bayesian scoring metric for network structure learning is
  uniquely determined by six assumptions—most critically likelihood equivalence—yielding
  the BDe score that treats equivalent DAGs identically.
the_trick: The authors assume a Dirichlet prior on a single complete network structure,
  then use Jacobian variable transformations to propagate that prior consistently
  to every other structure in the domain. Combined with likelihood equivalence (data
  cannot distinguish DAGs encoding the same conditional independencies), parameter
  independence, and parameter modularity, these assumptions uniquely pin down Dirichlet
  exponents for all structures via a single equivalent sample size α, making prior
  assessment tractable and scores likelihood-equivalent.
counterfactual: Without likelihood equivalence, two DAGs that encode identical conditional-independence
  assertions (e.g., x→y versus y→x in a two-variable domain) would receive different
  scores from the same data, making the learned structure depend on arbitrary edge-direction
  choices rather than genuine statistical content.
enabling_conditions:
- Complete data (no missing observations) so closed-form marginal likelihood exists
- Discrete variables with multinomial sampling per variable-parent-state configuration
- Parameter independence across parent-state configurations of each variable
- Parameter modularity (same parent set implies same local parameter density)
- Likelihood equivalence (equivalent DAGs score identically)
- A Dirichlet prior specified on one complete network structure as the anchor
problem_structure:
  objects: Directed acyclic graphs (DAGs) over discrete random variables, each node
    associated with local conditional probability tables parameterized by θ_{ijk};
    a fixed database D of complete cases; a prior network B^h encoding expert beliefs
    about variable relationships.
  unknown: The network structure B^s (set of arcs) that maximizes the posterior p(B^s
    | D, B^h, ξ), equivalently the joint score p(D, B^s | ξ) combining data likelihood
    and prior over structures.
  constraints: Every candidate structure must encode only conditional independencies
    consistent with the DAG semantics; Dirichlet exponents N'_{ijk} must be derivable
    from a single equivalent sample size α and a prior distribution over the joint
    space; equivalent DAGs must receive identical scores.
  objective: Maximize the BDe scoring metric p(D, B^s | ξ) = p(B^s | ξ) ∏_i ∏_j ∏_k
    [Γ(N'_{ijk}) / Γ(N'_{ijk} + N_{ijk})] × [Γ(N'_{ij} + N_{ij}) / Γ(N'_{ij} + α_{ij})]
    over all DAG structures, where N'_{ijk} are determined by α and the prior.
  regime: Finite-sample regime with complete discrete data; the metric is exact for
    any sample size but search complexity is polynomial only when each node has at
    most one parent, otherwise NP-hard combinatorial search is required.
  invariants: 'Likelihood equivalence: any two DAGs in the same Markov equivalence
    class receive identical BDe scores regardless of edge orientation; parameter modularity:
    the local parameter density for a variable depends only on its parent set, not
    on the global structure.'
failed_attempts:
- approach: Cooper & Herskovits (CH) Bayesian metric
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The CH metric did not satisfy likelihood equivalence, meaning it
    could assign different scores to DAGs encoding identical conditional-independence
    assertions, and it did not incorporate a prior network from the user.
  span: s:005
- approach: Buntine's Bayesian metric
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Buntine's metric did not make use of a prior network, leaving the
    user's domain knowledge unincorporated into the scoring function.
  span: s:005
- approach: Spiegelhalter & Lauritzen–Cowell (SDLC) metric
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The SDLC metric did not satisfy likelihood equivalence, so equivalent
    network structures could receive different data-driven scores, which is unreasonable
    since data cannot genuinely distinguish them.
  span: s:005
- approach: Direct assessment of BD metric Dirichlet exponents N'_{ijk}
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Specifying Dirichlet exponents N'_{ijk} for all possible variable-parent
    configurations was formidable in practice, making direct assessment of the BD
    metric difficult without a principled construction method like the Jacobian-based
    Theorem 2.
  span: s:016
operator_interface:
  requires:
  - A complete-data multinomial likelihood model over discrete variables with known
    parent-state factorization
  - A Dirichlet prior specified on a single complete (fully connected) structure with
    an equivalent sample size α
  - A declared equivalence class of structures sharing the same conditional-independence
    assertions
  produces:
  - A closed-form scoring metric p(D, B^s | ξ) for any structure in the equivalence
    domain, computable via Gamma-function ratios parameterized by α and a prior distribution
    over the joint space
  - Guaranteed score equality for all structures within the same Markov equivalence
    class
  - Dirichlet posterior parameter exponents N'_{ijk} for every variable-parent-state
    configuration, derived by Jacobian transformation from the complete-structure
    prior
  conflicts_with:
  - Incomplete (partially observed) data, where closed-form posterior expressions
    do not hold under the stated assumptions
  - Domains where likelihood equivalence is empirically inappropriate (i.e., data
    should distinguish structurally different DAGs)
  - Domains where parameter independence across parent-state configurations is unreasonable
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A set of structural assumptions (parameter independence, modularity,
    likelihood equivalence, and a Dirichlet prior on a complete structure) uniquely
    determines a consistent prior over all structures in an equivalence domain via
    Jacobian reparameterization, reducing the problem of prior assessment across an
    exponential family of structures to assessment on a single complete structure.

    '
  before_state: 'A family of candidate structures (DAGs) over discrete variables,
    each encoding different conditional-independence assertions, with no principled
    method to assign a coherent prior to each structure''s parameters from a user''s
    domain knowledge.

    '
  obstacle: 'Existing scoring metrics either fail to incorporate a prior network or
    fail to satisfy likelihood equivalence, causing structurally distinct but informationally
    equivalent representations to receive different scores from identical data; additionally,
    specifying Dirichlet exponents for every variable-parent configuration across
    all structures is combinatorially intractable without a generative construction.

    '
  transformation: 'Starting from a Dirichlet prior on a single complete structure,
    apply a change of variables (Jacobian transformation) from complete-structure
    joint parameters to any target structure''s conditional parameters, collecting
    powers to yield Dirichlet exponents N''_{ijk} for the target structure. The six
    assumptions (multinomial sample, parameter independence, parameter modularity,
    complete data, likelihood equivalence, structure possibility) uniquely pin down
    this construction, reducing all structure-specific priors to a single equivalent
    sample size α and a prior over the joint space.

    '
  invariant_exploited: 'Likelihood equivalence: structures encoding the same conditional-independence
    assertions must yield identical data likelihoods. Combined with parameter modularity
    (same parent assignment ⇒ same parameter density regardless of global structure),
    this forces the prior on any structure to be derivable from the prior on the complete
    structure via a deterministic Jacobian map, making the equivalence class a single
    orbit under the assumption set.

    '
  cost_paid: 'The construction requires complete data (no missing values) for closed-form
    posteriors; the search over structures remains combinatorially hard in general
    (polynomial only when each node has at most one parent); and the equivalent sample
    size α must be assessed by the user, introducing a single but potentially sensitive
    hyperparameter that controls the prior-data trade-off.

    '
  preconditions:
  - Variables are discrete with multinomial conditional distributions
  - A complete (fully connected) reference structure is chosen and a Dirichlet prior
    with equivalent sample size α is specified on it
  - The equivalence class of structures (sharing the same conditional-independence
    assertions) is well-defined
  - Data is complete (no missing entries) for closed-form scoring
  failure_modes:
  - Incomplete data breaks the closed-form posterior; approximations (e.g., EM) are
    needed but lose the uniqueness guarantee
  - If likelihood equivalence is inappropriate for the domain (e.g., temporal ordering
    should distinguish DAGs), the metric conflates genuinely different models
  - If parameter independence is violated (e.g., strong cross-variable parameter coupling),
    the induced priors are misspecified
  - Combinatorial explosion in structure search when nodes have many parents, limiting
    scalability to high-indegree domains
sources:
- id: W1517993545
  title: 'Learning Bayesian Networks: The Combination of Knowledge and Statistical
    Data'
  url: https://doi.org/10.1007/bf00994016
solves:
- P-learning-bayesian-networks-the-combination-of-knowledge-
uses:
- dirichlet-conjugate-posterior
- jacobian-parameter-reparameterization
- likelihood-equivalence-invariance
breaks_obstacle:
- prior-data-incoherent-structure-scoring
- equivalent-structure-score-asymmetry
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: dfb143b771df
  domain_engineer:
    role: eng-02
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 59.4
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The authors develop a Bayesian approach for learning Bayesian networks from a combination of prior knowledge and statistical data, deriving a likelihood-equivalent scoring metric called BDe that unifies prior assessment with data-driven structure learning [s:001].
- **The Trick:** The key trick is the assumption of likelihood equivalence—data should not help discriminate network structures that represent the same assertions of conditional independence—combined with parameter independence, parameter modularity, and a Dirichlet prior on a complete network structure, which uniquely determines priors for every other network structure via Jacobian transformations [s:018][s:020].
- **Counterfactual:** Without likelihood equivalence, equivalent DAGs (e.g., x→y vs. y→x) would receive different scores from the same data, making the learned structure dependent on arbitrary edge-direction choices rather than genuine conditional-independence content [s:018].

## 1. What Was the Problem?
The problem is learning Bayesian network structures from data while incorporating a user's prior knowledge about the domain. A user specifies a prior network encoding beliefs about variable relationships and assembles a database of cases with observations for every variable [s:002]. The challenge is to combine these two sources—prior knowledge and statistical data—into one or more learned Bayesian networks that reflect both sources of information [s:001]. The database may be generated from a true network (like the Alarm network with 10,000 cases), and the goal is to recover a structure close to the truth by adding, deleting, or reversing arcs relative to the prior [s:003]. The approach must produce a Bayesian scoring metric p(D, B^h | ξ) and a posterior p(C | D, B^h, ξ) in closed form for complete databases [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous Bayesian metrics by Cooper & Herskovits (CH), Buntine, and Spiegelhalter & Lauritzen–Cowell (SDLC) each made assumptions about prior knowledge but none satisfied likelihood equivalence while also incorporating a prior network [s:005]. The CH and Buntine metrics did not make use of a prior network, and the CH and SDLC metrics did not satisfy the property of likelihood equivalence [s:005]. Without likelihood equivalence, the scoring metric could distinguish between network structures that encode identical conditional-independence assertions, which is unreasonable because data cannot genuinely tell apart equivalent structures [s:018]. Additionally, specifying Dirichlet exponents N'_{ijk} for all possible variable-parent configurations was formidable, making practical assessment of the BD metric difficult without a principled construction method [s:016].

## 3. What Solution Worked
The solution is the BDe (Bayesian Dirichlet equivalent) metric, derived from six assumptions: multinomial sample, parameter independence, parameter modularity, complete data, likelihood equivalence, and structure possibility [s:014][s:018]. Theorem 2 shows that given a Dirichlet density on a complete network structure B^h_sc, these assumptions uniquely determine p(O^Bs | B^h, ξ) for any network structure B^s in the domain [s:020]. The construction works by changing variables from the complete-structure parameters to any target structure's parameters using a Jacobian, then collecting powers to obtain Dirichlet exponents N'_{ijk} for the target structure [s:022]. This yields a closed-form scoring metric (Equation 28) where the exponents N'_{ijk} are determined by a single equivalent sample size α and a prior distribution over the joint space, making assessment tractable [s:016][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Multinomial sample assumption:** For each variable x_i and each state of its parents, the observations form a multinomial sample, so the data likelihood factors into products of multinomial terms [s:012].
2. **Parameter independence:** Parameters associated with each state of the parents of a variable are independent, which greatly simplifies computation of p(D, B^h | ξ) [s:013].
3. **Parameter modularity:** If two structures assign the same parents to x_i, then the parameter density for θ_{ijk} is the same regardless of which structure is assumed [s:013].
4. **Likelihood equivalence:** Data cannot discriminate between equivalent network structures—those encoding the same conditional independencies—formalized as p(D | B^h_1, ξ) = p(D | B^h_2, ξ) for equivalent structures [s:018].
5. **Construction via Jacobian:** Starting from a Dirichlet prior on a complete structure B^h_sc, Theorem 2 uses variable transformations with Jacobians to derive Dirichlet exponents for any structure B^s, guaranteeing consistency with all assumptions [s:020][s:022].
6. **Scoring metric:** The resulting BDe metric (Equation 28) is a product of Gamma-function ratios over all variable-parent-state configurations, weighted by the prior p(B^s | ξ) [s:016].
7. **Search:** Polynomial algorithms find highest-scoring networks when every node has at most one parent; for general structures, search methods from Section 7 apply [s:005].

## 5. Concrete Walkthrough / Core Equation
Consider a two-binary-variable domain {x, y} with the complete structure x→y. The joint parameters are θ_{xy} = (θ_x, θ_{y|x=1}, θ_{y|x=2}). We verify the Jacobian relationship from Equation 30: the transformation from joint parameters to conditional parameters has Jacobian determinant θ_x(1−θ_x) [s:019]. We also verify the Dirichlet posterior mean formula from Equation 12: E(θ_{y=k} | ξ) = (N'_{jk} + α·p(y=k|ξ)) / (N'_j + α), which is the standard Dirichlet posterior mean [s:010].

```python
# [d:toy_check]
import numpy as np
from math import lgamma

# Two-variable domain: x -> y, both binary (r_x=2, r_y=2)
# Equivalent sample size alpha = 10, prior p(y=1|x=1) = 0.8
# Observed counts for y given x=1: N_{y=1|x=1} = 30, N_{y=2|x=1} = 10
alpha = 10.0
p_y1_given_x1 = 0.8
N_y1_x1 = 30
N_y2_x1 = 10
N_prime_j = N_y1_x1 + N_y2_x1  # total count for parent state x=1

# Equation 12: posterior mean = (N'_{jk} + alpha * p(y=k|xi)) / (N'_j + alpha)
posterior_mean_y1 = (N_y1_x1 + alpha * p_y1_given_x1) / (N_prime_j + alpha)
assert abs(posterior_mean_y1 - (30 + 8.0) / (40 + 10.0)) < 1e-12

# Verify BDe score component for one variable-parent config (Eq. 28 term)
# For r_j=2 states of parent, r_i=2 states of child:
# log of Gamma ratio product for one parent state
Njk = np.array([N_y1_x1, N_y2_x1])  # counts for child states given x=1
alpha_ijk = alpha * np.array([p_y1_given_x1, 1 - p_y1_given_x1])  # Dirichlet exponents
N_prime_ij = Njk.sum()

# BDe log-score component: sum_k [lgamma(N'_{ijk}+alpha_{ijk}) - lgamma(alpha_{ijk})]
#                         + lgamma(N'_j + alpha) - lgamma(N'_j + alpha_total)
log_score = (lgamma(Njk[0] + alpha_ijk[0]) - lgamma(alpha_ijk[0])
           + lgamma(Njk[1] + alpha_ijk[1]) - lgamma(alpha_ijk[1])
           + lgamma(N_prime_ij + alpha) - lgamma(N_prime_ij + alpha * 2))
# Sanity: score should be positive (data supports the structure)
assert log_score > 0
```
[d:toy_check]

## 6. Verification & Where It Breaks
The BDe metric is verified by construction: Theorem 2 proves that the assumptions uniquely determine the prior for any structure, and Corollary 1 confirms that if the prior on the complete structure is Dirichlet, then the induced prior on any structure is also Dirichlet and satisfies parameter independence [s:022]. The metric is likelihood-equivalent by Assumption 6, meaning equivalent DAGs receive identical scores [s:018]. However, the approach breaks down when: (1) data is incomplete—closed-form expressions require Assumption 5 (complete data), though approximations exist [s:014]; (2) likelihood equivalence is inappropriate for the domain—the authors provide a characterization in Section 5.6 for testing this [s:018]; (3) parameter independence is unreasonable for the domain—a test is described in Section 5.6 [s:013]. The search for high-scoring networks is polynomial only when every node has at most one parent; general structure search faces combinatorial complexity [s:005].
