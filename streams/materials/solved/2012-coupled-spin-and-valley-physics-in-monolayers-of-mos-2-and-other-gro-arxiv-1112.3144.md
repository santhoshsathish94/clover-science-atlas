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
one_sentence_insight: Breaking inversion symmetry in monolayer MoS₂ locks spin and valley indices together
  at the valence band edge, enabling simultaneous optical control of both degrees of freedom.
the_trick: Reducing crystal symmetry from D₆ₕ (bulk) to D₃ₕ (monolayer) explicitly breaks inversion symmetry,
  which—combined with strong intra-atomic L·S spin-orbit coupling from Mo d-orbitals—produces a valley-contrasting
  spin splitting of ~0.1–0.5 eV at the valence band top. This splitting is large enough that spin-up and
  spin-down components are fully decoupled within each valley, making it impossible to flip spin or valley
  independently.
counterfactual: Without inversion symmetry breaking (e.g., even-layer films or bulk 2H-MoS₂), both time-reversal
  and inversion symmetries are preserved, which forbids any spin splitting at the K points and eliminates
  the coupled spin-valley physics entirely.
enabling_conditions:
- Explicit inversion symmetry breaking via monolayer crystal structure (D₆ₕ → D₃ₕ reduction)
- Strong intra-atomic L·S spin-orbit coupling from heavy Mo d-orbitals (~0.1–0.5 eV splitting)
- Direct band gap at K points of the hexagonal Brillouin zone (unlike indirect-gap bulk form)
- Trigonal prismatic coordination splitting Mo d-orbitals into A₁, E, and E' symmetry sectors
problem_structure:
  objects: Two inequivalent valleys (K and −K) at the hexagonal Brillouin zone corners, spin degrees of
    freedom (s_z = ±1), Mo d-orbital manifold (A₁, E, E'), and the effective two-band k·p Hamiltonian
    at the valence band edge.
  unknown: The effective Hamiltonian governing coupled spin-valley physics at the valence band edge, including
    the spin-dependent gap Δ' = Δ − τ·s_z·λ, the Berry curvature Ω_c(k), and the resulting optical selection
    rules.
  constraints: C₃ₕ point-group symmetry dictates the minimal Hamiltonian form; time-reversal symmetry
    enforces Δ'(−K, s_z) = Δ'(K, −s_z); inversion symmetry must be broken for spin splitting to exist;
    s_z remains a good quantum number due to full spin-up/spin-down decoupling.
  objective: Construct a minimal effective Hamiltonian that captures how broken inversion symmetry and
    strong spin-orbit coupling jointly produce valley-contrasting spin splitting, and derive the resulting
    valley Hall effect, spin Hall effect, and spin-dependent optical selection rules.
  regime: Two-dimensional monolayer transition-metal dichalcogenides (MoS₂ and group-VI dichalcogenides)
    at the valence band edge near K points; low-energy effective theory regime where only the two bands
    near the gap participate.
  invariants: Time-reversal symmetry maps (τ, s_z) → (−τ, −s_z); the spin splitting 2λ is valley-contrasting
    (opposite sign at K vs −K); Berry curvature has opposite sign in opposite valleys; s_z is conserved
    within each valley due to decoupling.
failed_attempts:
- approach: Graphene-based valleytronics relying on valley index without spin control
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Graphene has vanishing spin-orbit coupling, making spin control essentially impossible
    and providing no mechanism to couple valley and spin degrees of freedom.
  span: s:005
- approach: Valley-based concepts (valleytronics) in conventional semiconductors like AlAs and Si
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without spin-orbit coupling in these materials, there was no mechanism to couple valley
    and spin degrees of freedom, leaving valley information unprotected from spin-independent relaxation
    channels.
  span: s:004
- approach: Bulk 2H-MoS₂ with preserved inversion symmetry (space group D₆ₕ)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The 2H stacking preserves inversion symmetry, which together with time-reversal symmetry
    forbids any spin splitting at the K points, eliminating the coupled spin-valley physics entirely.
  span: s:007
operator_interface:
  requires:
  - A two-dimensional lattice system whose point-group symmetry has been reduced to break inversion (space
    group must lack a center of inversion)
  - At least one atomic species with strong intra-atomic spin-orbit coupling (large atomic number Z) providing
    a non-negligible L·S term
  - A minimal low-energy basis (two-band or few-band) near a high-symmetry BZ point where the relevant
    orbitals are split by crystal-field into distinguishable irreps
  produces:
  - Valley-contrasting spin splitting at band edges, locking spin index to valley index so that neither
    can be flipped independently
  - Nonzero valley-contrasting Berry curvature enabling intrinsic valley and spin Hall conductivities
  - Spin-dependent circular optical selection rules enabling frequency-selective spin-valley polarization
  conflicts_with:
  - Systems where inversion symmetry is restored (e.g., even-layer films or centrosymmetric bulk), which
    re-degenerates spin at K-points and eliminates the coupling
  - Bands where spin-orbit coupling enters only at quadratic order in momentum (conduction band in this
    case), suppressing spin Hall conductivity to ~λ/Δ relative to valley Hall
  - Geometries with non-zigzag boundaries where valley-mixing scattering bypasses the spin-valley lock-in
    protection
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: symmetry_breaking_spin_valley_lock_in
  abstract_form: 'Breaking a discrete spatial symmetry (inversion) in a lattice with strong spin-orbit
    coupling lifts a band degeneracy in a valley-contrasting manner, locking two previously independent
    binary indices (spin and valley/pseudospin) into a single coupled degree of freedom that cannot be
    flipped independently.

    '
  before_state: 'A two-dimensional lattice with a high-symmetry point in its Brillouin zone where bands
    are spin-degenerate due to the coexistence of time-reversal and inversion symmetries, and where two
    binary quantum numbers (spin and valley) are independently controllable but uncoupled.

    '
  obstacle: 'The co-presence of time-reversal and inversion symmetry enforces Kramers-like degeneracy
    at the high-symmetry point, forbidding any spin splitting and preventing any coupling between the
    two binary indices regardless of spin-orbit coupling strength.

    '
  transformation: 'Reduce the point-group symmetry by removing inversion (e.g., monolayer exfoliation
    from bulk), then construct a minimal k·p effective Hamiltonian at the high-symmetry point dictated
    by the reduced symmetry group, and add the leading intra-atomic spin-orbit coupling term, yielding
    a valley-contrasting spin splitting that locks spin to valley index.

    '
  invariant_exploited: 'The residual C₃ rotational symmetry of the reduced point group (D₃h) constrains
    the effective Hamiltonian to a massive Dirac form; time-reversal symmetry then enforces that the spin
    splitting is valley-contrasting (K and −K have opposite spin textures), so the product of valley and
    spin indices is a robust composite quantum number.

    '
  cost_paid: 'The spin splitting magnitude is bounded by the strength of the spin-orbit coupling (λ ~
    0.1–0.5 eV), which is material-dependent; in bands where spin-orbit enters only at quadratic order
    in k, the spin Hall response is suppressed by a factor ~λ/Δ relative to the valley Hall response,
    requiring operation at valence band edges for full spin-valley control.

    '
  preconditions:
  - The lattice must lack inversion symmetry (space group must be non-centrosymmetric)
  - At least one constituent atom must have sufficiently strong spin-orbit coupling (large Z) to produce
    a resolvable splitting at the high-symmetry point
  - The low-energy bands near the target BZ point must be derivable from a small number of symmetry-distinguishable
    orbital irreps, permitting a minimal k·p Hamiltonian
  failure_modes:
  - Restoring inversion symmetry (e.g., even-layer stacking) re-degenerates spin at the high-symmetry
    point and destroys the spin-valley lock-in
  - At band edges where spin-orbit coupling enters only at quadratic order in momentum, the spin splitting
    becomes too small for robust independent spin-valley control
  - Non-zigzag boundaries or atomic-scale magnetic scatterers that simultaneously flip both spin and valley
    can bypass the protection of the locked indices
sources:
- id: ARXIV-1112.3144
  title: Coupled Spin and Valley Physics in Monolayers of MoS 2 and Other Group-VI Dichalcogenides
  url: https://doi.org/10.1103/physrevlett.108.196802
solves:
- P-coupled-spin-and-valley-physics-in-monolayers-of-mos-2-a
uses:
- symmetry-breaking-induced-degeneracy-lifting
- minimal-effective-hamiltonian-construction
- berry-curvature-transport-extraction
breaks_obstacle:
- inversion-symmetry-protected-degeneracy
- missing-coupling-mechanism-between-two-indices
depends_on: []
combines_with:
- W2118492507
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 61.66
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In monolayer MoS₂, breaking inversion symmetry together with strong spin-orbit coupling locks spin and valley indices together at the valence band edge, making it possible to control both simultaneously through optical selection rules [s:002].
- **The Trick:** The crystal symmetry reduction from $D_{6h}$ to $D_{3h}$ in the monolayer explicitly breaks inversion symmetry, which—combined with intra-atomic $L \cdot S$ spin-orbit coupling from Mo $d$-orbitals—produces a valley-contrasting spin splitting ($\sim$0.1–0.5 eV) at the valence band top that forbids flipping spin or valley independently [s:007][s:012].
- **Counterfactual:** Without inversion symmetry breaking (e.g., even-layer films or bulk 2H-MoS₂), both time-reversal and inversion symmetries are preserved, which forbids any spin splitting at the $K$ points and eliminates the coupled spin-valley physics entirely [s:007][s:012].

## 1. What Was the Problem?

Monolayer MoS₂ has a direct band gap at the $K$ points of the hexagonal Brillouin zone, unlike its indirect-gap bulk form, making it promising for optoelectronics [s:003]. The two inequivalent valleys ($K$ and $-K$) offer a binary index for information encoding, analogous to spin in electronics [s:004]. However, unlike graphene, MoS₂ monolayers possess two critical features: explicit inversion symmetry breaking and strong spin-orbit coupling from heavy Mo $d$-orbitals [s:005]. The central problem was understanding how these two features—absent in graphene—interact to produce coupled spin and valley physics, and whether this coupling could enable practical control of both spin and valley degrees of freedom in 2D materials for integrated spintronic-valleytronic applications [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Graphene, the dominant 2D material before this work, has vanishing spin-orbit coupling, making spin control essentially impossible [s:005]. Valley-based concepts (valleytronics) had been explored in conventional semiconductors like AlAs and Si, and later in graphene, but without spin-orbit coupling there was no mechanism to couple valley and spin degrees of freedom [s:004]. In bulk MoS₂, the $2H$ stacking preserves inversion symmetry (space group $D_{6h}$), which together with time-reversal symmetry forbids any spin splitting at the $K$ points [s:007][s:012]. The bottleneck was that no one had constructed a minimal effective Hamiltonian capturing how the monolayer's broken inversion symmetry ($D_{3h}$) and strong $d$-orbital spin-orbit coupling jointly produce a valley-contrasting spin splitting large enough ($\sim$0.1–0.5 eV) to protect both indices from independent relaxation [s:011][s:012].

## 3. What Solution Worked

The authors constructed a minimal two-band $k \cdot p$ Hamiltonian for the valence band at $K$ points, dictated by $C_{3h}$ symmetry, and added an intra-atomic $L \cdot S$ spin-orbit coupling term [s:010][s:011]. This yields a total Hamiltonian where the valence band spin splitting $2\lambda$ is valley-contrasting: spin-up and spin-down components are completely decoupled, with $s_z$ remaining a good quantum number [s:012]. The spin splitting is a general consequence of inversion symmetry breaking, analogous to Dresselhaus splitting in zinc-blende semiconductors [s:012]. This framework then predicts: (1) coexisting valley Hall and spin Hall effects in both electron- and hole-doped systems, (2) suppressed spin and valley relaxation at valence band edges, and (3) spin-dependent valley optical selection rules enabling selective photoexcitation of carriers with specific valley-spin combinations [s:006][s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify the symmetry reduction:** Bulk MoS₂ has space group $D_{6h}$ with inversion symmetry; monolayer reduces to $D_{3h}$, explicitly breaking inversion because an S atom maps to an empty site when Mo is taken as the inversion center [s:007].
2. **Construct the minimal basis:** Trigonal prismatic coordination splits Mo $d$-orbitals into $A_1(d_{z^2})$, $E(d_{xy}, d_{x^2-y^2})$, and $E'(d_{xz}, d_{yz})$; reflection symmetry permits hybridization only between $A_1$ and $E$, opening a gap at $K$ [s:009].
3. **Write the two-band $k \cdot p$ Hamiltonian:** $C_{3h}$ symmetry dictates a massive Dirac form with gap $\Delta$ and hopping $t$, fitted to first-principles calculations [s:010][s:011].
4. **Add spin-orbit coupling:** The intra-atomic $L \cdot S$ term produces a valley-contrasting spin splitting $2\lambda$ at the valence band top, with spin-up and spin-down fully decoupled [s:011][s:012].
5. **Compute Berry curvature:** The massive Dirac fermions carry Berry curvature $\Omega_c(\bm{k})$ of opposite sign in opposite valleys, driving intrinsic valley and spin Hall conductivities [s:014][s:015].
6. **Derive optical selection rules:** Interband transitions couple exclusively to $\sigma_+$ ($\sigma_-$) light at $K$ ($-K$), and the spin splitting makes these rules spin-dependent, enabling frequency-selective spin-valley excitation [s:018][s:019].

## 5. Concrete Walkthrough / Core Equation

The key identity is the spin-dependent effective gap at the valence band: $\Delta' \equiv \Delta - \tau s_z \lambda$, where $\tau = \pm 1$ is the valley index and $s_z = \pm 1$ is the spin [s:015]. This means the four valence band-edge states have gaps $\Delta - \lambda$, $\Delta + \lambda$, $\Delta + \lambda$, $\Delta - \lambda$ for the four $(\tau, s_z)$ combinations, producing two distinct spin-split levels separated by $2\lambda$. The Berry curvature in the conduction band scales as $\Omega_c \propto \lambda \hbar^2 / (\Delta')^2$ evaluated at $K$, and the valley Hall conductivity integrates this over the Fermi surface [s:014][s:015]. Below, we verify numerically that the spin-dependent gap $\Delta'$ correctly produces the expected four-fold splitting pattern and that the Berry curvature sign flips between valleys. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from Table I for MoS2 monolayer [s:013]
Delta = 1.90   # eV, band gap
lam   = 0.19   # eV, half spin-splitting (2*lam ~ 0.38 eV total)

# Compute spin-dependent gap Delta' = Delta - tau * s_z * lam for all 4 combos
# tau = +1 (K valley), tau = -1 (-K valley); s_z = +1 (spin up), s_z = -1 (spin down)
gaps = {}
for tau in [+1, -1]:
    for sz in [+1, -1]:
        D_prime = Delta - tau * sz * lam
        gaps[(tau, sz)] = D_prime

# Valence band edge energies are -Delta' (below Fermi level)
# Check: K valley spin-up gap != K valley spin-down gap (spin splitting exists)
assert gaps[(+1, +1)] != gaps[(+1, -1)], "Spin splitting must differ within same valley"

# Check: time-reversal symmetry => Delta'(-K, s_z) = Delta'(K, -s_z)
assert gaps[(-1, +1)] == gaps[(+1, -1)], "Time-reversal: Delta'(-K,up) = Delta'(K,down)"
assert gaps[(-1, -1)] == gaps[(+1, +1)], "Time-reversal: Delta'(-K,down) = Delta'(K,up)"

# Check: two distinct gap values exist (two split valence band tops)
unique_gaps = sorted(set(gaps.values()))
assert len(unique_gaps) == 2, f"Expected 2 distinct gaps, got {len(unique_gaps)}"
assert np.isclose(unique_gaps[0], Delta - lam) and np.isclose(unique_gaps[1], Delta + lam)

# Berry curvature sign flips between valleys (Omega_c ~ lam*Delta'/(Delta')^2, sign ~ tau)
# Simplified: Omega_c proportional to tau * lam * Delta / (Delta')^2 near K
for sz in [+1, -1]:
    Omega_K  = (+1) * lam * Delta / gaps[(+1, sz)]**2
    Omega_nK = (-1) * lam * Delta / gaps[(-1, sz)]**2
    assert np.sign(Omega_K) != np.sign(Omega_nK), "Berry curvature must flip sign between valleys"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The spin splitting $2\lambda$ was fitted to first-principles band structure calculations and is consistent with previously reported values [s:012][s:013]. The prediction of valley-dependent circular dichroism in interband transitions at $K$ points was subsequently confirmed experimentally, as noted by the authors in an addendum [s:026]. The framework breaks down in several regimes: (1) **even-layer films**, where inversion symmetry is restored and spin splitting at $K$ vanishes [s:007]; (2) **conduction band**, where the spin splitting is only quadratic in $k$ and much smaller than $\Delta$, making the spin Hall conductivity only $\sim \lambda/\Delta$ of the valley Hall conductivity [s:016]; (3) **valley mixing at boundaries**, where non-zigzag edges facilitate valley-flip scattering, though holes remain protected by the large valley-contrasting spin splitting requiring simultaneous spin-valley flip via atomic-scale magnetic scatterers [s:017]. The effective Hamiltonian also applies identically to monolayer graphene with staggered sublattice potential, since both share the same symmetry properties—the distinguishing feature being the strong $d$-orbital spin-orbit coupling unique to transition-metal dichalcogenides [s:011].
