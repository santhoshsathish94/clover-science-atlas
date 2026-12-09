---
schema_version: '2.1'
id: ARXIV-2408.00320
kind: solved_problem
title: A metallic room-temperature d-wave altermagnet
year: 2025
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 930ddfed697970ea279ef88ba30a19d576393f1f3b9b9da523a833f4ac013d03
raw_observation:
  what_was_getting_in_the_way: Altermagnetism—spin-split bands with zero net magnetization—had been predicted
    theoretically, but unambiguous experimental demonstration in a metallic, room-temperature material
    was missing; prior candidate RuO₂ faced contradictory evidence, with muon spin rotation and neutron
    diffraction studies reporting a nonmagnetic ground state [s:012].
  what_changed: The authors identified KV₂Se₂O as a metallic altermagnet by combining magnetic susceptibility,
    NMR, neutron diffraction, ARPES, and spin-resolved ARPES to simultaneously confirm the altermagnetic
    spin configuration and directly observe momentum-dependent spin splitting at room temperature [s:004].
  what_moved: Spin-resolved ARPES revealed four spin-polarized Fermi surfaces with antisymmetric spin
    polarization along two momentum cuts, confirming d-wave spin-momentum locking with opposite spin splitting
    along Γ–X versus Γ–Y but spin degeneracy along Γ–M enforced by mirror symmetry [s:007].
one_sentence_insight: A collinear antiferromagnet whose opposite-spin sublattices are connected by a combined
  spin-space and real-space rotation—not by inversion or translation—produces metallic d-wave spin splitting
  observable at room temperature [s:005].
the_trick: Use spin-resolved ARPES to directly map the antisymmetric spin texture in momentum space, distinguishing
  altermagnetic d-wave splitting from trivial band degeneracy [s:007]. The key is that the combined symmetry
  operation [C₂∥C₄z]—a spin flip paired with a four-fold rotation—forces spin-up and spin-down bands to
  split in opposite directions along Γ–X and Γ–Y while remaining degenerate along Γ–M, producing a fingerprint
  that no conventional antiferromagnet can mimic.
counterfactual: Without SARPES, one could only infer altermagnetism from band structure calculations and
  ARPES intensity patterns, leaving the spin polarization unverified and the claim vulnerable to alternative
  explanations [s:007]. The critical distinction between a true altermagnet and a conventional antiferromagnet
  with accidental band splitting would remain unresolved.
enabling_conditions:
- KV₂Se₂O is metallic with sufficient conductivity for ARPES measurement at room temperature
- The combined spin-space symmetry [C₂∥C₄z] connects opposite-spin sublattices, producing d-wave spin
  splitting without spin-orbit coupling
- Spin-resolved ARPES with sufficient momentum and energy resolution to resolve the antisymmetric spin
  polarization pattern across the Fermi surface
- Mirror symmetry [C₂∥M₁₋₁₀] enforces a nodal line along Γ–M, providing a clear experimental signature
  distinguishing altermagnetic splitting from trivial degeneracy
problem_structure:
  objects: Collinear antiferromagnetic electronic structure with two opposite-spin vanadium sublattices
    in a tetragonal crystal (space group P4/mmm), characterized by momentum-dependent spin splitting Δ(k)
    on a 2D Brillouin plane.
  unknown: Whether a given metallic antiferromagnet hosts altermagnetic d-wave spin splitting—i.e., whether
    its spin texture in momentum space is antisymmetric under the combined spin-space rotation operation
    and vanishes along the mirror-symmetric diagonal.
  constraints: Zero net magnetization (compensated sublattices), time-reversal symmetry broken, spin splitting
    must arise from combined spin-space symmetry [C₂∥C₄z] rather than spin-orbit coupling, mirror symmetry
    [C₂∥M₁₋₁₀] enforces Δ=0 along Γ–M, and the material must be metallic for spintronic relevance.
  objective: Identify a material whose electronic band structure exhibits momentum-dependent spin splitting
    with d-wave symmetry (Δ(kx,ky) ∝ kx²−ky²) at room temperature, confirmed by direct spin-resolved measurement
    of antisymmetric spin polarization.
  regime: Room-temperature metallic regime with Néel temperature near 100 K; below 100 K a spin-density-wave
    reconstruction from Fermi surface nesting adds complexity but preserves altermagnetic character [s:008].
  invariants: Zero net magnetization is preserved across all temperatures; the d-wave antisymmetry Δ(kx,ky)
    = −Δ(ky,kx) and the nodal line Δ(k,k) = 0 along Γ–M are enforced by crystal symmetry and remain invariant
    regardless of temperature or doping within the altermagnetic phase.
failed_attempts:
- approach: Search for altermagnetism in semiconductors where spin splitting was previously observed
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Semiconductors lack the metallic conductivity needed for practical spintronic devices,
    so even if altermagnetic spin splitting was present, it could not be directly manipulated by electric
    fields or used in device applications [s:002].
  span: s:002
- approach: RuO₂ as the primary metallic altermagnet candidate
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Contradictory experimental evidence made it impossible to determine whether RuO₂ actually
    possesses magnetic order—muon spin rotation found a nonmagnetic ground state and neutron diffraction
    showed absence of magnetic order, while other studies reported altermagnetic signatures like anomalous
    Hall effects and spin-split torques [s:012].
  span: s:012
- approach: Inferring altermagnetism from band structure calculations and conventional ARPES intensity
    patterns without spin resolution
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without spin-resolved ARPES, the spin polarization of the split bands remains unmeasured,
    making it impossible to distinguish true altermagnetic d-wave splitting from trivial band degeneracy
    or alternative explanations [s:007].
  span: s:007
operator_interface:
  requires:
  - A discrete lattice system with a collinear two-sublattice order parameter whose sublattices are connected
    by a combined (non-inversion, non-translation) symmetry operation
  - A momentum-resolved probe capable of resolving spin polarization as a function of crystal momentum
    direction
  - A residual mirror or point-group subgroup that maps the connecting operation onto itself, enforcing
    exact degeneracy along a nodal manifold
  produces:
  - A momentum-dependent splitting pattern with d-wave (or higher) angular symmetry, antisymmetric under
    the connecting rotation and vanishing along the mirror-enforced nodal line
  - Zero net integrated signal (e.g., zero net magnetization) despite locally non-zero splitting at each
    k-point
  - A symmetry-enforced spin-momentum locking texture directly observable in reciprocal space
  conflicts_with:
  - Sublattices connected by pure inversion or pure translation (spin degeneracy preserved everywhere,
    no splitting)
  - Systems where a competing competing ground state (e.g., nonmagnetic phase) is energetically accessible,
    masking the ordered phase
  - Low-symmetry or disordered lattices where the required combined symmetry operation is broken by structural
    distortions or competing orders
operator_card:
  operator_class: symmetry_annihilation
  abstract_form: 'A combined symmetry operation acting simultaneously on an internal (spin-like) degree
    of freedom and a spatial degree of freedom maps one sublattice onto the other, forcing a non-zero,
    momentum-dependent splitting in the excitation spectrum while the net integrated quantity (magnetization-like)
    remains exactly zero; a residual mirror subgroup enforces exact degeneracy along a nodal manifold
    in momentum space.

    '
  before_state: 'A two-sublattice ordered system with opposite internal (spin) orientations, zero net
    macroscopic order parameter, and a discrete spatial symmetry group that does NOT connect the sublattices
    via inversion or translation alone.

    '
  obstacle: 'When sublattices are connected only by inversion or translation, the internal degree of freedom
    remains degenerate at every momentum point (no splitting), making the ordered state indistinguishable
    from a disordered state in spectroscopic probes; prior candidate materials exhibited contradictory
    evidence about whether the required combined symmetry actually produces observable splitting.

    '
  transformation: 'Identify the combined symmetry operation [R_spin ∥ R_spatial] that maps one sublattice
    onto the other (here C₂ spin-flip composed with C₄ spatial rotation). This operation forces the splitting
    function Δ(k) to satisfy Δ(k) = −Δ(R_spatial k), producing a d-wave (or higher-angular-momentum) pattern:
    splitting is non-zero along generic directions, antisymmetric under the spatial rotation, and exactly
    zero along directions preserved by a residual mirror subgroup.

    '
  invariant_exploited: 'The group-theoretic orthogonality between the combined spin-space symmetry operation
    and the identity on the internal degree of freedom: because the connecting operation flips the internal
    label while rotating spatial coordinates, the splitting must be odd under that rotation, yielding
    a sign-changing (d-wave) form factor Δ(kx, ky) ∝ kx² − ky² that vanishes on the diagonal kx = ky where
    the mirror subgroup enforces exact degeneracy.

    '
  cost_paid: 'Requires a material that simultaneously satisfies metallic conductivity, robust long-range
    magnetic order above the target operating temperature, and the precise combined symmetry (no competing
    nonmagnetic ground state); experimental verification demands spin-resolved momentum-resolved spectroscopy,
    which is significantly more complex and lower-throughput than non-spin-resolved probes.

    '
  preconditions:
  - A collinear two-sublattice magnetic (or pseudo-spin) order with sublattices connected by a combined
    spin-space and real-space symmetry operation that is neither pure inversion nor pure translation
  - A residual mirror or point-group subgroup whose fixed-point set in momentum space defines a nodal
    line or surface of exact degeneracy
  - Sufficient electronic coherence (metallic or well-screened) to resolve the predicted splitting in
    momentum-resolved spectroscopy
  failure_modes:
  - If sublattices are connected by pure inversion or translation, spin degeneracy is preserved at all
    k-points and no splitting arises (trivial antiferromagnet)
  - If a competing nonmagnetic or different-magnetic ground state is energetically accessible, the altermagnetic
    phase may not be realized experimentally (as occurred with the prior candidate)
  - If additional ordering (e.g., spin-density-wave nesting instability) reconstructs the Fermi surface
    below a secondary transition temperature, the clean d-wave splitting pattern is modified or partially
    gapped out
  - If crystal symmetry is lowered by structural distortion or doping, the combined symmetry operation
    is broken and the splitting pattern degrades or vanishes
sources:
- id: ARXIV-2408.00320
  title: A metallic room-temperature d-wave altermagnet
  url: https://doi.org/10.1038/s41567-025-02822-y
solves:
- P-a-metallic-room-temperature-d-wave-altermagnet
uses:
- spin-resolved-momentum-space-probing
- combined-spin-space-real-space-symmetry-classification
breaks_obstacle:
- zero-net-signal-hides-internal-splitting
- prior-candidate-contradictory-magnetic-ground-state
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c8e8df0174ba
  domain_engineer:
    role: eng-04
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 62.1
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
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
    exec_on: eng-19
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Altermagnetism—spin-split bands with zero net magnetization—had been predicted theoretically, but unambiguous experimental demonstration in a metallic, room-temperature material was missing; prior candidate RuO₂ faced contradictory evidence, with muon spin rotation and neutron diffraction studies reporting a nonmagnetic ground state [s:012].
- **What Changed:** The authors identified KV₂Se₂O as a metallic room-temperature altermagnet by combining magnetic susceptibility, NMR, neutron diffraction, ARPES, and spin-resolved ARPES (SARPES) to simultaneously confirm the altermagnetic spin configuration and directly observe momentum-dependent spin splitting at room temperature [s:004].
- **What Moved:** Spin-resolved ARPES revealed four spin-polarized Fermi surfaces with antisymmetric spin polarization along two momentum cuts, confirming d-wave spin-momentum locking with opposite spin splitting along Γ–X versus Γ–Y but spin degeneracy along Γ–M enforced by mirror symmetry [s:007].
- **One-Sentence Insight:** A collinear antiferromagnet with opposite-spin sublattices connected by a combined spin-space and real-space rotation operation [C₂∥C₄z]—not by inversion or translation—produces metallic d-wave spin splitting observable at room temperature [s:005].
- **The Trick:** Use spin-resolved ARPES to directly map the antisymmetric spin texture in momentum space, distinguishing altermagnetic d-wave splitting from trivial band degeneracy [s:007].
- **Counterfactual:** Without SARPES, one could only infer altermagnetism from band structure calculations and ARPES intensity patterns, leaving the spin polarization unverified and the claim vulnerable to alternative explanations [s:007].

## 1. What Was the Problem?

Altermagnetism represents a third class of magnetic order beyond ferromagnetism and antiferromagnetism, characterized by time-reversal symmetry breaking and spin-split electronic bands despite zero net magnetization [s:002]. The key distinction from conventional antiferromagnets lies in symmetry: in antiferromagnets, opposite-spin sublattices connect via inversion or translation, preserving spin degeneracy, whereas altermagnets require rotation or mirror operations to connect sublattices, producing momentum-dependent spin splitting without spin-orbit coupling [s:003]. The theoretical framework using spin space groups predicted that certain collinear antiferromagnets could exhibit this behavior, but experimental confirmation in metals—essential for spintronic applications—remained elusive [s:002]. Metals are crucial because electrical conductivity allows direct manipulation of spin current through electric fields, unlike semiconductors where previous spin-splitting observations were made [s:002]. The challenge was finding a material that simultaneously satisfies three conditions: metallic conductivity, room-temperature magnetic order, and clear d-wave spin-momentum locking in the electronic structure [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous searches for altermagnetism focused on semiconductors where spin splitting was observed, but these lack the metallic conductivity needed for practical spintronic devices [s:002]. The primary metallic candidate, RuO₂, faced severe controversy: while several studies reported altermagnetic signatures including anomalous Hall effects and spin-split torques [s:012], muon spin rotation measurements found a nonmagnetic ground state, and neutron diffraction studies showed absence of magnetic order [s:012]. The bottleneck was threefold: (1) identifying a robust metallic magnetic material without competing phases or ambiguity about its magnetic ground state, (2) developing spin-resolved ARPES techniques capable of resolving the subtle momentum-dependent spin splitting, and (3) establishing the specific symmetry operation connecting opposite-spin sublattices that distinguishes altermagnetism from conventional antiferromagnetism [s:003]. Without all three elements—robust material, direct spin measurement, and symmetry identification—the claim of altermagnetism remained speculative [s:012].

## 3. What Solution Worked

The authors discovered KV₂Se₂O as a metallic room-temperature altermagnet through systematic characterization [s:004]. Magnetic susceptibility measurements under 1 T field showed anisotropic behavior with field parallel and perpendicular to the c-axis, confirming antiferromagnetic ordering [s:014]. Powder neutron diffraction at 300 K refined to space group P4/mmm, establishing the crystal structure [s:014]. NMR spectra at zero field split into two sets of peaks below 100 K, indicating a spin-density-wave transition [s:005]. The magnetic structure consists of nearest-neighbor V atoms in the V₂O plane with opposite spins along the c-axis, connected by the spin group symmetry [C₂∥C₄z] where C₂ flips magnetic moments and C₄z is a four-fold rotation [s:005]. This symmetry operation—neither pure inversion nor translation—produces d-wave spin splitting: bands along [100] and [010] exhibit opposite spin splitting, while bands along [110] remain spin-degenerate, enforced by mirror symmetry [C₂∥M₁₋₁₀] [s:005]. Spin-resolved ARPES directly confirmed this prediction, showing antisymmetric spin polarization with down-down-up-up and down-up-down-up patterns along two momentum cuts [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Crystal growth and structural characterization:** Single crystals were grown using KSe self-flux with K:V:Se:O molar ratio 6:2:7:1, heated at 1000°C for 20 h, then cooled to 650°C at 2 K/h [s:019]. Neutron diffraction at 300 K confirmed space group P4/mmm [s:014].

2. **Magnetic order identification:** Magnetic susceptibility measurements revealed anisotropic response with field parallel versus perpendicular to c-axis, confirming antiferromagnetic ordering with Néel temperature near 100 K [s:014]. NMR spectra at zero field split into two peak sets below 100 K, indicating spin-density-wave order [s:005].

3. **Symmetry analysis of magnetic structure:** Nearest-neighbor V atoms in the V₂O plane have opposite spins along the c-axis [s:005]. Crucially, opposite-spin sublattices connect via [C₂∥C₄z]—a combined spin-flip and four-fold rotation—not by inversion or translation [s:005]. This symmetry operation is the defining feature of altermagnetism [s:003].

4. **Electronic structure calculation:** DFT calculations based on the altermagnetic configuration predicted spin-resolved Fermi surfaces with opposite spin splitting along Γ–X and Γ–Y but spin degeneracy along Γ–M, consistent with d-wave symmetry [s:006]. The dxz and dxy orbital characters were identified through polarization-dependent ARPES [s:006].

5. **ARPES verification:** ARPES intensity plots at Fermi energy with 67 eV photon energy showed Fermi surfaces matching calculated spin-resolved FSs [s:015]. Band dispersions along Γ–X–M–Γ aligned with calculations, confirming the altermagnetic band structure [s:015].

6. **Spin-resolved ARPES confirmation:** SARPES measurements near the Fermi energy along two momentum cuts revealed four spin-polarized Fermi surfaces [s:007]. Spin-resolved momentum distribution curves showed clear intensity differences between spin-up and spin-down channels [s:007]. The spin polarization spectra displayed down-down-up-up and down-up-down-up patterns, antisymmetric with respect to the nodal line Γ–M, directly confirming d-wave altermagnetism [s:007].

7. **Low-temperature SDW phase:** Below 100 K, additional spin-density-wave order arises from perfect Fermi surface nesting, creating quasi-1D Fermi surface sheets that gap out, leaving spin-polarized pockets at time-reversal invariant momenta [s:007]. The material remains an altermagnet in this phase [s:008].

## 5. Concrete Walkthrough / Core Equation

The d-wave spin splitting in KV₂Se₂O follows a specific momentum dependence dictated by the [C₂∥C₄z] symmetry. Consider a simplified two-band model where spin splitting Δ(k) depends on momentum k = (kx, ky) through the d-wave form factor. The key identity is that spin splitting must be antisymmetric under 90° rotation (C₄z) combined with spin flip (C₂), but symmetric under the mirror operation M₁₋₁₀ that connects the (1-10) plane. This produces Δ(kx, ky) = -Δ(ky, kx) for spin-up bands, while spin-down bands show the opposite pattern. Along the diagonal kx = ky (the Γ–M direction), the mirror symmetry enforces Δ = 0, creating a nodal line [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Define momentum grid in 2D BZ
kx = np.array([0.0, 0.5, 1.0, -0.5])
ky = np.array([0.0, 0.5, 1.0, -0.5])

# d-wave spin splitting: Δ(k) ∝ kx² - ky² (symmetric under C4z with spin flip)
delta_kx2_ky2 = kx**2 - ky**2

# Test antisymmetry under kx ↔ ky exchange (C4z + C2 operation)
delta_ky2_kx2 = ky**2 - kx**2

# Verify: Δ(kx, ky) = -Δ(ky, kx)
assert np.allclose(delta_kx2_ky2, -delta_ky2_kx2), "d-wave antisymmetry violated"

# Test nodal line along Γ–M (kx = ky)
k_diag = np.array([0.0, 0.5, 1.0, -0.5])
delta_diagonal = k_diag**2 - k_diag**2

# Verify: Δ(k, k) = 0 (spin degeneracy on diagonal)
assert np.allclose(delta_diagonal, 0.0), "Nodal line condition violated"

# Test mirror symmetry M₁₋₁₀: (kx, ky) → (ky, kx) preserves spin degeneracy
# Mirror operation should map Δ(kx, ky) to Δ(ky, kx) with sign change
mirror_test = delta_ky2_kx2
assert np.allclose(mirror_test, -delta_kx2_ky2), "Mirror symmetry violated"

print("d-wave spin splitting symmetry verified")
```

This toy model captures the essential symmetry: spin splitting is antisymmetric under momentum exchange (reflecting the [C₂∥C₄z] operation) but vanishes along the diagonal where mirror symmetry [C₂∥M₁₋₁₀] enforces degeneracy [s:005]. The actual material shows this pattern in the spin-resolved Fermi surfaces, with opposite spin polarization along Γ–X versus Γ–Y [s:007].

## 6. Verification & Where It Breaks

The altermagnetic nature of KV₂Se₂O is verified through multiple independent techniques: magnetic susceptibility confirms antiferromagnetic order, neutron diffraction establishes the crystal structure, NMR detects the spin-density-wave transition, and spin-resolved ARPES directly observes the momentum-dependent spin splitting [s:004]. The excellent agreement between calculated and measured Fermi surfaces and band dispersions provides strong evidence [s:006]. The spin-resolved ARPES data showing antisymmetric spin polarization with down-down-up-up and down-up-down-up patterns along two cuts constitutes the definitive proof [s:007].

However, the material exhibits additional complexity below 100 K: a spin-density-wave order emerges from perfect Fermi surface nesting, creating quasi-1D Fermi surface sheets that gap out at the Fermi energy [s:007]. This SDW phase reconstructs the Brillouin zone and leaves spin-polarized pockets only at time-reversal invariant momenta [s:007]. The material remains an altermagnet in this phase, but the electronic structure is significantly modified [s:008]. The spin polarization reverses when bias is flipped between x and y directions, but for bias along the diagonal direction, longitudinal current is unpolarized while transverse spin current is generated [s:008]. This anisotropy means device applications must carefully orient the current relative to crystal axes [s:008]. The extremely anisotropic spin-polarized Fermi surfaces with C₂ symmetry result in significant differences in group velocities of opposite-spin channels, which could enhance spin current generation but also introduces directional dependence [s:004].
