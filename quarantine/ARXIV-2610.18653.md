---
schema_version: '2.1'
id: ARXIV-2610.18653
kind: solved_problem
title: 'Extending the mean first-passage-time formalism to the reconstruction of high free-energy barriers:
  A top-start approach'
year: 2026
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 18b2a03d43a7ef9f080f093a3ae4421ed0e331d6538ac7f09bab110975c941c4
one_sentence_insight: Starting trajectories near the barrier top instead of waiting for spontaneous crossings
  makes free-energy reconstruction feasible for high barriers.
the_trick: Rather than initializing trajectories in a metastable basin and waiting for them to spontaneously
  cross a high barrier, the top-start scheme launches trajectories from near the barrier top and reconstructs
  the free-energy profile from their subsequent evolution away from the barrier into lower-free-energy
  regions. The method uses a two-region construction where each side of the barrier is treated separately,
  then shows via transition-matrix and Markov-chain arguments that the same information can be recovered
  from a single top-start simulation exploring both sides.
counterfactual: Without the top-start trick, conventional MFPT sampling requires trajectories to spontaneously
  reach the barrier from a low-free-energy basin, but escape times grow exponentially with barrier height,
  making adequate barrier-region statistics computationally infeasible for high barriers.
enabling_conditions:
- One-dimensional diffusive dynamics with Markovian transition probabilities
- Known equilibrium Boltzmann distribution relating steady-state probability to free energy
- Ability to place reflecting and absorbing boundaries at controlled positions
- Hill relation connecting MFPT to steady-state flux for flux normalization
- Interior evaluation points chosen away from boundaries where auxiliary function B(x) vanishes
problem_structure:
  objects: One-dimensional free-energy landscape U(x), mean first-passage-time function τ(x), steady-state
    probability distribution P_st(x), auxiliary reconstruction function B(x), absorbing and reflecting
    boundaries, Brownian particle in a potential well.
  unknown: The one-dimensional free-energy profile βU(x) reconstructed from dynamical observables τ(x)
    and P_st(x).
  constraints: Markovian dynamics assumed; equilibrium distribution follows Boltzmann form; reflecting
    boundary at a with zero derivative of τ; absorbing boundaries where P_st vanishes; each regional profile
    determined only up to an additive constant requiring a matching procedure.
  objective: Accurately reconstruct the free-energy landscape βU(x) from measurable MFPT and steady-state
    distributions, validated against exact transition-matrix benchmarks.
  regime: Activated (high-barrier) regime where escape times scale exponentially with barrier height,
    spanning low, medium, and high free-energy barriers in one-dimensional stochastic dynamics.
  invariants: Hill relation τ(b) = ±1/J linking MFPT at absorbing boundary to steady-state flux; Boltzmann
    relation between equilibrium distribution and free energy; transition-matrix equivalence between discrete
    Markov chain and continuum diffusion.
failed_attempts:
- approach: Conventional MFPT sampling with trajectories initialized in a metastable basin waiting for
    spontaneous barrier crossings
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The characteristic escape time grows approximately exponentially with the free-energy
    barrier height, so for sufficiently high barriers the number of spontaneous crossings within feasible
    simulation times becomes vanishingly small, leaving inadequate statistics near the barrier region.
  span: s:008
- approach: Umbrella sampling with predefined reaction coordinate
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Umbrella sampling requires an appropriate predefined reaction coordinate and can be computationally
    demanding, limiting its applicability when the correct collective variable is unknown or when the
    landscape is complex.
  span: s:004
- approach: Transition path sampling and transition interface sampling
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These trajectory-based approaches focus on ensembles of reactive trajectories without
    directly reconstructing free-energy profiles, so they do not provide the free-energy landscape itself
    as output.
  span: s:004
operator_interface:
  requires:
  - A one-dimensional reaction coordinate on which stochastic dynamics are approximately Markovian
  - Ability to initialize trajectories at or near the barrier top (top-start seeding)
  - Reflecting boundary on one side and absorbing boundary on the other to define steady-state flux
  - Steady-state probability distribution P_st(x) obtainable from recycling or flux-balance protocol
  produces:
  - Free-energy profile beta*U(x) up to an additive constant per region, reconstructed from tau(x) and
    P_st(x) via auxiliary function B(x)
  - Mean first-passage times tau(x) as a function of position along the reaction coordinate
  - Exact discrete benchmarks via transition-matrix formulation for validation
  conflicts_with:
  - Evaluation at reflecting or absorbing boundaries where B(x) vanishes and logarithmic/integral terms
    diverge
  - Systems where the reaction coordinate is not known a priori or dynamics are non-Markovian on the chosen
    coordinate
  - Regions where the two-region additive constants cannot be matched by quadratic extrapolation to the
    common boundary
operator_card:
  operator_class: change_of_representation
  abstract_form: 'Re-seed stochastic trajectories at the top of a free-energy barrier rather than in a
    metastable basin, then reconstruct the underlying potential profile from the resulting mean first-passage
    times and steady-state distribution via an auxiliary integral function, converting an exponentially
    rare-event sampling problem into a tractable local-dynamics measurement.

    '
  before_state: 'A stochastic system on a one-dimensional coordinate with an unknown free-energy landscape
    containing a high barrier, where spontaneous barrier-crossing trajectories are exponentially rare
    and cannot be adequately sampled within feasible computation time.

    '
  obstacle: 'The characteristic escape time from a metastable basin grows approximately exponentially
    with barrier height, so the number of spontaneous barrier-crossing events available for statistical
    reconstruction decreases exponentially, making conventional bottom-start sampling of the MFPT and
    steady-state distribution infeasible for high barriers.

    '
  transformation: '(1) Initialize trajectories near the barrier top instead of in a low-free-energy basin.
    (2) Measure the mean first-passage time tau(x) and steady-state distribution P_st(x) from trajectories
    evolving away from the barrier toward lower-free-energy regions. (3) Construct the auxiliary function
    B(x) from P_st(x) and tau(x) via an integral expression involving the cumulative steady-state weight
    and the normalized MFPT difference. (4) Recover the free-energy profile beta*U(x) by integrating 1/B(x)
    and taking the logarithm of B(x) relative to a reference point. (5) For a two-region setup, repeat
    on each side of the barrier and match the two profiles at the common boundary by quadratic extrapolation
    of interior points.

    '
  invariant_exploited: 'The Hill relation (MFPT at the absorbing boundary equals the inverse steady-state
    flux) and the exact correspondence between the Fokker-Planck steady-state distribution and the MFPT
    field, which together allow the drift and diffusion coefficients—and hence the free-energy profile—to
    be algebraically recovered from two measurable dynamical quantities without requiring spontaneous
    barrier crossings.

    '
  cost_paid: '(1) The reconstruction is valid only in the interior of each region; boundary points where
    B(x) vanishes are excluded. (2) Each regional profile is determined only up to an additive constant,
    requiring a separate matching procedure (quadratic extrapolation of six interior points) to join two-region
    reconstructions. (3) The method assumes Markovian dynamics along the chosen one-dimensional coordinate;
    non-Markovianity introduces systematic bias.

    '
  preconditions:
  - The stochastic dynamics along the chosen one-dimensional coordinate are approximately Markovian
  - A reflecting boundary and an absorbing boundary can be placed to define a non-equilibrium steady state
    with measurable flux
  - Trajectories can be initialized near the barrier top (top-start seeding is physically or computationally
    feasible)
  - The free-energy barrier is sufficiently well-defined along the chosen coordinate to identify the barrier
    top
  failure_modes:
  - At the reflecting boundary, the spatial derivative of tau vanishes so B(a) = 0 and the logarithmic/integral
    reconstruction diverges
  - At absorbing boundaries, P_st vanishes so B(x) is not directly evaluable
  - If the two-region additive constants cannot be reliably matched (e.g., poor quadratic fit near the
    common boundary), the combined profile is discontinuous
  - If the reaction coordinate is poor (dynamics strongly non-Markovian along it), the reconstructed profile
    carries systematic errors from hidden degrees of freedom
  dimension_preserving: false
  bijective: false
sources:
- id: ARXIV-2610.18653
  title: 'Extending the mean first-passage-time formalism to the reconstruction of high free-energy barriers:
    A top-start approach'
  url: https://arxiv.org/abs/2610.18653
solves:
- P-extending-the-mean-first-passage-time-formalism-to-the-r
uses:
- mean-first-passage-time-from-stochastic-trajectories
- steady-state-distribution-from-recycling-boundary-flux
- hill-relation-linking-mfpt-to-flux
- auxiliary-function-integral-reconstruction
breaks_obstacle:
- exponential-scaling-of-spontaneous-crossing-times-with-barrier-height
depends_on: []
combines_with:
- ARXIV-2210.02672
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 56.35
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The mean first-passage-time (MFPT) formalism reconstructs a one-dimensional free-energy profile from $\tau(x)$ and $P_{\mathrm{st}}(x)$, but conventional implementations fail for high barriers because spontaneous crossings are too rare to sample adequately [s:002][s:008].
- **The Trick:** Initiate trajectories near the barrier top and reconstruct the profile from their subsequent evolution away from the barrier toward lower-free-energy regions, rather than waiting for trajectories to spontaneously cross the barrier from a metastable basin [s:009].
- **Counterfactual:** Without this top-start approach, reconstructing free-energy landscapes for high-barrier systems requires prohibitively long simulations because adequate statistics near the barrier region cannot be obtained within feasible computational times [s:008][s:003].

## 1. What Was the Problem?
Rare events such as crystal nucleation in supercooled liquids involve waiting times much longer than microscopic dynamics timescales [s:002]. Direct molecular dynamics or Monte Carlo simulations become trapped in metastable basins and rarely sample the barrier region within feasible computational times [s:003]. The MFPT formalism developed by Wedekind and Reguera provides a direct connection between dynamical evolution and the underlying one-dimensional free-energy landscape [s:005]. However, its main limitation lies in its reliance on observing spontaneous barrier crossings [s:008]. For activated processes, the characteristic escape time grows approximately exponentially with the free-energy barrier height, making spontaneous barrier crossings increasingly rare as the barrier increases [s:008]. This sampling inefficiency complicates both the estimation of transition rates and the reconstruction of free-energy landscapes for high-barrier systems [s:003][s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck is exponential scaling of escape times with barrier height [s:008]. Conventional MFPT sampling requires trajectories initialized in a low-free-energy region to spontaneously reach the barrier, but for sufficiently high barriers, adequate statistics near the barrier region require prohibitively long simulations [s:008]. Existing methods like umbrella sampling require an appropriate predefined reaction coordinate and can be computationally demanding [s:004]. Trajectory-based approaches such as transition path sampling and transition interface sampling focus on ensembles of reactive trajectories without directly reconstructing free-energy profiles [s:004]. The MFPT formalism's reliance on spontaneous barrier crossings becomes increasingly inefficient as barrier height increases, because the characteristic escape time grows approximately exponentially with the free-energy barrier height [s:008]. This limited exploration of phase space near the top of the barrier complicates both the estimation of transition rates and accurate reconstruction of free-energy landscapes [s:003].

## 3. What Solution Worked
The top-start scheme initiates trajectories near the barrier top and reconstructs the free-energy profile from their subsequent evolution away from the barrier toward lower-free-energy regions [s:009]. Rather than waiting for trajectories initialized in a low-free-energy region to reach the barrier, top-start trajectories begin near the barrier top [s:009]. The method develops through a two-region construction where the two sides of the barrier are treated separately, then shows how the same information can be recovered using a single top-start simulation setup that allows trajectories to explore both sides of the barrier [s:009]. The connection between the two schemes is established using transition-matrix and Markov-chain arguments [s:009]. The reconstruction uses two key equations: an auxiliary function $B(x)$ defined in terms of $P_{\mathrm{st}}(x)$ and $\tau(x)$, and a direct formula yielding the free-energy profile $\beta U(x)$ from $B(x)$ [s:006][s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Establish the theoretical framework:** The Kramers problem concerns escape of a Brownian particle from a potential well across an activation barrier due to thermal fluctuations [s:013]. Markovian dynamics are assumed, where transition probability at each step depends only on the current state [s:014]. The equilibrium probability distribution follows the Boltzmann distribution $\rho_{\mathrm{eq}}(x) \propto e^{-\beta U(x)}$ [s:017].

2. **Define MFPT and steady-state quantities:** For one-dimensional diffusive dynamics, $\tau(x)$ is defined as the mean time required for a trajectory to reach target coordinate $x$ for the first time [s:023]. A reflecting boundary is placed at $a$, and trajectories are initialized at $x_0$ [s:023]. The steady-state distribution $P_{\mathrm{st}}(x)$ is obtained from a recycling mechanism where trajectories reaching the absorbing boundary are immediately returned to the initial position [s:026].

3. **Establish two-region construction:** Region A is the interval $[b_1,a]$ with absorbing boundary at $b_1<a$, while region B is the interval $[a,b_2]$ with absorbing boundary at $b_2>a$ [s:024]. The Hill relation connects MFPT to steady-state flux: $\tau_A(b_1)=-1/J_A$ and $\tau_B(b_2)=1/J_B$ [s:029].

4. **Reconstruct free-energy profiles:** For region B, the auxiliary function $B(x)$ is expressed in terms of $P_{\mathrm{st}}^B(x)$ and $\tau_B(x)$ [s:031]. The free-energy profile is reconstructed as $\beta U(x) = \beta U(x_R) + \ln[B(x)/B(x_R)] - \int_{x_R}^{x}dx'/B(x')$ [s:031]. For region A, the direction is reversed and $A(x) \equiv -\partial \tau_A(x)/\partial x$ [s:032].

5. **Implement top-start scheme:** Top-start trajectories begin near the barrier top and their subsequent evolution away from the barrier is used to construct the MFPT and steady-state statistics [s:009]. The transition-matrix formulation provides exact discrete benchmarks for the reconstructions [s:036][s:042].

## 5. Concrete Walkthrough / Core Equation
Consider a simple two-state system with a free-energy barrier. Let region B extend from reflecting boundary at $x=a$ to absorbing boundary at $x=b_2$. The core reconstruction equation for region B is:

$$\beta U(x) = \beta U(x_R) + \ln\left[ \frac{B(x)}{B(x_R)} \right] - \int_{x_R}^{x}\frac{dx'}{B(x')}$$

where $B(x) = -\frac{1}{P_{\mathrm{st}}^B(x)} \left[ \int_x^{b_2}P_{\mathrm{st}}^B(x')\,dx' + \frac{\tau_B(x)-\tau_B(b_2)} {\tau_B(b_2)} \right]$ [s:031].

For a toy example with linear free-energy landscape $\beta U(x) = \alpha x$ on $[0,1]$ with constant diffusion $D(x) = D_0$, the steady-state distribution and MFPT can be computed analytically. The reconstruction should recover the linear profile. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy example: linear free-energy landscape beta*U(x) = alpha*x on [0, L]
# with constant diffusion D0, reflecting boundary at a=0, absorbing at b=L.
alpha = 2.0
D0 = 1.0
L = 1.0
N = 2000
x = np.linspace(0.0, L, N)
dx = x[1] - x[0]

# Analytical steady-state distribution (normalized) for region B [s:026]
# P_st(x) = J * exp(-beta*U(x)) * integral_x^L exp(beta*U(y))/D0 dy
# with 1/J = integral_0^L exp(-beta*U(x)) * integral_x^L exp(beta*U(y))/D0 dy  [s:028]
exp_pos = np.exp(alpha * x) / D0
exp_neg = np.exp(-alpha * x)

# Inner integral: I(x) = integral_x^L exp(alpha*y)/D0 dy
I = (np.exp(alpha * L) - exp_pos) / alpha

# Unnormalized P_st and normalization constant
P_st_unnorm = exp_neg * I
J_inv = np.trapezoid(P_st_unnorm, x)  # = 1/J_B  [s:028]
P_st = P_st_unnorm / J_inv

# Analytical MFPT: tau(x) = integral_0^x dy exp(alpha*y)/D0 * integral_y^L dz exp(-alpha*z)
# This is the MFPT from reflecting boundary at 0 to position x [s:023]
inner = (np.exp(alpha * L) - np.exp(-alpha * x)) / alpha  # integral_x^L exp(-alpha*z) dz
tau = np.zeros(N)
for i in range(N):
    tau[i] = np.trapezoid(exp_pos[:i+1] * inner[:i+1], x[:i+1])

# Hill relation check: tau(L) = 1/J_B  [s:029]
assert abs(tau[-1] - J_inv) / J_inv < 0.01, f"Hill relation failed: tau(L)={tau[-1]}, 1/J={J_inv}"

# Reconstruct B(x) using Eq. for region B [s:031]
# B(x) = -(1/P_st(x)) * [integral_x^L P_st(x')dx' + (tau(x) - tau(L))/tau(L)]
cum_P = np.zeros(N)
for i in range(N):
    cum_P[i] = np.trapezoid(P_st[i:], x[i:])

B = -(1.0 / P_st) * (cum_P + (tau - tau[-1]) / tau[-1])

# Reconstruct beta*U(x) from B(x) using reference point x_R [s:031]
x_R_idx = N // 2
x_R = x[x_R_idx]
beta_U_recon = np.zeros(N)
for i in range(N):
    if i < x_R_idx:
        integral_term = -np.trapezoid(1.0 / B[i:x_R_idx + 1], x[i:x_R_idx + 1])
    else:
        integral_term = np.trapezoid(1.0 / B[x_R_idx:i + 1], x[x_R_idx:i + 1])
    beta_U_recon[i] = np.log(B[i] / B[x_R_idx]) + integral_term

# Shift to match reference and compare
beta_U_recon -= beta_U_recon[x_R_idx] - alpha * x_R_idx * dx

# Check correlation in interior (avoid boundaries where B->0)
interior = slice(N // 10, 9 * N // 10)
corr = np.corrcoef(beta_U_recon[interior], alpha * x[interior])[0, 1]
assert corr > 0.99, f"Reconstruction failed: correlation = {corr}"
print(f"Reconstruction successful! Correlation: {corr:.6f}")
```

## 6. Verification & Where It Breaks
The method is validated using one-dimensional random-walk simulations across low, medium, and high free-energy barriers, with transition-matrix calculations providing exact discrete benchmarks [s:002][s:009]. The transition-matrix formulation provides exact discrete steady-state distributions and MFPTs for the same stochastic dynamics sampled by the random-walk simulations [s:042]. The equivalence between top-start and two-region constructions is established using transition-matrix and Markov-chain arguments [s:009][s:042].

**Where it breaks:** The reconstruction equations are evaluated at interior points of the corresponding intervals, with the reference position $x_R$ chosen within the same interior [s:033]. At the reflecting boundary $a$, $\partial\tau/\partial x=0$ and hence $B(a)=0$, so the logarithmic and integral terms cannot be evaluated by direct substitution [s:033]. At the absorbing boundaries, $P_{\mathrm{st}}^A(b_1)=0$ and $P_{\mathrm{st}}^B(b_2)=0$, so the corresponding expressions for $B(x)$ are likewise not directly evaluable at $b_1$ and $b_2$ [s:033]. For the two-region reconstruction, each regional free-energy profile is determined up to an additive constant, and the relative shift between regions A and B must be determined if the two regional reconstructions are to be combined into a single profile [s:034]. A practical matching procedure extrapolates the two reconstructed profiles to their common boundary $a$ by fitting the six interior points nearest $a$ in each region with a quadratic polynomial [s:034].
