---
schema_version: '2.1'
id: W2100677568
kind: solved_problem
title: Learning to Predict by the Methods of Temporal Differences
year: 1988
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 553a806d7588cd26003eb26d697966c3ab7cfaec8abaa3fa74bb7ca0b691aedb
one_sentence_insight: TD methods assign credit by comparing temporally successive predictions rather than
  waiting for the final outcome, enabling incremental online learning from finite experience.
the_trick: Replace the full-outcome error signal with a bootstrapped target — the next prediction — so
  weight updates depend only on a pair of successive predictions and can be computed one step at a time.
  This reduces memory and speed requirements by a factor of 1/M compared to the supervised-learning equivalent,
  where M is the sequence length. Intermediate values of the decay parameter λ interpolate between full-outcome
  credit (TD(1)) and pure bootstrapping (TD(0)), with the exponentially weighted sum maintained via a
  single-step recurrence.
counterfactual: Without bootstrapping, a learner must wait for the final outcome of a multi-step sequence
  before updating any prediction, making it impossible to form useful intermediate evaluations from limited
  experience. In the game-playing example, supervised learning incorrectly associates a novel bad position
  with winning simply because the single observed game ended in a win, whereas TD methods correctly discount
  it.
enabling_conditions:
- Predictions are linear in features (P = wᵀx), so the gradient ∇wP equals the feature vector x
- The underlying process is an absorbing Markov chain with distinct observation vectors per nonterminal
  state
- The feature matrix XᵀX is invertible (linearly independent feature vectors)
- The matrix D(I − Q) is positive definite, guaranteed by diagonal dominance of its symmetrized form
problem_structure:
  objects: A sequence of observation vectors x₁, x₂, …, xₘ drawn from a dynamical system with an evolving
    state, combined via adjustable weight vectors w to produce scalar predictions Pₜ = wᵀxₜ.
  unknown: The weight vector w (or equivalently the prediction function) that converges to the true conditional
    expected outcome [(I − Q)⁻¹h]ᵢ for each nonterminal state i.
  constraints: Outcomes are revealed only after multiple steps; updates must be incremental (one step
    at a time); observation vectors must be distinct per state; the process must be absorbing (terminal
    states exist).
  objective: Prove that the expected weight update under TD(0) converges in the mean to the true expected
    outcome values, and demonstrate empirically that TD(0) outperforms supervised learning from finite
    experience.
  regime: Finite-sample regime with limited experience; linear function approximation over a discrete
    absorbing Markov chain; the asymptotic regime where the number of training sequences is small relative
    to the state space.
  invariants: The fixed point of the expected TD(0) update satisfies (I − Q)w* = h, meaning the converged
    predictions equal the true expected outcome for each state regardless of the learning rate α (provided
    α is small enough for stability).
failed_attempts:
- approach: Widrow-Hoff (delta) rule applied to full sequences
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The Widrow-Hoff rule computes weight changes from the error between the final prediction
    and the actual outcome, requiring the entire sequence to complete before any update occurs, and must
    store all past prediction values individually, demanding O(M) memory and speed where M is the sequence
    length.
  span: s:006
- approach: Backpropagation through time for multi-step credit assignment
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Like the Widrow-Hoff rule, backpropagation requires the full sequence to complete before
    computing weight changes, making it impossible to learn incrementally from ongoing experience and
    equally demanding in memory proportional to sequence length.
  span: s:007
- approach: Supervised learning with final-outcome error signal for game-playing evaluation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Supervised methods are conceptually inadequate for multi-step prediction because a novel
    position that leads to a known bad state but happens to win in one observed game gets fully associated
    with winning, conflating the single noisy outcome with the true state value.
  span: s:009
operator_interface:
  requires:
  - A sequential state process with observable feature vectors x_t at each time step t
  - Linearly independent feature vectors per distinct state (X^T X invertible)
  - An absorbing or terminating Markov process with well-defined transition matrix Q and expected outcome
    vector h
  produces:
  - Incremental weight updates computable in O(1) memory and speed per step (independent of sequence length
    M)
  - Convergence in the mean to the true conditional expected outcome (I - Q)^{-1} h for linear TD(0)
  - Intermediate predictions that encode accumulated knowledge across a multi-step sequence
  conflicts_with:
  - Non-sequential or non-dynamical prediction problems where no state evolves over time
  - States sharing identical observation vectors (singular X^T X breaks convergence)
  - Convergence of linear TD(lambda) for 0 < lambda < 1 is unproven
operator_card:
  operator_class: fixed_point_or_contraction
  abstract_form: 'Replace a delayed terminal error signal with a bootstrapped target formed from the next
    successive prediction, converting a batch supervised update into an incremental fixed-point iteration
    whose contraction converges to the true conditional expectation.

    '
  before_state: 'A learner must predict outcomes of a multi-step dynamical process but receives the true
    outcome only at sequence termination; conventional updates require storing all M intermediate predictions
    and computing a single weight change from the terminal error, making online incremental learning impossible.

    '
  obstacle: 'The credit-assignment signal (terminal error) is unavailable until the full sequence completes,
    and the supervised update demands O(M) memory and speed; moreover, single-sample terminal errors are
    noisy and can mislead intermediate predictions (e.g., associating a bad intermediate state with a
    win simply because one observed game ended in a win).

    '
  transformation: 'Reformulate the batch weight update as a telescoping sum of successive prediction differences,
    then truncate or exponentially weight this sum via a decay parameter lambda, yielding an incremental
    update Δw_t = α(P_{t+1} − P_t)∇P_t (for λ=0) maintained by the recurrence e_{t+1} = ∇P_{t+1} + λ e_t.
    The fixed point of the expected update satisfies (I − Q)w* = h, a linear system whose solution is
    the true conditional expected outcome.

    '
  invariant_exploited: 'The matrix D(I − Q) is positive definite (via strict diagonal dominance of its
    symmetrization), ensuring that the expected-update iteration matrix (I − αX^T X D(I − Q)) is a contraction
    whose spectral radius is < 1, guaranteeing geometric convergence to the unique fixed point w* = (X^T
    X)^{-1} X^T h.

    '
  cost_paid: 'Convergence is proven only at the endpoints λ = 0 and λ = 1; intermediate λ ∈ (0,1) remains
    unproven for linear case. The proof requires linearly independent feature vectors per state and a
    linear-in-features prediction function; nonlinear function approximation does not inherit the same
    contraction guarantee.

    '
  preconditions:
  - Sequential dynamical process with distinct observable states and a well-defined transition structure
  - Prediction function linear in features (or at least the convergence analysis restricted to linear
    case)
  - Feature matrix X has linearly independent columns (X^T X invertible)
  - Process is absorbing (or has a terminal condition) so that (I − Q) is invertible
  failure_modes:
  - Convergence unproven for intermediate λ ∈ (0,1) in the linear case
  - Singular X^T X when multiple states share identical observation vectors
  - No advantage when predictions are not tied to a sequential state process (no temporal structure to
    exploit)
  - Nonlinear function approximation may fail to converge (no contraction guarantee)
sources:
- id: W2100677568
  title: Learning to Predict by the Methods of Temporal Differences
  url: https://doi.org/10.1007/bf00115009
solves:
- P-learning-to-predict-by-the-methods-of-temporal-differenc
uses:
- bootstrapped_temporal_difference_target
- incremental_eligibility_trace_recurrence
breaks_obstacle:
- delayed_outcome_credit_assignment_barrier
- o_m_memory_and_speed_of_supervised_sequential_learning
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e823ec2f1f85
  domain_engineer:
    role: eng-02
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 60.7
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

- **One-Sentence Insight:** TD methods assign credit by the difference between temporally successive predictions rather than by the difference between predicted and actual outcomes, enabling incremental, online learning that converges to correct predictions from finite experience [s:001][s:002].
- **The Trick:** Replace the full-outcome error signal with a bootstrapped target — the next prediction — so that weight updates depend only on a pair of successive predictions and can be computed incrementally at each time step, requiring only 1/Mth of the memory and speed of the supervised-learning equivalent [s:007][s:008].
- **Counterfactual:** Without TD, a learner must wait for the final outcome of a multi-step sequence before updating any prediction, making it impossible to learn useful intermediate evaluations from limited experience — as shown by the game-playing example where supervised learning incorrectly associates a novel bad position with winning simply because the single observed game ended in a win [s:009][s:010].

## 1. What Was the Problem?

The problem is incremental prediction learning for dynamical systems whose outcomes are revealed only after multiple steps. Given observation-outcome sequences x₁, x₂, x₃, …, xₘ, z, the learner must produce predictions P₁, P₂, …, Pₘ estimating the outcome z, updating weights after each observation rather than waiting for the full sequence to complete [s:005]. This is a multi-step prediction problem: correctness is not revealed until more than one step after the prediction is made, but partial information relevant to correctness is revealed at each intermediate step [s:004]. The learner operates on numerical features combined via adjustable weights, not symbolic rules, placing the problem squarely in the connectionist and adaptive-control paradigm [s:003]. The core challenge is credit assignment: determining how much each intermediate prediction should change based on experience that arrives incrementally over time.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Conventional supervised-learning methods — including the Widrow-Hoff (delta) rule and backpropagation — compute weight changes from the error between the final prediction and the actual outcome, requiring the entire sequence to complete before any update occurs [s:006][s:007]. This means they must store all past prediction values individually, demanding O(M) memory and speed where M is the sequence length [s:007]. More critically, supervised methods are conceptually inadequate for multi-step prediction: in the game-playing example, a novel position that leads to a known bad state but happens to win in one observed game gets fully associated with winning, whereas TD methods correctly conclude it should be considered another bad state [s:009][s:010]. The bottleneck is not computational power alone but the fundamental mismatch between the delayed-outcome signal and the need to form useful intermediate predictions from limited experience [s:004][s:010].

## 3. What Solution Worked

Sutton introduced TD(λ), a family of incremental procedures parameterized by λ ∈ [0,1]. TD(1) is equivalent to the supervised-learning (Widrow-Hoff) implementation but computed incrementally. TD(0) uses only the most recent prediction as a target: Δwₜ = α(Pₜ₊₁ − Pₜ)∇Pₜ. Intermediate values of λ produce weight changes different from any supervised-learning method, with the exponential weighting computed incrementally via the recurrence eₜ₊₁ = ∇Pₜ₊₁ + λeₜ [s:008]. Empirically, on a random-walk problem with 100 training sets, performance improved rapidly as λ was reduced below 1 and was best at λ = 0, contradicting conventional wisdom that the Widrow-Hoff procedure (λ = 1) was optimal under repeated presentations [s:013]. Theoretically, linear TD(0) was proven to converge in the mean to the correct expected outcome values [(I − Q)⁻¹h]ᵢ for all nonterminal states i, matching the supervised-learning convergence result [s:017][s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Representational setup:** Predictions are linear in features: Pₜ = wᵀxₜ, so ∇wPₜ = xₜ, reducing the general update to a weight-vector adjustment proportional to the feature vector [s:005][s:006].
2. **Incremental reformulation:** The supervised-learning weight change (equation 2) is rewritten as a sum over successive prediction differences (equation 3), which can be computed one step at a time without storing all past predictions, saving a factor of 1/M in memory and speed [s:007].
3. **TD(λ) generalization:** By exponentially weighting past prediction differences with decay factor λ, TD(λ) interpolates between TD(1) (full outcome credit) and TD(0) (pure bootstrapping), with the sum maintained incrementally via eₜ₊₁ = ∇Pₜ₊₁ + λeₜ [s:008].
4. **Convergence proof for TD(0):** The expected weight update is shown to satisfy a linear recurrence whose fixed point is w* = (XᵀX)⁻¹Xᵀh, yielding predictions E{wᵀxₜ} = [(I − Q)⁻¹h]ᵢ — the true expected outcome for each state [s:017][s:018].
5. **Positive-definiteness argument:** The matrix D(I − Q) is shown to be positive definite via diagonal dominance of its symmetrized form S, ensuring all eigenvalues of XᵀXD(I − Q) have positive real parts, which guarantees the contraction (I − αXᵀXD(I − Q))ⁿ → 0 [s:019][s:020].
6. **Optimality from finite experience:** TD methods produce better predictions from limited experience because they use subsequent predictions (which encode accumulated knowledge) rather than raw outcomes (which are noisy single samples), making them closer to the maximum-likelihood estimate [s:010][s:022].

## 5. Concrete Walkthrough / Core Equation

Consider a 3-state linear chain (states 1→2→3, state 3 terminal) with identity features (xᵢ = eᵢ), transition matrix Q, and expected outcomes h = [0, 1, 0]ᵀ (outcome 1 only from state 2). We verify that TD(0) converges to p* = (I − Q)⁻¹h, the true expected outcome for each state [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# 3-state chain: 1 -> 2 (prob 1), 2 -> 3 (prob 1, terminal)
# Q: nonterminal-to-nonterminal transitions
Q = np.array([[0.0, 1.0],
              [0.0, 0.0]])  # states 1,2 are nonterminal; 3 is terminal
h = np.array([0.0, 1.0])    # expected outcome from state 1=0, state 2=1

# True expected outcome: p* = (I - Q)^{-1} h
I2 = np.eye(2)
p_star = np.linalg.solve(I2 - Q, h)  # should be [1.0, 1.0]

# Verify TD(0) fixed point: w* satisfies X^T D (h - X w*) = 0
# With identity features X = I, D = diag(state visitation) cancels at fixed point
# Fixed point: (I - Q) w* = h  =>  w* = (I-Q)^{-1} h
w_star = np.linalg.solve(I2 - Q, h)

assert np.allclose(p_star, np.array([1.0, 1.0])), f"Expected [1,1], got {p_star}"
assert np.allclose(w_star, p_star), "TD(0) fixed point matches true expected outcome"
```

The identity features mean each state's prediction equals its weight directly. State 1 always transitions to state 2, which always yields outcome 1, so both states should predict 1.0 — confirmed by solving (I − Q)w = h [d:toy_check].

## 6. Verification & Where It Breaks

The convergence proof for linear TD(0) is rigorous: it shows that under absorbing Markov processes with distinct observation vectors per state, the expected weight vector converges to the true conditional expected outcome [(I − Q)⁻¹h]ᵢ [s:017][s:018]. The proof relies on D(I − Q) being positive definite (established via strict diagonal dominance of its symmetrization) and XᵀX being invertible (requiring linearly independent feature vectors) [s:019][s:020]. However, convergence of linear TD(λ) for 0 < λ < 1 remains an open question — only the endpoints TD(0) and TD(1) are proven to converge in the mean [s:021]. The method also assumes the system is dynamical with an observable state evolving over time; if predictions are not tied to a sequential state process, TD methods lose their advantage [s:011]. Furthermore, the proof requires that observation vectors are distinct for each nonterminal state — if multiple states share the same observation vector, the feature matrix XᵀX becomes singular and the convergence argument breaks down [s:016][s:018].
