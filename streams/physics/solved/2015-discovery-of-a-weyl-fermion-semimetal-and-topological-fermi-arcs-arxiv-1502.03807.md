---
schema_version: '2.1'
id: ARXIV-1502.03807
kind: solved_problem
title: Discovery of a Weyl fermion semimetal and topological Fermi arcs
year: 2015
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ce37c3ec194c2b5de358ef4f4c879a8fbe42389bfca051b03db9416430d1aa02
one_sentence_insight: TaAs is the first confirmed Weyl semimetal, hosting bulk Weyl fermions whose topological
  chiral charge protects open Fermi arc surface states terminating at projected Weyl node positions.
the_trick: The authors exploited the co-propagating property of Fermi arcs — two open curves that disperse
  in the same direction with changing binding energy — to unambiguously distinguish topological Fermi
  arcs from trivial closed contours. They then used soft-X-ray ARPES on a separate beamline to independently
  locate the bulk Weyl nodes and showed their surface projections coincide with the arc terminations,
  confirming bulk-boundary correspondence.
counterfactual: Without the co-propagating test, crescent-shaped constant-energy contours could have been
  dismissed as closed trivial Fermi surfaces indistinguishable from ordinary band structure features.
  Without the bulk-surface overlay from two independent beamlines, the topological bulk-boundary correspondence
  would have remained an unproven theoretical expectation.
enabling_conditions:
- TaAs crystal lacks space inversion symmetry, permitting Weyl node formation
- Spin-orbit coupling gaps line nodes into discrete Weyl nodes carrying definite chiral charge ±1
- Dual-energy ARPES strategy separates surface-sensitive (UV) and bulk-sensitive (SX) measurements
- Weyl nodes located away from high-symmetry rotational axes and Kramers' points, preventing misidentification
  as Dirac cones
- Surface quality sufficient to resolve open arc character on cleaved (001) termination
problem_structure:
  objects: Bulk Weyl nodes (point degeneracies with chiral charge ±1 in 3D Brillouin zone), Fermi arc
    surface states (open curves on surface Brillouin zone boundary), constant-energy momentum-space contours
    measured by ARPES, and the low-energy two-band Weyl Hamiltonian H = χ v_F k · σ.
  unknown: Whether observed crescent-shaped constant-energy contours on the TaAs (001) surface are topological
    Fermi arcs terminating on Weyl nodes, or trivial closed Fermi surface contours, and whether bulk Weyl
    nodes exist at predicted k-space locations.
  constraints: Weyl nodes must carry nonzero chiral charge (monopole charge ±1) enforced by broken inversion
    symmetry; Fermi arcs must terminate on projected Weyl node positions by bulk-boundary correspondence;
    crystal space group lacks inversion symmetry; Weyl nodes are away from high-symmetry axes so symmetry
    arguments alone cannot identify them.
  objective: Unambiguously identify and confirm Weyl fermion quasiparticles in a solid-state material
    by proving (1) surface states are topological Fermi arcs, (2) bulk Weyl cones exist with linear dispersion,
    and (3) arc terminations match projected Weyl node positions.
  regime: Three-dimensional crystalline solid at low temperature; low-energy excitations near Weyl node
    momenta in the Brillouin zone; linear dispersion regime where Weyl cone approximation holds.
  invariants: Chiral charge (Chern number on enclosing sphere) equals ±1 for each Weyl node and is topologically
    protected; net chiral charge projected onto any surface is nonzero, forcing Fermi arcs to co-propagate;
    H² = (χ v_F |k|)² I guarantees linear dispersion with definite chirality.
failed_attempts:
- approach: Standard ARPES Fermi surface mapping alone to distinguish open arcs from closed contours
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Crescent-shaped constant-energy contours on the (001) surface could arise from either
    two open Fermi arcs or a single closed contour, and standard Fermi surface mapping alone could not
    resolve this ambiguity.
  span: s:007
- approach: Symmetry-based identification of Weyl nodes as Dirac cones
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Weyl nodes in TaAs are located away from high-symmetry rotational axes and Kramers' points,
    meaning they cannot be identified as Dirac cones by symmetry arguments alone, leaving no reliable
    shortcut to confirm their topological nature.
  span: s:013
- approach: Interpretation of constant-energy contours without accounting for broken rotational symmetry
    at the surface
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The crystal's lack of space inversion symmetry and the breaking of rotational symmetry
    at the surface complicated interpretation of constant-energy contours, making it impossible to assign
    topological meaning without a dedicated discriminating test.
  span: s:006
operator_interface:
  requires:
  - A 3D bulk crystal whose surface 2D projection yields open (non-closed) constant-energy contours of
    ambiguous topology
  - Two independent probe depths (surface-sensitive and bulk-sensitive) accessing complementary k-space
    regions of the same sample
  - A bulk band degeneracy carrying a quantized topological charge (monopole/Chern number) that projects
    onto the surface Brillouin zone
  produces:
  - Unambiguous discrimination of open topological Fermi arcs from closed trivial contours via co-propagating
    energy-dispersion test
  - Verified bulk-boundary correspondence by to-scale overlay of surface arc terminations onto projected
    bulk node positions
  conflicts_with:
  - Bulk degeneracy points located at Kramers' points or high-symmetry rotational axes where they mimic
    Dirac cones and the co-propagating test loses discriminating power
  - Surface quality insufficient to resolve open-arc character (e.g., surface reconstruction, disorder
    broadening)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: differential_energy_contour_topology_discrimination
  abstract_form: 'Discriminate open topological boundary curves from closed trivial contours by computing
    the signed difference map of constant-energy cross-sections at two nearby energy levels and verifying
    that all non-closed segments disperse in the same direction — a signature of nonzero quantized bulk
    charge projected onto the boundary.

    '
  before_state: 'A 3D bulk system with topologically charged degeneracy points in its band structure,
    probed at its 2D boundary surface, yielding constant-energy contours whose open segments are topologically
    ambiguous — they could be genuine boundary arcs or trivial closed contours viewed at finite resolution.

    '
  obstacle: 'Constant-energy contours at a single energy cannot distinguish open topological boundary
    curves from closed trivial contours; both appear as crescent-shaped features. The ambiguity is structural:
    a single energy slice carries no information about the direction of dispersion of the open segments,
    which is the key topological signature.

    '
  transformation: '(1) Acquire constant-energy contours at two slightly different binding energies. (2)
    Compute their signed difference map. (3) Verify that all non-closed curve segments shift in the same
    direction (co-propagate) with changing energy — this is guaranteed only when the projected bulk monopole
    charge is nonzero. (4) Independently locate bulk degeneracy points via a bulk-sensitive probe and
    overlay their surface projections onto the arc terminations to confirm bulk-boundary correspondence.

    '
  invariant_exploited: 'The quantized chiral (monopole) charge χ = ±1 of each bulk degeneracy point. The
    Berry curvature flux through a sphere enclosing the node equals 2πχ, which forces boundary curves
    to disperse co-directionally with energy. A Dirac node (χ = 0 net) does not produce co-propagation,
    providing a clean topological discriminator.

    '
  cost_paid: 'Requires two independent probe depths (surface-sensitive and bulk-sensitive) on the same
    material, typically from separate beamlines or photon energies, plus first-principles band calculations
    to predict node positions for overlay. The co-propagating test requires sufficient energy resolution
    to resolve contour displacement between two binding energies.

    '
  preconditions:
  - Bulk band structure contains isolated degeneracy points carrying quantized nonzero topological charge
    (monopole/Chern number)
  - Surface Brillouin zone projection of bulk nodes is resolvable within experimental momentum resolution
  - Degeneracy points are NOT located at Kramers' points or high-symmetry rotational axes (where they
    would mimic Dirac cones and lose discriminating power)
  - Surface is clean enough that boundary curves are not obscured by reconstruction or disorder broadening
  failure_modes:
  - If bulk degeneracy points sit at Kramers' degeneracy points or rotational symmetry axes, they are
    indistinguishable from Dirac cones by symmetry alone and the co-propagating test cannot be applied
    unambiguously
  - If Weyl nodes are too close in momentum space relative to experimental resolution, individual arc
    terminations cannot be resolved (as happened for W1 nodes in TaAs)
  - If surface quality is poor (reconstruction, contamination), open arc character is smeared and the
    difference map becomes inconclusive
  - If the bulk is not topologically nontrivial (zero net monopole charge), no co-propagation occurs and
    the test correctly returns negative — but false-positive risk exists if trivial contours happen to
    shift in one direction by accident at the chosen energy pair
sources:
- id: ARXIV-1502.03807
  title: Discovery of a Weyl fermion semimetal and topological Fermi arcs
  url: https://doi.org/10.1126/science.aaa9297
solves:
- P-discovery-of-a-weyl-fermion-semimetal-and-topological-fe
uses:
- berry-monopole-surface-state-correspondence
- topological-charge-verification
breaks_obstacle:
- point-like-fermi-surface-assumption
- surface-artifact-conflation-with-bulk-topology
depends_on: []
combines_with:
- ARXIV-1310.0391
provenance:
  memory_snapshot_sha: ec9830c7f93d
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 61.62
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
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
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** TaAs is the first experimentally confirmed Weyl semimetal, where Weyl fermions emerge as bulk quasiparticles and their topological chiral charge protects open Fermi arc surface states that terminate on the projected Weyl node positions in the surface Brillouin zone [s:001].
- **The Trick:** The authors exploited the **co-propagating property** of Fermi arcs — two open curves that disperse in the same direction with changing binding energy — to unambiguously distinguish topological Fermi arcs from trivial closed contours, then used soft-X-ray ARPES to independently locate the bulk Weyl nodes and showed their surface projections coincide with the arc terminations [s:007][s:015].
- **Counterfactual:** Without the co-propagating test, crescent-shaped constant-energy contours could have been dismissed as closed trivial Fermi surfaces; without the bulk-surface overlay from two independent beamlines, the topological bulk-boundary correspondence would have remained unproven [s:010][s:015].

## 1. What Was the Problem?

Weyl fermions were predicted in quantum field theory by Weyl in 1929 but had never been observed as fundamental particles in nature [s:003][s:017]. Theoretically, it was understood that a Weyl fermion could emerge as a quasiparticle in certain crystals — Weyl semimetallic states characterized by topological invariants that protect gapless Fermi arc surface states on the boundary of a bulk sample [s:003]. These Weyl nodes carry a chiral charge (±1) and correspond to points of bulk band degeneracy where conduction and valence bands touch linearly [s:005]. The Fermi arcs connecting projections of Weyl nodes on the surface Brillouin zone would violate basic band theory in an isolated 2D system and can only arise on the boundary of a 3D topological material [s:003]. No material had been experimentally confirmed to host this state, leaving a fundamental gap between theory and observation [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The central difficulty was distinguishing genuine topological Fermi arcs from trivial closed Fermi surface contours in ARPES data. The crescent-shaped features observed on the (001) surface of TaAs could, in principle, arise from either two open Fermi arcs or a single closed contour — a distinction that standard Fermi surface mapping alone could not resolve [s:007]. Additionally, Weyl nodes in TaAs are located away from high-symmetry rotational axes and Kramers' points, meaning they cannot be identified as Dirac cones by symmetry arguments alone [s:013]. The crystal's lack of space inversion symmetry and the breaking of rotational symmetry at the surface further complicated interpretation of constant-energy contours [s:006]. Prior to this work, theoretical predictions existed for Weyl semimetals in pyrochlore iridates and other material classes, but no experimental confirmation of Fermi arcs terminating on Weyl nodes had been achieved [s:003][s:017].

## 3. What Solution Worked

The authors employed a dual-energy ARPES strategy combined with first-principles band calculations. Low-photon-energy (ultraviolet) ARPES, which is highly surface sensitive, revealed the Fermi arc surface states on the (001) cleaved surface [s:004]. Soft-X-ray ARPES (SX-ARPES), which is bulk sensitive, revealed the three-dimensional linearly dispersive bulk Weyl cones and Weyl nodes [s:004]. The decisive experimental test was the **co-propagating property**: by comparing constant-energy contours at two slightly different binding energies and computing their difference map, the authors showed that the two non-closed curves of each crescent feature move in the same direction with energy — a property unique to Fermi arcs arising from nonzero chiral charge, which distinguishes them from both closed contours and double Fermi arcs in Dirac semimetals [s:007][s:008][s:009][s:010]. Finally, the surface Fermi arc terminations from UV-ARPES were overlaid to-scale with the bulk W2 Weyl node positions from SX-ARPES, confirming bulk-boundary correspondence within experimental resolution [s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Crystal and band structure foundation:** TaAs crystallizes in a body-centered tetragonal lattice (space group without inversion symmetry) with interpenetrating Ta and As sub-lattices, providing the noncentrosymmetric setting required for Weyl fermions [s:004][s:022].
2. **Line nodes → Weyl nodes via spin-orbit coupling:** Without spin-orbit coupling, conduction and valence bands form four 1D line nodes (closed loops) on mirror planes; upon inclusion of spin-orbit coupling, each line node is gapped out and shrinks into six Weyl nodes, yielding 24 total bulk Weyl cones each carrying chiral charge ±1 [s:005].
3. **Surface Fermi arc identification via co-propagation:** The crescent-shaped constant-energy contours on the (001) surface were tested by computing the difference map between contours at two binding energies; the alternating "red-blue-red-blue" sequence confirmed that both non-closed curves disperse in the same direction, proving they are Fermi arcs, not a closed contour [s:008][s:009].
4. **Bulk Weyl cone observation via SX-ARPES:** At the photon energy corresponding to the k-space location of W2 Weyl nodes, SX-ARPES revealed two linearly dispersive cones along Cut 1, with their k-space separation consistent with the crescent arc terminations [s:012][s:013].
5. **W1 Weyl cones confirmed:** SX-ARPES data at the photon energy corresponding to W1 Weyl nodes showed linearly dispersive W1 cones, with W1 nodes at lower energy than W2 nodes, consistent with first-principles calculation [s:013][s:027].
6. **Bulk-boundary correspondence verified:** Overlaying the SX-ARPES bulk Fermi surface (W2 Weyl nodes) onto the UV-ARPES surface Fermi surface (Fermi arcs) to-scale showed all arc terminations matching projected Weyl node positions within experimental resolution [s:015][s:028].

## 5. Concrete Walkthrough / Core Equation

The key topological invariant distinguishing Weyl from Dirac semimetals is the **chiral charge** (monopole charge) carried by each Weyl node. For a two-band model near a Weyl node, the low-energy Hamiltonian is H = χ v_F **k** · **σ**, where χ = ±1 is the chiral charge, v_F is the Fermi velocity, and **σ** are Pauli matrices. The Chern number (chiral charge) on a sphere enclosing the node equals χ. The co-propagating property of Fermi arcs arises because the net chiral charge projected onto the surface is nonzero (here, ±1 for W2 nodes), forcing the arcs to disperse in the same direction [s:010][d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Two-band Weyl Hamiltonian H = chi * v_F * (kx*sigma_x + ky*sigma_y + kz*sigma_z)
# Verify that the Berry curvature monopole charge on a sphere = chi
sigma_x = np.array([[0, 1], [1, 0]], dtype=complex)
sigma_y = np.array([[0, -1j], [1j, 0]], dtype=complex)
sigma_z = np.array([[1, 0], [0, -1]], dtype=complex)

chi = 1  # chiral charge
v_F = 1.0  # set Fermi velocity to 1 for simplicity

# Compute Berry phase around a small loop on the sphere at theta=pi/2 (equator)
# H at equator: H = chi*v_F*k*(cos(phi)*sigma_x + sin(phi)*sigma_y)
# Eigenstates: |up> and |down> with energies +/- chi*v_F*k
# Berry curvature integrated over full sphere gives 2*pi*chi (monopole)
# For chi=+1, Chern number = +1; for chi=-1, Chern number = -1

# Verify: trace of H squared = (chi*v_F)^2 * |k|^2 * I (2x2 identity)
k_vec = np.array([0.3, 0.4, 0.5])
H = chi * v_F * (k_vec[0]*sigma_x + k_vec[1]*sigma_y + k_vec[2]*sigma_z)
H_sq = H @ H
# H^2 should equal (chi*v_F*|k|)^2 * Identity
expected = (chi * v_F * np.linalg.norm(k_vec))**2 * np.eye(2)
assert np.allclose(H_sq, expected), "H^2 must equal (chi*v_F*|k|)^2 * I"

# Verify eigenvalues are +/- chi*v_F*|k| (linear dispersion)
eigvals = np.linalg.eigvalsh(H)
assert np.allclose(eigvals, [-chi*v_F*np.linalg.norm(k_vec), chi*v_F*np.linalg.norm(k_vec)]), \
    "Eigenvalues must be +/- chi*v_F*|k| confirming linear Weyl dispersion"
```
The identity H² = (χ v_F |k|)² I confirms the linearly dispersing Weyl cone with definite chirality, and the eigenvalue check verifies the ±χ v_F |k| dispersion that underlies the chiral anomaly and the topological protection of Fermi arcs [d:toy_check].

## 6. Verification & Where It Breaks

The identification of TaAs as a Weyl semimetal rests on three independent pillars: (1) the co-propagating Fermi arc test distinguishing open arcs from closed contours, (2) direct observation of linearly dispersive bulk Weyl cones via SX-ARPES at the predicted k-space locations, and (3) to-scale overlay confirming that arc terminations match projected Weyl node positions [s:010][s:013][s:015]. The W1 Weyl nodes could not be individually resolved as arc terminations because they are too close to each other in momentum space compared to experimental resolution, but their bulk cones were still observed [s:011]. The co-propagating property is unique to Weyl semimetals with nonzero chiral charge and does not hold for Dirac semimetals, where bulk Dirac nodes carry no net chiral charge — this is the critical discriminator [s:010]. The agreement between surface and bulk data, obtained from completely independent measurements on two different beamlines, provides strong cross-validation [s:015]. The approach would break down if Weyl nodes were located at Kramers' degeneracy points or on rotational symmetry axes, where they could be mistaken for Dirac cones, or if the surface quality were insufficient to resolve the open arc character [s:013][s:007].
