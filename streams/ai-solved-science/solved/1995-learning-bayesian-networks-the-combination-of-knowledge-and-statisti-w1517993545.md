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
one_sentence_insight: A Bayesian scoring metric for network structure learning can correctly combine a
  user's prior network with complete statistical data by enforcing likelihood equivalence and parameter
  modularity.
the_trick: The key mechanism is imposing likelihood equivalence so that any two network structures encoding
  the same conditional-independence assertions receive identical data scores, combined with parameter
  independence and parameter modularity to decompose the joint probability into tractable local factors.
  These assumptions, together with Dirichlet priors, uniquely determine the BDe metric in closed form,
  allowing exact scoring of candidate structures without enumerating all parameter values.
counterfactual: Without likelihood equivalence, two structures representing the same probabilistic content
  would receive different scores purely because of arc orientation, causing the learner to reward accidental
  graph geometry rather than genuine independence claims. Without parameter modularity, local parameter
  densities would not transfer consistently across structures, making cross-structure comparison impossible.
enabling_conditions:
- Complete data (every variable observed in every case)
- Multinomial sampling model for each variable given its parent configuration
- Parameter independence across local parameter sets
- Parameter modularity (same parents imply same local parameter density)
- Likelihood equivalence (equivalent structures score identically)
- Dirichlet prior on the complete structure
problem_structure:
  objects: Directed acyclic graphs (Bayesian network structures) over a fixed set of discrete variables,
    complete case databases, Dirichlet prior distributions over local conditional parameter tables, and
    a user-supplied prior network encoding domain beliefs.
  unknown: The network structure (or set of high-probability structures) that maximizes the relative posterior
    probability given the prior network and observed data.
  constraints: Structures must be acyclic; equivalent structures (related by arc reversals preserving
    independence) must receive equal scores; local parameter densities must satisfy parameter independence
    and modularity; data must be complete for every variable in the prior network.
  objective: Maximize the relative posterior probability P(structure | data, prior network) over the space
    of candidate DAG structures, using a closed-form scoring metric (BDe) that decomposes into local Dirichlet-exponent
    terms.
  regime: Finite-sample regime with complete data; the metric is exact in closed form for any sample size,
    though structure search becomes combinatorial as variable count grows (polynomial only when each node
    has at most one parent).
  invariants: Likelihood equivalence class — the set of conditional-independence assertions encoded by
    a structure — is invariant under allowed arc reversals and must map to a single score value.
failed_attempts:
- approach: CH (Cooper-Herskovits) metric
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The CH metric did not satisfy likelihood equivalence, so two structures encoding identical
    conditional-independence assertions could receive different scores, and it did not incorporate a user-supplied
    prior network.
  span: s:005
- approach: Buntine metric
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The Buntine metric did not use a prior network, so it could not combine domain knowledge
    with statistical data as required by the learning task.
  span: s:005
- approach: SDLC (Spirtes, Glymour, Scheines) constraint-based method
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: SDLC did not satisfy likelihood equivalence, meaning equivalent structures representing
    the same independence claims could be scored differently, conflating graph orientation with genuine
    probabilistic content.
  span: s:005
operator_interface:
  requires:
  - A prior graphical structure over the same variable set as the data
  - Complete observed cases for every variable in the prior structure
  - Discrete (or discretizable) variables admitting a multinomial local likelihood
  - A user-supplied equivalent sample size α controlling prior strength
  produces:
  - A scoring function P(structure | data, prior) that is invariant over Markov-equivalent structures
  - Closed-form local Dirichlet predictive probabilities for each parent-state configuration
  - A ranked set of candidate structures ordered by posterior score
  conflicts_with:
  - Incomplete (missing-value) data without approximation, since closed-form derivation assumes complete
    cases
  - Continuous variables without discretization, since the multinomial local likelihood does not apply
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A scoring operator that unifies a user-supplied prior structural hypothesis with observed
    complete data into a single posterior score over candidate structures, by imposing four axioms (parameter
    independence, parameter modularity, likelihood equivalence, and a conjugate prior) that uniquely determine
    local parameter densities and yield a closed-form metric invariant over equivalence classes of structures.

    '
  before_state: 'A prior structural hypothesis (a directed acyclic graph over a shared variable set) and
    a database of complete observed cases, with no principled way to combine the two sources of information
    into a single ranking of alternative structures.

    '
  obstacle: 'Existing scoring metrics either ignore the prior structure entirely or fail to satisfy likelihood
    equivalence, causing structurally distinct but semantically equivalent graphs (those encoding identical
    conditional-independence assertions) to receive different scores, thereby rewarding arbitrary arc
    orientation rather than genuine probabilistic content.

    '
  transformation: 'Impose parameter independence (joint parameter density factorizes across local parameter
    sets), parameter modularity (same parent set implies same local density), and likelihood equivalence
    (equivalent structures receive equal data likelihood). Show that these three axioms together with
    a Dirichlet prior on the complete structure uniquely determine the local Dirichlet exponents, yielding
    a closed-form score P(data | structure) = ∏_i ∏_j [Γ(α_ij) / Γ(α_ij + N_ij)] ∏_k [Γ(N_ijk + α_ijk)
    / Γ(α_ijk)], where α_ijk = α · p(x_k | parent-state j) encodes the prior and α is the equivalent sample
    size.

    '
  invariant_exploited: 'Likelihood equivalence: the data likelihood is invariant under arc reversals that
    preserve the set of conditional-independence assertions (d-separation equivalences). This is the graphical-model
    analogue of a gauge symmetry — structures related by allowed reversals are in the same equivalence
    class and must receive the same score.

    '
  cost_paid: '(1) The derivation requires complete data; missing values break the closed-form and require
    approximation (e.g., EM or sampling). (2) The search over structures is NP-hard in general; polynomial
    algorithms exist only when each node has at most one parent. (3) The equivalent sample size α is a
    user-chosen hyperparameter that controls the prior-data trade-off and must be set or learned externally.

    '
  preconditions:
  - Variables are discrete or have been discretized to admit a multinomial local likelihood
  - The database contains complete observations for every variable in the prior structure
  - A prior directed acyclic graph over the same variable set is available
  - The user specifies an equivalent sample size α (or it is set by convention)
  failure_modes:
  - Incomplete data invalidates the closed-form score; naive deletion of incomplete cases introduces bias
  - Continuous variables without discretization violate the multinomial local likelihood assumption
  - Very large parent sets cause exponential blow-up in the number of local Dirichlet cells, making the
    score computationally intractable
  - Poor variable ordering in the search space can prevent discovery of many conditional independencies
    even when the score is correct
sources:
- id: W1517993545
  title: 'Learning Bayesian Networks: The Combination of Knowledge and Statistical Data'
  url: https://doi.org/10.1007/bf00994016
solves:
- P-learning-bayesian-networks-the-combination-of-knowledge-
uses:
- dirichlet_conjugate_prior_decomposition
- likelihood_equivalence_score_invariance
- modular_local_parameter_assignment
breaks_obstacle:
- equivalent_structures_scored_unequally
- prior_knowledge_incompatible_with_statistical_score
depends_on: []
combines_with:
- W2577537660
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 53.13
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-13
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The paper shows that Bayesian network structure learning can combine a user’s prior network with complete statistical data by searching for network structures with high relative posterior probability under a carefully designed Bayesian scoring metric [s:004].
- **The Trick:** The key move is to impose likelihood equivalence, so data cannot distinguish network structures that encode the same conditional-independence assertions, and then use parameter independence, parameter modularity, and Dirichlet priors to derive the BDe metric [s:005][s:018][s:020].
- **Counterfactual:** Without likelihood equivalence, equivalent structures could receive different scores even though they represent the same conditional-independence claims, so the score would reward accidental graph orientation rather than the same probabilistic content [s:007][s:018].

## 1. What Was the Problem?
The problem was to learn a Bayesian network from both prior knowledge and statistical data, not from data alone [s:002]. The user supplies a prior network expressing beliefs about the domain, plus a database of cases containing observations for every variable in that prior network [s:002]. The learning method must then produce one or more new Bayesian networks that reflect both sources of information [s:002]. In the paper’s illustration, a prior network is combined with a 10,000-case database generated from the Alarm network, and the learned network is compared to the Alarm structure by added, deleted, or reversed arcs [s:003]. The task is therefore not merely curve fitting; it is structure inference under prior beliefs and observed cases [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was that a Bayesian score had to respect both the data and the user’s prior network [s:005]. Existing metrics such as CH and Buntine did not use a prior network, while CH and SDLC did not satisfy likelihood equivalence [s:005]. Likelihood equivalence matters because two different network structures can encode the same assertions of conditional independence [s:007]. The paper’s equivalence theorem says that two structures are equivalent exactly when one can be transformed into the other through a sequence of allowed arc reversals that preserve acyclicity and end in the same structure [s:007]. Without this property, a scoring metric could prefer one graph orientation over another even when both represent the same independence claims [s:018].

## 3. What Solution Worked
The solution was a Bayesian scoring metric built from a prior network, complete data, and a set of assumptions [s:005]. The assumptions include the multinomial-sample assumption, parameter independence, parameter modularity, complete data, and likelihood equivalence [s:012][s:013][s:014][s:018]. The paper derives closed-form expressions for the joint probability of data and structure, and for predictive probability over a new case [s:005][s:015]. The resulting BDe metric uses Dirichlet exponents together with the prior probability of each network structure [s:016]. The paper also gives polynomial algorithms for finding highest-scoring networks when every node has at most one parent [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The user supplies a prior network and confidence in that network, then supplies complete cases for every variable in the prior network [s:002].  
2. The learning task is framed as searching for network-structure hypotheses with high relative posterior probability [s:004].  
3. The data model assumes that, for each variable and each parent-state configuration, the observations form a multinomial sample [s:012].  
4. Parameter independence lets the joint parameter density decompose across local parameter sets, which simplifies computation of the data-and-structure probability [s:013][s:014].  
5. Parameter modularity says that if two structures give a variable the same parents, the associated parameter density is the same [s:013].  
6. Likelihood equivalence says data should not discriminate between equivalent structures representing the same conditional-independence assertions [s:018].  
7. The paper shows that parameter independence, parameter modularity, likelihood equivalence, and structure possibility uniquely determine local parameter densities from a complete-structure prior [s:020].  
8. A Dirichlet prior on the complete structure yields Dirichlet local priors that satisfy parameter independence [s:022].  
9. The BDe metric then combines Dirichlet exponents with the prior probability of each structure to score candidate networks [s:016].

## 5. Concrete Walkthrough / Core Equation
Use the paper’s two-binary-variable example with variables `x` and `y`, where the three structures are `x -> y`, `x <- y`, and the empty structure [s:011]. The toy numbers below are constructed only to check the Dirichlet predictive formula from the paper, where the predictive probability uses counts `N_ijk` and `N'_ij` [s:016]. Let `N_ijk = 3` mean that `x = 1` was observed three times when `y = 1`, and let `N'ij = 6` be the total count for parent state `y = 1` [d:toy_check]. The paper’s predictive expression has the form `(N_ijk + α p(y=k|ξ)) / (N'_ij + α)` [s:016]. With `α = 2` and `p(y=1|ξ) = 0.5`, the predictive probability is `(3 + 2·0.5)/(6 + 2) = 0.5` [d:toy_check]. This verifies the exact algebraic identity used in the BDe predictive computation [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy instantiation of the BDe predictive formula from [s:016]:
#   pred = (N_ijk + alpha * p_next) / (N_ij + alpha)
#
# Four local parameter cells, each with a parent-state total and a
# Dirichlet-prior-weighted next-observation probability.

N_ijk  = np.array([3, 2, 1, 4], dtype=float)   # counts for x=k given parent state j
N_ij   = np.array([6, 5, 4, 7], dtype=float)   # parent-state totals N'_ij
alpha  = 2.0                                    # equivalent sample size
p_next = np.array([0.5, 0.4, 0.3, 0.2], dtype=float)  # Dirichlet prior mean p(y=k|ξ)

# Compute predictive probability for each cell
pred = (N_ijk + alpha * p_next) / (N_ij + alpha)

# Hand-verified expected values:
#   cell 0: (3 + 2*0.5) / (6 + 2) = 4.0 / 8.0 = 0.5
#   cell 1: (2 + 2*0.4) / (5 + 2) = 2.8 / 7.0 = 0.4
#   cell 2: (1 + 2*0.3) / (4 + 2) = 1.6 / 6.0 ≈ 0.266666...
#   cell 3: (4 + 2*0.2) / (7 + 2) = 4.4 / 9.0 ≈ 0.488888...
expected = np.array([0.5, 0.4, 1.6/6.0, 4.4/9.0], dtype=float)

assert np.allclose(pred, expected), f"Mismatch: {pred} vs {expected}"
```

## 6. Verification & Where It Breaks
Verification rests on checking that the score is derived from the stated assumptions, not from ad hoc graph preference [s:014]. The multinomial-sample assumption makes each local data block fit the assumed Bayesian-network parameterization [s:012]. Parameter independence and parameter modularity make the local parameter densities computable across different structures [s:013]. Likelihood equivalence prevents equivalent structures from being scored differently merely because their arcs point in different directions [s:018]. The method assumes complete databases, because the paper derives closed-form expressions under that assumption [s:014]. For incomplete databases, the paper says these probabilities can in principle be computed and in practice can be approximated by known statistical methods [s:014]. The paper also notes that network structure depends on variable order, and careless ordering can fail to reveal many conditional independencies [s:007].
