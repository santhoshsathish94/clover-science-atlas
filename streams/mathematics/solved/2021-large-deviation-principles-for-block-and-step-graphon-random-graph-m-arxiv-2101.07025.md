---
schema_version: '2.1'
id: ARXIV-2101.07025
kind: solved_problem
title: Large Deviation Principles for Block and Step Graphon Random Graph Models
year: 2021
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 9ed9ca49a7097fece31cb2444852479ef9cc6696237b4328367ba7ad62a7adad
one_sentence_insight: The block-model rate function is already lower semi-continuous,
  so the regularization step is unnecessary and the LDP extends to arbitrary real
  block ratios.
the_trick: Prove that the rate function J_{α,p} is lower semi-continuous on the cut-distance
  topology by exploiting compactness of k-coloured graphons, which guarantees the
  infimum over weakly isomorphic copies behaves well under limits. Once lsc is established
  without regularization, the block-model LDP extends from integer to real-valued
  block ratios, and the step-graphon LDP follows by contracting over the simplex of
  block-ratio vectors.
counterfactual: Without the lsc proof, one must work with the regularized rate function
  (J_{α,p})_lsc, which obscures the explicit formula and blocks extension to non-integer
  block ratios. The step-graphon LDP at speed n² would remain inaccessible because
  the contraction argument requires the unregularized rate function.
enabling_conditions:
- Compactness of k-coloured graphons under the cut-distance topology
- Block ratios converge as a_{n,i}/n → α_i for real α_i
- The graphon W is a k-step graphon with finitely many parts
problem_structure:
  objects: Graphons (equivalence classes of graph functions on [0,1]² under measure-preserving
    maps), block-model random graphs G(n, α, p) with k blocks and edge-probability
    matrix p, rate functions J_{α,p} and R_p defined via relative entropy integrals
    over graphon blocks.
  unknown: Whether the rate function J_{α,p} is lower semi-continuous without regularization,
    and the resulting large deviation rate function for random W-graphs at speed n².
  constraints: Block ratios must converge (a_{n,i}/n → α_i); the graphon W must be
    a k-step function; the topology is the cut-distance δ_□ on the quotient space
    W̃ of graphons under weak isomorphism.
  objective: Establish a large deviation principle with an explicit, unregularized
    rate function for block-model and step-graphon random graph sequences, then contract
    over block-ratio vectors to obtain the step-graphon rate function.
  regime: Dense random graph regime with speed n² (number of edges scales quadratically
    in vertex count), finite number of blocks k, and block proportions converging
    to fixed real values.
  invariants: The cut-distance topology on W̃, the relative entropy kernel h_p(ρ)
    = ρ log(ρ/p) + (1-ρ) log((1-ρ)/(1-p)), and the partition structure of [0,1] into
    intervals of prescribed lengths α_i / ‖α‖₁.
failed_attempts:
- approach: Borgs, Chayes, Gaudio, Petti and Sen block-model LDP restricted to integer
    block ratios with regularized rate function
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The original proof could only handle integer block ratios α ∈ ℕᵏ
    and required taking the lower semi-continuous regularization (J_{α,p})_lsc because
    the authors could not prove J_{α,p} itself was lsc, leaving the explicit formula
    obscured and the extension to real ratios blocked.
  span: s:015
- approach: Independent graphon LDP proof via k-coloured graphons (Chatterjee-Varadhan
    method extended)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The authors initially proved the graphon LDP independently via k-coloured
    graphons but found the proof long and sharing many steps with the Borgs et al.
    approach, making it a redundant and unwieldy path rather than a clean derivation
    from the strengthened block-model LDP.
  span: s:028
operator_interface:
  requires:
  - A compact metric space of structured objects (e.g., k-coloured graphons under
    cut-distance)
  - A rate function defined as an infimum over equivalence classes in that space
  - A parameter vector converging to a limit on a compact simplex
  produces:
  - A lower semi-continuous rate function without explicit regularization
  - An LDP at arbitrary (real-valued) scaling ratios, not just integer ones
  - A contracted rate function via optimization over a compact parameter set
  conflicts_with:
  - Non-compact or unboundedly-many-colour object spaces where the infimum may fail
    lsc
  - Parameter ratios that do not converge (no limiting alpha exists)
  - Non-step (general) graphons where the contraction over block ratios is not applicable
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Prove that a rate function defined as an infimum over equivalence
    classes in a compact metric space is already lower semi-continuous, eliminating
    the need for explicit regularization, then contract over a compact parameter simplex
    to obtain a simplified large deviation principle at arbitrary scaling ratios.

    '
  before_state: 'A rate function J defined as an infimum over weakly isomorphic copies
    of an object in a quotient space, where lower semi-continuity is not established
    and the parameter domain is restricted to integer-valued ratios.

    '
  obstacle: 'Without compactness of the underlying coloured-object space, the infimum
    over equivalence classes may fail to be lower semi-continuous, forcing use of
    the lsc regularization (J)_lsc and restricting the LDP to integer block ratios.

    '
  transformation: 'Exploit compactness of the k-coloured object space under the cut-distance
    metric to prove J is already lsc (removing regularization), extend the parameter
    domain from integer to real-valued ratios via a convergence condition, and apply
    the contraction principle to optimize J over the simplex of block-ratio vectors.

    '
  invariant_exploited: 'Compactness of k-coloured graphons under the cut-distance
    topology ensures that infima over equivalence classes preserve lower semi-continuity;
    the contraction principle preserves lsc under infima over compact index sets.

    '
  cost_paid: 'Requires establishing compactness of the specific coloured-object space
    (a non-trivial topological result); the contraction step requires the parameter
    simplex to be compact, which holds for fixed k but fails if k grows with n.

    '
  preconditions:
  - The space of k-coloured objects is compact under the relevant metric topology
  - The rate function is expressible as an infimum over equivalence classes in that
    space
  - Block-ratio parameters converge to a limit on the simplex
  - The object has a fixed finite number of structural components (k is fixed)
  failure_modes:
  - Unboundedly many colours or components cause loss of compactness, breaking the
    lsc argument
  - Non-convergent parameter ratios prevent application of the extended LDP
  - For general (non-step) objects, the contraction over block ratios is not available
    and the speed-n^2 LDP remains open
sources:
- id: ARXIV-2101.07025
  title: Large Deviation Principles for Block and Step Graphon Random Graph Models
  url: https://arxiv.org/abs/2101.07025
solves:
- P-large-deviation-principles-for-block-and-step-graphon-ra
uses:
- compactness_of_colored_object_space_under_metric_topology
- contraction_principle_for_ldp_over_parameter_simplex
- lower_semicontinuity_via_compact_infimum
breaks_obstacle:
- unnecessary_lsc_regularization_of_rate_function
- restriction_to_integer_block_ratios_in_ldp
depends_on: []
combines_with:
- W1951724000
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 58.01
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-11
    box: BoxC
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
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The rate function $J_{\V\alpha,\V p}$ for block model random graphs is already lower semi-continuous on $(\tW, \delta_\Box)$, eliminating the need for regularization and enabling extension to arbitrary real block ratios [s:017][s:020].
- **The Trick:** Prove lower semi-continuity of $J_{\V\alpha,\V p}$ directly, then derive the LDP for random $W$-graphs from step graphons by optimizing over block-ratio vectors $\V\alpha$ on the simplex [s:028][s:026].
- **Counterfactual:** Without proving $J_{\V\alpha,\V p}$ is lsc, one must work with $(J_{\V\alpha,\V p})_{\mathrm{lsc}}$, which obscures the formula and restricts the LDP to integer block ratios [s:015][s:017].

## 1. What Was the Problem?
Borgs, Chayes, Gaudio, Petti and Sen proved an LDP for block model random graphs but restricted to integer block ratios $\V\alpha \in \NZ^k$, and their rate function required taking the lower semi-continuous regularization $(J_{\V\alpha,\V p})_{\mathrm{lsc}}$ [s:015]. The question was whether $J_{\V\alpha,\V p}$ itself is already lsc, which would remove the regularization step [s:017]. Additionally, establishing an LDP at speed $n^2$ for sampling from a general step graphon $W$ was identified as rather difficult [s:022]. The goals were to prove $J_{\V\alpha,\V p}$ is lsc, extend to real-valued block ratios, and derive an LDP for random $W$-graphs when $W$ is a $k$-step graphon [s:017][s:020][s:026].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The original Chatterjee-Varadhan method established an LDP for $\IG(n,p)$ using graphons and the cut-distance metric [s:008][s:011]. Borgs et al. extended this to block models but could only handle integer block ratios $\V\alpha \in \NZ^k$, and their rate function required the lsc regularization $(J_{\V\alpha,\V p})_{\mathrm{lsc}}$ [s:015]. The bottleneck was that proving $J_{\V\alpha,\V p}$ is already lsc requires controlling the infimum over weakly isomorphic copies $V \in \T U$ in the definition of $J_{\V\alpha,\V p}$ [s:013]. The authors initially proved the graphon LDP independently via $k$-coloured graphons but found the proof long and sharing many common steps with Borgs et al., built upon the Chatterjee-Varadhan method [s:028].

## 3. What Solution Worked
The authors proved that $J_{\V\alpha,\V p}$ is lower semi-continuous on $(\tW, \delta_\Box)$ for any real non-zero $\V\alpha \in [0,\infty)^k$ (Theorem labeled th:JLSC) [s:018]. This removed the need for regularization and allowed extending the LDP to sequences $\V a_n$ with $a_{n,i}/n \to \alpha_i$ for arbitrary real $\alpha_i$, with speed $\|\V a_n\|_1^2$ and rate function $J_{\V\alpha,\V p}$ (Theorem labeled th:GenLDP) [s:020]. They then derived the LDP for random $W$-graphs from step graphons by optimizing $J_{\V\alpha,\V p}$ over all block-ratio vectors $\V\alpha$ on the simplex, obtaining $R_{\V p}(\T U) = \inf_{\V\alpha} J_{\V\alpha,\V p}(\T U)$ (Theorem labeled th:ourLDP) [s:026]. The key insight was to derive the graphon LDP from the strengthened block-model LDP rather than reproving everything from scratch [s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define $J_{\V\alpha,\V p}(\T U) = \inf_{V \in \T U} \frac{1}{2}\sum_{i,j} \int_{\cI{\V\alpha}{i} \times \cI{\V\alpha}{j}} h_{p_{i,j}}(V(x,y))\,dx\,dy$, where $\cI{\V\alpha}{i}$ partitions $[0,1]$ into intervals of length $\alpha_i / \|\V\alpha\|_1$ [s:013].
2. Prove $J_{\V\alpha,\V p}$ is lower semi-continuous on $(\tW, \delta_\Box)$ using a compactness result for $k$-coloured graphons (Section 3 of the paper) [s:018][s:029].
3. Extend the LDP from integer ratios $\V a = n\V\alpha$ to arbitrary sequences $\V a_n$ with $a_{n,i}/n \to \alpha_i$, with speed $\|\V a_n\|_1^2$ and rate function $J_{\V\alpha,\V p}$ without regularization [s:020].
4. For a $k$-step graphon $W$ with parts $A_1, \ldots, A_k$ and edge probabilities $p_{i,j}$, observe that sampling $\IG(n,W)$ assigns each vertex to block $i$ independently with probability $\lambda(A_i)$, so block counts are binomially distributed [s:024].
5. Apply the extended block-model LDP and contract over $\V\alpha$: define $R_{\V p}(\T U) = \inf_{\V\alpha \in [0,1]^k, \sum \alpha_i = 1} J_{\V\alpha,\V p}(\T U)$, which is lsc and gives the LDP for $(\tR_{n,W})$ with speed $n^2$ [s:026].

## 5. Concrete Walkthrough / Core Equation
Consider a 2-block model with $k=2$, $\V\alpha = (1,1)$ (equal block sizes), and $\V p = \begin{pmatrix} 0.3 & 0.5 \\ 0.5 & 0.7 \end{pmatrix}$ [d:toy_check]. The rate function at a graphon $U$ is $J_{\V\alpha,\V p}(\T U) = \inf_{V \in \T U} \frac{1}{2}\sum_{i,j \in \{1,2\}} \int_{\cI{i} \times \cI{j}} h_{p_{i,j}}(V(x,y))\,dx\,dy$ where $\cI{1} = [0, 1/2]$ and $\cI{2} = [1/2, 1]$ [s:013]. For the constant graphon $U \equiv 0.4$, we compute $J$ by evaluating $h_p(0.4)$ on each block pair [d:toy_check]:

```python
# [d:toy_check]
import numpy as np

def h(p, rho):
    """Relative entropy h_p(rho) = rho*log(rho/p) + (1-rho)*log((1-rho)/(1-p))"""
    if p == 0:
        return 0.0 if rho == 0 else np.inf
    if p == 1:
        return 0.0 if rho == 1 else np.inf
    if rho == 0:
        return np.log(1/(1-p))
    if rho == 1:
        return np.log(1/p)
    return rho * np.log(rho / p) + (1 - rho) * np.log((1 - rho) / (1 - p))

# 2-block model, equal sizes (alpha=(1,1)), constant graphon U = 0.4
p_matrix = np.array([[0.3, 0.5], [0.5, 0.7]])
U_val = 0.4

# Each block pair (i,j) occupies area (1/2)*(1/2) = 1/4 of [0,1]^2
# J = (1/2) * sum_{i,j} (1/4) * h_{p_ij}(U_val)
J = 0.5 * sum(0.25 * h(p_matrix[i,j], U_val) for i in range(2) for j in range(2))

# Verify J is positive (rate function > 0 when U != p)
assert J > 0, f"Rate function should be positive, got {J}"

# Verify against manual calculation
h03 = 0.4 * np.log(0.4/0.3) + 0.6 * np.log(0.6/0.7)
h05 = 0.4 * np.log(0.4/0.5) + 0.6 * np.log(0.6/0.5)
h07 = 0.4 * np.log(0.4/0.7) + 0.6 * np.log(0.6/0.3)
J_manual = 0.5 * (0.25*h03 + 0.25*h05 + 0.25*h05 + 0.25*h07)
assert abs(J - J_manual) < 1e-10, f"Mismatch: {J} vs {J_manual}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The lsc proof of $J_{\V\alpha,\V p}$ relies on a compactness result for $k$-coloured graphons established in Section 3 of the paper [s:029]. The extension to real block ratios requires $a_{n,i}/n \to \alpha_i$; if the ratios do not converge, the LDP does not apply [s:020]. For general (non-step) graphons $W$, the speed $n^2$ LDP remains open—the authors established only speed $n$ for general $W$ in prior work [s:022]. The rate function $R_{\V p}$ involves an infimum over $\V\alpha$ on the simplex, and its lsc is stated in the theorem labeled th:ourLDP [s:026]. The paper is noted as fully superseded by arXiv:2311.06531 [s:002].
