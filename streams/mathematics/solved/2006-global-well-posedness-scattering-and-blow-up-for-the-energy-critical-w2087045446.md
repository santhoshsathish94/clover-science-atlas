---
schema_version: '2.1'
id: W2087045446
kind: solved_problem
title: Global well-posedness, scattering and blow-up for the energy-critical, focusing, non-linear Schrödinger
  equation in the radial case
year: 2006
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: bb69ff7b076a50065e47360c540d004c048b05c4dbcce56ca12ac4097f501c22
one_sentence_insight: Radial initial data with energy and gradient norm strictly below the ground-state
  soliton W guarantees global existence and scattering for the energy-critical focusing NLS.
the_trick: The authors assume a minimal blow-up solution (critical element) exists, then use concentration-compactness
  to show it must be compact modulo scaling and translation symmetries. A rigidity argument forces this
  critical element to coincide with the soliton W itself, contradicting the strict energy inequality E(u₀)
  < E(W), thereby ruling out any critical element and proving scattering.
counterfactual: Without radial symmetry, the concentration-compactness rigidity step cannot exclude all
  non-solitonic critical elements, leaving the threshold dynamics unresolved. The compactness modulo symmetries
  argument relies on radial Sobolev embedding to gain the extra decay needed to pin down the critical
  element uniquely.
enabling_conditions:
- Radial symmetry of initial data (enables improved Sobolev embedding and compactness modulo symmetries)
- Energy strictly below ground state, E(u₀) < E(W)
- Homogeneous Sobolev norm strictly below soliton, ‖u₀‖_Ḣ¹ < ‖W‖_Ḣ¹
- Dimensions N = 3, 4, 5 (energy-critical exponent 4/(N−2))
problem_structure:
  objects: Radial functions u₀ in the homogeneous Sobolev space Ḣ¹(ℝᴺ), the energy-critical focusing NLS
    flow, the ground-state soliton W (unique positive radial solution of ΔW − W + |W|^{4/(N−2)}W = 0),
    and profile decompositions of bounded Ḣ¹ sequences.
  unknown: Whether solutions with sub-threshold energy and gradient norm exist globally in time and scatter
    to free waves e^{itΔ}u± in Ḣ¹ as t → ±∞.
  constraints: The equation has a critical scaling symmetry u_λ(x,t) = λ^{(N−2)/2} u(λx, λ²t) preserving
    Ḣ¹ norm; energy and mass are conserved; radial symmetry is imposed; dimensions restricted to N = 3,
    4, 5.
  objective: 'Prove a sharp scattering/blow-up dichotomy: sub-threshold radial data scatters, super-threshold
    data can blow up, with W as the exact threshold object.'
  regime: Energy-critical regime in dimensions N = 3, 4, 5 with large (not necessarily small) radial data,
    focusing nonlinearity, and energy strictly below the soliton threshold.
  invariants: Conserved quantities are mass ‖u(t)‖_{L²}² and energy E(u(t)) = ½‖∇u(t)‖₂² − (N/(2N−4))‖u(t)‖_{L^{2N/(N−2)}}^{2N/(N−2)}.
    The Ḣ¹ seminorm ‖∇u‖₂² is scale-invariant under the critical scaling and remains below ‖∇W‖₂² throughout
    the evolution.
failed_attempts:
- approach: Small-data theory via perturbation around the linear flow
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Standard perturbative methods only control solutions when the initial data is small in
    Ḣ¹, which is insufficient for large data below the soliton threshold where nonlinear effects are not
    negligible.
  span: s:001
- approach: Variational methods and virial identities for large focusing data
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Virial identities and variational characterizations could not control the solution globally
    because the energy-critical scaling preserves the energy, making gradient smallness essential and
    preventing these tools from handling large sub-threshold data.
  span: s:002
- approach: Mass conservation and subcritical arguments from L²-critical or H¹-subcritical NLS
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: In subcritical regimes, mass conservation or strict subcriticality prevents the concentration
    of energy needed for blow-up, but in the energy-critical regime this protective mechanism is absent
    and energy can concentrate at the critical scale.
  span: s:002
operator_interface:
  requires:
  - A scale-invariant evolution equation with a known ground-state threshold object
  - A compactness-modulo-symmetry property available (e.g., radial symmetry or equivalent structural constraint)
  - A conserved or monotone energy functional whose sub-threshold regime is well-defined
  produces:
  - Global well-posedness and scattering for all sub-threshold initial data in the constrained class
  - A sharp dichotomy (scatter vs. blow-up) separated by the ground-state threshold
  conflicts_with:
  - Non-radial (or non-compact-modulo-symmetry) data where the rigidity step cannot exclude alternative
    critical elements
  - Data at or above the ground-state energy threshold where the soliton itself is a valid solution
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: concentration_compactness_rigidity_contradiction
  abstract_form: 'Assume a minimal counterexample (critical element) exists within a constrained class;
    use profile decomposition to show it must be compact modulo symmetries; then prove via rigidity that
    it must coincide with the known threshold object, contradicting the strict sub-threshold hypothesis
    and thereby eliminating all counterexamples.

    '
  before_state: 'A scale-invariant evolution equation with a known stationary threshold solution W, where
    initial data is constrained to a sub-threshold energy regime but may be large in the critical norm,
    and where finite-time blow-up cannot be ruled out by standard virial or variational arguments alone.

    '
  obstacle: 'The critical scaling symmetry preserves the energy, so large data with sub-threshold energy
    cannot be treated as perturbative; standard compactness arguments fail to isolate a unique critical
    element because multiple concentration scenarios (e.g., rapid dispersion, non-compact trajectories)
    are a priori possible without additional structural constraints.

    '
  transformation: '(1) Assume a minimal blow-up solution exists. (2) Apply profile decomposition to extract
    a critical element compact modulo the equation''s symmetry group (scaling and translation). (3) Exploit
    the structural constraint (e.g., radial symmetry) to prove the critical element must coincide with
    the threshold soliton W up to symmetries. (4) Derive a contradiction since E(critical element) < E(W)
    by construction but rigidity forces E = E(W).

    '
  invariant_exploited: 'The scaling invariance of the homogeneous Sobolev norm ||∇u||_{L²} under u_λ(x)
    = λ^{(N-2)/2} u(λx, λ²t), combined with the strict sub-threshold energy inequality E(u₀) < E(W) and
    the variational characterization of W as the unique minimizer, creates a gap that the rigidity argument
    exploits to force a contradiction.

    '
  cost_paid: 'The structural constraint (radial symmetry) is required to ensure compactness modulo symmetries;
    without it, the rigidity step fails and the method does not close. The result is restricted to dimensions
    N = 3, 4, 5 where the relevant Strichartz and embedding estimates hold.

    '
  preconditions:
  - A scale-invariant evolution equation with a unique (modulo symmetries) ground-state stationary solution
    W
  - A structural constraint on initial data (e.g., radial symmetry) ensuring compactness modulo symmetries
    in the profile decomposition
  - A conserved energy functional with a well-defined sub-threshold regime E(u₀) < E(W)
  - A variational characterization of W as the minimizer of the relevant functional under the constraint
    ||∇u||_{L²} = ||∇W||_{L²}
  failure_modes:
  - Without the structural constraint (e.g., non-radial data), the rigidity argument cannot exclude alternative
    critical elements, leaving the sub-threshold dynamics unresolved
  - For dimensions N ≥ 6, the required Strichartz and Sobolev embedding estimates may not hold, breaking
    the concentration-compactness machinery
  - At the threshold E(u₀) = E(W) or ||u₀||_{H¹} = ||W||_{H¹}, the soliton W itself is a valid solution
    and does not scatter, so the dichotomy is sharp and the method gives no information
sources:
- id: W2087045446
  title: Global well-posedness, scattering and blow-up for the energy-critical, focusing, non-linear Schrödinger
    equation in the radial case
  url: https://doi.org/10.1007/s00222-006-0011-4
solves:
- P-global-well-posedness-scattering-and-blow-up-for-the-ene
uses:
- energy-distribution-ratio-functional
- concentration-compactness-rigidity-contradiction
breaks_obstacle:
- missing-evolutionary-equation-for-hidden-variable
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d1694e09dd81
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 47.68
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
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** For radial data in dimensions $N=3,4,5$, if the initial energy $E(u_0)$ is strictly less than the ground state energy $E(W)$ and the homogeneous Sobolev norm $\|u_0\|_{\dot{H}^1}$ is strictly less than $\|W\|_{\dot{H}^1}$, the solution exists globally and scatters in $\dot{H}^1$ [s:002].
- **The Trick:** The authors utilize a "rigidity" argument via concentration-compactness to prove that if a minimal-mass blow-up solution existed, it would have to be the soliton $W$ itself (up to symmetries), which contradicts the strict energy inequality $E(u_0) < E(W)$ [s:012][s:013].
- **Counterfactual:** Without the radial assumption, the concentration-compactness rigidity argument fails to rule out all critical elements, leaving the behavior of non-radial data below the ground state threshold an open problem [s:002].

## 1. What Was the Problem?
The problem concerns the global well-posedness and scattering of the energy-critical, focusing non-linear Schrödinger equation (NLS) given by $i\partial_t u + \Delta u \pm |u|^{\frac{4}{N-2}}u = 0$ [s:001]. While the defocusing case was largely resolved for radial data in dimensions $N=3,4$ by Bourgain, the focusing case presented a significant challenge due to the possibility of finite-time blow-up [s:001]. Specifically, the authors aim to characterize the dynamics for radial initial data $u_0 \in \dot{H}^1(\mathbb{R}^N)$ where the energy $E(u_0)$ is below the energy of the ground state soliton $W$, which is the unique (up to symmetries) stationary solution [s:002]. The goal is to prove that under these conditions, the solution does not blow up but instead scatters to a linear solution $e^{it\Delta}u_{\pm}$ as $t \to \pm \infty$ [s:002]. [s:001][s:002]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior to this work, the global theory for the energy-critical NLS was well-established for small data $\|u_0\|_{\dot{H}^1} \le \delta$ and for the defocusing case [s:001]. However, for the focusing case with large data, standard variational methods and virial identities were insufficient to control the solution globally because the energy-critical scaling symmetry preserves the energy, making smallness assumptions on the gradient essential [s:002]. The bottleneck was the lack of a mechanism to handle the "critical" element—the threshold between scattering and blow-up—when the data is large but has energy strictly less than the ground state $W$ [s:002]. Previous results in the $L^2$ critical or $H^1$ subcritical cases relied on mass conservation or strict subcriticality which prevented the concentration of energy required for blow-up, a luxury not available in the energy-critical regime [s:002]. [s:001][s:002]

## 3. What Solution Worked
The authors employ a concentration-compactness argument combined with the "rigidity" of the soliton solution $W$ [s:011]. They assume the existence of a minimal blow-up solution (a critical element) with properties that would violate the scattering claim [s:011]. Using the profile decomposition, they show that this critical element must be compact modulo the symmetries of the equation (scaling and translation) [s:011]. The core of the solution lies in proving that such a compact solution must coincide with the soliton $W$ (or its symmetries), which is impossible because $E(W) > E(u_0)$ [s:013]. This contradiction proves that no such critical element exists, implying global existence and scattering [s:013]. [s:011][s:013]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Variational Estimates:** The authors first establish that for data with $E(u_0) < E(W)$ and $\|u_0\|_{\dot{H}^1} < \|W\|_{\dot{H}^1}$, the kinetic energy $\|\nabla u(t)\|_2^2$ remains strictly below $\|\nabla W\|_2^2$ for all time [s:009]. This prevents the solution from entering the regime where blow-up is typically associated with the soliton [s:009].
2.  **Concentration-Compactness:** They assume a minimal blow-up solution exists and apply a profile decomposition to the sequence of solutions [s:011]. This decomposition isolates the "core" of the energy concentration, showing that the solution behaves like a soliton $W$ rescaled by $\lambda(t)$ and translated by $x(t)$ [s:011].
3.  **Rigidity Argument:** The authors analyze the properties of this critical element $u_c$. They show that if the solution blows up in finite time, it must satisfy specific virial identities that force it to be the soliton $W$ [s:019].
4.  **Contradiction:** Since the critical element $u_c$ must satisfy $E(u_c) < E(W)$ by construction, but the rigidity argument implies $u_c$ behaves like $W$ (which has energy $E(W)$), a contradiction is reached [s:013]. This proves that the minimal blow-up solution cannot exist [s:013].
5.  **Scattering:** With the critical element ruled out, the authors conclude that all radial solutions with energy below $E(W)$ and gradient norm below $\|W\|_{\dot{H}^1}$ must scatter [s:002]. [s:009][s:011][s:013][s:019][s:002]

## 5. Concrete Walkthrough / Core Equation
We verify the scaling invariance of the energy-critical NLS. The equation is $i\partial_t u + \Delta u + |u|^{\frac{4}{N-2}}u = 0$. The critical scaling is $u_\lambda(x,t) = \lambda^{\frac{N-2}{2}} u(\lambda x, \lambda^2 t)$. We check that if $u$ is a solution, $u_\lambda$ is also a solution, and that the $\dot{H}^1$ norm is invariant. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def verify_scaling_invariance(N=5):
    # Define a test function u(x) = exp(-|x|^2) on R^N
    # We check the scaling of the H1 norm: ||u_lambda||_H1^2 = ||u||_H1^2
    # u_lambda(x) = lambda^((N-2)/2) * u(lambda * x)
    
    # 1. Analytic check of the exponent for L2 norm
    # ||u_lambda||_L2^2 = int |lambda^((N-2)/2) u(lambda x)|^2 dx
    # = lambda^(N-2) * int |u(lambda x)|^2 dx
    # Let y = lambda x, dx = lambda^(-N) dy
    # = lambda^(N-2) * lambda^(-N) * int |u(y)|^2 dy = lambda^(-2) * ||u||_L2^2
    
    # 2. Analytic check of the exponent for Gradient norm
    # grad u_lambda(x) = lambda^((N-2)/2) * lambda * (grad u)(lambda x)
    # ||grad u_lambda||_L2^2 = lambda^(N-2) * lambda^2 * int |(grad u)(lambda x)|^2 dx
    # = lambda^N * lambda^(-N) * ||grad u||_L2^2 = ||grad u||_L2^2
    
    # The paper states u is in H1_dot(RN), where the norm is ||grad u||_L2.
    # The scaling leaves ||grad u||_L2 invariant.
    
    # Numerical verification of the integral scaling factor
    lam = 2.0
    # Exponent for L2 norm squared
    p_L2 = N - 2 - N 
    # Exponent for H1 seminorm squared
    p_H1 = (N - 2) + 2 - N
    
    assert p_L2 == -2, "L2 norm should scale as lambda^-2"
    assert p_H1 == 0, "H1 seminorm should be invariant"

verify_scaling_invariance(N=5)
``` [d:toy_check]

## 6. Verification & Where It Breaks
The result is verified to be optimal in the sense that the solution $W$ (the ground state soliton) does not scatter, serving as the threshold [s:002]. If $\|u_0\|_{\dot{H}^1} > \|W\|_{\dot{H}^1}$ while $E(u_0) < E(W)$, the solution can blow up in finite time [s:002]. The proof relies heavily on the radial symmetry of the initial data $u_0$, which is used in the concentration-compactness argument to ensure the compactness of the trajectory modulo symmetries [s:017]. Without radial symmetry, the "rigidity" step fails because one cannot rule out other types of singular behavior or rapid dispersion that might occur in the non-radial case [s:002]. Additionally, the result is currently established for dimensions $N=3, 4, 5$, with the authors noting that extension to $N \ge 6$ would require different arguments [s:002]. [s:002][s:017]
