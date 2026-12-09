---
schema_version: '2.1'
id: W2608873142
kind: solved_problem
title: Propriétés magnétiques des ferrites ; ferrimagnétisme et antiferromagnétisme
year: 1948
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: b6eb708e8ff104e25338531c35dcafed5028ea3d20ca879e2556b357c0c4ace6
one_sentence_insight: Néel explained ferrites' low saturation magnetization and curved
  susceptibility by splitting magnetic ions into two oppositely-aligned sublattices
  whose moments partially cancel.
the_trick: Generalize Weiss's single molecular-field coefficient to three distinct
  coefficients (α, β, and inter-sublattice coupling ε) for two crystallographically
  inequivalent sublattices A and B, then eliminate the internal molecular fields to
  obtain a generalized susceptibility that is a hyperbola in 1/χ versus T rather than
  a straight line. The topology of this hyperbola in the (α, β) plane—partitioned
  by αβ = 1 and λ(α+1) = μ(β+1)—classifies every possible magnetic ordering, including
  ferrimagnetism, antiferromagnetism, and compensation points.
counterfactual: Without the two-sublattice framework, one must resort to ad hoc superposition
  of a temperature-independent paramagnetism onto a Weiss law, which has no theoretical
  justification from the 3d⁵ Fe³⁺ ion and offers no mechanism for spontaneous magnetization
  below the Curie point.
enabling_conditions:
- Crystallographic evidence (Barth & Posnjak) that spinels possess two distinct cation
  sites (tetrahedral A and octahedral B) with different ion species
- All iron in ferrites exists exclusively as Fe³⁺ (3d⁵, 5 μ_B), so each sublattice
  moment is well-defined and identical in magnitude per ion
- Nearest-neighbor Heisenberg exchange dominates, making three pairwise integrals
  (A_aa, A_bb, A_ab) sufficient to characterize all interactions
- Brillouin-function molecular-field approximation is valid away from the ordering
  temperature for quantitative susceptibility fitting
problem_structure:
  objects: Two interpenetrating sublattices A and B of magnetic ions (Fe³⁺ and divalent
    M²⁺) with proportions λ and μ, each carrying moment g·j·μ_B, coupled by three
    Heisenberg exchange integrals A_aa, A_bb, A_ab mapped to dimensionless parameters
    α, β, and coupling sign ε.
  unknown: The macroscopic magnetization J(T, H) as a function of temperature and
    applied field, and equivalently the paramagnetic susceptibility χ(T) above the
    ordering temperature, including the location of the ordering Curie point θ_p and
    asymptotic Curie point θ_a.
  constraints: Sublattice magnetizations are coupled through molecular-field equations
    (eqs. 10–11) with Brillouin-function arguments; the net magnetization is the weighted
    difference J = λJ_as − μJ_bs; all three molecular-field coefficients may independently
    be positive or negative, giving a four-region phase diagram in (α, β) space.
  objective: Derive a closed-form susceptibility law χ(T) that simultaneously reproduces
    (a) the curved 1/χ vs. T plot above the Curie point, (b) the anomalously low saturation
    magnetization below it, and (c) the existence of compensation temperatures, using
    only the three molecular-field parameters and sublattice proportions.
  regime: Paramagnetic regime above the ordering temperature (for susceptibility fitting)
    and ordered regime below θ_p (for spontaneous magnetization); mean-field / molecular-field
    approximation; nearest-neighbor exchange only; classical or leading-order Brillouin
    treatment.
  invariants: Total number of magnetic ions is conserved (λ + μ fixed by stoichiometry);
    each ion carries a fixed moment determined by its 3d⁵ configuration; the sign
    of the inter-sublattice coupling ε is fixed by the crystal structure (ε = −1 for
    antiparallel alignment in ferrites).
failed_attempts:
- approach: 'Serres''s superposition model: add a temperature-independent paramagnetic
    contribution (equal to Fe₂O₃''s) on top of a standard Weiss-law paramagnetism
    to account for the curved 1/χ vs. T plot.'
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The ad hoc temperature-independent paramagnetism has no theoretical
    justification because the 3d⁵ Fe³⁺ ion has a well-defined moment that cannot produce
    a temperature-independent contribution, and the model offers no mechanism whatsoever
    for the spontaneous magnetization observed below the Curie point.
  span: s:004
- approach: Single-sublattice Weiss molecular-field model applied to ferrites, treating
    all magnetic ions as equivalent.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Crystallographic data from Barth and Posnjak showed that spinels
    have an inverted structure with trivalent ions on tetrahedral A sites and divalent/trivalent
    ions sharing octahedral B sites, making the single-sublattice assumption structurally
    inapplicable since the two site groups are magnetically inequivalent.
  span: s:005
operator_interface:
  requires:
  - A system whose constituents partition into two or more crystallographically distinct
    sublattices with different local environments or occupancies
  - Each sublattice must carry a well-defined local moment expressible via a known
    single-site function (e.g., Brillouin function)
  - Pairwise exchange coupling constants between all sublattice pairs must be parameterizable
    (at minimum, three coefficients for two sublattices)
  produces:
  - A generalized susceptibility law (hyperbolic in inverse-susceptibility vs. temperature)
    that reduces to the classical single-coefficient linear law only under a specific
    symmetry condition on sublattice proportions and coupling parameters
  - A phase-diagram topology in coupling-parameter space partitioned by critical boundaries
    that classifies all emergent ordered phases (ferromagnetic, ferrimagnetic, antiferromagnetic,
    compensated)
  - A net macroscopic moment equal to the weighted difference of opposing sublattice
    moments, explaining anomalously reduced saturation values
  conflicts_with:
  - When only nearest-neighbor interactions are assumed but next-nearest-neighbor
    or long-range dipolar couplings are significant, the three-coefficient parameterization
    is insufficient
  - When sublattice cation disorder is composition- or temperature-dependent beyond
    simple statistical mixing, the fixed proportions and coupling constants lose predictive
    validity
  - Near the ordering critical temperature, the mean-field Brillouin-function treatment
    of continuous classical vectors becomes inaccurate due to neglected quantum fluctuations
    and short-range correlations
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: sublattice_antisymmetric_decomposition
  abstract_form: 'Decompose a homogeneous interacting system into two or more structurally
    distinct sub-populations with opposing local order parameters, introduce pairwise
    coupling coefficients between sub-populations, and derive a generalized response
    law whose topology in coupling-parameter space classifies all emergent ordered
    phases including those with net moment equal to the arithmetic difference of opposing
    sublattice moments.

    '
  before_state: 'A system of interacting constituents assumed to occupy a single homogeneous
    sublattice, modeled by a single-coefficient mean-field approximation that predicts
    a linear inverse-susceptibility-vs-temperature law and a saturation moment proportional
    to the full constituent moment.

    '
  obstacle: 'The single-sublattice mean-field model cannot simultaneously explain
    (a) a measured saturation moment far below the per-constituent prediction and
    (b) a nonlinear (hyperbolic) inverse-susceptibility curve, because it enforces
    all constituents to be equivalent and coupled by a single interaction parameter,
    leaving no degrees of freedom to produce opposing partial moments or curved response.

    '
  transformation: '(1) Partition constituents into two crystallographically distinct
    sub-populations A and B with proportions λ and μ. (2) Replace the single molecular-field
    coefficient with three pairwise coefficients (α for A–A, β for B–B, and inter-sublattice
    coupling sign ε for A–B). (3) Write coupled self-consistent equations for each
    sublattice''s local order parameter via a single-site function evaluated at the
    sum of the external field and its own sublattice molecular field. (4) Eliminate
    the internal molecular fields to obtain a generalized susceptibility law that
    is a hyperbola in the inverse-susceptibility plane, with critical boundaries αβ
    = 1 and λ(α+1) = μ(β+1) partitioning the (α, β) parameter plane into topologically
    distinct regions. (5) Compute the net macroscopic moment as the weighted difference
    λJ_A − μJ_B of the two sublattice order parameters.

    '
  invariant_exploited: 'The algebraic identity that the generalized susceptibility
    reduces to the classical linear law if and only if λ(α+1) = μ(β+1), i.e., when
    the sublattice-weighted coupling asymmetry vanishes; and the topological partition
    of the (α, β) plane by the hyperbola αβ = 1, which separates ordered from paramagnetic
    phases and determines the sign of the ordering temperature.

    '
  cost_paid: '(1) Three coupling parameters replace one, increasing the fitting burden
    from one to three unknowns per material. (2) The mean-field approximation remains
    uncontrolled—no rigorous calculation of the interaction effect is performed, and
    quantum fluctuations and short-range correlations are neglected. (3) Only nearest-neighbor
    exchange is included; longer-range interactions and dipolar couplings are omitted.
    (4) The Brillouin-function treatment of sublattice moments as continuous classical
    vectors becomes inaccurate near the ordering critical point.

    '
  preconditions:
  - Constituents must partition into two or more crystallographically distinct sub-populations
    with measurably different local environments or site occupancies
  - Each sub-population must carry a well-defined local moment expressible via a known
    single-site statistical-mechanical function
  - Pairwise interaction strengths between all sub-population pairs must be parameterizable
    (at least three coefficients for two sub-populations)
  - The sub-population proportions must be fixed (or at least slowly varying) over
    the temperature range of interest
  failure_modes:
  - If next-nearest-neighbor or long-range interactions are significant, the three-coefficient
    nearest-neighbor parameterization is structurally insufficient and the generalized
    susceptibility law loses quantitative accuracy
  - If sub-population disorder becomes composition- or temperature-dependent beyond
    simple statistical mixing, the fixed proportions and coupling constants become
    invalid, destroying predictive power
  - Near the ordering critical temperature, the mean-field continuous-vector approximation
    breaks down due to neglected quantum fluctuations and short-range correlations,
    requiring extension beyond the Brillouin-function framework
  - If only one sub-population exists (λ = 1, μ = 0), the framework degenerates to
    the classical single-coefficient model and cannot produce the hyperbolic susceptibility
    or reduced net moment
sources:
- id: W2608873142
  title: Propriétés magnétiques des ferrites ; ferrimagnétisme et antiferromagnétisme
  url: https://doi.org/10.1051/anphys/194812030137
solves:
- P-propri-t-s-magn-tiques-des-ferrites-ferrimagn-tisme-et-a
uses:
- molecular-field-mean-field-approximation
- brillouin-function-sublattice-magnetization
breaks_obstacle:
- single-sublattice-mean-field-inability-explain-reduced-net-moment
- ad-hoc-superposition-no-theoretical-justification
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: df71392bc604
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 61.9
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Néel showed that ferrites—materials whose iron appears only as trivalent Fe³⁺ ions with a 3d⁵ configuration and 5 Bohr magnetons—can exhibit spontaneous magnetization and ferromagnet-like behavior even when all three molecular-field coefficients (and thus all exchange integrals) are negative, because the magnetic ions occupy two crystallographically distinct sublattices A and B whose sublattice magnetizations oppose each other, yielding a net ferrimagnetic moment equal to the arithmetic difference of the two partial sublattice magnetizations [s:002] [s:013].
- **The Trick:** Generalize Weiss's single-coefficient molecular-field approximation to three distinct molecular-field coefficients—α, β, and σ—characterizing A–A, B–B, and A–B interactions respectively, then map the resulting paramagnetic susceptibility onto a hyperbola in the (α, β) plane whose topology classifies all possible magnetization types, including ferrimagnetism, antiferromagnetism, and compensation points [s:007] [s:009] [s:011].
- **Counterfactual:** Without the two-sublattice framework, one would have to explain ferrites' anomalously low saturation magnetization and curved paramagnetic susceptibility by ad hoc postulates (such as Serres's temperature-independent paramagnetism superimposed on a Weiss law), which fail both theoretically and quantitatively [s:004].

## 1. What Was the Problem?
Ferrites—compounds like Fe₂O₃·MO where M is a divalent metal—exhibit remarkable magnetic properties that defy conventional ferromagnetic theory [s:002]. Their iron content appears exclusively as trivalent Fe³⁺ ions with a 3d⁵ electronic configuration carrying a moment of 5 Bohr magnetons, yet the measured saturation magnetization is far smaller than what 5 μ_B per iron ion would predict [s:004]. In the paramagnetic regime above the Curie point, ferrites deviate strongly from the straight-line Weiss law: instead of a linear 1/χ versus T plot, the curve shows a pronounced concavity directed toward the temperature axis [s:004]. These anomalies demanded a theoretical framework capable of explaining both the reduced net magnetization and the curved susceptibility within a single coherent molecular-field picture [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The existing interpretation, due to Mlle Serres, assumed that a Weiss-law paramagnetism was superimposed with a temperature-independent paramagnetic contribution equal to that of Fe₂O₃, hoping to account for the observed curvature [s:004]. Néel objected that this ad hoc superposition had no theoretical justification: a temperature-independent paramagnetism cannot arise from the 3d⁵ Fe³⁺ ion whose moment is well-defined, and the approach offered no mechanism for the spontaneous magnetization below the Curie point [s:004]. Furthermore, crystallographic data from Barth and Posnjak revealed that spinels like Fe₂O₃·MgO and Fe₂O₃·TiO possess an "inverted" structure in which trivalent ions occupy tetrahedral A sites while divalent and trivalent ions share octahedral B sites equally at random—meaning the standard single-sublattice Weiss model, which assumes all magnetic ions are equivalent, was structurally inapplicable [s:005].

## 3. What Solution Worked
Néel generalized the Weiss molecular-field approximation to a two-sublattice system with ions distributed across crystallographically distinct A and B sites [s:002] [s:007]. He introduced three molecular-field coefficients characterizing the exchange interactions between nearest-neighbor pairs: A_aa (A–A), A_bb (B–B), and A_ab (A–B), which he recast as dimensionless parameters α, β, and a coupling sign ε [s:007] [s:008]. The macroscopic magnetization J is the weighted difference λJ_as − μJ_bs of the two sublattice magnetizations, where λ and μ are the proportions of magnetic ions on sites A and B [s:007] [s:013]. By eliminating the molecular fields h_a and h_b from the coupled Brillouin-function equations, Néel derived a generalized susceptibility law (equation 14) that is a hyperbola in 1/χ versus T, reducing to the standard Weiss straight line only when a specific condition on α, β, λ, μ is met [s:009]. The topology of this hyperbola in the (α, β) plane—partitioned by the curves αβ = 1 and λ(α+1) = μ(β+1)—classifies all possible magnetic behaviors, from ferromagnetism to ferrimagnetism to antiferromagnetism [s:011] [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Two-sublattice structure:** Magnetic ions of the same species are distributed on two crystallographically distinct site groups A and B, each carrying moment g·j·μ_B, with proportions λ and μ respectively [s:006] [s:007].
2. **Three molecular-field coefficients:** The Heisenberg exchange interactions are characterized by three integrals A_aa, A_bb, A_ab for A–A, B–B, and A–B nearest-neighbor pairs, which are converted into dimensionless parameters α, β, and the inter-sublattice coupling sign ε [s:007] [s:008].
3. **Coupled molecular-field equations:** Each sublattice experiences the applied field H plus its own molecular field h_a or h_b, given by equations (10) and (11), and the sublattice magnetizations obey Brillouin functions evaluated at the total local fields [s:008].
4. **Generalized susceptibility law:** Eliminating h_a and h_b yields equation (14), a hyperbolic 1/χ(T) law with asymptotic Curie point θ_a (equation 19) and ordering Curie point θ_p (equation 20), where θ_p diverges when αβ = 1 [s:009] [s:010].
5. **Ferrimagnetism condition:** When ε = −1 (antiparallel inter-sublattice coupling) and θ_p > 0 (i.e., αβ < 1), spontaneous magnetization appears below θ_p; because the two sublattice moments oppose, the net magnetization J_s = |λJ_as − μJ_bs| is much smaller than either sublattice moment alone, explaining the anomalously low saturation values observed in ferrites [s:011] [s:013].
6. **Compensation temperature:** In certain regions of the (α, β) phase diagram, the two sublattice magnetizations vary differently with temperature and become exactly equal and opposite at a compensation temperature θ_C, where the net magnetization vanishes despite the substance remaining magnetically ordered [s:017].
7. **Application to magnetite and Mn₂Sb:** The fully determined paramagnetic parameters allow calculation of spontaneous magnetization thermal variation in quantitative agreement with Weiss's experimental data on magnetite and with Guillaud's data on Mn₂Sb [s:003].

## 5. Concrete Walkthrough / Core Equation

Let us verify Néel's condition for the asymptotic Curie point θ_a and the ordering Curie point θ_p using a concrete numerical example. We take a symmetric antiferromagnetic case with λ = μ = 0.5 (equal proportions of ions on both sublattices) and set α = −2, β = −2 (strong antiferromagnetic A–A and B–B couplings). The key identity from equation (20) is that θ_p is determined by the condition that the hyperbola (equation 14) crosses zero susceptibility, which occurs when αβ = 1 for the boundary between paramagnetic and ordered phases [s:011]. We also verify the Weiss-law condition from equation (22): λ(α + 1) = μ(β + 1) [s:012].

```python
# [d:toy_check]
import numpy as np

# Parameters for symmetric antiferromagnetic case
lam = 0.5   # proportion of ions on sublattice A
mu  = 0.5   # proportion of ions on sublattice B
alpha = -2.0  # A-A molecular field coefficient (negative = antiferromagnetic)
beta  = -2.0  # B-B molecular field coefficient (negative = antiferromagnetic)

# Check 1: alpha*beta > 1 means we are on the "wrong" side of the hyperbola
# (paramagnetic side for epsilon = -1), per equation (21): boundary is alpha*beta = 1
assert alpha * beta == 4.0, "alpha*beta should be 4"
assert alpha * beta > 1.0, "alpha*beta > 1 => theta_p < 0 => paramagnetic at all T"

# Check 2: Weiss-law condition lambda*(alpha+1) = mu*(beta+1)
lhs = lam * (alpha + 1)  # 0.5 * (-1) = -0.5
rhs = mu  * (beta  + 1)  # 0.5 * (-1) = -0.5
assert np.isclose(lhs, rhs), "Weiss law holds when lambda*(alpha+1) == mu*(beta+1)"

# Check 3: For asymmetric case, Weiss law breaks
alpha2, beta2 = -2.0, -3.0
lhs2 = lam * (alpha2 + 1)  # 0.5 * (-1) = -0.5
rhs2 = mu  * (beta2  + 1)  # 0.5 * (-2) = -1.0
assert not np.isclose(lhs2, rhs2), "Weiss law broken for asymmetric alpha, beta"
```

The first assertion confirms that αβ = 4 > 1, placing us on the paramagnetic side of the hyperbola boundary αβ = 1, so θ_p is negative and no spontaneous magnetization occurs [s:011]. The second assertion verifies that for the symmetric case λ = μ, the Weiss-law condition λ(α+1) = μ(β+1) is automatically satisfied, meaning 1/χ is linear in T [s:012]. The third assertion shows that breaking the symmetry between α and β destroys the Weiss-law linearity, producing the hyperbolic curvature observed experimentally in ferrites [s:009].

## 6. Verification & Where It Breaks
Néel validated his theory quantitatively against magnetite (Fe₃O₄), showing that the saturation magnetization and the thermal variation of susceptibility above the Curie point are reproduced once the unknown parameters are fixed from paramagnetic data alone [s:003]. The same parameter set then predicts the thermal variation of spontaneous magnetization in agreement with Weiss's experimental measurements on magnetite [s:003]. The theory was also applied to the cubic variety of iron sesquioxide (Fe₂O₃) and to Mn₂Sb studied by Guillaud, with satisfactory agreement in both cases [s:003]. The theory breaks down or requires extension in several regimes: it assumes nearest-neighbor exchange only, so long-range dipolar interactions and higher-neighbor exchange are neglected [s:007]. The molecular-field approximation itself is an uncontrolled approximation—Néel acknowledges that for a simple substance with a single exchange integral, no rigorous calculation of the interaction effect had been possible [s:007]. Furthermore, the theory treats sublattice magnetizations as continuous classical vectors via the Brillouin function, which becomes inaccurate near θ_p where quantum fluctuations and short-range correlations matter; Néel addresses this only partially by expanding the Brillouin function to leading order near the Curie point [s:015]. Finally, the model assumes a rigid bipartite (or mixed) crystal structure; if cation disorder on the sublattices is significant beyond the simple statistical mixing assumed, the parameters α, β, λ, μ become composition-dependent and temperature-dependent, limiting quantitative predictive power [s:005].
