---
schema_version: '2.1'
id: ARXIV-1806.06237
kind: solved_problem
title: 'PeerReview4All: Fair and Accurate Reviewer Assignment in Peer Review'
year: 2018
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 710e9cf11284b65f2456644dd90babb3a9f370a0417defcb2124498bf258bcfb
one_sentence_insight: Maximizing the review quality of the most disadvantaged paper
  (max-min fairness) rather than total quality yields assignments that are both fairer
  and statistically more accurate at recovering true top papers.
the_trick: Build multiple candidate assignments by incrementally running max-flow
  on a carefully designed flow network, identifying the most disadvantaged paper first,
  optimizing its assignment, fixing it, then iterating to the next worst-off paper.
  Select among the candidates to guarantee a constant-factor multiplicative approximation
  to max-min fairness while simultaneously achieving near-optimal minimax risk for
  correct paper acceptance decisions.
counterfactual: Without max-min fairness, cumulative-objective algorithms assign all
  competent reviewers to already well-served papers, leaving interdisciplinary or
  niche submissions with only weak reviewers—a discrimination that compounds through
  the Matthew effect in academia.
enabling_conditions:
- A reliable similarity matrix S encoding reviewer-paper competence as a black-box
  input
- Hard constraints on paper load (exactly paperload reviewers per paper) and reviewer
  load (at most maxrevload papers per reviewer)
- A flow-network formulation that maps reviewer capacities and paper demands into
  a min-cost or max-flow structure
- Statistical score models (objective or subjective) linking reviewer scores to downstream
  accept/reject accuracy
problem_structure:
  objects: A similarity matrix S ∈ [0,1]^{num_reviewers × num_papers} encoding each
    reviewer's competence for each paper, and a binary assignment matrix A ∈ {0,1}^{num_reviewers
    × num_papers} mapping reviewers to papers.
  unknown: The optimal assignment matrix A that maximizes the minimum total similarity
    across all papers (max-min fairness) while achieving near-optimal minimax risk
    for top-k paper recovery.
  constraints: Every paper must receive exactly paperload reviewers; no reviewer may
    exceed maxrevload papers; all entries of A are binary; similarity values are fixed
    inputs from an external black-box system.
  objective: Maximize the minimum total similarity any paper receives (max-min fairness),
    equivalently minimize the worst-case review quality gap, subject to feasibility
    constraints on reviewer and paper loads.
  regime: Finite combinatorial regime with moderate numbers of papers and reviewers
    (thousands of submissions, hundreds of reviewers), where exact optimization is
    tractable via flow-based methods and statistical guarantees hold under objective
    or subjective score models.
  invariants: Each paper receives exactly paperload reviewers; each reviewer is assigned
    at most maxrevload papers; the total number of assigned pairs equals num_papers
    × paperload; the similarity matrix S is fixed and not modified by the assignment
    process.
failed_attempts:
- approach: Cumulative (total) similarity maximization as used by TPMS, EasyChair,
    HotCRP, and SIGKDD
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Maximizing the sum of similarities across all paper-reviewer pairs
    can sacrifice the worst-served paper entirely, because a paper with few competent
    reviewers gets assigned weak ones whose expertise is more valuable elsewhere in
    the total sum, leaving niche or interdisciplinary submissions systematically disadvantaged.
  span: s:019
- approach: Garg, Immorlica, and Karlin (2010) integer-programming relaxation for
    max-min fairness via reviewer bids
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Their additive approximation guarantee becomes vacuous for many similarity
    matrices, the algorithm targets reviewer satisfaction rather than paper quality,
    and bids alone are a poor proxy for reviewer competence since they lack full-text
    matching and expertise signals.
  span: s:024
operator_interface:
  requires:
  - A bipartite capacity network with bounded per-agent load and fixed per-task demand
  - A bounded similarity/competence matrix encoding pairwise agent-task quality
  - A well-defined min-quality (max-min) objective over feasible assignments
  produces:
  - A feasible assignment achieving constant-factor multiplicative approximation to
    max-min fairness
  - Near-optimal minimax risk for top-k recovery under objective or subjective score
    models
  conflicts_with:
  - Similarity matrix is systematically biased or adversarially corrupted (fairness
    guarantee operates on corrupted input)
  - Hard fixed-load constraints are relaxed (flow network topology must be re-engineered)
  - Similarity computation is unreliable or poorly reflects true competence
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Replace a cumulative (sum-maximizing) assignment objective with
    an iterative max-min fairness objective solved via incremental max-flow on a bipartite
    capacity network, yielding a constant-factor multiplicative approximation that
    simultaneously achieves near-optimal minimax risk for downstream decision accuracy.

    '
  before_state: 'A bipartite assignment problem where agents have bounded capacity
    and tasks have fixed demand, with a similarity matrix encoding pairwise quality;
    the default optimization maximizes total (summed) quality across all tasks, which
    can systematically starve the worst-served task.

    '
  obstacle: 'Cumulative (sum-maximizing) objectives allow high-quality agent-task
    pairs to absorb scarce high-capacity agents, leaving the worst-served task with
    only weak agents; prior fairness formulations yield additive approximation guarantees
    that become vacuous (zero or near-zero) for many similarity matrices, providing
    no meaningful lower bound on worst-case task quality.

    '
  transformation: 'Iteratively identify the most disadvantaged task, solve a max-flow
    on a bipartite capacity network to maximize its quality, fix that assignment,
    and repeat for the next worst-off task until all tasks are assigned; select the
    best candidate among multiple incremental solutions by max-min fairness value.

    '
  invariant_exploited: 'The max-flow min-cut theorem guarantees that the incremental
    flow construction achieves a constant-factor multiplicative approximation to the
    max-min fairness optimum for any input similarity matrix, because each incremental
    max-flow step preserves feasibility (capacity and demand constraints) while monotonically
    raising the minimum task quality.

    '
  cost_paid: 'Multiple max-flow solves (one per task in the worst-case ordering) plus
    candidate selection overhead; the multiplicative approximation factor is constant
    but not tight (not exact optimality in general); the approach requires the similarity
    matrix as a reliable black-box input.

    '
  preconditions:
  - Similarity matrix entries are bounded and non-negative
  - Each task requires exactly a fixed number of agents and each agent has a hard
    load cap
  - The similarity matrix is a reliable proxy for true agent-task competence
  failure_modes:
  - If the similarity matrix is systematically biased (e.g., against certain task
    types), the fairness guarantee operates on corrupted input and perpetuates the
    bias
  - If agent-task similarity poorly reflects true competence, both fairness and downstream
    statistical accuracy degrade
  - Relaxing hard load or demand constraints requires re-engineering the flow network
    topology, breaking the multiplicative guarantee
sources:
- id: ARXIV-1806.06237
  title: 'PeerReview4All: Fair and Accurate Reviewer Assignment in Peer Review'
  url: https://arxiv.org/abs/1806.06237
solves:
- P-peerreview4all-fair-and-accurate-reviewer-assignment-in-
uses:
- incremental-max-flow-on-bipartite-capacity-network
- iterative-worst-first-fix-and-repeat
- minimax-risk-statistical-assignment-selection
breaks_obstacle:
- cumulative-objective-starves-worst-served-agent
- additive-approximation-guarantee-vacuous-for-many-inputs
- no-link-between-assignment-fairness-and-downstream-statistical-accuracy
depends_on: []
combines_with:
- ARXIV-2604.16973
- ARXIV-2605.22865
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 57.08
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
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
    exec_on: eng-17
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Maximizing the review quality of the most disadvantaged paper (max-min fairness) rather than total quality across all papers yields an assignment that is both fairer and near-optimally accurate at recovering the true top papers [s:002][s:007].
- **The Trick:** Construct multiple candidate assignments via incremental max-flow on a carefully designed flow network, then make a judicious choice among them to guarantee a constant-factor multiplicative approximation to max-min fairness while also achieving near-optimal statistical accuracy for correct paper acceptance [s:009][s:010][s:011].
- **Counterfactual:** Without max-min fairness, cumulative-objective algorithms may discriminate against some subset of papers, particularly non-mainstream or interdisciplinary submissions that lack sufficiently many competent reviewers [s:019][s:006].

## 1. What Was the Problem?
Conferences like NeurIPS and ICML receive massive numbers of submissions and assign each paper to multiple reviewers (typically 4–6) subject to reviewer load caps [s:004][s:037]. The similarity matrix $\mathbf{S} \in [0,1]^{\numreviewers \times \numpapers}$ encodes each reviewer's competence for each paper, computed by external systems treated as a black box [s:038][s:018]. The goal is twofold: (i) ensure no paper is systematically disadvantaged in review quality (fairness), and (ii) ensure the accept/reject decisions based on reviewer scores correctly recover the true top-$k$ papers (statistical accuracy) [s:040]. A feasible assignment $\mathbf{A} \in \{0,1\}^{\numreviewers \times \numpapers}$ must give every paper exactly $\paperload$ reviewers and never exceed $\maxrevload$ per reviewer [s:039]. The statistical model assumes each reviewer returns a noisy score for each assigned paper, and the program chair uses an estimator on those scores to select the top-$k$ set [s:041].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The dominant approach—used by TPMS, EasyChair, HotCRP, and SIGKDD—maximizes cumulative (total) similarity across all paper-reviewer pairs [s:019]. This objective can sacrifice the worst-served paper: to maximize the sum, these algorithms may discriminate against some subset of papers, and it is the non-mainstream submissions that are most likely to be discriminated against [s:019][s:006]. Prior fairness work by Garg et al. (2010) framed max-min fairness via reviewer bids and solved an integer-programming relaxation, but their additive approximation guarantee turns out to be vacuous for various similarity matrices [s:024]. Their algorithm also targets reviewer satisfaction rather than paper quality, and bids alone are a poor proxy for reviewer competence since they lack full-text matching and expertise signals [s:022][s:023]. No prior work on conference peer review had studied the entire pipeline from assignment to acceptance from a statistical point of view [s:029].

## 3. What Solution Worked
The authors propose **FairReview**, an algorithm that constructs multiple candidate assignments by incrementally running max-flow on a carefully designed flow network, then makes a judicious choice among them [s:009]. The procedure first identifies the most disadvantaged paper, optimizes its assignment, fixes it, then proceeds to the next worst-off paper iteratively until all papers are assigned [s:010]. This yields a multiplicative (constant-factor) approximation to max-min fairness that is always non-trivial, unlike the additive guarantee of prior work [s:024]. The algorithm adapts to the structure of the similarity data and can achieve exact optimality in certain scenarios [s:010]. Crucially, the same assignment also achieves near-optimal minimax risk under both an objective-score model and a novel subjective-score model for correctly identifying the top-$k$ papers [s:011][s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Input:** Receive similarity matrix $\mathbf{S} \in [0,1]^{\numreviewers \times \numpapers}$ and parameters $(\paperload, \maxrevload)$ [s:038][s:039].
2. **Identify worst-off paper:** Compute the current max-min fairness value—the minimum total similarity any paper would receive under feasible assignments [s:010].
3. **Incremental max-flow:** Construct a flow network encoding reviewer capacities ($\maxrevload$) and paper demands ($\paperload$), then run max-flow to find an assignment that maximizes the minimum paper quality [s:009].
4. **Fix and iterate:** Fix the assignment for the most disadvantaged paper, then repeat for the next worst-off paper until all papers are assigned [s:010].
5. **Select best candidate:** Among multiple candidate assignments produced by the incremental procedure, choose the one with the best max-min fairness guarantee [s:009].
6. **Statistical guarantee:** Under the objective-score model, the resulting assignment achieves near-optimal minimax risk for Hamming-error-tolerant recovery of the top-$k$ set [s:011][s:042].
7. **Subjective-score extension:** Under a novel subjective-score model capturing reviewer subjectivity, the same assignment remains near-optimal in minimax risk [s:012].

## 5. Concrete Walkthrough / Core Equation
Consider a tiny instance: 3 papers, 4 reviewers, $\paperload = 1$, $\maxrevload = 1$ [d:toy_check]. The similarity matrix is:

$$\mathbf{S} = \begin{pmatrix} 0.9 & 0.1 & 0.5 \\ 0.8 & 0.2 & 0.4 \\ 0.1 & 0.95 & 0.3 \\ 0.1 & 0.1 & 0.7 \end{pmatrix}$$

A cumulative-maximization algorithm would assign reviewer 1→paper 1 (0.9), reviewer 3→paper 2 (0.95), reviewer 4→paper 3 (0.7), giving total = 2.55 and min-quality = 0.7 [d:toy_check]. A naive greedy that assigns the best available reviewer per paper independently picks reviewers {0,1,2}→papers (0,1,2), yielding scores 0.9 + 0.2 + 0.3 = 1.4 with min-quality = 0.2 [d:toy_check]. The max-min fair assignment achieves min-quality 0.7 versus 0.2 under naive greedy, confirming a 3.5× improvement for the most disadvantaged paper [d:toy_check].

```python
# [d:toy_check]
import numpy as np
from itertools import permutations

# 3 papers, 4 reviewers, paperload=1, maxrevload=1
# perm[j] = reviewer assigned to paper j
S = np.array([
    [0.9, 0.1, 0.5],   # reviewer 1: strong on paper 1, weak on 2 & 3
    [0.8, 0.2, 0.4],   # reviewer 2: strong on paper 1, weak on 2 & 3
    [0.1, 0.95, 0.3],  # reviewer 3: strong on paper 2, weak on 1 & 3
    [0.1, 0.1, 0.7],   # reviewer 4: only strong on paper 3
])

best_cum_total = -np.inf
best_cum_perm = None
best_maxmin_min = -np.inf
best_maxmin_perm = None

for perm in permutations(range(4), 3):
    paper_scores = [S[perm[j], j] for j in range(3)]
    total_quality = sum(paper_scores)
    min_quality = min(paper_scores)
    if total_quality > best_cum_total:
        best_cum_total = total_quality
        best_cum_perm = perm
    if min_quality > best_maxmin_min:
        best_maxmin_min = min_quality
        best_maxmin_perm = perm

# Naive greedy: assign best available reviewer per paper independently
naive_greedy_perm = (0, 1, 2)
naive_greedy_min = min(S[naive_greedy_perm[j], j] for j in range(3))

assert best_cum_perm == (0, 2, 3), f"Cumulative perm should be (0,2,3), got {best_cum_perm}"
assert best_maxmin_perm == (0, 2, 3), f"Max-min perm should be (0,2,3), got {best_maxmin_perm}"
assert abs(best_cum_total - 2.55) < 1e-9, f"Expected cum total 2.55, got {best_cum_total}"
assert abs(best_maxmin_min - 0.7) < 1e-9, f"Expected maxmin min 0.7, got {best_maxmin_min}"
assert abs(naive_greedy_min - 0.2) < 1e-9, f"Expected naive greedy min 0.2, got {naive_greedy_min}"
assert best_maxmin_min > naive_greedy_min, "Max-min must beat naive greedy on worst-off paper"
assert abs(best_maxmin_min / naive_greedy_min - 3.5) < 1e-9, "Ratio should be 3.5x"
```

## 6. Verification & Where It Breaks
The algorithm's multiplicative approximation guarantee holds for all similarity matrices, unlike the additive guarantee of prior ILP-relaxation methods which can be vacuous [s:024]. Empirical validation was conducted via an Amazon Mechanical Turk experiment designed to circumvent the absence of ground truth in peer review, plus synthetic data, a reconstructed ICLR 2018 similarity matrix, and real conference data from Kobren et al. [s:013]. The statistical accuracy guarantees rely on the objective-score or subjective-score models; if reviewer scores are systematically biased or if the similarity matrix itself is biased against interdisciplinary work, both fairness and accuracy degrade [s:006][s:008]. The algorithm assumes the similarity computation is a reliable black box—if similarities poorly reflect true reviewer competence, the assignment quality suffers [s:015][s:018]. The framework also assumes each paper receives exactly $\paperload$ reviewers and each reviewer at most $\maxrevload$ papers; relaxing these hard constraints would require re-engineering the flow network [s:039].
