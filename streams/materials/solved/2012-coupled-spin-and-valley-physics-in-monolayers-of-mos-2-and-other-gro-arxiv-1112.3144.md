---
schema_version: '2.1'
id: ARXIV-1112.3144
kind: solved_problem
title: Coupled Spin and Valley Physics in Monolayers of MoS 2 and Other Group-VI Dichalcogenides
year: 2012
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 1b57cc87dc189fa21555c7853947bb4ab335029ad80c2752024882093fed812f
one_sentence_insight: Breaking inversion symmetry in monolayer MoS₂ combined with
  strong spin-orbit coupling locks spin and valley degrees of freedom together at
  the K-point band edges.
the_trick: Thinning bulk 2H-MoS₂ to a single layer reduces the space group from D₆ₕ⁴
  to D₃ₕ¹, explicitly breaking inversion symmetry so that the heavy Mo d-orbital spin-orbit
  coupling L·S can produce a valley-contrasting valence band splitting of 2λ ≈ 0.1–0.5
  eV. Because spin-up and spin-down components are fully decoupled at each valley,
  flipping spin alone or valley alone is energetically forbidden—both must flip together,
  which requires atomic-scale magnetic scatterers and therefore strongly suppresses
  relaxation.
counterfactual: Without inversion symmetry breaking (e.g., bulk 2H-MoS₂ or even-layer
  films), time-reversal and inversion symmetries together forbid any spin splitting
  at the K points, destroying the coupled spin-valley physics entirely. Graphene,
  lacking strong spin-orbit coupling, similarly cannot support any spin-valley locking
  regardless of its valley structure.
enabling_conditions:
- Monolayer (odd-layer) thickness that explicitly breaks inversion symmetry by reducing
  the space group to D₃ₕ¹
- Heavy transition-metal d-orbitals (Mo or W) providing sufficiently strong spin-orbit
  coupling (λ ≈ 0.1–0.5 eV)
- Trigonal prismatic coordination splitting Mo d-orbitals into A₁, E, and E' manifolds
  with z-reflection permitting A₁–E hybridization to open a direct band gap at K
- C₃ₕ symmetry constraining the low-energy k·p Hamiltonian to a minimal two-band massive
  Dirac form with valley-contrasting spin splitting
problem_structure:
  objects: Two inequivalent valley indices (τ = ±1) at the K and −K corners of the
    hexagonal Brillouin zone, electron spin (s_z = ±1), and the orbital d-manifold
    of the transition-metal atom under trigonal prismatic crystal-field symmetry.
  unknown: The coupled spin-valley band structure at the K-point valence band edge,
    specifically the spin-splitting magnitude 2λ, the effective gap Δ' = Δ − τ s_z
    λ for each valley-spin combination, and the resulting Berry curvature, Hall conductivities,
    and optical selection rules.
  constraints: Time-reversal symmetry forces opposite spin splitting signs at K and
    −K; inversion symmetry must be broken (odd-layer only); C₃ₕ symmetry dictates
    the two-band k·p form; s_z remains a good quantum number because spin-up and spin-down
    sectors are fully decoupled.
  objective: Construct a minimal effective Hamiltonian that captures valley-contrasting
    spin splitting and derive observable consequences—valley Hall effect, spin Hall
    effect, spin-dependent optical selection rules, and boundary spin-valley accumulation.
  regime: Two-dimensional monolayer limit of group-VI dichalcogenides at the K-point
    band edge, low-energy effective theory near the direct gap, room-temperature operating
    conditions.
  invariants: Time-reversal symmetry guarantees Δ'(τ, s_z) = Δ'(−τ, −s_z); s_z is
    conserved at each valley because spin sectors are decoupled; the spin splitting
    2λ is a general consequence of inversion symmetry breaking and does not depend
    on microscopic model details.
failed_attempts:
- approach: Graphene-based spintronics exploiting valley degrees of freedom
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Graphene has vanishingly small spin-orbit coupling, making it impossible
    to explore spin physics or achieve spin-valley locking in that platform.
  span: s:005
- approach: Valley-based information carriers in conventional semiconductors (AlAs,
    Si)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Conventional semiconductors like AlAs and Si lack the strong spin-orbit
    coupling needed for spin-valley coupling, so valley index alone cannot be harnessed
    for integrated spin-valley control.
  span: s:004
- approach: Bulk or bilayer 2H-MoS₂ for spin-valley physics
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Bulk 2H-MoS₂ preserves inversion symmetry (space group D₆ₕ⁴), which
    together with time-reversal symmetry forbids any spin splitting at the K points;
    even in bilayer films the observed valence band splitting arises from interlayer
    coupling rather than intrinsic spin-orbit effects, and inversion symmetry is still
    present.
  span: s:012
operator_interface:
  requires:
  - A 2D lattice whose point group lacks inversion symmetry (space group must permit
    a non-centrosymmetric monolayer)
  - Constituent atoms with sufficiently strong spin-orbit coupling (large atomic-Z
    *d*- or *f*-orbital manifold) to produce a spin splitting resolvable above thermal
    energy kT
  - Band-edge states at a non-Γ point in the Brillouin zone where orbital angular
    momentum is partially quenched but still carries a good quantum number under the
    residual point-group symmetry
  produces:
  - Valley-contrasting spin splitting at band edges, locking spin index to valley
    index so that simultaneous spin-valley flip is required for relaxation
  - Nonzero Berry curvature of opposite sign at time-reversed valleys, yielding quantized
    or semiclassical valley/spin Hall conductivities
  - Spin-dependent optical selection rules enabling circularly polarized light to
    selectively address a single valley-spin species
  conflicts_with:
  - Systems with preserved inversion symmetry (even-layer films, bulk centrosymmetric
    crystals) where time-reversal + inversion together forbid spin splitting
  - Materials composed of light elements (e.g., carbon, boron) where spin-orbit coupling
    is too weak to produce a resolvable splitting above kT at operating temperatures
operator_card:
  operator_class: symmetry_annihilation
  abstract_form: 'Deliberate reduction of spatial symmetry (breaking inversion) in
    a periodic lattice, combined with a strong intra-cell spin-orbit term, annihilates
    a previously protected degeneracy at specific high-symmetry momentum points, producing
    a valley-contrasting spin splitting that locks two distinct binary indices together.

    '
  before_state: 'A periodic lattice possessing both inversion symmetry and time-reversal
    symmetry, with a pair of degenerate band-edge states at inequivalent momenta related
    by time reversal. Spin is a good quantum number but is decoupled from the valley/momentum
    index; no Berry curvature asymmetry exists between valleys.

    '
  obstacle: 'The joint presence of inversion symmetry and time-reversal symmetry enforces
    Kramers-like degeneracy at each high-symmetry momentum point, forbidding any spin
    splitting regardless of spin-orbit coupling strength. Additionally, in materials
    with weak spin-orbit coupling the splitting would be unresolvable even if symmetry
    were broken.

    '
  transformation: '(1) Reduce the space group by dimensional confinement to a monolayer,
    explicitly breaking inversion symmetry while preserving the three-fold rotational
    and residual mirror symmetries. (2) Construct a minimal k·p Hamiltonian at the
    target momentum point dictated by the reduced point-group symmetry. (3) Add an
    intra-atomic L·S spin-orbit coupling term, which is allowed by the reduced symmetry
    but forbidden by the original inversion symmetry. The result is a valley-contrasting
    spin splitting of magnitude 2λ with opposite signs at the two time-reversed valleys.

    '
  invariant_exploited: 'Time-reversal symmetry is preserved (not broken), enforcing
    that the spin splitting at +k equals the negative of that at −k (Kramers degeneracy
    at each valley is lifted, but the two valleys remain related by time reversal).
    The residual C₃ rotational symmetry dictates the form of the k·p Hamiltonian and
    ensures that orbital angular momentum remains a good quantum number at the high-symmetry
    point, making the L·S term the leading spin-orbit coupling. The product of valley
    index and spin index (τ·s_z) is the invariant that labels the four degenerate-or-split
    states.

    '
  cost_paid: 'The material must be thinned to an odd number of monolayers (exactly
    one layer for maximal effect), sacrificing bulk mechanical robustness. The spin
    splitting, while large (~0.1–0.5 eV), is still finite, so at elevated temperatures
    thermal fluctuations can partially populate both spin-valley branches. The spin
    Hall conductivity is suppressed relative to the valley Hall conductivity by the
    ratio λ/Δ, making pure spin transport subdominant. Second-order k·p corrections
    are neglected (justified as small but not rigorously bounded).

    '
  preconditions:
  - The crystal structure must admit a symmetry-lowering transition from a centrosymmetric
    to a non-centrosymmetric space group (e.g., odd-to-even layer counting in a layered
    material)
  - At least one atomic species in the unit cell must have a large enough atomic number
    to provide strong intra-atomic spin-orbit coupling (λ >> kT at operating temperature)
  - The band edge of interest must sit at a high-symmetry momentum point (K, K′) where
    the reduced point group still has nontrivial irreducible representations allowing
    L·S coupling
  failure_modes:
  - If inversion symmetry is restored (even-layer films, bulk crystal), the spin splitting
    vanishes identically and the coupled spin-valley physics is destroyed
  - If spin-orbit coupling is weak (light-element materials), the splitting 2λ falls
    below kT and spin-valley locking is thermally washed out
  - At domain boundaries or defects that break valley-momentum conservation, intervalley
    scattering can bypass the spin-valley lock, enabling spin flips without simultaneous
    valley flips
  - In the conduction band, if the orbital magnetic moment is quenched differently
    than predicted by the minimal model, the spin-valley locking may be weaker than
    the valence-band prediction
sources:
- id: ARXIV-1112.3144
  title: Coupled Spin and Valley Physics in Monolayers of MoS 2 and Other Group-VI
    Dichalcogenides
  url: https://doi.org/10.1103/physrevlett.108.196802
solves:
- P-coupled-spin-and-valley-physics-in-monolayers-of-mos-2-a
uses:
- mechanical-exfoliation-to-atomically-thin-limit
breaks_obstacle:
- inversion-symmetry-protects-degeneracy
- vanishing-soc-in-light-element-materials
depends_on: []
combines_with:
- ARXIV-1403.5039
provenance:
  memory_snapshot_sha: 4d1a1ec02707
  domain_engineer:
    role: eng-05
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 64.89
  clarity_editor:
    role: eng-08
    exec_on: eng-17
    box: BoxE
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** In monolayer MoS₂, the explicit breaking of inversion symmetry combined with strong spin-orbit coupling from the metal *d*-orbitals locks spin and valley degrees of freedom together at the *K*-point band edges, enabling simultaneous control of both indices in a single 2D material [s:002].
- **The Trick:** The valence band-edge states split by a valley-contrasting spin splitting of ~0.1–0.5 eV, so flipping spin alone or valley alone is energetically forbidden—both must flip together, which requires atomic-scale magnetic scatterers and therefore strongly suppresses relaxation [s:006][s:017].
- **Counterfactual:** Without inversion symmetry breaking (e.g., bulk 2H-MoS₂ with space group $D_{6h}^{4}$), time-reversal and inversion symmetry together forbid any spin splitting at the *K* points, destroying the coupled spin-valley physics entirely [s:007][s:012].

## 1. What Was the Problem?

Monolayer MoS₂ and related group-VI dichalcogenides present a direct band gap in the visible frequency range, making them attractive for optoelectronic applications, and room-temperature transistor mobility over 200 cm²/(V·s) has been demonstrated [s:003]. The two inequivalent valleys at the *K* points of the hexagonal Brillouin zone offer a binary index for information carriers, analogous to spin in electronics [s:004]. However, unlike graphene, monolayer MoS₂ breaks inversion symmetry and possesses strong spin-orbit coupling from the heavy metal *d*-orbitals [s:005]. The central problem was that these two features—broken inversion symmetry and strong SOC—had never been shown to work together to produce coupled spin and valley physics that could be harnessed for device-relevant control [s:006]. Without understanding how spin and valley degrees of freedom interact, neither valleytronics nor spintronics could be integrated into a single 2D platform [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Graphene, the prototypical 2D material studied before monolayer MoS₂, has vanishing spin-orbit coupling, making it impossible to explore spin physics or spintronics applications in that platform [s:005]. Conventional semiconductors like AlAs and Si had suggested using valley index as an information carrier, but they lack the strong SOC needed for spin-valley coupling [s:004]. In bulk MoS₂, the 2H stacking order preserves inversion symmetry (space group $D_{6h}^{4}$), which together with time-reversal symmetry forbids any spin splitting at the *K* points [s:012]. Even in bilayer films, the observed valence band splitting at *K* points arises from interlayer coupling rather than intrinsic spin-orbit effects, and the presence of both inversion and time-reversal symmetry still forbids spin splitting [s:012]. The bottleneck was therefore structural: only odd-layer monolayers break inversion symmetry, and only the heavy *d*-orbitals of Mo or W provide sufficient SOC to produce a large enough spin splitting (~0.1–0.5 eV) to lock spin to valley [s:007][s:006].

## 3. What Solution Worked

The authors constructed a minimal two-band $k \cdot p$ Hamiltonian for the valence band edge at the *K* points, dictated by $C_{3h}$ symmetry, and added an intra-atomic spin-orbit coupling term $\bm{L} \cdot \bm{S}$ [s:011][s:012]. This yields massive Dirac fermions with a spin-split valence band whose splitting $2\lambda$ is valley-contrasting: spin-up and spin-down components are completely decoupled, and $s_z$ remains a good quantum number [s:012]. The spin splitting does not depend on model details—it is a general consequence of inversion symmetry breaking, analogous to Dresselhaus spin splitting in zinc-blende semiconductors [s:012]. Parameters ($a$, $t$, $\Delta$, $\lambda$) were fitted to first-principles band structure calculations for four group-VI dichalcogenides and tabulated [s:013]. This effective model then predicts coexisting valley Hall and spin Hall effects, spin-dependent optical selection rules, and photo-induced spin and valley accumulations on sample boundaries [s:006][s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Structural symmetry reduction:** Bulk 2H-MoS₂ has inversion symmetry ($D_{6h}^{4}$); thinning to a monolayer reduces the space group to $D_{3h}^{1}$, explicitly breaking inversion symmetry because a sulfur atom maps onto an empty site under inversion through the Mo center [s:007].
2. **Orbital splitting at *K*:** Trigonal prismatic coordination splits Mo *d*-orbitals into $A_1(d_{z^2})$, $E(d_{xy}, d_{x^2-y^2})$, and $E'(d_{xz}, d_{yz})$; reflection symmetry in $\hat{z}$ permits hybridization only between $A_1$ and $E$, opening a band gap at *K* [s:009].
3. **Minimal Hamiltonian:** $C_{3h}$ symmetry dictates a two-band $k \cdot p$ Hamiltonian with Pauli matrices $\hat{\sigma}$, lattice constant $a$, hopping $t$, and gap $\Delta$, fitted to first-principles calculations [s:011].
4. **SOC addition:** Adding $\bm{L} \cdot \bm{S}$ splits the valence band by $2\lambda$ at each *K* point with opposite signs in the two valleys (time-reversal constraint), while the conduction band remains spin-degenerate at *K* [s:012].
5. **Berry curvature and Hall effects:** The massive Dirac fermion structure produces Berry curvature of opposite sign in opposite valleys; valley Hall and spin Hall conductivities are computed from $\sigma^{\text{int}} = (e^2/\hbar)\int[d\bm{k}]\,f(\bm{k})\,\Omega(\bm{k})$ [s:014][s:015].
6. **Optical selection rules:** Interband transitions couple exclusively to $\sigma_+$ ($\sigma_-$) light at the *K* ($-K$) valley; combined with spin splitting, this yields spin-dependent selection rules at two distinct transition frequencies $\omega_u$ and $\omega_d$ [s:019].
7. **Suppressed relaxation:** Valley flips require atomic-scale scatterers (large momentum separation), and spin flips require magnetic defects; at the valence band edge, simultaneous spin-valley flip is needed to conserve energy, giving long lifetimes [s:017].

## 5. Concrete Walkthrough / Core Equation

We verify the spin-dependent effective gap $\Delta' \equiv \Delta - \tau s_z \lambda$ from the paper, which governs the Berry curvature and optical selection rules at each valley-spin combination [s:015]. For a given valley index $\tau = \pm 1$ and spin $s_z = \pm 1$, there are four combinations, and we check that $\Delta'$ takes four distinct values consistent with time-reversal symmetry (swapping $\tau \to -\tau$ and $s_z \to -s_z$ leaves $\Delta'$ unchanged) [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Representative parameters from Table I for MoS2 [s:013]
Delta = 1.90   # eV, band gap
lam   = 0.19   # eV, half spin-splitting (2*lam ~ 0.38 eV)

# Compute Delta' = Delta - tau * s_z * lam for all four (tau, s_z) combos
results = {}
for tau in [+1, -1]:
    for sz in [+1, -1]:
        Delta_prime = Delta - tau * sz * lam
        results[(tau, sz)] = Delta_prime

# Time-reversal symmetry: Delta'(+tau,+sz) == Delta'(-tau,-sz)
assert results[(+1, +1)] == results[(-1, -1)], "TR symmetry violated"
assert results[(+1, -1)] == results[(-1, +1)], "TR symmetry violated"

# The two distinct gaps should be Delta - lam and Delta + lam
assert results[(+1, +1)] == Delta - lam, "Wrong gap for (K, spin-up)"
assert results[(+1, -1)] == Delta + lam, "Wrong gap for (K, spin-down)"

# Verify ordering: Delta - lam < Delta < Delta + lam
assert (Delta - lam) < Delta < (Delta + lam), "Gap ordering wrong"
```

The four values of $\Delta'$ are 1.71 eV, 2.09 eV, 2.09 eV, and 1.71 eV, confirming that the spin-split valence band produces two distinct optical transition frequencies $\omega_d$ and $\omega_u$ as shown in Fig. 2b [s:019][s:013][d:toy_check].

## 6. Verification & Where It Breaks

The spin splitting $2\lambda$ at the valence band edge was previously reported in first-principles studies and the fitted values are listed in Table I for four group-VI dichalcogenides [s:013]. The spin splitting is a general consequence of inversion symmetry breaking and does not depend on model details, making it robust across the family of materials [s:012]. Experimental evidence on the optical selection rules for interband transitions at *K* points in monolayer MoS₂ was reported shortly after this work [s:026]. However, the predicted effects are expected only in thin films with an odd number of layers, since inversion symmetry is restored in films with even layer counts [s:007]. Valley scattering in the conduction band can be facilitated on boundaries by valley mixing except with perfect zigzag edges, and spin flips require coupling with magnetic defects [s:017]. The spin Hall conductivity in the electron-doped regime is about $\lambda/\Delta$ of the valley Hall conductivity, making it relatively small [s:016]. The model approximates SOC by the intra-atomic contribution $\bm{L} \cdot \bm{S}$ and neglects second-order $k \cdot p$ terms, which were found negligible compared with first-order terms [s:011].
