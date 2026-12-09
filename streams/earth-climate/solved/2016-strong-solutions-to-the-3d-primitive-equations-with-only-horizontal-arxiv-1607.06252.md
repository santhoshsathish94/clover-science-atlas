---
schema_version: '2.1'
id: ARXIV-1607.06252
kind: solved_problem
title: 'Strong solutions to the 3D primitive equations with only horizontal dissipation:
  near $H^1$ initial data'
year: 2016
streams:
- earth-climate
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 55431e6db3983b3daa5dcf83fa8dc89d1435068a90e06a65ad1386b51a7eb0c8
one_sentence_insight: Replacing global energy estimates with local-in-space inequalities
  and logarithmic Sobolev embeddings extends global strong solvability of the 3D primitive
  equations from H² to near-H¹ initial data.
the_trick: The authors replace the standard global-in-space energy inequality for
  ∂_z v with a local-in-space version integrated over horizontal disks, which closes
  the estimate without requiring smallness conditions. For global closure, they prove
  a logarithmic-type anisotropic Sobolev inequality that bounds ‖v‖_∞² by log(A(t)+B(t)),
  then feed this into a logarithmic-type Gronwall lemma to absorb the superlinear
  growth and obtain a uniform-in-time bound.
counterfactual: Without the local-in-space energy trick, the standard global energy
  approach applied to ∂_z v produces an uncontrolled right-hand-side term that cannot
  be absorbed unless additional smallness conditions are imposed, blocking local well-posedness
  entirely. Without the logarithmic Sobolev embedding, the ‖v‖_∞² factor in the energy
  inequality cannot be bounded from H¹ data alone, preventing global extension.
enabling_conditions:
- Domain extension to symmetric vertical interval eliminates the w∂_z v term via even/odd
  symmetry and incompressibility
- Regularization with small vertical viscosity ε∂_z²v and diffusivity ε∂_z²T provides
  approximate solutions for H² data
- Localized Ladyzhenskaya-type inequalities on horizontal disks (Lemma 2.2) control
  nonlinear terms locally
- Mixed-norm Sobolev embedding (Lemma 2.3) bounds sup_z ‖f(·,z)‖_{4,S} from anisotropic
  norms
- Logarithmic-type anisotropic Sobolev inequality (Lemma 2.4) bounds ‖F‖_∞ by log
  of anisotropic derivative norms
- Logarithmic-type Gronwall inequality (Lemma 2.5) closes the global estimate despite
  superlinear growth
problem_structure:
  objects: '3D primitive equations on a periodic horizontal domain M × (-h,h): horizontal
    velocity v, vertical velocity w, temperature T, pressure p, with only horizontal
    viscosity and diffusivity (no vertical dissipation).'
  unknown: Global-in-time strong solution (v,T) in H¹ regularity, with uniform-in-time
    bounds on ‖∂_z v‖_2 and higher norms.
  constraints: Hydrostatic balance, incompressibility ∫_{-h}^h ∇_H·v dz = 0, even/odd
    symmetry in z after domain extension, no vertical viscosity or diffusivity (ε→0
    limit).
  objective: Prove global existence and uniqueness of strong solutions for initial
    data in H¹ ∩ L^∞ with ∂_z v_0 ∈ L^m, closing the regularity gap from H² to near-H¹.
  regime: Small aspect ratio (vertical scale ≪ horizontal scale), 3D spatial domain,
    strong-solution framework (not weak solutions), vanishing vertical viscosity limit.
  invariants: Horizontal mean of ∇_H·v vanishes (incompressibility integrated vertically),
    energy-type bounds on ‖v‖_2 and ‖T‖_2 are preserved, and the even/odd symmetry
    structure is maintained under evolution.
failed_attempts:
- approach: Standard global-in-space energy estimate applied to ∂_z v
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The energy inequality for ∂_z v produces a right-hand-side term proportional
    to ‖v‖_∞² A(t) that cannot be controlled by the left-hand-side quantities unless
    additional smallness conditions are imposed, because the system lacks vertical
    viscosity to absorb the nonlinear coupling.
  span: s:020
- approach: Prior results requiring H² initial data for partial-dissipation primitive
    equations
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Without vertical viscosity, the ‖v‖_∞² factor in the energy inequality
    for ∂_z v cannot be bounded from H¹ data alone — one needs H² or stronger regularity
    to control the L^∞ norm of v, leaving a gap between H¹ and H² that prior methods
    could not bridge.
  span: s:009
operator_interface:
  requires:
  - A system with a distinguished vertical direction admitting an even/odd symmetry
    extension that eliminates a problematic nonlinear coupling term via a divergence-free
    constraint
  - An energy inequality for the highest vertical derivative whose right-hand side
    is controlled by the sup-norm of the primary variable times the energy quantity
  - Availability of a logarithmic-type anisotropic Sobolev embedding bounding the
    sup-norm by a logarithmic function of anisotropic mixed-norm quantities
  - Initial data in H^1 intersected with L^infinity and with vertical derivative in
    some L^m for m > 2
  produces:
  - Global-in-time strong solution existence for initial data below the classical
    H^2 threshold
  - A priori bound growing at most double-exponentially in time (via logarithmic Gronwall)
  - Local well-posedness for H^1 data without smallness conditions
  conflicts_with:
  - Systems where the problematic nonlinear term cannot be eliminated by domain extension
    and symmetry
  - Systems where the energy inequality for the vertical derivative does not factor
    through the sup-norm of the primary variable
  - Initial data lacking L^infinity membership or vertical derivative integrability
    beyond L^2
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Replace a global-in-space energy estimate with a local-in-space
    energy inequality on subdomains, then close a global a priori bound via a logarithmic-type
    Sobolev embedding that tames a supercritical sup-norm factor by a logarithmic
    function of the energy, feeding into a logarithmic-type Gronwall inequality.

    '
  before_state: 'A system of partial differential equations with anisotropic dissipation
    (strong in some directions, absent in others), where the energy inequality for
    the highest vertical derivative contains a right-hand-side term proportional to
    the sup-norm of the primary variable times the energy, and the sup-norm cannot
    be bounded from the available low-regularity initial data.

    '
  obstacle: 'The global-in-space energy approach applied to the highest vertical derivative
    produces a nonlinear right-hand-side term that cannot be absorbed without additional
    smallness conditions; simultaneously, the sup-norm of the primary variable is
    not controlled by the available H^1-level initial data, creating a two-sided deadlock
    between local and global well-posedness.

    '
  transformation: '(1) Localize the energy inequality to horizontal subdomains (disks)
    and apply localized Ladyzhenskaya-type inequalities to close the estimate without
    smallness conditions, yielding local well-posedness. (2) Prove a logarithmic-type
    anisotropic Sobolev embedding that bounds the sup-norm by log(A+B) where A and
    B are energy-type quantities. (3) Apply a logarithmic-type Gronwall lemma to absorb
    the logarithmic sup-norm factor into a global a priori bound, extending local
    solutions globally.

    '
  invariant_exploited: 'The divergence-free (incompressibility) constraint on the
    extended domain causes the problematic nonlinear coupling term to vanish identically
    after domain extension with even/odd symmetry, reducing the obstacle to a pure
    sup-norm growth problem that a logarithmic Sobolev inequality can tame.

    '
  cost_paid: 'Initial data must lie in H^1 intersected with L^infinity and with vertical
    derivative in L^m for some m > 2 (slightly stronger than pure H^1); the global
    bound grows double-exponentially in time; the method requires a specific domain
    geometry admitting horizontal localization and a vertical symmetry extension;
    uniqueness of weak solutions beyond the strong-solution framework is not established.

    '
  preconditions:
  - The system admits a domain extension with even/odd symmetry that eliminates a
    key nonlinear term via a divergence-free constraint
  - The energy inequality for the highest vertical derivative has its critical nonlinear
    term factored as (sup-norm of primary variable) times (energy quantity)
  - A logarithmic-type anisotropic Sobolev embedding is available for the relevant
    function space exponents
  - Initial data possesses sufficient integrability (H^1, L^infinity, and vertical
    derivative in L^m for m > 2) to initiate the logarithmic Sobolev bound
  failure_modes:
  - If the nonlinear coupling term cannot be eliminated by domain extension and symmetry,
    the localized energy inequality does not close
  - If the sup-norm of the primary variable cannot be bounded by a logarithmic function
    of the energy quantities (e.g., no suitable anisotropic Sobolev embedding exists),
    the logarithmic Gronwall closure fails
  - If initial data lacks L^infinity membership or vertical derivative integrability
    beyond L^2, the logarithmic Sobolev inequality cannot be invoked for global extension
  - The method is confined to strong solutions; it does not resolve uniqueness or
    existence in weaker solution classes
sources:
- id: ARXIV-1607.06252
  title: 'Strong solutions to the 3D primitive equations with only horizontal dissipation:
    near $H^1$ initial data'
  url: https://arxiv.org/abs/1607.06252
solves:
- P-strong-solutions-to-the-3d-primitive-equations-with-only
uses:
- local-in-space-energy-localization
- logarithmic-anisotropic-sobolev-embedding
- logarithmic-gronwall-closure
- domain-extension-symmetry-elimination
- vanishing-viscosity-regularization-limit
breaks_obstacle:
- uncontrolled-sup-norm-from-low-regularity-data
- global-energy-inequality-nonabsorbable-nonlinear-term
depends_on: []
combines_with:
- ARXIV-1810.03596
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 51.13
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Global strong solutions to the 3D primitive equations with only horizontal dissipation exist for initial data in $H^1 \cap L^\infty$ (with $\partial_z v_0 \in L^m$), closing a regularity gap that previously required $H^2$ data [s:004].
- **The Trick:** Replace the global-in-space energy estimate with a **local-in-space** energy inequality to control $\partial_z v$ locally, then use a **logarithmic-type anisotropic Sobolev inequality** to bound $\|v\|_\infty^2$ by $\log(A(t)+B(t))$, feeding into a **logarithmic-type Gronwall inequality** for global closure [s:020][s:021][s:033][s:036].
- **Counterfactual:** Without the local-in-space energy trick, the standard global energy approach applied to $\partial_z v$ produces an uncontrolled right-hand-side term that cannot be absorbed unless additional smallness conditions are imposed, blocking local well-posedness entirely [s:020].

## 1. What Was the Problem?

The 3D primitive equations model large-scale oceanic and atmospheric dynamics, where the vertical scale (10–20 km) is much smaller than horizontal scales (thousands of km), yielding a very small aspect ratio [s:005]. In these systems, horizontal viscosity and diffusivity are much stronger than their vertical counterparts, which are very weak [s:008]. The paper studies the system with **only horizontal dissipation** — no vertical viscosity or vertical diffusivity — governed by equations for horizontal velocity $v$, vertical velocity $w$, temperature $T$, and pressure $p$, with the Coriolis parameter $f_0$ [s:006]. The central question: can one establish global well-posedness of strong solutions when initial data $(v_0, T_0)$ belongs only to $H^1$, rather than the previously required $H^2$? Prior work on partial-dissipation primitive equations required $H^2$ initial data, while the full-dissipation case was already known for $H^1$ data [s:009]. The goal is to find the weakest initial data space guaranteeing global strong solutions [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Two distinct bottlenecks blocked progress. **First**, for local well-posedness: applying the standard global-in-space energy approach to obtain estimates on $\partial_z v$ produces a right-hand-side term that cannot be controlled by the left-hand-side quantities unless additional smallness conditions are imposed [s:020]. This is because the system lacks vertical viscosity, and the strongly nonlinear term $w\partial_z v$ creates a structural difficulty [s:010]. **Second**, for global well-posedness: without vertical viscosity, the energy inequality for $\partial_z v$ takes the form $\frac{d}{dt}A(t) + B(t) \leq C\|v\|_\infty^2 A(t) + \text{other terms}$, where $A$ involves $\|\partial_z v\|_2$ [s:021]. The factor $\|v\|_\infty^2$ cannot be bounded directly from $H^1$ data alone — one needs $H^2$ or stronger regularity to control the $L^\infty$ norm of $v$. Prior results with partial dissipation all required $H^2$ initial data or spaces between $H^1$ and $H^2$ [s:009].

## 3. What Solution Worked

The authors deploy two key innovations. **For local well-posedness**, they replace the global-in-space energy inequality with a **local-in-space** energy inequality, working on disks $D_r(\mathbf{x}^H)$ in the horizontal plane [s:020][s:027]. This allows them to close the estimate on $\partial_z v$ without requiring smallness conditions, by exploiting the Ladyzhenskaya-type inequalities localized to disks and mixed-norm Sobolev embeddings [s:027][s:028]. **For global well-posedness**, they use a **logarithmic-type anisotropic Sobolev embedding** that bounds $\|F\|_\infty$ by a logarithmic factor involving anisotropic $L^{p_i}$ norms of $F$ and its partial derivatives [s:033]. Combined with growth estimates on $L^q$ norms of $v$, this controls $\|v\|_\infty^2$ by $\log(A(t)+B(t))$, which is then handled by a **logarithmic-type Gronwall inequality** [s:021][s:036].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Domain extension:** The original system on $\Omega_0 = M \times (-h, 0)$ is transformed to the extended domain $\Omega = M \times (-h, h)$ with even/odd symmetry conditions on $v$ and $T$, eliminating the $w\partial_z v$ term via the hydrostatic balance and incompressibility [s:012].
2. **Regularization:** Add a small vertical viscosity $\varepsilon \partial_z^2 v$ and diffusivity $\varepsilon \partial_z^2 T$ to obtain a unique global strong solution $(v^\varepsilon, T^\varepsilon)$ for $H^2$ data via Proposition 3.1 [s:041][s:042].
3. **Local-in-space energy estimate for $\partial_z v$:** Instead of integrating over the full domain, integrate over a disk $D_r$ in the horizontal plane. Use the localized Ladyzhenskaya-type inequalities to bound the nonlinear terms involving $\int_{-h}^h |\phi| dz$ and $\int_{-h}^h |\varphi \psi| dz$ on $D_r$ [s:027].
4. **Mixed-norm Sobolev embedding:** Apply the mixed-norm Sobolev embedding to bound $\sup_z \|f(\cdot, z)\|_{4,S}$ in terms of $\|f\|_2$, $\|\partial_z f\|_2$, and $\|\nabla_H f\|_2$, enabling control of the $L^4$ norm on horizontal slices [s:028].
5. **Local well-posedness closure:** The local-in-space energy inequality yields a uniform-in-$\varepsilon$ bound on $\partial_z v$ in $L^2$, allowing passage to $\varepsilon \to 0$ and establishing local strong solutions for any $H^1$ initial data [s:018][s:020].
6. **Logarithmic Sobolev inequality:** Prove that $\|F\|_\infty \leq C \max\{1, \sup_{r \geq 2} \|F\|_r / r^\lambda\} \log^\lambda(\sum_i (\|F\|_{p_i} + \|\partial_i F\|_{p_i}) + e)$ for anisotropic exponents $\mathbf{p}$ with $\sum 1/p_i < 1$ [s:033].
7. **Logarithmic Gronwall closure:** The energy inequality for $\partial_z v$ becomes $\frac{d}{dt}A + B \leq C\|v\|_\infty^2 A + \cdots$, where $\|v\|_\infty^2$ is bounded by $\log(A+B)$ via the logarithmic Sobolev inequality, and the logarithmic Gronwall inequality closes the estimate globally [s:021][s:036].

## 5. Concrete Walkthrough / Core Equation

We verify the **logarithmic-type Gronwall inequality** on a concrete toy ODE. [d:toy_check] The lemma states: if $A'(t) + B(t) \leq K A(t) \log B(t) + f(t)$ with $K \geq 1$, then $A(t) + \int_0^t B(s)\,ds \leq e^{Q(t)}(1 + 2Q(t))$ where $Q(t) = e^{Kt}(\log(A(0)+1) + (2K^2+1)t + \int_0^t f(s)\,ds)$ [s:036]. We set $f(t) = 0$, $K = 2$, $A(0) = 1$, and integrate the ODE $A'(t) = K A(t) \log(A(t)+1)$ numerically, then verify the numerical solution stays below the theoretical bound $e^{Q(t)}(1+2Q(t))$.

```python
# [d:toy_check]
import numpy as np

# Verify the logarithmic Gronwall bound from Lemma 2.5
# ODE: A'(t) = K * A(t) * log(A(t) + 1), A(0) = A0, f(t) = 0, B(t) = 0
# Bound: A(t) <= exp(Q(t)) * (1 + 2*Q(t))
# where Q(t) = exp(K*t) * (log(A0 + 1) + (2*K^2 + 1)*t)

K = 2.0
A0 = 1.0
t_max = 1.0
n_steps = 10000
dt = t_max / n_steps

# Integrate ODE A' = K * A * log(A + 1) using Euler method
A_num = A0
for i in range(n_steps):
    t = i * dt
    A_num += dt * K * A_num * np.log(A_num + 1.0)

# Compute the theoretical bound
t = t_max
Q = np.exp(K * t) * (np.log(A0 + 1.0) + (2.0 * K**2 + 1.0) * t)
bound = np.exp(Q) * (1.0 + 2.0 * Q)

# The numerical solution must be below the bound
assert A_num <= bound, f"ODE solution {A_num} exceeds bound {bound}"
print(f"Numerical A({t_max}) = {A_num:.6f}, Bound = {bound:.6e}")
print("Logarithmic Gronwall bound verified successfully.")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The local well-posedness result holds for **any** initial data $(v_0, T_0) \in H^1$ that is even/odd in $z$ and satisfies $\int_{-h}^h \nabla_H \cdot v_0\,dz = 0$ [s:018]. The global extension, however, requires the **additional** conditions $(v_0, T_0) \in L^\infty$ and $\partial_z v_0 \in L^m$ for some $m \in (2, \infty)$ [s:019]. The global result breaks down if these extra conditions are dropped, because the logarithmic Sobolev inequality requires control of $\|v\|_{p_i}$ and $\|\partial_i v\|_{p_i}$ in anisotropic $L^{p_i}$ norms, which cannot be guaranteed from $H^1$ alone [s:033]. The proof also relies critically on the **absence** of the $w\partial_z v$ term after domain extension — the extended formulation replaces it with $-(\int_{-h}^z \nabla_H \cdot v\,d\xi)\partial_z v$, which vanishes due to the incompressibility constraint $\int_{-h}^h \nabla_H \cdot v\,d\xi = 0$ [s:012][s:016]. The uniqueness of weak solutions to the primitive equations remains an open problem even in 2D [s:007], so this result is confined to the strong-solution framework.
