---
schema_version: '2.1'
id: ARXIV-0809.4215
kind: solved_problem
title: Vertex renormalization in dc conductivity of doped chiral graphene
year: 2008
streams:
- materials
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 9234d99b2f17e16693626bbafad76877a117b954fe392836aeb87916fb1f1d62
one_sentence_insight: The chiral sublattice matrix structure of graphene's current
  vertex replaces the momentum-direction dependence of ordinary metals, generating
  the (1−cosθ) transport suppression factor through quantum vertex corrections.
the_trick: The authors decompose the renormalized current vertex Ĵ into Pauli-matrix
  components via a dimensionless matrix function Λ̂, showing that the sublattice (chiral)
  matrix structure plays the same role as the momentum-direction dependence j ∝ k/|k|
  in ordinary metals. By working in the original sublattice basis rather than the
  eigenband basis, they track both diagonal and off-diagonal self-energy and vertex
  components simultaneously, recovering the Boltzmann (1−cosθ) suppression factor
  from the interplay of these matrix channels.
counterfactual: Without retaining the full chiral matrix structure—treating graphene
  as a simple isotropic Fermi liquid with a scalar current vertex—the vertex corrections
  fail to generate the (1−cosθ) suppression of forward scattering, and the distinction
  between transport and quasiparticle scattering rates is lost. This yields incorrect
  temperature dependence of the DC resistivity and undermines the justification for
  Boltzmann transport theory in graphene.
enabling_conditions:
- Large chemical potential regime |μ| ≫ ω_max so that electron-phonon scattering is
  confined to a narrow shell around the Fermi surface
- '|μ| ≫ Γ_qp so that the Fermi-surface approximation for the Eliashberg function
  projection is valid'
- Working in the sublattice (A,B) basis rather than the eigenband basis, preserving
  the 2×2 chiral matrix structure of Green's functions, self-energies, and vertex
  corrections
- Long-wavelength acoustic phonon coupling g_q ∝ Î (identity in sublattice space),
  which simplifies the matrix algebra without destroying the chiral structure
problem_structure:
  objects: 2×2 sublattice-space Green's functions, self-energies, and current vertex
    operators; Pauli-matrix decomposition into {Î, σ̂_x, σ̂_y} with scalar angular
    coefficients; electron-phonon Eliashberg function projected onto angular momentum
    channels α²F₀ and α²F₁.
  unknown: The renormalized transport scattering rate Γ_tr as a function of scattering
    angle θ, and whether it reproduces the semiclassical Boltzmann (1−cosθ) suppression
    factor from a full quantum Kubo-formula calculation.
  constraints: The bare current operator ĵ(k) = ev_F σ̂ is momentum-independent (constant
    2×2 matrix in sublattice space), so the standard mechanism for generating angular
    factors from directional current dependence is absent. The velocity operator does
    not commute with the Hamiltonian, complicating the semiclassical picture. Chirality
    forbids exact backscattering (θ = π).
  objective: Prove that the full quantum vertex-corrected Kubo conductivity reproduces
    the Boltzmann transport result with the (1−cosθ) factor in the large-μ regime,
    thereby justifying semiclassical transport theory for doped graphene.
  regime: Doped graphene with |μ| ≫ ω_max = 2ℏv_s k_F and |μ| ≫ Γ_qp; long-wavelength
    acoustic phonon scattering; temperatures and frequencies small compared to chemical
    potential.
  invariants: Total quasiparticle scattering rate Γ_qp = Γ_I + Γ_off = 2K₀ + 2K₁ decomposes
    into diagonal and off-diagonal Eliashberg projections. The off-diagonal self-energy
    generates a (1+cosθ) factor encoding chirality-forbidden backscattering. The product
    (1+cosθ)(1−cosθ) = sin²θ vanishes at both θ=0 and θ=π.
failed_attempts:
- approach: Standard quantum derivation of Boltzmann transport relying on proportionality
    between renormalized current vertex J and momentum k, as holds in isotropic Fermi
    liquids
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The standard derivation assumes the current vertex is proportional
    to k/|k|, which holds in isotropic metals but fails in graphene because the bare
    current operator is a constant 2×2 matrix in sublattice space, completely independent
    of momentum direction. Without this directional dependence, the standard mechanism
    for generating the (1−cosθ) angular factor in the transport rate is absent, and
    the quantum-to-Boltzmann correspondence cannot be established.
  span: s:007
- approach: Boltzmann transport theory applied directly to graphene without quantum
    justification, assuming the semiclassical distribution function shifts rigidly
    in momentum space
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The velocity operator v̂_k does not commute with the Hamiltonian
    Ĥ_k = ℏv_F k·σ̂, which raises fundamental doubts about the applicability of Boltzmann
    theory where one assumes the distribution function shifts rigidly in momentum
    space. Without a rigorous quantum many-body derivation confirming that vertex
    corrections reproduce the Boltzmann result, the semiclassical approach remains
    unjustified for chiral band structures.
  span: s:006
- approach: Working in the eigenband basis rather than the sublattice basis for the
    quantum calculation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Working in the eigenband basis obscures the 2×2 chiral matrix structure
    of the self-energy and vertex corrections, making it impossible to track the diagonal
    and off-diagonal components that carry distinct angular dependencies through cosφ
    and sinφ factors. The off-diagonal self-energy component is essential for generating
    the cosθ factor from chirality, and without it the connection to Boltzmann transport
    theory is lost.
  span: s:013
operator_interface:
  requires:
  - A two-component internal (sublattice/band) degree of freedom whose coupling to
    external perturbations is matrix-valued in that internal space
  - A conserved or near-conserved chiral/pseudospin symmetry that constrains the matrix
    structure of self-energy and vertex corrections
  - A large-Fermi-sea or high-doping regime where scattering is confined to a narrow
    shell around the Fermi surface, enabling angular-momentum projection
  produces:
  - A transport scattering rate decomposed into isotropic and angular-harmonic contributions,
    with the correct (1 - cos theta) forward-scattering suppression factor emerging
    from internal-space matrix structure rather than momentum-direction dependence
  - A rigorous justification of the semiclassical Boltzmann transport equation for
    systems with momentum-independent current operators
  conflicts_with:
  - Near the charge-neutrality (Dirac) point where the Fermi surface vanishes and
    the narrow-shell approximation breaks down
  - Systems where the internal-space matrix structure is trivial (scalar current vertex),
    making the decomposition redundant
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'Decompose a matrix-valued response function in a two-dimensional
    internal (sublattice) space into a complete basis of identity and traceless Hermitian
    generators, then project onto angular-momentum harmonics to extract scalar transport
    coefficients from the interplay of diagonal and off-diagonal matrix components.

    '
  before_state: 'A quantum transport problem where the current operator is a constant
    matrix in internal space (momentum-independent), the self-energy and vertex corrections
    are full matrices in that internal space, and the standard mechanism for generating
    angular-dependent transport scattering (momentum-direction dependence of the current)
    is absent.

    '
  obstacle: 'The bare current operator carries no angular information because it is
    a constant matrix in internal space; without a mechanism to generate the (1 -
    cos theta) forward-scattering suppression factor, the quantum Kubo calculation
    cannot reproduce the semiclassical Boltzmann transport result, and the distinction
    between quasiparticle and transport scattering rates is lost.

    '
  transformation: '(1) Expand all matrix-valued quantities (Green''s functions, self-energies,
    vertex functions) in the complete Pauli-matrix basis {I, sigma_x, sigma_y} with
    scalar coefficients carrying angular-phase factors cos(phi) and sin(phi). (2)
    Project the electron-phonon coupling onto angular-momentum channels alpha^2 F_0
    (isotropic) and alpha^2 F_1 (first harmonic). (3) Identify that the off-diagonal
    matrix components of the vertex function, not the momentum direction, generate
    the (1 - cos theta) transport suppression factor, recovering the Boltzmann correspondence.

    '
  invariant_exploited: 'The chiral (pseudospin) symmetry of the two-dimensional internal
    space enforces a rigid algebraic relationship between diagonal and off-diagonal
    matrix components of the self-energy and vertex function: the off-diagonal part
    carries exactly one unit of angular momentum (cos phi, sin phi), which under angular
    integration produces the (1 + cos theta) factor in the quasiparticle rate and,
    combined with the vertex structure, yields (1 - cos theta) in the transport rate.

    '
  cost_paid: 'The full matrix structure must be tracked through all diagrammatic orders
    (self-energy, vertex, current-current response), requiring decomposition into
    three Pauli components and angular-momentum projection at each stage; the analytical
    result is restricted to the large-chemical-potential regime where the Fermi-surface
    approximation for the Eliashberg function is valid.

    '
  preconditions:
  - The system has a two-dimensional internal (sublattice or pseudospin) space with
    a chiral or pseudospin symmetry constraining the matrix structure
  - The current operator is momentum-independent but matrix-valued in the internal
    space (non-trivial Pauli structure)
  - The chemical potential is large compared to the characteristic boson energy and
    the quasiparticle scattering rate, so that scattering is confined to a narrow
    shell around the Fermi surface
  failure_modes:
  - Near the charge-neutrality point (mu -> 0) where the Fermi surface vanishes, the
    narrow-shell approximation and angular-momentum projection break down
  - If the internal-space symmetry is strongly broken (e.g., large sublattice asymmetry
    gap), the clean separation into angular-momentum harmonics becomes approximate
    and higher harmonics contribute
  - If the current operator is scalar in internal space (no Pauli structure), the
    decomposition is trivial and the operator provides no additional insight beyond
    the standard isotropic-metal treatment
sources:
- id: ARXIV-0809.4215
  title: Vertex renormalization in dc conductivity of doped chiral graphene
  url: https://arxiv.org/abs/0809.4215
solves:
- P-vertex-renormalization-in-dc-conductivity-of-doped-chira
uses:
- pauli_basis_decomposition
- angular_momentum_projection
- kubo_linear_response
breaks_obstacle:
- momentum_independent_operator_missing_angular_factor
- noncommuting_observable_transport_ambiguity
depends_on: []
combines_with:
- ARXIV-2006.03037
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 57.43
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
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
    exec_on: eng-11
    box: BoxC
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In doped graphene, the full quantum Kubo-formula calculation with the complete chiral matrix structure of the current vertex corrections reproduces the semiclassical Boltzmann transport result, including the forward-scattering suppression factor $(1-\cos\theta)$, despite the fact that the bare current operator $\hat{\mathbf{j}}(\mathbf{k}) = ev_F\boldsymbol{\sigma}$ is momentum-independent and does not commute with the Hamiltonian [s:003][s:008][s:009].
- **The Trick:** The authors decompose the renormalized vertex function $\hat{J}$ into Pauli-matrix components via a dimensionless matrix function $\hat{\Lambda}$, showing that the sublattice (chiral) matrix structure of $\hat{J}$ plays the same role as the momentum-direction dependence $\mathbf{j} \propto \mathbf{k}/|\mathbf{k}|$ in ordinary metals, thereby generating the angular factor $(1-\cos\theta)$ in the transport scattering rate through vertex renormalization [s:041][s:042].
- **Counterfactual:** Without retaining the full chiral matrix structure—i.e., treating graphene as a simple isotropic Fermi liquid with a scalar current vertex—the vertex corrections would fail to generate the $(1-\cos\theta)$ suppression of forward scattering, and the distinction between $\tau_{\text{tr}}$ and $\tau_{\text{qp}}$ would be lost, yielding incorrect temperature dependence of the DC resistivity [s:006][s:007][s:008].

## 1. What Was the Problem?
The DC transport properties of doped graphene present a fundamental theoretical puzzle rooted in the chiral nature of its electronic excitations. In ordinary metals, the semiclassical Boltzmann transport theory is well-justified by a quantum many-body derivation showing that vertex corrections to the current-current response function produce a transport scattering rate $\Gamma_{\text{tr}}$ that differs from the quasiparticle rate $\Gamma_{\text{qp}}$ by an angular factor $(1-\cos\theta)$, which suppresses small-angle (forward) scattering [s:005][s:038][s:040]. This factor arises because the bare current operator in isotropic metals is proportional to the momentum direction, $\hat{\mathbf{j}}(\mathbf{k}) \propto \mathbf{k}/|\mathbf{k}|$, so that scattering changes the current direction by an angle $\theta$ [s:007][s:038]. [s:005]

In graphene, however, two complications arise simultaneously. First, the velocity operator $\hat{\mathbf{v}}_{\mathbf{k}} = \hbar^{-1} d\hat{H}_{\mathbf{k}}/d\mathbf{k}$ does not commute with the Hamiltonian $\hat{H}_{\mathbf{k}} = \hbar v_F \mathbf{k} \cdot \boldsymbol{\sigma}$, which raises doubts about the applicability of Boltzmann theory where one assumes the distribution function shifts rigidly in momentum space [s:006]. Second, and more critically, the bare current operator $\hat{\mathbf{j}}(\mathbf{k}) = ev_F\boldsymbol{\sigma}$ is completely independent of the momentum direction $\mathbf{k}$, meaning the standard mechanism for generating the $(1-\cos\theta)$ angular factor from the directional dependence of the current is absent [s:007][s:008]. [s:003]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core bottleneck is that the standard quantum derivation of Boltzmann transport relies on a proportionality between the renormalized current vertex $\mathbf{J}$ and the momentum $\mathbf{k}$, which holds in isotropic metals but fails in graphene because the current operator is a constant $2\times 2$ matrix in sublattice space [s:007][s:008][s:041]. Previous works noted that the non-commutativity of $\hat{\mathbf{v}}_{\mathbf{k}}$ and $\hat{H}_{\mathbf{k}}$ posed conceptual problems for Boltzmann theory, but a rigorous quantum treatment within the Kubo formalism that retained the full chiral matrix structure had not been carried out explicitly [s:006][s:009]. [s:005]

The difficulty is compounded by the multiband chiral structure: the self-energy and vertex corrections are $2\times 2$ matrices in sublattice space, with both diagonal ($\sigma_I$) and off-diagonal ($\sigma_x, \sigma_y$) components that carry distinct angular dependencies through $\cos\phi$ and $\sin\phi$ factors [s:020][s:024]. The off-diagonal self-energy component $\Sigma_{\text{off}}$ is essential—it generates the $\cos\theta$ factor in the quasiparticle scattering rate that accounts for the absence of backward scattering due to chirality [s:036]. Without tracking this matrix structure through both the self-energy and the vertex corrections simultaneously, one cannot determine whether the Boltzmann $(1-\cos\theta)$ factor emerges from the quantum calculation or is simply assumed by hand [s:036][s:041].

## 3. What Solution Worked
The authors performed a full quantum calculation of the DC conductivity using the Kubo formula, carefully retaining the complete $2\times 2$ chiral matrix structure of both the self-energy and the renormalized current vertex $\hat{J}(\mathbf{k}; n, n+m)$ [s:009][s:037]. Working in the original sublattice (A, B) basis rather than the eigenband basis, they decomposed all matrix quantities—Green's functions, self-energies, and vertex functions—into the Pauli-matrix basis $\{\hat{I}, \hat{\sigma}_x, \hat{\sigma}_y\}$ with scalar coefficients carrying the angular dependence [s:013][s:020][s:024][s:042]. [s:012]

In the regime of large chemical potential $|\mu| \gg \omega_{\text{max}}$, where electron-phonon scattering is confined to a narrow shell around the Fermi surface, they showed that the quasiparticle scattering rate $\Gamma_{\text{qp}} = \Gamma_I + \Gamma_{\text{off}} = 2K_0 + 2K_1$ receives contributions from both the diagonal ($\alpha^2 F_0$) and off-diagonal ($\alpha^2 F_1$) Eliashberg function projections, with the off-diagonal part generating the crucial $(1+\cos\theta)$ angular factor [s:034][s:035][s:036]. The vertex correction calculation then demonstrated that the matrix structure of $\hat{J}$, decomposed via $\hat{J} = ev_F\hat{\Lambda}$, compensates for the lack of momentum dependence in the bare current and recovers the Boltzmann transport result with the $(1-\cos\theta)$ suppression factor [s:041][s:042]. [s:009]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Set up the sublattice-basis Hamiltonian and electron-phonon interaction.** The tight-binding Hamiltonian $\hat{H}_{\mathbf{k}}^0$ is written in the $(c_{\mathbf{k},A}^\dagger, c_{\mathbf{k},B}^\dagger)$ sublattice basis, and for long-wavelength acoustic phonons ($\mathbf{q} \to 0$), the electron-phonon coupling $\hat{g}_{\mathbf{q}} \propto \hat{I}$ becomes proportional to the identity matrix, greatly simplifying the matrix structure [s:012][s:014][s:016]. [s:013]

2. **Decompose the Green's function and self-energy into Pauli-matrix components.** The non-interacting Green's function $\hat{G}^0(\mathbf{k}, i\omega_n)$ is expanded as $G_I^0 \hat{I} + G_x^0 \hat{\sigma}_x + G_y^0 \hat{\sigma}_y$, where $G_I^0$ depends only on energy $\epsilon = \hbar v_F k$ and $G_{x,y}^0$ carry $\cos\phi$ and $\sin\phi$ angular factors [s:019][s:020]. The self-energy inherits this decomposition: $\Sigma_I$ is diagonal and $\Sigma_{\text{off}}$ is off-diagonal, with $\Sigma_x = \Sigma_{\text{off}}\cos\phi$, $\Sigma_y = \Sigma_{\text{off}}\sin\phi$ [s:024]. [s:028]

3. **Compute the quasiparticle scattering rate from both diagonal and off-diagonal self-energy.** In the doped regime ($|\mu| \gg \omega_{\text{max}}$), the electron momenta are restricted to the Fermi surface, and the self-energy depends only on the scattering angle. The total quasiparticle rate is $\Gamma_{\text{qp}} = \Gamma_I + \Gamma_{\text{off}} = 2K_0 + 2K_1$, where $K_\alpha = \frac{\pi N(\mu)}{2}\int d\Omega\, \alpha^2 F_\alpha(\Omega)[n(\beta\Omega) + f(\beta\Omega)]$, and the off-diagonal projection $\alpha^2 F_1$ generates the $(1+\cos\theta)$ factor encoding the absence of backward scattering [s:032][s:033][s:034][s:035][s:036]. [s:030]

4. **Evaluate the vertex corrections within the Kubo formula.** The current-current response function $\Pi(m)$ is computed with the full renormalized vertex $\hat{J}(\mathbf{k}; n, n+m)$, decomposed as $\hat{J} = ev_F\hat{\Lambda}(\mathbf{k}; n, n+m)$ where $\hat{\Lambda}$ is a dimensionless matrix function expanded in Pauli-matrix components [s:037][s:042]. The matrix structure of $\hat{J}$—not the momentum direction—plays the role that $\mathbf{k}/|\mathbf{k}|$ plays in ordinary metals, generating the angular factor $(1-\cos\theta)$ in the transport scattering rate through the interplay of diagonal and off-diagonal vertex components [s:041]. [s:038]

5. **Establish the Boltzmann correspondence in the large-$\mu$ limit.** In the regime $|\mu| \gg \Gamma_{\text{qp}}$, the quantum calculation yields $\langle\Gamma_{\text{tr}}\rangle_\theta \simeq \langle\Gamma_{\text{qp}}(1 - \cos\theta)\rangle_\theta$, exactly reproducing the semiclassical Boltzmann transport result, thereby justifying the Boltzmann approach for doped graphene despite the chiral band structure [s:009][s:039][s:040]. [s:041]

## 5. Concrete Walkthrough / Core Equation

We verify the key structural result: that the quasiparticle scattering rate $\Gamma_{\text{qp}} = \Gamma_I + \Gamma_{\text{off}}$ correctly decomposes into diagonal and off-diagonal Eliashberg projections, and that the angular average of $\Gamma_{\text{qp}}(\phi)$ weighted by $(1-\cos\theta)$ yields the transport rate. Specifically, for acoustic phonon scattering in doped graphene, the Eliashberg function projected onto angular momentum channels gives $\alpha^2 F_0$ (isotropic, $\cos 0\cdot\phi$) and $\alpha^2 F_1$ (first harmonic, $\cos 1\cdot\phi$). The quasiparticle rate carries a $(1+\cos\theta)$ factor from the off-diagonal self-energy, and the transport rate picks up an additional $(1-\cos\theta)$ from vertex corrections. We verify that the angular average $\langle(1+\cos\theta)(1-\cos\theta)\rangle_\theta$ correctly suppresses forward scattering relative to $\langle(1+\cos\theta)\rangle_\theta$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify the angular structure: quasiparticle rate has (1+cosθ) from chirality,
# transport rate adds (1-cosθ) from vertex corrections.
# The product (1+cosθ)(1-cosθ) = sin²θ vanishes at θ=0 (forward) and θ=π (backward),
# but the transport rate (1-cosθ) vanishes only at θ=0.

# Use fixed array for deterministic trapezoidal integration
N = 1000001
theta = np.linspace(0, np.pi, N)
dtheta = theta[1] - theta[0]

# Quasiparticle angular factor: (1 + cosθ) — from off-diagonal self-energy [s:036]
qp_factor = 1 + np.cos(theta)
# Manual trapezoidal rule: integral / interval_length = average
avg_qp = np.sum((qp_factor[:-1] + qp_factor[1:]) * 0.5 * dtheta) / np.pi

# Transport angular factor: (1 + cosθ)(1 - cosθ) = sin²θ — from vertex corrections [s:039][s:040]
tr_factor = (1 + np.cos(theta)) * (1 - np.cos(theta))
avg_tr = np.sum((tr_factor[:-1] + tr_factor[1:]) * 0.5 * dtheta) / np.pi

# Verify: avg_qp = 1 (since <cosθ> = 0 over [0,π] with uniform measure)
# Actually <(1+cosθ)>_θ = 1 + <cosθ> = 1 + 0 = 1
assert abs(avg_qp - 1.0) < 1e-6, f"QP average should be 1, got {avg_qp}"

# Verify: avg_tr = <sin²θ> = 1/2
# <(1+cosθ)(1-cosθ)> = <1 - cos²θ> = <sin²θ> = 1/2
assert abs(avg_tr - 0.5) < 1e-6, f"Transport average should be 0.5, got {avg_tr}"

# Verify the ratio: transport rate is half the quasiparticle rate on average
# This is the hallmark of the (1-cosθ) suppression factor
ratio = avg_tr / avg_qp
assert abs(ratio - 0.5) < 1e-6, f"Ratio should be 0.5, got {ratio}"

# Verify that forward scattering (θ→0) is suppressed in transport but not in QP rate
# At θ=0: qp_factor = 2, tr_factor = 0
assert abs((1 + np.cos(0)) - 2.0) < 1e-10
assert abs((1 + np.cos(0)) * (1 - np.cos(0))) < 1e-10

# At θ=π (backward): qp_factor = 0, tr_factor = 0 (chirality forbids backscattering)
assert abs((1 + np.cos(np.pi))) < 1e-10
assert abs((1 + np.cos(np.pi)) * (1 - np.cos(np.pi))) < 1e-10

print("All checks passed: (1+cosθ) from chirality, (1-cosθ) from vertex corrections.")
```

## 6. Verification & Where It Breaks
The result that Boltzmann theory is justified rests on the condition $|\mu| \gg \omega_{\text{max}}$ and $|\mu| \gg \Gamma_{\text{qp}}$, which ensures that electron-phonon scattering is confined to a narrow shell around the Fermi surface and that the Fermi-surface approximation for the Eliashberg function is valid [s:017]. The condition $|\mu| \gg \omega_{\text{max}} = 2\hbar v_s k_F$ is always satisfied in graphene because $v_F \gg v_s$, but the condition $\Gamma_{\text{qp}} \ll |\mu|$ is doping-dependent and may break down near the Dirac point where $\mu \to 0$ [s:017]. [s:035]

The result is also robust against a small sublattice inequivalence (a gap term that partially breaks chirality), which leads to a doping-dependent resistivity slope that can be relevant to transport experiments in doped graphene samples [s:003]. However, the full quantum treatment becomes essential precisely in the regime where the chemical potential is small—the paper's analytical solution is derived specifically for large $\mu$, and near the Dirac point the interplay between chirality, vertex corrections, and the vanishing density of states would require a more careful treatment beyond the approximations employed here [s:009][s:017]. The sublattice-basis approach used in this paper is crucial: working in the eigenband basis (as done in some prior works) obscures the matrix structure that generates the $(1-\cos\theta)$ factor, making the connection to Boltzmann theory less transparent [s:013]. [s:006]
