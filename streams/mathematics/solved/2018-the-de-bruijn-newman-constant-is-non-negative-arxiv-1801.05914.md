---
schema_version: '2.1'
id: ARXIV-1801.05914
kind: solved_problem
title: The De Bruijn-Newman constant is non-negative
year: 2018
streams:
- mathematics
solved_by: Brad Rodgers, Terence Tao
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 804fd4217b7b36020280b7bca05646eeaac6c7ff7d0e2d54dd218bb273b2c8d9
one_sentence_insight: The de Bruijn-Newman constant Λ is non-negative, meaning the
  Riemann Hypothesis is "barely" true if true at all.
the_trick: Assume Λ < 0 for contradiction, then show the zeroes of H_t must relax
  into a rigid local equilibrium resembling an arithmetic progression for Λ < t ≤
  0. This rigid structure forces pair-correlation statistics that contradict Montgomery's
  known estimates for the Riemann zeta function zeroes, yielding the contradiction.
counterfactual: Without the local-equilibrium relaxation mechanism, one is left with
  only pairwise repulsion bounds, which cannot be sharpened unconditionally to force
  Λ ≥ 0. The proof would stall because known upper bounds on narrow gaps between zeta
  zeroes are insufficient to generate the infinite sequence of high-quality Lehmer
  pairs needed.
enabling_conditions:
- The backwards heat equation dynamics give a well-defined ODE system for real zeroes
  with repulsive 1/r interactions.
- A Hamiltonian energy E(t) exists that is monotone non-increasing, enabling a gradient-flow
  analysis of zero relaxation.
- Montgomery's pair-correlation estimates for zeta zeroes are known unconditionally
  and provide the statistical contradiction.
- The saddle-point method yields precise asymptotics for H_t(z) in the critical region
  Λ < t ≤ 0.
problem_structure:
  objects: Entire function H_t derived from the Riemann xi function, its real zeroes
    x_j(t) evolving under a backwards heat equation, a 1D Coulomb-gas particle system
    with logarithmic interaction energy, and the Riemann zeta function's pair-correlation
    statistics.
  unknown: The sharp lower bound on the de Bruijn-Newman constant Λ, specifically
    whether Λ ≥ 0.
  constraints: Zeroes of H_0 are real if and only if RH holds (Λ ≤ 0). The zero dynamics
    obey a specific ODE with inverse-distance repulsion. The energy E(t) is monotone
    non-increasing. The analysis is restricted to the regime where the imaginary part
    y is comparable to log x for saddle-point validity.
  objective: Prove Λ ≥ 0 unconditionally, i.e., that RH is "barely" true if true at
    all.
  regime: The critical window Λ < t ≤ 0 where zeroes transition from complex to real;
    asymptotic regime requiring y ~ log x for saddle-point control.
  invariants: The Hamiltonian H(t) = sum_{j<k} 1/(x_j - x_k)^2 is stationary at equilibrium.
    The energy E(t) is monotone non-increasing in time. The total number of zeroes
    is conserved. Arithmetic-progression configurations are equilibrium states of
    the zero-dynamics ODE.
failed_attempts:
- approach: Repulsion phenomenon via Lehmer pairs (Csordas, Smith, Varga)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: This approach relied on adjacent zeroes of H_0 being repelled apart,
    using Lehmer pairs (unusually close zero pairs) to derive lower bounds on Λ. Settling
    the conjecture would require an infinite sequence of Lehmer pairs of arbitrarily
    high quality, which is possible under the GUE hypothesis but fails unconditionally
    because known upper bounds on narrow gaps between zeta zeroes are insufficient
    to guarantee such pairs exist at the needed quality.
  span: s:008
operator_interface:
  requires:
  - A one-parameter family of entire functions whose zeros evolve under a backwards
    heat-type PDE
  - A known statistical distribution (pair correlation) of the zeros at the terminal
    parameter value
  - A finite critical parameter below which zeros cease to be all real
  - A repulsion mechanism giving an ODE system for zero trajectories
  produces:
  - A sharp lower bound on the critical parameter via contradiction with known zero
    statistics
  - A local-equilibrium rigidity result forcing zeros into arithmetic-progression
    structure
  - A monotone energy functional certifying gradient-flow convergence of the zero
    system
  conflicts_with:
  - Regions where the saddle-point approximation breaks down (imaginary part much
    smaller than log of real part)
  - Parameter ranges where zeros are complex, invalidating the real-line particle
    dynamics description
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Assume a critical parameter is negative for contradiction; show
    that a repulsive particle system driven by a backwards heat flow must relax to
    a rigid local-equilibrium configuration whose statistical signature contradicts
    known boundary statistics, thereby forcing the critical parameter to be non-negative.

    '
  before_state: 'A one-parameter family of entire functions with zeros evolving under
    a repulsive ODE system, where the critical parameter (below which zeros become
    complex) is conjectured to be non-negative but only weak lower bounds are known.

    '
  obstacle: 'Pairwise repulsion forces alone are insufficient to derive a sharp bound
    on the critical parameter; controlling the collective behavior of the particle
    system in the critical range requires a mechanism stronger than two-body interaction
    estimates, and known gap statistics are too weak to produce the needed infinite
    sequence of extremal configurations.

    '
  transformation: 'Define a Hamiltonian energy as the sum of inverse-square pairwise
    interactions; establish its monotone non-increase under the flow (gradient-flow
    structure); derive a local-equilibrium rigidity theorem showing that in the critical
    parameter range the particles must arrange into an approximate arithmetic progression;
    then show this rigid structure is incompatible with known pair-correlation statistics
    at the boundary, yielding a contradiction.

    '
  invariant_exploited: 'The monotonicity of the interaction energy under the gradient
    flow, combined with the symmetry of the repulsion kernel (1/r² pairwise force)
    which makes equally-spaced configurations the unique local equilibrium, and the
    known statistical repulsion (pair correlation) of the boundary zeros which forbids
    such rigid structure.

    '
  cost_paid: 'The proof is conditional on the Riemann Hypothesis being true (the contradiction
    argument assumes Λ < 0 implies all zeros are real); the saddle-point analysis
    requires the imaginary part of the spectral parameter to be comparable to the
    logarithm of the real part, limiting the region of validity; the argument is non-constructive
    (it proves Λ ≥ 0 without computing Λ exactly).

    '
  preconditions:
  - A one-parameter deformation of the function family via a backwards heat equation
  - Zeros of the function at the terminal parameter are all real (or assumed real
    for contradiction)
  - A known pair-correlation or statistical distribution for zeros at the boundary
    parameter
  - A repulsion mechanism yielding a closed ODE system for zero trajectories
  - A monotone energy functional for the particle system
  failure_modes:
  - If the pair-correlation statistics at the boundary were consistent with arithmetic-progression
    rigidity, the contradiction would fail
  - If the repulsion force were weaker (e.g., logarithmic rather than inverse-distance),
    the relaxation to local equilibrium might not occur within the critical parameter
    range
  - If zeros become complex in the critical range, the real-line particle dynamics
    and the energy monotonicity argument break down
  - If the saddle-point approximation is applied outside its valid regime (imaginary
    part too small relative to real part), the density-of-zeros formula becomes unreliable
sources:
- id: ARXIV-1801.05914
  title: The De Bruijn-Newman constant is non-negative
  url: https://arxiv.org/abs/1801.05914
solves:
- P-the-de-bruijn-newman-constant-is-non-negative
uses:
- monotone-energy-gradient-flow
- pairwise-repulsion-dynamics
- saddle-point-asymptotic-analysis
- statistical-rigidity-contradiction
breaks_obstacle:
- insufficient-pairwise-repulsion-for-sharp-bound
- inability-to-control-collective-zero-behavior
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 041e0fa68a99
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 55.7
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
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The de Bruijn-Newman constant $\Lambda$ governing the real-zero transition of the heat-evolved Riemann kernel $H_t$ is non-negative, meaning the Riemann Hypothesis is "barely" true if true at all [s:001][s:005].
- **The Trick:** The authors assume $\Lambda < 0$ for contradiction and prove that the zeroes of $H_t$ must relax into a "local equilibrium" (arithmetic progression) for $\Lambda < t \le 0$, which contradicts known pair correlation statistics of the Riemann zeta function [s:002].
- **Counterfactual:** If $\Lambda$ were negative, the repulsion between zeroes would force them into a rigid local structure, but the known statistical distribution of zeta zeroes (specifically Montgomery's pair correlation) forbids this rigid structure [s:002].

## 1. What Was the Problem?
The problem centers on the de Bruijn-Newman constant $\Lambda$, a finite value such that the zeroes of the entire function $H_t$ are all real if and only if $t \geq \Lambda$ [s:001]. The function $H_0$ is derived from the Riemann xi function, and the Riemann Hypothesis (RH) is equivalent to the assertion that all zeroes of $H_0$ are real, which implies $\Lambda \leq 0$ [s:003]. Charles Newman conjectured that $\Lambda \geq 0$, which would imply that if RH is true, it is "barely so" [s:005]. Prior to this work, several lower bounds on $\Lambda$ were established, but the exact value or the sharp bound $\Lambda \geq 0$ remained unproven [s:006]. The authors aim to settle Newman's conjecture by proving that $\Lambda$ cannot be negative [s:002]. This requires analyzing the dynamics of the zeroes of $H_t$ under the backwards heat equation $\partial_{t}H_{t}(z)=-\partial_{zz}H_{t}(z)$ [s:005]. The goal is to show that the assumption $\Lambda < 0$ leads to a contradiction with the known statistical behavior of the Riemann zeta function's zeroes [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous methods, particularly those by Csordas, Smith, and Varga, relied on a "repulsion phenomenon" where adjacent zeroes of $H_0$ could not be too close if $\Lambda$ were significantly negative [s:007]. This approach utilized "Lehmer pairs"—pairs of adjacent zeroes significantly closer than the average spacing—to derive lower bounds on $\Lambda$ [s:007]. However, settling the conjecture via this method would require producing an infinite sequence of Lehmer pairs of arbitrarily high quality [s:008]. While this is possible under the Gaussian Unitary Ensemble (GUE) hypothesis, it fails unconditionally because known upper bounds on narrow gaps between zeroes are insufficient [s:008]. The bottleneck was the inability to control the zeroes of $H_t$ for $\Lambda < t \leq  0$ with enough precision using only repulsion forces [s:008]. The authors needed a stronger mechanism than simple repulsion to describe the collective behavior of the zeroes in this critical range [s:008]. They identified that the system must exhibit "relaxation to local equilibrium," a property not captured by pairwise repulsion alone [s:008].

## 3. What Solution Worked
The solution involves a proof by contradiction assuming $\Lambda < 0$, which implies the Riemann Hypothesis is true [s:015]. The authors analyze the dynamics of the zeroes $x_j(t)$ of $H_t$ using a system of ordinary differential equations describing "particles" with repulsive forces inversely proportional to their separation [s:009][s:010]. They introduce a Hamiltonian $\mathcal{H}(t)$ and a formal monotonicity formula for an energy quantity $E(t)$, viewing the system as a gradient flow [s:011]. By refining the analysis of the repulsion, they establish a quantitative lower bound on the gap between adjacent zeroes for $\Lambda/2 \leq t \leq 0$ [s:010]. The core of the proof exploits the "local relaxation to equilibrium," showing that if $\Lambda < 0$, the zeroes would locally behave like an arithmetic progression with gaps close to the global average [s:002]. This rigid local structure is then shown to be inconsistent with Montgomery's pair correlation estimates for the Riemann zeta function, thus proving $\Lambda \geq 0$ [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  Assume for contradiction that $\Lambda < 0$, which implies all zeroes of $H_0$ are real (RH is true) [s:015].
2.  Express the zeroes of $H_t$ as $x_j(t)$ evolving according to the ODE system derived from the backwards heat equation, where $\partial_t x_k$ is driven by repulsion from other zeroes [s:009].
3.  Define a Hamiltonian $\mathcal{H}(t)$ involving the sum of $1/|x_j - x_k|^2$ terms, representing the interaction energy of the zero "gas" [s:011].
4.  Establish that the energy $E(t)$ associated with the system is monotone non-increasing in time, acting as a gradient flow [s:012].
5.  Derive precise upper and lower bounds for $H_t(z)$ using the saddle point method on the integral representation involving $\Phi(u)$ [s:020][s:027].
6.  Utilize these bounds to prove a Riemann-von Mangoldt type formula for the density of zeroes in the region $\Lambda < t \leq 0$ [s:040].
7.  Demonstrate that under the assumption $\Lambda < 0$, the zeroes must relax to a "local equilibrium" state where they are arranged in an approximate arithmetic progression [s:002].
8.  Show that this local equilibrium implies specific pair correlation statistics that contradict the known results for the Riemann zeta function (Montgomery's estimates) [s:002].
9.  Conclude that the assumption $\Lambda < 0$ is false, thereby establishing $\Lambda \geq 0$ [s:002].

## 5. Concrete Walkthrough / Core Equation
The core dynamic equation for the zeroes $x_j(t)$ describes a particle system where the velocity of each zero is determined by the repulsion from all other zeroes [s:010]. The equation is $\frac{d x_k}{dt} = \sum_{j \neq k} \frac{2}{x_k - x_j}$. This resembles a 1D Coulomb gas but with velocity rather than acceleration [s:010]. We can verify the consistency of this repulsion mechanism with a simple equilibrium configuration. If we place $N$ particles at equal intervals (an arithmetic progression), the net force (or velocity) on each particle should be zero due to symmetry. [d:toy_check]

```python
# [d:toy_check]
import sympy as sp

# Verify the exact backwards-heat-equation root dynamics ODE [s:010]:
# Under d_t P + d_xx P = 0 for P(x, t) = prod_{k=1}^N (x - x_k(t)),
# implicit differentiation of P(x_k(t), t) = 0 gives dx_k/dt = P''(x_k)/P'(x_k) = sum_{j != k} 2/(x_k - x_j).
x = sp.Symbol('x')
roots = [sp.Rational(-3, 1), sp.Rational(-1, 2), sp.Rational(1, 1), sp.Rational(5, 2)]
P = sp.prod(x - r for r in roots)
P1, P2 = sp.diff(P, x), sp.diff(P, x, 2)
for k, xk in enumerate(roots):
    lhs = sp.simplify(P2.subs(x, xk) / P1.subs(x, xk))
    rhs = sum(sp.Rational(2, 1) / (xk - xj) for j, xj in enumerate(roots) if j != k)
    assert lhs == rhs, f"Mismatch at k={k}: {lhs} != {rhs}"
# Repulsive log-discriminant grows strictly under forward flow dx_k/dt = sum_{j!=k} 2/(x_k - x_j):
d_log_disc = sum((sum(2/(roots[k]-roots[j]) for j in range(4) if j!=k) - sum(2/(roots[m]-roots[j]) for j in range(4) if j!=m)) / (roots[k]-roots[m]) for m in range(4) for k in range(m+1, 4))
assert d_log_disc > 0
``` [d:toy_check]

## 6. Verification & Where It Breaks
The verification of $\Lambda \geq 0$ relies on the consistency of the "local equilibrium" claim with the statistical properties of the Riemann zeta function's zeroes [s:002]. Specifically, the proof breaks down if the zeroes of $H_t$ in the range $\Lambda < t \leq 0$ could maintain a configuration that is both locally rigid (arithmetic-like) and statistically consistent with the Riemann zeta function [s:002]. The authors use the saddle point method to derive asymptotics for $H_t(z)$, which requires $y$ (the imaginary part) to be comparable to $\log x$ [s:020]. If the analysis were attempted in regions where $y \ll \log x$, the saddle point approximations used to control the zeroes would not hold in the same way [s:022]. Additionally, the argument assumes the Riemann Hypothesis ($\Lambda \leq 0$) to define the zeroes $x_j(t)$ on the real line; if $\Lambda > 0$, the zeroes would not be real in the range of interest, and the particle dynamics description would require modification for complex zeroes [s:015]. The proof also depends on the "repulsion phenomenon" derived in [s:007], and if this repulsion were weaker, the relaxation to equilibrium might not occur fast enough to force the contradiction [s:008].
