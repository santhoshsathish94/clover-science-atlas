---
schema_version: '2.1'
id: ARXIV-0902.1968
kind: solved_problem
title: Skyrmion Lattice in a Chiral Magnet
year: 2009
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 859cd051c55f1138719e45091c310b028d47b063b99d193cd3769959ac11b0c7
one_sentence_insight: A cubic three-particle interaction among magnetic fluctuations, enabled by a field-induced
  magnetization, locks three helical wave-vectors into a stable hexagonal skyrmion lattice in MnSi.
the_trick: The applied magnetic field creates a finite uniform magnetization that breaks time-reversal
  symmetry, which in turn allows the quartic term in the Ginzburg-Landau free energy to generate effectively
  cubic interactions among the modulated spin amplitudes. These cubic terms force three helical wave-vectors
  of equal modulus to sit at 120° in a plane perpendicular to the field, summing to zero and lowering
  the energy. Gaussian thermal fluctuations around the mean-field solution then tip the free-energy balance
  so that the resulting multi-Q hexagonal crystal — carrying a quantized skyrmion number of −1 per unit
  cell — becomes the true equilibrium phase rather than a metastable one.
counterfactual: Without the external field breaking time-reversal symmetry, three-particle collisions
  of magnetic fluctuations remain forbidden, so the cubic interaction that drives hexagonal ordering cannot
  exist and no skyrmion lattice forms. Even if the cubic interaction were somehow present, mean-field
  theory alone leaves the skyrmion lattice metastable; only Gaussian fluctuations stabilize it as the
  ground state.
enabling_conditions:
- Lack of inversion symmetry in the cubic B20 crystal structure producing a Dzyaloshinskii-Moriya interaction
  that sets a long-pitch helical period (~190 Å) far exceeding the lattice constant (~4.56 Å), decoupling
  spin order from crystalline anisotropy.
- An applied magnetic field in a specific window (roughly 0.1 T to 0.6 T) that induces a finite uniform
  magnetization, breaking time-reversal symmetry and enabling cubic interactions among spin-wave amplitudes.
- Temperature sufficiently close to but below T_c = 29.5 K so that Gaussian thermal fluctuations are large
  enough to stabilize the multi-Q crystal as the equilibrium phase.
problem_structure:
  objects: Continuous magnetization field M(r) in a chiral cubic magnet, described by Ginzburg-Landau
    amplitudes of helical spin-density-wave modes with wave-vector Q, plus the uniform magnetization M_f
    induced by the external field.
  unknown: The equilibrium spin texture (ground-state magnetic order) in the field-temperature phase diagram
    of MnSi, specifically the nature and stability of the anomalous "A phase."
  constraints: Cubic B20 crystal symmetry with broken inversion symmetry; time-reversal symmetry broken
    only by the applied field; Dzyaloshinskii-Moriya interaction fixes helicity; long helical pitch decouples
    spin structure from atomic lattice; fluctuations must be treated beyond mean field.
  objective: Identify the thermodynamically stable magnetic phase in the A-phase pocket by minimizing
    the Ginzburg-Landau free energy including Gaussian fluctuation corrections, and determine the topological
    character of the resulting spin texture.
  regime: Three-dimensional itinerant chiral magnet near the ordering temperature T_c, in an intermediate
    magnetic-field window (B ≈ 0.1–0.6 T), where the helical period is much larger than the lattice constant
    and fluctuations are moderate (Gaussian regime).
  invariants: The magnitude |Q| of each helical wave-vector is fixed by the competition of exchange and
    DM interaction; the skyrmion number per unit cell is quantized to Φ = −1; the three Q-vectors must
    sum to zero with 120° relative angles in a plane perpendicular to B.
failed_attempts:
- approach: Single-Q helix interpretation of the A phase with Q perpendicular to the applied field
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The single-Q helix model could not account for the specific heat peak, the discontinuous
    drop in AC susceptibility, or the discontinuous change in magnetostriction observed at the A-phase
    boundary, and neutron scattering later revealed six-fold Bragg symmetry inconsistent with a single
    modulation direction.
  span: s:006
- approach: Mean-field Ginzburg-Landau theory of skyrmion lattices in non-centrosymmetric materials (Bogdanov
    et al.)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: In mean-field theory for cubic materials like MnSi, the skyrmion lattice is always metastable
    rather than the ground state; the conical phase has lower free energy, so mean-field theory alone
    cannot predict the A phase as an equilibrium phase.
  span: s:024
- approach: Relying on crystalline anisotropy or Fermi-surface effects to stabilize a regular spin crystal
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The cubic B20 crystal structure and Fermi surface strongly break rotational and translational
    invariance, but the resulting crystalline anisotropy is only fourth order in the small spin-orbit
    coupling parameter, making it far too weak to drive a stable crystalline spin order decoupled from
    the atomic lattice.
  span: s:003
operator_interface:
  requires:
  - A chiral-symmetry-breaking interaction (linear in spatial gradients) that selects a finite characteristic
    wave-vector modulus Q₀
  - An external symmetry-breaking field that induces a finite uniform order parameter, breaking the symmetry
    that forbids cubic interaction terms
  - A large separation between the intrinsic length scale (1/Q₀) and the underlying discrete lattice spacing,
    so crystalline anisotropy is negligible
  - Access to a fluctuation-correction framework (e.g., Gaussian or beyond) capable of resolving near-degenerate
    free-energy minima
  produces:
  - A long-range-ordered hexagonal superstructure of topologically quantized unit-cell textures (skyrmion
    number Φ = −1 per cell)
  - A stable equilibrium phase in a finite parameter window, selected by fluctuation corrections over
    competing mean-field minima
  - Six-fold Bragg scattering symmetry independent of the underlying crystal orientation
  conflicts_with:
  - Parameter regimes where the external symmetry-breaking field is too strong (suppresses the multi-Q
    instability) or too weak (cubic interaction term vanishes)
  - Temperature regimes too far from the ordering transition where Gaussian fluctuation corrections are
    insufficient to stabilize the multi-Q phase against competing single-Q order
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: fluctuation_stabilized_multi_q_symmetry_activated_ordering
  abstract_form: 'A symmetry-breaking external field activates a cubic interaction among fluctuation modes
    of equal modulus constrained to a hyperplane orthogonal to the field; three modes at 120° sum to zero,
    satisfying the cubic vertex condition and producing a hexagonal superstructure whose topological charge
    per unit cell is quantized; Gaussian fluctuations around the mean-field solution select this multi-Q
    state as the true equilibrium phase over competing single-Q minima.

    '
  before_state: 'A continuous order-parameter field in a chiral-symmetry-breaking medium with a single
    characteristic wave-vector modulus Q₀, in a disordered or single-Q helical phase, with no finite uniform
    component of the order parameter (time-reversal-like symmetry intact).

    '
  obstacle: 'The symmetry that forbids cubic interaction terms among fluctuation modes in the disordered
    phase eliminates the only mechanism (three-body vertex) that can lock multiple modes of equal modulus
    into a regular superstructure; mean-field theory alone predicts the multi-Q state is metastable, never
    the ground state.

    '
  transformation: 'Apply an external field that induces a finite uniform order-parameter component, breaking
    the forbidding symmetry and generating effective cubic interaction terms from the quartic part of
    the free-energy functional. Three wave-vectors of equal modulus Q₀ at 120° in the plane orthogonal
    to the field satisfy the cubic vertex condition (vector sum = 0), forming a hexagonal superposition.
    Compute Gaussian fluctuation corrections to the mean-field free energy with a momentum-space cutoff;
    these corrections lower the multi-Q free energy below the competing single-Q minimum, stabilizing
    the hexagonal phase as equilibrium.

    '
  invariant_exploited: 'The algebraic identity Q₁ + Q₂ + Q₃ = 0 for three equal-modulus vectors at 120°
    in a plane is the unique resonance condition for a cubic interaction vertex among modes of fixed modulus.
    The topological charge density integrates to an integer (Φ = −1) per unit cell of the hexagonal lattice,
    providing a quantized invariant robust to continuous deformations.

    '
  cost_paid: 'An external symmetry-breaking field must be applied and maintained within a finite window
    (too weak: cubic term vanishes; too strong: multi-Q instability suppressed). Gaussian fluctuation
    approximation breaks down very close to the ordering transition where higher-order corrections dominate.
    The three-helix truncation neglects higher Fourier harmonics, valid only near the transition temperature.

    '
  preconditions:
  - A chiral (linear-in-gradient) interaction selecting a finite characteristic wave-vector modulus Q₀
  - A large ratio of intrinsic length scale (1/Q₀) to underlying lattice spacing, ensuring weak crystalline
    anisotropy
  - An external field tunable within a window that induces a finite uniform order-parameter component
    without fully suppressing the modulated phase
  - A free-energy functional with quartic terms capable of generating effective cubic interactions when
    the uniform component is nonzero
  failure_modes:
  - External field too strong — uniform component saturates, modulated amplitude vanishes, cubic interaction
    term is quenched
  - External field too weak — uniform component negligible, cubic interaction term vanishes by symmetry,
    no multi-Q stabilization
  - Temperature too far below the ordering transition — Gaussian fluctuation approximation insufficient,
    higher-order corrections destabilize the multi-Q phase
  - Crystalline anisotropy too strong (small 1/Q₀ / lattice-spacing ratio) — discrete lattice pins the
    modulation wave-vectors, destroying the continuous hexagonal degeneracy and six-fold rotational symmetry
sources:
- id: ARXIV-0902.1968
  title: Skyrmion Lattice in a Chiral Magnet
  url: https://doi.org/10.1126/science.1166767
solves:
- P-skyrmion-lattice-in-a-chiral-magnet
uses:
- magnetic-exchange-symmetry-breaking
- effective-noncollinear-exchange-field
breaks_obstacle:
- asymmetric-interface-engineering-for-chiral-texture-stabilization
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 67416b11467d
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 65.79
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
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A two-dimensional lattice of topologically stable skyrmion lines spontaneously forms in the chiral magnet MnSi when a small magnetic field is applied just below the helical ordering temperature, stabilized not by crystalline anisotropy but by Gaussian thermal fluctuations acting on a cubic three-Q interaction. [s:001] [s:024]

- **The Trick:** The authors exploit the cubic three-particle interaction of magnetic excitations — enabled by a finite uniform magnetization that breaks time-reversal symmetry — to lock three helical wave-vectors at 120° in a plane perpendicular to the applied field, producing a hexagonal multi-Q structure whose skyrmion number per unit cell is quantized to −1. [s:016] [s:022]

- **Counterfactual:** Without the external magnetic field breaking time-reversal symmetry, three-particle collisions of magnetic fluctuations are forbidden, and the cubic interaction that drives hexagonal ordering cannot exist — no skyrmion lattice would form. [s:003] [s:004]

## 1. What Was the Problem?

The formation of ordinary crystals from liquids relies on three mechanisms: interplay of local repulsions and long-range attraction, three-particle collisions that lower energy, and quantization of atoms into unit cells. [s:002] For spin structures in magnetic materials, it was believed that none of these mechanisms could operate. [s:003] The underlying atomic lattice and Fermi surface strongly break rotational and translational invariance, and three-particle collisions of magnetic fluctuations in a paramagnet are forbidden by time-reversal symmetry. [s:003] The question remained open as to which quantized entities — perhaps topologically stable objects like skyrmions, hedgehogs, or merons — could serve as building blocks of novel electronic order analogous to crystal structures. [s:003] Experimental evidence for such topological building blocks in magnetic materials was scarce. [s:003] The specific puzzle was the nature of the "A phase" observed in MnSi just below $T_c = 29.5\,\text{K}$ in a finite magnetic field window, which had been vaguely attributed to a single-Q helix with **Q** perpendicular to the applied field. [s:006]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The A phase in MnSi had been observed previously and was tentatively explained as a single-**Q** helix with **Q** perpendicular to the applied field. [s:006] This interpretation could not account for the specific heat showing a tiny peak at the border of the A phase, the discontinuous drop in AC susceptibility, or the discontinuous change in magnetostriction. [s:006] The fundamental bottleneck was theoretical: in a paramagnetic metal, three-particle collisions of magnetic fluctuations are forbidden by time-reversal symmetry, removing the primary mechanism that drives crystal formation in ordinary liquids. [s:003] Furthermore, the cubic B20 crystal structure and Fermi surface strongly break rotational and translational invariance, making it unclear how any regular crystalline spin order could decouple from the atomic lattice. [s:003] Prior mean-field models by Bogdanov and collaborators had established the theoretical existence of skyrmion lattices in anisotropic non-centrosymmetric materials, but for cubic materials like MnSi the skyrmion lattice was always metastable within mean-field theory — never the ground state. [s:024] No experimental evidence of a stable skyrmion lattice in a cubic chiral magnet had been reported. [s:003] [s:024]

## 3. What Solution Worked

The authors performed small-angle neutron scattering with the magnetic field parallel to the incident neutron beam — a geometry complementary to prior work — on two MnSi samples with different orientations. [s:007] They observed that in the A phase, six Bragg spots emerge on a regular hexagon perpendicular to the applied field, with six-fold symmetry independent of crystal orientation. [s:008] [s:009] Rocking scans revealed that the A phase has even longer-range magnetic order than the helical state, with a reduced mosaicity of $\eta_m \approx 1.75°$ corresponding to a correlation length of at least $\xi \approx 5500\,\text{Å}$. [s:010] Theoretically, they showed that in the presence of a finite uniform magnetization **M**$_f$, the quartic term in the Ginzburg-Landau free energy generates effectively cubic interactions among modulated moment amplitudes, allowing three **Q**-vectors of fixed modulus at 120° to add up to zero and lower the energy. [s:015] [s:016] The resulting superposition of three helices with the same chirality forms a structure whose skyrmion density integrates to a quantized skyrmion number $\Phi = -1$ per unit cell. [s:022] Crucially, Gaussian thermal fluctuations around the mean-field solution stabilize the A crystal as the true equilibrium phase at intermediate fields near $B \approx 0.4 B_{c2}$, resolving the metastability problem of prior mean-field theories. [s:019] [s:020] [s:024]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Chiral spin-orbit coupling sets the stage.** The lack of inversion symmetry in the cubic B20 crystal of MnSi produces a Dzyaloshinsky-Moriya interaction that, combined with ferromagnetic exchange, generates a long-pitch helical spin spiral with periodicity $\lambda_h \approx 190\,\text{Å}$, far larger than the lattice constant $a \approx 4.56\,\text{Å}$. [s:005] This large separation of length scales decouples the magnetic structure from the atomic lattice, so crystalline anisotropy is weak — only fourth power in the small spin-orbit coupling. [s:005]

2. **Applied field aligns the conical state.** Below $T_c = 29.5\,\text{K}$, a field exceeding $B_{c1} \approx 0.1\,\text{T}$ unpins the helical order and aligns its wave-vector **Q** parallel to **B**, forming the conical phase. [s:006] Above $B_{c2} \approx 0.6\,\text{T}$, the DM interaction is suppressed and a fully spin-aligned ferromagnetic state emerges. [s:006]

3. **Three-Q cubic interaction drives hexagonal order.** In the presence of a finite uniform magnetization **M**$_f$ (which breaks time-reversal symmetry), the quartic term in the Ginzburg-Landau functional generates effectively cubic terms in the modulated amplitudes. [s:015] These cubic terms allow three **Q**-vectors of fixed modulus to add to zero, forcing relative angles of 120° in a plane perpendicular to **B**, producing six-fold Bragg symmetry. [s:016]

4. **Thermal fluctuations stabilize the A crystal.** Mean-field theory alone predicts the conical phase has the lowest energy, with the A crystal only metastable. [s:018] However, Gaussian fluctuations around the mean-field solution — computed with a momentum-space cutoff — stabilize the A crystal at intermediate fields near $B \approx 0.4 B_{c2}$, making it the equilibrium phase close to $T_c$. [s:019] [s:020]

5. **Neutron scattering confirms the multi-Q hexagonal structure.** With **B** parallel to the neutron beam, six Bragg spots appear on a regular hexagon in the A phase, independent of crystal orientation. [s:008] [s:009] Rocking scans show reduced mosaicity $\eta_m \approx 1.75°$ (correlation length $\geq 5500\,\text{Å}$), confirming long-range order. [s:010]

6. **Topological characterization.** Minimizing the Ginzburg-Landau free energy yields a spin texture of magnetic vortices. [s:021] The skyrmion density $\phi$ is finite and oscillates between positive and negative values, and the integrated skyrmion number per unit cell is quantized: $\Phi = -1$. [s:022] This identifies the A crystal as a lattice of antiskyrmion lines — magnetic vortices with magnetization at the core antiparallel to the applied field. [s:022]

## 5. Concrete Walkthrough / Core Equation

The key algebraic identity from the paper is that three wave-vectors **Q**₁, **Q**₂, **Q**₃ of equal modulus $|Q|$ arranged at 120° in a plane sum to zero, which is the condition for the cubic interaction term to lower the free energy. [s:016] We verify this with a concrete numerical check: three unit vectors at 0°, 120°, and 240° in the $xy$-plane must sum to the zero vector. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Three Q-vectors of equal modulus at 120° in the xy-plane
Q1 = np.array([1.0, 0.0, 0.0])
Q2 = np.array([np.cos(2*np.pi/3), np.sin(2*np.pi/3), 0.0])
Q3 = np.array([np.cos(4*np.pi/3), np.sin(4*np.pi/3), 0.0])

# Verify equal modulus
assert np.allclose(np.linalg.norm(Q1), np.linalg.norm(Q2)), "Q1 and Q2 moduli differ"
assert np.allclose(np.linalg.norm(Q2), np.linalg.norm(Q3)), "Q2 and Q3 moduli differ"

# Verify pairwise angles are 120° (cos = -0.5)
cos12 = np.dot(Q1, Q2) / (np.linalg.norm(Q1) * np.linalg.norm(Q2))
assert np.isclose(cos12, -0.5), f"Angle Q1-Q2 cosine is {cos12}, expected -0.5"

# Verify vector sum is zero (the cubic interaction condition)
Q_sum = Q1 + Q2 + Q3
assert np.allclose(Q_sum, 0.0, atol=1e-14), f"Q sum is {Q_sum}, expected zero"

# Verify all three vectors lie in the xy-plane (perpendicular to B along z)
assert np.allclose(Q1[2], 0.0) and np.allclose(Q2[2], 0.0) and np.allclose(Q3[2], 0.0), \
    "Q-vectors not confined to xy-plane"
```

The condition $\mathbf{Q}_1 + \mathbf{Q}_2 + \mathbf{Q}_3 = 0$ with equal moduli and 120° relative angles is exactly what allows the cubic interaction to gain energy, as described in the paper. [s:016] The plane defined by these three vectors has a normal $\hat{n}$ along **B**, and the energy gain is proportional to $\mathbf{M}_f \cdot \hat{n}$, locking the hexagonal pattern perpendicular to the field. [s:016]

## 6. Verification & Where It Breaks

The experimental verification rests on several pillars. First, the six-fold Bragg pattern appears for all crystal orientations tested across two samples, ruling out artifacts tied to the atomic lattice. [s:009] Second, rocking scans confirm long-range magnetic order with correlation length $\xi \approx 5500\,\text{Å}$, far exceeding the helical period $\lambda_h \approx 190\,\text{Å}$. [s:010] Third, the theoretical phase diagram from Ginzburg-Landau theory with Gaussian fluctuation corrections reproduces the main features: the A crystal is stable at intermediate fields not too far from $T_c$, bounded by first-order transitions to both the conical and paramagnetic phases. [s:020] [s:023]

The theory has clear limitations. The Ginzburg-Landau functional with Gaussian fluctuations is only valid for small fluctuations and cannot be applied too close to $T_c$, where strong fluctuations are expected to drive the transition first-order and substantially shift the transition line into the paramagnet. [s:020] The mean-field A crystal is metastable without fluctuation corrections — it is the Gaussian fluctuations that tip the energy balance in its favor at intermediate fields. [s:018] [s:024] Higher-order Fourier components beyond the three-helix superposition are needed for a full minimization of $F[\mathbf{M}]$, though these remain small close to $T_c$. [s:017] Weak features in the scattering patterns — continuous radial streaks from the six main spots and coexistence with conical order — account for less than 1% of total integrated intensity and may result from weak heterogeneities at the first-order phase boundaries or from demagnetizing fields. [s:023] The approach does not address whether skyrmion lattices can be stabilized in cubic materials without an external field, which prior work showed requires long-range interactions or additional phenomenological parameters. [s:024]
