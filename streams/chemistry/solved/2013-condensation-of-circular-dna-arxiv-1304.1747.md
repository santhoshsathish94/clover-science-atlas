---
schema_version: '2.1'
id: ARXIV-1304.1747
kind: solved_problem
title: Condensation of circular DNA
year: 2013
streams:
- chemistry
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 1c85c50c3f32b4496c039b837375a988df5f765e9e8b0d5c0a3a599200b153a3
one_sentence_insight: A single orientation-dependent interaction parameter ν² = γ_r/γ
  controls whether circular DNA condenses into toroids or racquets, yielding a complete
  analytical phase diagram.
the_trick: Introduce a dimensionless orientation parameter ν that scales the antiparallel
  self-attraction energy relative to the parallel case, breaking the symmetry that
  previously made racquets structurally inferior by construction. Then derive closed-form
  energy expressions for both toroid and racquet families using elliptic-integral
  head bending and triangular-lattice coordination numbers, and compare them analytically
  via critical-length equations to obtain exact hyperbolic phase boundaries without
  simulation.
counterfactual: Without the orientation parameter ν (i.e., setting ν = 1), racquets
  always lose to toroids regardless of polymer length, because the toroid-racquet
  boundary remains strictly below the bisector for all physically relevant torsional
  stiffness values. The entire question of whether sequence-dependent antiparallel
  attraction can stabilise racquets becomes unanswerable.
enabling_conditions:
- Circular closure topology that makes toroids acquire nonzero writhe and torsional
  energy cost while racquets require extra end-loop bending
- Orientation-dependent interaction coefficient γ_r distinct from parallel coefficient
  γ, allowing antiparallel contacts to be energetically favoured
- Zero-thickness filament approximation enabling exact triangular-lattice coordination
  number counting
- Non-dimensionalisation via condensation length and energy reducing the problem to
  two parameters λ and c
problem_structure:
  objects: Semi-flexible circular polymer (closed dsDNA) in poor solvent, characterised
    by contour length L, bending stiffness B, torsional stiffness C, and two competing
    condensate morphologies (toroid and racquet) built from packed strands on a triangular
    lattice cross-section.
  unknown: The complete ground-state phase diagram in the (μ, λ) plane, mapping which
    condensate morphology (N-covered toroid or M-fold racquet) minimises total energy
    for each combination of polymer length and interaction parameters.
  constraints: Circular closure enforces writhe conservation (linking number Lk =
    Tw + Wr fixed), zero polymer thickness, no stretching energy, and zero temperature.
    The coordination number α_N = ⌈√(12N−3)⌉ is fixed by triangular lattice geometry.
  objective: Minimise total dimensionless conformational energy (bending + torsion
    + interaction) over all admissible toroid and racquet coverings to identify the
    global energy minimum at each point in parameter space.
  regime: Athermal, zero-thickness, inextensible semi-flexible polymer regime; physically
    relevant torsional-to-bending stiffness ratio c ∈ [0.5, 2.5] for dsDNA; polymer
    lengths spanning multiple covering transitions.
  invariants: Linking number (Lk = Tw + Wr) is conserved under isomerisation; the
    coordination number α_N is a deterministic function of strand count N; the dimensionless
    parameters λ = L/L_c and c = C/B fully characterise the problem after non-dimensionalisation.
failed_attempts:
- approach: Open-chain polymer model with orientation-independent self-attraction
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior models treated the self-attraction as orientation-independent,
    meaning parallel and antiparallel contacts had identical energy gain γ, which
    made racquets structurally inferior by construction since toroids pack more efficiently
    on a triangular lattice. This assumption erased the real physics that sequence-dependent
    interactions can strengthen antiparallel binding, making the question of whether
    primary structure controls condensate morphology unanswerable within the theoretical
    framework.
  span: s:005
- approach: Open-chain metastability analysis (racquets always metastable relative
    to toroids)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Earlier studies of open polymer chains established that racquets
    are always metastable relative to toroids, but experiments with circular plasmids
    showed intermediate racquet-like shapes occurring more frequently for unnicked
    DNA, indicating that closure topology fundamentally changes the energy landscape
    and open-chain results do not transfer to closed circular polymers.
  span: s:006
operator_interface:
  requires:
  - A semi-flexible closed-loop polymer with two competing packing morphologies whose
    contact energies differ by orientation
  - Elastic bending and torsional stiffnesses that can be non-dimensionalized into
    a single stiffness-ratio parameter
  - A discrete lattice-packing model for contact counting (e.g., triangular lattice
    coordination numbers)
  produces:
  - A complete ground-state phase diagram in dimensionless parameter space partitioned
    by analytically derived hyperbolic boundaries
  - Closed-form critical-length equations determining optimal packing multiplicity
    at any polymer length
  - A single dimensionless orientation parameter whose deviation from unity controls
    the topology of the phase diagram
  conflicts_with:
  - Polymer thickness is non-negligible relative to contour length (zero-thickness
    approximation breaks)
  - Thermal fluctuations dominate over elastic energy (zero-temperature assumption
    invalid)
  - Elastic moduli are sequence-dependent and spatially varying (homogeneous-stiffness
    assumption invalid)
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Introduce a dimensionless parameter that modulates the relative
    energy gain of two competing interaction orientations, compute closed-form total
    energies (elastic + interaction) for each candidate morphology family, derive
    critical-length equations that partition parameter space into ground-state domains,
    and trace the complete phase diagram by equating energies across families to obtain
    analytic boundary curves.

    '
  before_state: 'A closed-loop semi-flexible polymer in a poor solvent with two topologically
    distinct compact morphologies, where the interaction energy is orientation-independent
    (all contacts equally favorable), making one morphology trivially dominant and
    the other structurally inferior by construction.

    '
  obstacle: 'The orientation-independent interaction model makes the energy comparison
    degenerate—one morphology always wins regardless of polymer length or stiffness—because
    the competing morphology cannot gain sufficient interaction energy to offset its
    higher elastic cost, and no free parameter exists to break the degeneracy.

    '
  transformation: '(1) Split the interaction coefficient into orientation-specific
    values and form their dimensionless ratio ν². (2) Non-dimensionalize lengths and
    energies by natural scales √(B/γ) and √(Bγ), reducing the problem to two parameters
    (λ, c). (3) Compute closed-form total energies for each morphology family using
    discrete lattice coordination numbers for interaction and elliptic-integral or
    polynomial expressions for elastic bending/torsion. (4) Derive critical-length
    equations for successive coverings/folds within each family. (5) Equate energies
    across families to obtain hyperbolic boundary curves and trace the full phase
    diagram by connecting triple points.

    '
  invariant_exploited: 'The triangular-lattice coordination number α_N = ⌈√(12N−3)⌉
    provides an exact combinatorial count of inter-strand contacts as a function of
    bundle size, converting a geometric packing problem into a closed-form algebraic
    expression; additionally, the writhe-twist-linking-number constraint for closed
    loops provides an exact topological invariant that fixes the torsional energy
    penalty for each toroid covering number.

    '
  cost_paid: 'Zero-thickness filament approximation (finite cross-section neglected);
    zero-temperature assumption (thermal fluctuations ignored); homogeneous elastic
    moduli (sequence-dependent stiffness variation ignored); elliptic-integral evaluation
    for racquet head geometry adds non-trivial but closed-form computation.

    '
  preconditions:
  - Polymer is a closed loop (topological closure constraint must be enforced)
  - Two distinct packing morphologies exist with different contact orientations (parallel
    vs. antiparallel)
  - Elastic energies are quadratic in curvature/twist (linear elastic regime)
  - Contact interactions are pairwise additive and captured by a lattice coordination
    number
  failure_modes:
  - When ν = 1 (orientation-independent interaction), the racquet phase is never stable
    for any physical stiffness ratio c, collapsing the phase diagram to a single-morphology
    map
  - For thick filaments where polymer radius is non-negligible, the zero-thickness
    approximation underestimates bending costs for small bundles, shifting or eliminating
    phase boundaries
  - At finite temperature, thermal fluctuations can stabilize metastable morphologies
    not predicted by the zero-temperature ground-state analysis
  - The quadruple point where multiple phase boundaries converge exists only at a
    specific c value determined by the zero-thickness model and shifts under model
    refinements
sources:
- id: ARXIV-1304.1747
  title: Condensation of circular DNA
  url: https://arxiv.org/abs/1304.1747
solves:
- P-condensation-of-circular-dna
uses:
- non-dimensionalization-by-natural-scales
- discrete-lattice-coordination-counting
- closed-form-elastic-energy-decomposition
- critical-length-boundary-tracing
breaks_obstacle:
- orientation-blind-interaction-blindness
- open-chain-model-cannot-capture-closure-topology
depends_on: []
combines_with:
- PMC-3777791
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 55.09
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** For a circularly closed semi-flexible polymer in poor solvent, the competition between toroidal and racquet condensates is governed by a single orientation-dependent interaction parameter $\nu^2 = \gamma_r/\gamma$, and the ground-state conformation can be mapped as a complete phase diagram in the $(\mu, \lambda)$ plane [s:002][s:019].
- **The Trick:** Introduce a dimensionless orientation parameter $\nu$ that scales the antiparallel self-attraction energy relative to the parallel case, then derive closed-form energy expressions for both toroid and racquet families and compare them analytically via critical-length equations, yielding exact phase boundaries without simulation [s:019][s:020][s:021].
- **Counterfactual:** Without the orientation parameter $\nu$ (i.e., setting $\nu=1$), racquets always lose to toroids regardless of polymer length, because the toroid-racquet boundary remains strictly below the bisector $\nu\equiv\lambda/\mu=1$ for all physically relevant torsional stiffness values $c$ [s:037].

## 1. What Was the Problem?
When circular double-stranded DNA encounters a condensing agent, it collapses into compact shapes that minimise exposure to the solvent and maximise self-contact sites [s:003]. Because dsDNA is stiff, any shape change costs elastic energy in bending and twisting [s:003]. Two canonical condensate morphologies exist: multicovered circles (toroids) where parallel segments align, and multifold two-headed racquets where antiparallel segments pair [s:004]. The central question is: for a given polymer length and torsional stiffness, which conformation is the true ground state? Prior work on open chains showed racquets are always metastable relative to toroids [s:006], but circular closure changes the topology—toroids acquire nonzero writhe (costing torsional energy) while racquets require extra end-loop bending [s:042]. The problem is to determine the full phase diagram of ground states as a function of polymer length and interaction parameters, accounting for the circular closure constraint [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Earlier studies of open polymer chains established that racquets are metastable—always losing to toroids in energy, though the difference may be small [s:006]. However, experiments with circular plasmids showed intermediate racquet-like shapes occurring more frequently for unnicked DNA [s:006], suggesting that closure topology matters but was not captured by open-chain models. The key bottleneck was that prior models treated the self-attraction as orientation-independent, meaning parallel and antiparallel contacts had identical energy gain $\gamma$ [s:005]. This assumption made racquets structurally inferior by construction, since toroids pack more efficiently on a triangular lattice. The real physics—that sequence-dependent interactions can strengthen antiparallel binding—was absent from the energy comparison [s:005][s:006]. Without a parameter to modulate orientation-dependent attraction, no phase diagram could show racquet stability, and the question of whether primary structure controls condensate morphology remained unanswerable within the theoretical framework [s:005].

## 3. What Solution Worked
The solution introduces an orientation-dependent interaction coefficient $\gamma_r$ for antiparallel contacts in racquets, distinct from $\gamma$ for parallel contacts in toroids, and defines the dimensionless ratio $\nu^2 = \gamma_r/\gamma$ [s:019]. The total conformational energy for each morphology is computed in dimensionless form using the condensation length $L_c = \sqrt{B/\gamma}$ and condensation energy $U_c = \sqrt{B\gamma}$ [s:012]. For toroids, the energy combines bending ($2\pi^2 N^2/\lambda$), torsion ($2\pi^2 c(N-1)^2/\lambda$), and interaction ($(\alpha_N/N - 3)\lambda$) terms [s:016]. For racquets, the energy uses elliptic-integral-based head bending, a $2M$-bundle handle, and the $\nu$-scaled interaction [s:020]. Critical-length equations are derived for comparing successive toroid coverings ($\lambda_{NP}^2$) and successive racquet folds ($\mu_{MQ}$), and a quadratic equation determines the toroid-racquet boundary [s:021][s:026][s:030]. The full phase diagram in $(\mu,\lambda)$ space is then constructed algorithmically by tracing hyperbolic boundary segments between triple points [s:032].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define elastic energies:** Bending energy is $U_{bend} = (B/2)\int \kappa^2 ds$ and torsional energy is $U_{tors} = (C/2)\int \omega^2 ds$, with no stretching included [s:009].
2. **Define interaction energy via coordination number:** The coordination number $\alpha_N = \lceil\sqrt{12N-3}\rceil$ counts binding sites on $N$ packed strands in a triangular lattice cross-section, giving $U_N = -\gamma(\alpha_1 N - \alpha_N)L_N$ [s:010][s:011].
3. **Non-dimensionalise:** Lengths are scaled by $L_c = \sqrt{B/\gamma}$ and energies by $U_c = \sqrt{B\gamma}$, reducing the problem to two parameters: $\lambda = L/L_c$ and $c = C/B$ [s:012].
4. **Compute toroid energy:** For an $N$-covered circle, writhe is $\pm(N-1)$, twist compensates to conserve linking number, and total energy is $u_t = (2\pi^2/\lambda)(N^2 + c(N-1)^2) + (\alpha_N/N - 3)\lambda$ [s:014][s:015][s:016].
5. **Compute racquet energy:** Head bending uses elliptic integrals with modulus $k_0$ found from $2\eta(k_0)=\xi(k_0)$; optimal head length is $\chi = \sqrt{2aM/(\alpha_M - \alpha_{2M} + 3M)}$; total energy is $u_r = 2\sqrt{2aM(\alpha_M - \alpha_{2M} + 3M)}\,\nu + (\alpha_{2M}/(2M) - 3)\lambda\,\nu^2$ [s:017][s:018][s:020].
6. **Build optimal sequences:** Critical lengths $\lambda_{NP}^2$ and $\mu_{MQ}$ determine which $N_i$-toroid or $M_j$-racquet is optimal at each length, constructed iteratively [s:021][s:027].
7. **Map the phase diagram:** Equating $u_t = u_r$ gives a hyperbola in $(\mu,\lambda)$; tracing boundary segments between triple points yields the complete ground-state map [s:030][s:032].

## 5. Concrete Walkthrough / Core Equation
Let us verify the coordination number formula and the toroid energy for a small case. Take $N=2$: the coordination number should be $\alpha_2 = \lceil\sqrt{12\cdot2 - 3}\rceil = \lceil\sqrt{21}\rceil = 5$ [s:010][s:011]. With $\alpha_1 = 3$, the interaction energy coefficient for $N=2$ is $(\alpha_2/2 - 3) = (5/2 - 3) = -0.5$, meaning the interaction term contributes $-0.5\lambda$ to the total energy [s:016]. For the bending part with $N=2$ and $c=1.5$: $u_{bend} + u_{tors} = (2\pi^2/\lambda)(4 + 1.5\cdot1) = (2\pi^2/\lambda)(5.5)$. The total toroid energy is then $u_t = 11\pi^2/\lambda - 0.5\lambda$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np
import math

# Coordination numbers
def alpha(N):
    return math.ceil(math.sqrt(12*N - 3))

# Verify alpha values from the paper
assert alpha(1) == 3, f"alpha_1 should be 3, got {alpha(1)}"
assert alpha(2) == 5, f"alpha_2 should be 5, got {alpha(2)}"
assert alpha(3) == 6, f"alpha_3 should be 6, got {alpha(3)}"

# Toroid total energy for N=2, c=1.5
N = 2
c = 1.5
lam = 10.0  # arbitrary test length

u_bend_tors = (2 * math.pi**2 / lam) * (N**2 + c * (N-1)**2)
u_int = (alpha(N)/N - 3) * lam
u_t = u_bend_tors + u_int

# Manual check: u_bend_tors = 2*pi^2/10 * (4 + 1.5*1) = 2*pi^2*5.5/10
expected_bend_tors = 2 * math.pi**2 * 5.5 / 10.0
assert abs(u_bend_tors - expected_bend_tors) < 1e-10, "Bending+torsion mismatch"

# Interaction: (5/2 - 3)*10 = -0.5*10 = -5
expected_int = -0.5 * 10.0
assert abs(u_int - expected_int) < 1e-10, "Interaction energy mismatch"

# Total energy
expected_total = expected_bend_tors + expected_int
assert abs(u_t - expected_total) < 1e-10, "Total energy mismatch"

print(f"alpha(2) = {alpha(2)}")
print(f"u_t(N=2, c=1.5, lambda=10) = {u_t:.6f}")
print("All assertions passed.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The model is verified internally by consistency checks: the toroid energy formula for $c=0$ reproduces Eq. (4) of Ref. [Battle09] [s:016], and the coordination number formula $\alpha_N = \lceil\sqrt{12N-3}\rceil$ gives exact values for triangular lattice packing [s:010]. The phase diagram construction is algorithmically deterministic—given $c$ and $\nu$, every ground-state domain is uniquely determined by tracing hyperbolic boundaries [s:032]. The model breaks down in several regimes: (1) it assumes zero polymer thickness, which matters for thick filaments like chromatin fibres where 1-racquets can become stable [s:041]; (2) it neglects temperature effects and thermal fluctuations [s:003]; (3) it does not account for sequence-dependent elastic moduli [s:009]; and (4) the zero-thickness approximation means the quadruple point where toroid-racquet boundaries converge exists only at a specific $c=1.4830$ and shifts with model refinements [s:033]. For DNA with $c$ in the physical range $\sim0.5$–$2.5$, racquets never win unless $\nu > 1$, confirming that sequence-dependent antiparallel attraction is the necessary condition for racquet stability [s:037].
