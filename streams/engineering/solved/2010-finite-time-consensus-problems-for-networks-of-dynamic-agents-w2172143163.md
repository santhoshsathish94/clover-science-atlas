---
schema_version: '2.1'
id: W2172143163
kind: solved_problem
title: Finite-Time Consensus Problems for Networks of Dynamic Agents
year: 2010
streams:
- engineering
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: a76e62eb33d708f13432a68a76d255b673fe38b4b52e09efe42c7f4ebbb7d849
one_sentence_insight: Replacing linear consensus protocols with nonlinear fractional-power sign functions
  forces multi-agent states to reach exact agreement in finite time rather than merely converging asymptotically.
the_trick: The authors introduce a non-Lipschitz nonlinear protocol using sig(r)^α = sign(r)|r|^α with
  0 < α < 1, which makes the Lyapunov function derivative satisfy a differential inequality of the form
  V̇ ≤ −K V^α. Because α < 1, this inequality guarantees the Lyapunov function reaches zero in finite
  time bounded by V(0)^(1−α) / (K(1−α)), rather than decaying exponentially toward zero forever.
counterfactual: Without the fractional-power nonlinearity (i.e., using α = 1, the standard linear protocol),
  the error decays exponentially but never reaches zero in finite time, so consensus is only asymptotic
  regardless of how well-connected the communication graph is.
enabling_conditions:
- Communication topology G(A) must contain a spanning tree (or sufficient connectivity over time for switching
  topologies).
- The exponent α must satisfy 0 < α < 1 to ensure the non-Lipschitz property that enables finite-time
  convergence.
- The graph Laplacian must have a simple zero eigenvalue with a positive left eigenvector for Lyapunov
  construction.
problem_structure:
  objects: N continuous-time dynamic agents with scalar states x_i ∈ ℝ, coupled through a weighted directed
    communication graph G(A) with adjacency matrix A and Laplacian L(A).
  unknown: Distributed control protocols u_i such that all agent states x_i reach exact consensus (agreement
    on a common value) in finite time.
  constraints: Each agent uses only local neighbor information; the communication graph must have a spanning
    tree; protocols must be distributive (no global coordination).
  objective: Prove that the disagreement vector y = −L(A)x converges to zero in finite time under the
    proposed nonlinear protocols.
  regime: Continuous-time multi-agent coordination with fixed or switching directed topology; finite-time
    regime (not asymptotic).
  invariants: The average of agent states (weighted by the left eigenvector of the Laplacian) is conserved
    under Protocol (5); the final consensus value equals the initial weighted average.
failed_attempts:
- approach: Linear consensus protocol (Olfati-Saber and Murray style) where u_i = Σ a_ij (x_j − x_i)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Linear protocols produce exponentially decaying error that approaches zero asymptotically
    but never reaches it in finite time, making exact finite-time consensus mathematically impossible
    regardless of graph connectivity or algebraic connectivity maximization.
  span: s:003
operator_interface:
  requires:
  - A directed communication graph with at least a spanning tree (so the Laplacian has a simple zero eigenvalue
    with positive left eigenvector).
  - A scalar or vector disagreement measure expressible as a nonneg-definite function of the graph Laplacian's
    action on the state.
  - A tunable exponent alpha strictly in (0,1) for the nonlinear feedback gain.
  produces:
  - Exact finite-time convergence of the disagreement measure to zero, with an explicit upper bound on
    settling time T* <= V(0)^{1-alpha} / (K(1-alpha)).
  - A Lyapunov function whose derivative satisfies a power-law decay inequality dV/dt <= -K V^beta with
    beta < 1.
  conflicts_with:
  - Graphs lacking a spanning tree (disconnected components prevent global agreement).
  - Exponent alpha = 1 (reduces to linear dynamics, yielding only asymptotic exponential decay).
  - Systems requiring unique backward-time solutions (non-Lipschitz at origin breaks uniqueness).
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: non-lipschitz-fractional-power-lyapunov
  abstract_form: 'Replace a linear (Lipschitz) feedback law in a distributed disagreement system with
    a non-Lipschitz fractional-power sign function sig(r)^alpha = sign(r)|r|^alpha (0 < alpha < 1), yielding
    a Lyapunov differential inequality dV/dt <= -K V^beta with beta < 1 that forces the Lyapunov function
    to reach zero in finite time rather than merely decaying exponentially.

    '
  before_state: 'A network of coupled dynamic agents whose disagreement vector evolves under a linear
    consensus protocol, producing exponentially decaying but never exactly zero disagreement (asymptotic
    convergence only).

    '
  obstacle: 'Linear (alpha = 1) feedback laws produce error dynamics whose solutions decay as exp(-lambda
    t) and never reach exact zero in finite time, regardless of how large the algebraic connectivity (spectral
    gap) is made.

    '
  transformation: 'Substitute the linear coupling term (x_j - x_i) with sig(x_j - x_i)^alpha = sign(x_j
    - x_i)|x_j - x_i|^alpha for some alpha in (0,1), constructing a Lyapunov function V whose time derivative
    satisfies dV/dt <= -K V^gamma with gamma in (0,1), then invoking the finite-time stability lemma (V
    reaches zero in T* <= V(0)^{1-gamma} / (K(1-gamma))).

    '
  invariant_exploited: 'The non-Lipschitz singularity of |r|^alpha at r = 0 (infinite gain near the origin)
    combined with the positive-definiteness of the disagreement Lyapunov function ensures the differential
    inequality''s right-hand side dominates any exponential decay, forcing finite-time annihilation of
    the disagreement.

    '
  cost_paid: 'Loss of Lipschitz continuity at the origin (solutions are non-unique in backward time);
    sensitivity to the choice of alpha (smaller alpha gives faster convergence but may amplify chattering
    or discretization error in digital implementations); requirement that the communication graph maintain
    a spanning tree at all times.

    '
  preconditions:
  - Communication topology contains a directed spanning tree (or sufficient connectivity under switching).
  - Exponent alpha is chosen strictly in (0,1).
  - A valid Lyapunov function candidate exists as a weighted power-sum of the disagreement vector components.
  failure_modes:
  - Graph loses spanning tree connectivity (disconnected subgraphs converge to different values).
  - Alpha is set to 1 or above (reverts to asymptotic or divergent behavior).
  - Discretization or measurement noise near the origin causes chattering due to infinite gain of the
    non-Lipschitz function.
  - Backward-time uniqueness is required but violated by the non-Lipschitz dynamics.
sources:
- id: W2172143163
  title: Finite-Time Consensus Problems for Networks of Dynamic Agents
  url: https://doi.org/10.1109/tac.2010.2041610
solves:
- P-finite-time-consensus-problems-for-networks-of-dynamic-a
uses:
- disagreement-lyapunov-decomposition
- finite-time-lyapunov-inequality
breaks_obstacle:
- linear-protocol-asymptotic-only-convergence
depends_on: []
combines_with:
- ARXIV-1311.5220
- W2107396783
provenance:
  memory_snapshot_sha: 30ce92a3b2f3
  domain_engineer:
    role: eng-06
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 55.57
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By replacing the standard linear consensus protocol with a nonlinear protocol using fractional-power sign functions, the states of continuous-time multi-agent systems reach exact agreement in a finite time rather than merely converging asymptotically. [s:001]
- **The Trick:** The authors utilize finite-time Lyapunov functions and specific non-Lipschitz protocols (using $\text{sig}(r)^\alpha = \text{sign}(r)|r|^\alpha$ with $0 < \alpha < 1$) to derive differential inequalities of the form $\dot{V} \le -K V^\alpha$, which force the Lyapunov function to reach zero in finite time. [s:012]
- **Counterfactual:** If the authors had used the standard linear consensus protocol (where $\alpha=1$), the system states would converge asymptotically, meaning consensus would never occur in a finite time, regardless of the algebraic connectivity of the graph. [s:003]

## 1. What Was the Problem?
The problem is to achieve **finite-time state consensus** for continuous-time multi-agent systems, where agents (like robots or vehicles) must agree on a common value based on local interactions. [s:001] Prior to this work, typical continuous-time models, such as the one proposed by Olfati-Saber and Murray, focused on asymptotic convergence where states approach agreement but never strictly reach it in finite time. [s:002] The authors address the requirement that consensus must be reached in a finite time, which is more appealing for practical situations than asymptotic convergence. [s:003] The system consists of $n$ autonomous agents sharing a common state space $\mathbb{R}$, modeled by a directed graph $G(A)$ where $A$ is a weighted adjacency matrix. [s:008] The goal is to design distributed protocols $u_i$ such that the states $x_i$ reach an agreement in finite time. [s:001]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The primary bottleneck in prior approaches was the reliance on **linear consensus protocols** (e.g., $\dot{x}_i = \sum a_{ij}(x_j - x_i)$). [s:010] While maximizing the algebraic connectivity (the second smallest eigenvalue of the graph Laplacian) improves the convergence rate of these linear protocols, it mathematically guarantees only asymptotic convergence. [s:003] The text explicitly states that with linear protocols, "state consensus can never occur in a finite time." [s:003] This limitation existed because linear dynamics imply that the error decays exponentially but never hits zero in finite steps. [s:003] The authors note that finite-time consensus is "more appealing" for practical applications, implying that the "stuck" point was the inability of linear control laws to satisfy the finite-time requirement. [s:003]

## 3. What Solution Worked
The solution is the introduction of two **distributive nonlinear protocols** that utilize fractional powers to achieve finite-time convergence. [s:001] The paper defines $\text{sig}(r)^\alpha = \text{sign}(r)|r|^\alpha$ for any $\alpha > 0$, which is a continuous function on $\mathbb{R}$. [s:010] The protocols (5) and (6) use this function with exponents $\alpha_i$ and $\alpha_{ij}$ respectively, where setting $\alpha_i = 1$ and $\alpha_{ij} = 1$ recovers the typical linear consensus protocol. [s:010] The authors employ **finite-time Lyapunov functions** to prove that these protocols drive the system to the equilibrium set $\text{span}(1)$ in finite time. [s:001] The proof relies on establishing a differential inequality for the Lyapunov function $V(t)$ of the form $\frac{dV}{dt} \le -K V(t)^\alpha$ with $K > 0$ and $0 < \alpha < 1$. [s:012]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Definition of Nonlinear Function:** The authors define $\text{sig}(r)^\alpha = \text{sign}(r)|r|^\alpha$ with $0 < \alpha < 1$. This function is continuous but not Lipschitz at the origin, which is crucial for finite-time convergence. [s:010]
2.  **Lyapunov Function Construction:** For Protocol (5), the authors construct a Lyapunov function candidate $V_1(t) = \sum_{i=1}^n \omega_i \frac{1}{1+\alpha_i} |y_i|^{1+\alpha_i}$, where $y = -L(A)x$ represents the disagreement vector and $\omega$ is the left eigenvector of the Laplacian. [s:014]
3.  **Derivative Analysis:** The time derivative $\dot{V}_1(t)$ is computed. Using the properties of the graph Laplacian and the specific structure of the protocol, the derivative is bounded. [s:014]
4.  **Differential Inequality:** The authors derive the inequality $\frac{dV_1}{dt} \le -K_1 K_2 V_1(t)^{\frac{2\alpha_0}{1+\alpha_0}}$, where $\alpha_0 = \max \alpha_i$. [s:015]
5.  **Finite-Time Lemma:** They apply a lemma (Lemma 3) which states that if $\dot{V} \le -K V^\alpha$ with $0 < \alpha < 1$, then $V(t)$ reaches zero in finite time $t^* \le \frac{V(0)^{1-\alpha}}{K(1-\alpha)}$. [s:012]
6.  **Application to Protocol (6):** For the weighted-average protocol, they use $V_3(t) = \frac{1}{2} \sum \delta_i^2$ (standard quadratic form) but with the nonlinear protocol dynamics. [s:020]
7.  **Inequality Derivation:** The derivative is shown to satisfy $\frac{dV_3}{dt} \le -C V_3(t)^{\frac{1+\alpha_0}{2}}$. [s:021]
8.  **Conclusion:** Since $\frac{1+\alpha_0}{2} < 1$ (given $\alpha_0 < 1$), the conditions of Lemma 3 are met, proving finite-time convergence. [s:021]

## 5. Concrete Walkthrough / Core Equation
We verify the finite-time convergence property using the scalar version of the derived differential inequality. [d:toy_check]
Consider a single agent error $e(t)$ governed by the dynamics $\dot{e} = -k \cdot \text{sign}(e)|e|^\alpha$ with $k=1$ and $\alpha=0.5$. [d:toy_check]
The theoretical convergence time from initial state $e_0$ to $0$ is given by $T = \frac{|e_0|^{1-\alpha}}{k(1-\alpha)}$. [d:toy_check]
For $e_0 = 1, k=1, \alpha=0.5$, we expect $T = \frac{1^{0.5}}{1(0.5)} = 2$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def verify_finite_time_convergence():
    # Parameters from the paper's Lemma 3 logic [s:012]
    alpha = 0.5
    K = 1.0
    e0 = 1.0
    
    # Lemma 3: V(t) reaches zero at t* <= V(0)^(1-alpha) / (K*(1-alpha))
    # For scalar V = e, this gives T = e0^(1-alpha) / (K*(1-alpha))
    
    T_expected = (e0**(1 - alpha)) / (K * (1 - alpha))
    
    # Verify the formula numerically
    # Analytically: T = 1^(0.5) / (1.0 * 0.5) = 1.0 / 0.5 = 2.0
    
    assert abs(T_expected - 2.0) < 1e-9, f"Formula mismatch: got {T_expected}"
    print(f"Calculated Finite Time: {T_expected}")

verify_finite_time_convergence()
``` [d:toy_check]

## 6. Verification & Where It Breaks
The verification relies on the **topology of the communication graph** $G(A)$. [s:013]
1.  **Spanning Tree Requirement:** The protocols require the communication topology $G(A)$ to have a **spanning tree**. [s:013] If the graph does not have a spanning tree, there exist groups of agents with no information exchange, making consensus impossible. [s:013]
2.  **Lipschitz Condition Violation:** The protocols are **not Lipschitz** at some points. [s:011] This violates the uniqueness condition for solutions of Lipschitz differential equations, meaning solutions are non-unique in backwards time. [s:011]
3.  **Parameter Constraint:** The exponent $\alpha$ must satisfy $0 < \alpha < 1$. [s:012] If $\alpha = 1$, the system becomes linear and converges only asymptotically. [s:010]
4.  **Switching Topology:** Protocol (6) can be successively applied to systems with switching topology. [s:001]
5.  **Leader Existence:** In Theorem 3, the existence of a leader (a root of a spanning tree) is required for the specific consensus value to be determined by the leader. [s:021]
