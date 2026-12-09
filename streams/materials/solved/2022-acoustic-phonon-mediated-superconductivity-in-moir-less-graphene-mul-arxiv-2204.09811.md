---
schema_version: '2.1'
id: ARXIV-2204.09811
kind: solved_problem
title: Acoustic-phonon-mediated superconductivity in moiréless graphene multilayers
year: 2022
streams:
- materials
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 36e60353abe467b8feeb2e4101a99b29ae383de02371d833262bf40424cd41de
one_sentence_insight: Acoustic phonons can mediate superconductivity in moiréless
  graphene multilayers, but only survive Coulomb repulsion when density of states
  is large enough for Thomas-Fermi screening to win.
the_trick: Map the full frequency-dependent Eliashberg equations into an effective
  frequency-independent BCS gap equation by replacing the bare phonon coupling g with
  a renormalized effective coupling g* = g − U_R(E_F), where U_R is the Coulomb repulsion
  renormalized through a self-consistent ladder Dyson equation and Thomas-Fermi screening.
  This reduces a prohibitively expensive two-scale integral equation to a single-parameter
  competition between phonon attraction and screened Coulomb repulsion, making system-dependent
  superconductivity criteria analytically transparent.
counterfactual: Without the μ* Coulomb renormalization, one would overestimate T_c
  across all systems and fail to explain why BBG superconductivity is confined to
  a narrow doping window near the Van Hove singularity while RTG and ABCA sustain
  it broadly. The distinct experimental phase diagrams would remain inexplicable.
enabling_conditions:
- Enlarged SU(2)×SU(2) valley symmetry in graphene multilayers protects both spin-singlet
  and spin-triplet pairing channels from acoustic-phonon coupling.
- Thomas-Fermi screening strength scales with DOS at the Fermi energy, creating a
  system-dependent crossover between screened and unscreened Coulomb regimes.
- Migdal theorem holds (v_F > v_s) at generic dopings, justifying the adiabatic separation
  of phonon and electronic energy scales.
- Gate geometry provides additional tanh(qd) screening that supplements intraband
  Thomas-Fermi screening.
problem_structure:
  objects: Multilayer graphene band structures (BBG, RTG, ABCA tetralayer) described
    by k·p models; electron-acoustic-phonon interaction vertex; long-range Coulomb
    potential with gate and Thomas-Fermi screening; Eliashberg gap kernel with frequency-dependent
    phonon and Coulomb parts.
  unknown: The critical temperature T_c as a function of doping (carrier density)
    for each graphene multilayer system, and the dominant pairing symmetry (spin-singlet
    s-wave vs spin-triplet f-wave).
  constraints: Superconductivity requires g* = g − U_R(E_F) > 0; Migdal theorem requires
    v_F > v_s (adiabatic regime); Thomas-Fermi screening is controlled only in the
    high-density/many-flavor limit; intrasublattice pairing dominates over intersublattice
    due to sublattice energy asymmetry in low-energy bands.
  objective: Determine whether acoustic-phonon-mediated pairing can universally explain
    the distinct superconducting phases observed across BBG, RTG, and ABCA tetralayer
    graphene, and identify the doping ranges where g* > 0 for each system.
  regime: Doped graphene multilayers in the adiabatic regime (v_F > v_s), away from
    magic-angle flat bands, with metallic gates providing dielectric screening; spans
    from near the Van Hove singularity (low DOS) to moderate doping (high DOS).
  invariants: The SU(2)×SU(2) valley symmetry of the acoustic-phonon coupling is preserved
    across all three systems; the phonon-mediated interaction is always attractive;
    the bare Coulomb repulsion is always repulsive at all frequencies; the total number
    of pairing channels (singlet and triplet) is fixed by symmetry.
failed_attempts:
- approach: Magic-angle twisted bilayer/multilayer graphene flat-band paradigm
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The dominant paradigm focused on magic-angle twisted graphene where
    flat bands enhance correlations, but robust reproducible superconductivity had
    not been systematically established in other moiré systems, and monolayer graphene
    is not known to be superconducting, leaving moiréless multilayer superconductivity
    unexplained.
  span: s:004
- approach: Naive BCS treatment ignoring frequency dependence of Coulomb interaction
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: A naive BCS treatment ignoring frequency dependence would miss the
    retardation effect entirely, which is the essential mechanism by which phonon
    attraction and Coulomb repulsion separate in frequency space and allow net attraction
    at the Fermi surface.
  span: s:034
- approach: Full numerical Eliashberg solution without simplification
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: A full Eliashberg numerical solution requires prohibitively large
    momentum and frequency meshes, making systematic exploration across multiple graphene
    multilayer systems and doping ranges computationally intractable without a controlled
    simplification.
  span: s:034
- approach: Universal Coulomb treatment without system-specific renormalization
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The density of states varies dramatically across systems—BBG has
    much smaller DOS than RTG and ABCA tetralayer graphene—meaning Thomas-Fermi screening
    efficiency differs fundamentally, making it impossible to use a single universal
    Coulomb treatment without system-specific renormalization.
  span: s:014
operator_interface:
  requires:
  - A two-channel interaction where one channel is attractive and frequency-independent
    (or weakly frequency-dependent) and the other is repulsive and long-range in momentum
    space
  - A well-defined density of states at the Fermi level for each subsystem, enabling
    system-dependent screening strength
  - Separation of interaction energy scales into low-frequency (attractive) and high-frequency
    (repulsive) regimes via a cutoff ω_c
  produces:
  - A single effective coupling constant g* = g − U_R(ε_F) that determines whether
    net attraction survives after Coulomb renormalization
  - System-dependent phase boundaries (e.g., doping ranges where g* > 0) derived from
    DOS variation across parameter space
  conflicts_with:
  - Regime where Fermi velocity drops below sound velocity (non-adiabatic vertex corrections
    invalidate Migdal theorem)
  - Very low carrier density where Thomas-Fermi screening approximation loses controlled
    validity (DOS too small for V_C·ρ ≫ 1)
operator_card:
  operator_class: renormalization_or_coarse_graining
  abstract_form: 'Replace a bare attractive coupling competing with a long-range repulsive
    interaction by an effective coupling obtained through self-consistent renormalization
    of the repulsive channel, reducing a full frequency-dependent integral equation
    to a simplified frequency-independent form whose sign determines whether ordered
    phases survive.

    '
  before_state: 'A coupled two-channel interaction problem: a short-range attractive
    channel (frequency-independent or weakly dispersive) competing against a long-range
    repulsive channel (strongly frequency-dependent, screened by a system-dependent
    response function proportional to density of states).

    '
  obstacle: 'The repulsive channel dominates at all frequencies in the bare treatment,
    and a full frequency-dependent solution requires prohibitively fine momentum and
    frequency meshes; naive frequency-independent BCS treatment misses the retardation
    effect that allows attraction to survive.

    '
  transformation: 'Split the interaction kernel into low-frequency (attractive) and
    high-frequency (repulsive) regimes at a cutoff ω_c; renormalize the repulsive
    interaction via a self-consistent ladder Dyson equation incorporating system-dependent
    screening (proportional to DOS at the Fermi level); absorb the renormalized repulsion
    into the bare attraction to yield a single effective coupling g* = g − U_R(ε_F);
    solve the resulting simplified gap equation.

    '
  invariant_exploited: 'Separation of energy scales (adiabatic regime: characteristic
    boson frequency ≪ Fermi energy) ensures that the attractive kernel is approximately
    frequency-independent over the relevant pairing window, while the repulsive kernel''s
    frequency dependence can be integrated out perturbatively via the ladder resummation.

    '
  cost_paid: 'The mapping is approximate—validated qualitatively but not exactly against
    the full frequency-dependent solution; Thomas-Fermi screening is exact only in
    the high-density / many-flavor limit; the cutoff ω_c introduces a systematic uncertainty
    in U_R; Migdal theorem validity must be checked a posteriori.

    '
  preconditions:
  - Two-channel interaction with clear separation of attractive (low-frequency) and
    repulsive (high-frequency) regimes
  - System-dependent density of states at the Fermi level available for computing
    screening strength
  - Adiabatic regime holds (boson velocity ≪ characteristic fermion velocity at the
    Fermi surface)
  - Repulsive interaction is amenable to ladder resummation (weak-to-moderate coupling
    in the repulsive channel)
  failure_modes:
  - Non-adiabatic regime (fermion velocity drops below boson velocity) invalidates
    the frequency-independent approximation and requires full vertex corrections
  - Very low carrier density where DOS is too small for screening to saturate, making
    the Thomas-Fermi approximation uncontrolled and g* generically negative
  - Strong-coupling regime in the repulsive channel where ladder resummation is insufficient
    and higher-order diagrams dominate U_R
sources:
- id: ARXIV-2204.09811
  title: Acoustic-phonon-mediated superconductivity in moiréless graphene multilayers
  url: https://arxiv.org/abs/2204.09811
solves:
- P-acoustic-phonon-mediated-superconductivity-in-moir-less-
uses:
- thomas_fermi_screening
- eliashberg_to_bcs_mapping
- ladder_dyson_renormalization
- deformation_potential_phonon_coupling
breaks_obstacle:
- coulomb_repulsion_overwhelms_short_range_attraction
- prohibitive_frequency_momentum_mesh_for_full_eliashberg
depends_on: []
combines_with:
- ARXIV-0809.4215
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 50.58
  clarity_editor:
    role: eng-08
    exec_on: eng-00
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
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Acoustic phonons in moiréless graphene multilayers (BBG, RTG, ABCA tetralayer) can mediate both spin-singlet and spin-triplet pairing, and after accounting for Thomas-Fermi screened Coulomb repulsion via a $\mu^*$ renormalization, superconductivity survives over a wide doping range in RTG and ABCA tetralayer graphene but only near the Van Hove singularity in BBG [s:003][s:039].
- **The Trick:** Map the full frequency-dependent Eliashberg equations into an effective frequency-independent BCS gap equation by replacing the bare phonon coupling $g$ with a renormalized effective coupling $g^* = g - U_R(\mathcal{E}_F)$, where $U_R$ is the Coulomb repulsion renormalized through a self-consistent ladder Dyson equation and Thomas-Fermi screening [s:038][s:035].
- **Counterfactual:** Without the $\mu^*$ Coulomb renormalization, one would overestimate $T_c$ across all systems and fail to explain why BBG superconductivity is confined to a narrow doping window near the Van Hove singularity while RTG and ABCA sustain it broadly [s:029][s:041].

## 1. What Was the Problem?
Recent experiments discovered robust superconductivity in moiréless graphene multilayers—specifically Bernal bilayer graphene (BBG) and rhombohedral trilayer graphene (RTG)—without any magic-angle twist [s:005]. RTG exhibits two distinct superconducting phases: SC1, suppressed by an in-plane magnetic field within the Pauli limit (consistent with spin-singlet pairing), and SC2, which persists under large in-plane fields violating the Pauli limit (likely spin-triplet) [s:005]. BBG superconductivity is even more puzzling, requiring a sufficiently large in-plane magnetic field to induce a spin-polarized spin-triplet state [s:005]. The central question was whether acoustic-phonon-mediated pairing, which naturally produces both spin-singlet and spin-triplet channels due to the enlarged $SU(2)\times SU(2)$ valley symmetry in graphene, could universally explain these distinct experimental observations across different multilayer systems [s:006]. Furthermore, the competition with long-range Coulomb repulsion—potentially overwhelming the phonon attraction—needed to be quantitatively resolved [s:018].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The dominant paradigm for superconductivity in graphene focused on magic-angle twisted bilayer and multilayer graphene, where flat bands enhance correlations [s:004]. However, robust reproducible superconductivity had not been systematically established in other moiré systems, and monolayer graphene is not known to be superconducting [s:004]. The key bottleneck was that the bare phonon-mediated attraction $g$ competes with a long-range Coulomb repulsion $V_C(\mathbf{q})$ that is repulsive at all frequencies [s:018]. A naive BCS treatment ignoring frequency dependence would miss the retardation effect entirely, while a full Eliashberg numerical solution requires prohibitively large momentum and frequency meshes [s:034]. Additionally, the density of states (DOS) varies dramatically across systems—BBG has much smaller DOS than RTG and ABCA tetralayer graphene—meaning Thomas-Fermi screening efficiency differs fundamentally, making it impossible to use a single universal Coulomb treatment without system-specific renormalization [s:014][s:020].

## 3. What Solution Worked
The authors developed a simplified but controlled approach: they mapped the full Eliashberg theory into an effective BCS framework by introducing a renormalized coupling $g^* = g - U_R(\mathcal{E}_F)$ [s:038]. The Coulomb repulsion $V_C(\mathbf{q})$ was screened by both metallic gates (via image charges, giving $V_C(\mathbf{q}) = \frac{2\pi e^2}{\epsilon|\mathbf{q}|}\tanh(|\mathbf{q}|d)$) and intraband Thomas-Fermi screening proportional to the DOS at the Fermi energy [s:019][s:020]. The renormalized Coulomb repulsion $U_R$ was computed via a self-consistent ladder Dyson equation that accounts for high-energy-state renormalization [s:035]. The resulting effective gap equation uses $g^*$ in place of $g$, and superconductivity requires $g^* > 0$ [s:038]. This approach was validated against full numerical Eliashberg solutions in the Appendix, showing qualitative agreement [s:022]. The dominant pairing channels were identified as intrasublattice $s$-wave spin-singlet and $f$-wave spin-triplet, protected by the $SU(2)\times SU(2)$ symmetry of acoustic-phonon coupling [s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Band structure setup:** Use $\mathbf{k}\cdot\mathbf{p}$ models for BBG ($n=2$), RTG ($n=3$), and ABCA tetralayer ($n=4$) graphene under a displacement field, computing DOS numerically on a $10^4 \times 10^4$ momentum grid [s:011][s:015].
2. **Electron-acoustic-phonon coupling:** Integrate out phonon fields to obtain an attractive interaction $V_g(\nu_n, \mathbf{q}) = g\frac{\omega_{\mathbf{q}}^2}{\omega_{\mathbf{q}}^2 + \nu_n^2}$ with coupling strength $g = D^2/(\rho_m v_s^2)$, where $D$ is the deformation potential [s:023].
3. **Coulomb screening:** Screen the long-range Coulomb potential $V_C(\mathbf{q})$ using both gate geometry ($\tanh(|\mathbf{q}|d)$) and Thomas-Fermi intraband screening $V_{\text{TF}}(\mathbf{q}, \mathcal{E}_F) = V_C(\mathbf{q})/[1 + V_C(\mathbf{q})\rho(\mathcal{E}_F)]$, where $\rho(\mathcal{E}_F)$ is the total DOS [s:019][s:020].
4. **Eliashberg-to-BCS mapping:** Split the gap equation into low-frequency ($|\omega_n| < \omega_c$, phonon-mediated) and high-frequency ($|\omega_n| > \omega_c$, Coulomb-dominated) regimes, then renormalize the Coulomb repulsion via a ladder Dyson equation to obtain $U_R(\mathcal{E}_F)$ [s:034][s:035].
5. **Effective coupling and gap equation:** Replace $g \to g^* = g - U_R(\mathcal{E}_F)$ in the BCS linearized gap equation; solve numerically for $T_c$ on a fine momentum mesh [s:038][s:041].
6. **System-dependent outcome:** For RTG and ABCA, large DOS ensures strong Thomas-Fermi screening ($V_C\rho \gg 1$), making $g^* > 0$ over a wide doping range; for BBG, smaller DOS yields weaker screening and $g^* > 0$ only near the Van Hove singularity [s:020][s:039][s:041].

## 5. Concrete Walkthrough / Core Equation
The core relation is the Thomas-Fermi screened Coulomb potential and the resulting effective coupling. Consider a toy model where we set $V_C(q) = \frac{2\pi e^2}{\epsilon q}$ (ignoring gate screening for simplicity), a constant DOS $\rho$, and a bare phonon coupling $g$. The Thomas-Fermi screened potential is $V_{\text{TF}}(q) = V_C(q)/[1 + V_C(q)\rho]$, and in the strong-screening limit ($V_C\rho \gg 1$), $V_{\text{TF}} \approx 1/\rho$, independent of $\epsilon$ and $d$ [s:020]. The effective coupling is $g^* = g - U_R$, where $U_R$ is the renormalized Coulomb repulsion. Superconductivity requires $g^* > 0$ [s:038]. We verify that for large DOS, screening saturates and $g^*$ becomes insensitive to dielectric constant, while for small DOS, $g^*$ is more negative (Coulomb repulsion dominates) [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy parameters
e = 1.0          # effective charge (arbitrary units)
epsilon = 10.0   # dielectric constant
q = 0.1          # momentum transfer (arbitrary units)

# Bare Coulomb potential
V_C = 2.0 * np.pi * e**2 / (epsilon * q)

# Case 1: Large DOS (RTG/ABCA-like) -> strong screening
rho_large = 10.0  # large DOS
V_TF_large = V_C / (1.0 + V_C * rho_large)

# Case 2: Small DOS (BBG-like) -> weak screening
rho_small = 0.1   # small DOS
V_TF_small = V_C / (1.0 + V_C * rho_small)

# In strong-screening limit, V_TF -> 1/rho (independent of epsilon, d)
assert np.isclose(V_TF_large, 1.0 / rho_large, rtol=0.1), \
    f"Strong-screening limit failed: V_TF_large={V_TF_large}, 1/rho={1.0/rho_large}"

# Weak screening: V_TF_small should be closer to bare V_C
assert V_TF_small > V_TF_large, \
    f"Expected weaker screening for small DOS: V_TF_small={V_TF_small}, V_TF_large={V_TF_large}"

# Effective coupling g* = g - U_R; superconductivity requires g* > 0
g = 5.0  # bare phonon coupling (arbitrary units)
g_star_large = g - V_TF_large   # large DOS -> small U_R -> g* > 0
g_star_small = g - V_TF_small   # small DOS -> large U_R -> g* smaller or negative

assert g_star_large > 0, f"Expected g*>0 for large DOS, got {g_star_large}"
assert g_star_small < g_star_large, \
    f"Expected smaller g* for small DOS: {g_star_small} vs {g_star_large}"

print("All assertions passed. Strong-screening limit confirmed.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The theory was validated against full numerical Eliashberg solutions (Appendix of the paper), showing qualitative agreement with the simplified $\mu^*$-renormalized BCS approach [s:022]. The Migdal theorem validity was checked by comparing the average Fermi velocity $\bar{v}_F = 2\sqrt{|n_e|}/(\hbar\sqrt{\pi}\rho)$ to the sound velocity $v_s$: at generic dopings $\bar{v}_F > v_s$, confirming the adiabatic regime [s:027]. However, near the Van Hove singularity where $\bar{v}_F < v_s$, non-adiabatic vertex corrections become important and $T_c$ is generically suppressed, meaning the Migdal-based theory breaks down [s:027]. The theory also assumes intrasublattice pairing dominates; intersublattice pairings are strongly suppressed because one sublattice per layer is at high energy in the low-energy bands [s:025]. The Thomas-Fermi screening approximation is exact only in the high-density/many-flavor limit, so at very low doping where DOS is small, the screening treatment becomes less controlled [s:020]. Finally, the prediction of superconductivity in ABCA tetralayer graphene remains experimentally unverified at the time of publication [s:007].
