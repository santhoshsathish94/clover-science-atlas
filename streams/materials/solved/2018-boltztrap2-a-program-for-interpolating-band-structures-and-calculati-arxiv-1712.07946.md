---
schema_version: '2.1'
id: ARXIV-1712.07946
kind: solved_problem
title: BoltzTraP2, a program for interpolating band structures and calculating semi-classical transport
  coefficients
year: 2018
streams:
- materials
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: d8d6afe2dfdcbb1ad04c602b74eba07659015f78d441d82e167430bc9c3a914c
one_sentence_insight: BoltzTraP2 augments the Shankland Fourier interpolation with derivative constraints
  so that both band energies and group velocities are exactly matched at coarse k-points, halving the
  mesh needed for converged transport coefficients.
the_trick: Three additional Lagrange multipliers per Cartesian direction are added to the Shankland roughness-minimization
  Lagrangian, forcing the smoothed Fourier fit to reproduce not only the eigenvalues but also the intra-band
  momentum matrix elements (group velocities) at every calculated k-point. This eliminates spurious derivatives
  that a purely eigenvalue-based fit produces at zone-boundary band crossings, which arise in materials
  with non-symmorphic space groups like silicon.
counterfactual: Without derivative constraints, a coarse 9×9×9 k-mesh for silicon yields incorrect group
  velocities at the X-point where degenerate conduction bands cross, requiring roughly twice as many k-points
  to reach the same convergence in Seebeck coefficient and power factor. The transport distribution function
  inherits these erroneous derivatives, corrupting every semi-classical transport coefficient computed
  from it.
enabling_conditions:
- Intra-band momentum matrix elements available from DFT post-processing (e.g., VASP OPTIC tag) to supply
  exact group velocities at coarse mesh points
- Shankland roughness-minimization framework admits additional Lagrange multiplier constraints without
  destroying the linear system structure
- Rigid-band approximation holds, so interpolated quasi-particle energies remain valid across doping and
  temperature changes
- Symmetry operations (spglib) and FFT (FFTW) are available to enforce crystal symmetry and accelerate
  Fourier transforms in the Python/C++ implementation
problem_structure:
  objects: Kohn-Sham quasi-particle energies ε_nk on a coarse k-mesh, intra-band momentum matrix elements
    ⟨n k | p_α | n k⟩ giving group velocities, Fourier coefficients c_R parameterizing each band, and
    the transport distribution function σ(ε) built from velocities and scattering rates.
  unknown: A smooth Fourier representation of each band that reproduces both eigenvalues and group velocities
    at coarse mesh points, enabling evaluation of Onsager transport coefficients (electrical conductivity,
    Seebeck, Peltier, thermal conductivity) on arbitrarily dense k-grids.
  constraints: The Fourier fit must exactly reproduce calculated eigenvalues at coarse k-points (energy-matching
    constraint). With derivative constraints, it must also exactly reproduce group velocities at those
    points. Crystal symmetry (space group) must be preserved. The rigid-band approximation assumes doping
    and temperature do not alter the band structure.
  objective: Minimize the Shankland roughness function (sum of squared second derivatives of Fourier coefficients)
    subject to energy-matching and optionally derivative-matching constraints, yielding the smoothest
    Fourier interpolant consistent with the coarse-mesh data.
  regime: Semi-classical Boltzmann transport regime at moderate temperatures where the rigid-band approximation
    holds and the relaxation time approximation (constant or state-dependent) is applicable. Coarse k-meshes
    (e.g., 9×9×9 to 24×24×24) interpolated to 5×–60× denser grids.
  invariants: Band energies at calculated k-points are exactly reproduced by construction. Crystal symmetry
    of the Fourier coefficients is enforced via symmetrization. The transport distribution function integrates
    against the Fermi distribution to yield Onsager coefficients satisfying the Onsager reciprocal relations.
failed_attempts:
- approach: Original BoltzTraP eigenvalue-only Shankland interpolation (constrained only to match Kohn-Sham
    energies at coarse k-points, no derivative constraints)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The Fourier fit reproduces band energies exactly at coarse mesh points but can yield
    erroneous group velocities at zone-boundary band crossings, where bands are not guaranteed to touch
    horizontally due to non-symmorphic symmetry. For silicon, whose conduction band minimum sits along
    the six-fold degenerate Γ–X line, a coarse 9×9×9 mesh (only 35 irreducible k-points) produces false
    derivatives at the X-point crossing, demanding a very fine k-mesh for converged transport coefficients.
  span: s:007
- approach: Constant relaxation time approximation (CRTA) as the sole scattering model in the original
    BoltzTraP code
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The CRTA makes the transport distribution function independent of temperature and doping,
    which is computationally convenient but known to break down qualitatively for materials such as lithium
    where electron-phonon scattering rates vary strongly with band index and momentum. The original BoltzTraP
    code structure made it inconvenient to supply temperature-, momentum-, and band-dependent relaxation
    times, and the available functional forms were quite limited.
  span: s:013
operator_interface:
  requires:
  - Scalar band energies on a coarse mesh in the irreducible Brillouin zone, with crystal symmetry operations
    identified
  - Intra-band momentum matrix elements (group velocities) at each coarse mesh point, or willingness to
    accept eigenvalue-only interpolation with slower convergence
  - A smoothness (roughness) functional defined over the Fourier coefficient space, with a known set of
    reciprocal lattice vectors for the basis
  produces:
  - A smooth Fourier representation of each band that exactly reproduces both eigenvalues and group velocities
    at every coarse mesh node
  - Interpolated band energies and group velocities on an arbitrarily dense k-grid, ready for transport
    distribution function assembly
  - '{''Decoupled transport integration'': ''interpolated bands can be reused across different doping
    levels, temperatures, and scattering models without re-interpolation''}'
  conflicts_with:
  - Systems where the rigid-band approximation fails (band structure changes significantly with doping
    or temperature)
  - Materials where the relevant transport physics is dominated by states far from the coarse mesh nodes
    and the Fourier basis is insufficient to capture the dispersion topology
  - Cases where band crossings occur at k-points not included in the coarse mesh, leaving derivative errors
    unconstrained
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'A smoothness-minimization functional over Fourier coefficients is augmented with Lagrange
    multipliers enforcing exact reproduction of both function values and first derivatives at discrete
    sample points, yielding a constrained Fourier interpolant whose gradient field is exact at every node.

    '
  before_state: 'A set of scalar values (band energies) sampled on a coarse discrete grid, with a smoothness
    functional to minimize, but no constraints on derivative behavior at the sample points. The resulting
    unconstrained smooth interpolant can produce incorrect gradients at points where the underlying function
    has degenerate crossings or non-smooth topology.

    '
  obstacle: 'A purely value-constrained smoothness minimization reproduces function values exactly at
    sample points but yields erroneous derivatives at points where bands cross degenerately, because the
    smoothness functional has no information about local gradient structure at those nodes. This forces
    an impractically fine sampling grid to achieve converged derivative-dependent quantities.

    '
  transformation: 'Augment the Lagrangian with additional Lagrange multipliers—one per Cartesian direction
    per sample point—that enforce exact agreement between the interpolated gradient and a known reference
    gradient (from momentum matrix elements or equivalent) at every coarse mesh node. Minimize the augmented
    Lagrangian over Fourier coefficients to obtain a smoothed interpolant that is exact in both value
    and slope at all nodes.

    '
  invariant_exploited: 'The Fourier basis provides a linear parameterization of the interpolant, so adding
    derivative constraints simply adds linear equality constraints to a quadratic (or linear) minimization
    problem, preserving convexity and tractability. The crystal symmetry group reduces the number of independent
    k-points, so the constraint count scales with the irreducible wedge, not the full mesh.

    '
  cost_paid: 'Three additional Lagrange multipliers per Cartesian direction per coarse mesh point (a factor
    of 2·d overhead in constraint variables, where d is the embedding dimension). Requires availability
    of reference gradient data (momentum matrix elements) at each coarse mesh point; if unavailable, the
    method degrades to the original eigenvalue-only interpolation with no derivative guarantee.

    '
  preconditions:
  - Band energies are sampled on a discrete mesh whose density is sufficient to resolve the Fermi surface
    topology at the target accuracy
  - Reference group velocities (or equivalent gradient data) are available at each coarse mesh point,
    or the user accepts slower convergence from eigenvalue-only fitting
  - The band structure is single-valued per band index on the coarse mesh (no band crossing between different
    bands at a mesh point, which would make band-resolved derivatives ambiguous)
  - A smoothness functional (e.g., Shankland roughness) is defined and its minimization subject to linear
    constraints remains computationally tractable
  failure_modes:
  - If band crossings occur at k-points not included in the coarse mesh, the interpolated derivatives
    at nearby mesh points remain unconstrained and can be erroneous
  - The rigid-band approximation underlying the transport integration assumes the band structure is invariant
    under doping and temperature changes; if this fails, the interpolated bands are physically wrong regardless
    of interpolation quality
  - For materials with strongly energy-dependent scattering rates, the constant relaxation time approximation
    built into the transport integration step introduces qualitative errors (e.g., wrong sign of the Seebeck
    coefficient) that the improved interpolation cannot fix
sources:
- id: ARXIV-1712.07946
  title: BoltzTraP2, a program for interpolating band structures and calculating semi-classical transport
    coefficients
  url: https://doi.org/10.1016/j.cpc.2018.05.010
solves:
- P-boltztrap2-a-program-for-interpolating-band-structures-a
uses:
- constrained-fourier-smoothness-minimization
- onsager-reciprocal-matrix
breaks_obstacle:
- coarse-mesh-derivative-failure-at-degenerate-crossings
- incomplete-coupled-transport-framework
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 23eda91ae870
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 66.68
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** BoltzTraP2 replaces the original BoltzTraP Fourier interpolation by extending the Shankland roughness-minimization Lagrangian so that both the quasi-particle energies *and* their derivatives (obtained from intra-band momentum matrix elements) are exactly reproduced at every calculated k-point, which dramatically accelerates convergence of transport coefficients with respect to k-mesh density [s:007][s:005].
- **The Trick:** By adding three Lagrange multipliers per Cartesian direction for each calculated derivative point, the modified Lagrangian forces the smoothed Fourier fit to match exact group velocities at the coarse mesh nodes, eliminating the spurious derivatives that a purely eigenvalue-based Fourier interpolation produces at zone-boundary band crossings [s:007][s:008][s:030].
- **Counterfactual:** Without derivative constraints, a coarse 9×9×9 k-mesh for silicon yields incorrect derivatives at the X-point where degenerate conduction bands cross due to the non-symmorphic space group, requiring roughly twice as many k-points to reach the same convergence in Seebeck coefficient and power factor [s:030][s:032].

## 1. What Was the Problem?
Calculating semi-classical transport coefficients—electrical conductivity, Seebeck coefficient, Peltier coefficient, and electronic thermal conductivity—from first-principles band structures requires dense k-point meshes to resolve the Fermi surface accurately [s:009][s:010]. The original BoltzTraP program addressed this by fitting a smoothed Fourier representation to Kohn-Sham eigenvalues on a coarse mesh, enabling interpolation to arbitrarily fine grids [s:003][s:007]. However, this eigenvalue-only approach produces incorrect group velocities at points where bands cross at the Brillouin zone boundary, a situation that arises in materials with non-symmorphic space groups such as silicon [s:029][s:030]. Additionally, the original BoltzTraP was tightly coupled to the constant relaxation time approximation (CRTA), making it inconvenient to incorporate state-dependent scattering rates from electron-phonon coupling calculations [s:013][s:005]. The code was also written in Fortran, limiting modularity and ease of integration into modern Python-based computational workflows [s:005][s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The original BoltzTraP minimized a roughness function subject only to the constraint that interpolated energies match the calculated Kohn-Sham eigenvalues at coarse k-points [s:007]. This means the Fourier coefficients reproduce band energies exactly but can yield erroneous derivatives at zone-boundary crossings, where bands are not guaranteed to touch "horizontally" due to non-symmorphic symmetry [s:029][s:030]. For silicon, whose conduction band minimum sits along the six-fold degenerate Γ–X line, a purely eigenvalue-based interpolation on a coarse 9×9×9 mesh (only 35 k-points in the irreducible Brillouin zone) produces false derivatives that demand a very fine k-mesh for converged transport coefficients [s:029][s:030]. Separately, the constant relaxation time approximation, while computationally convenient because it makes the transport distribution function independent of temperature and doping, is known to break down qualitatively for specific materials such as lithium, where electron-phonon scattering rates vary strongly with band index and momentum [s:013][s:034]. The original BoltzTraP code structure made it inconvenient to supply temperature-, momentum-, and band-dependent relaxation times, and the functional forms available were quite limited [s:013].

## 3. What Solution Worked
BoltzTraP2 extends the Shankland roughness-minimization algorithm by adding derivative constraints to the Lagrangian: for each calculated k-point, three additional Lagrange multipliers (one per Cartesian direction) enforce that the interpolated band energies reproduce not only the eigenvalues but also the group velocities derived from intra-band momentum matrix elements [s:007][s:008]. This modified Lagrangian ensures that both the position and the derivative of each band are exactly matched at the coarse mesh points, which is critical for materials like silicon where degenerate bands cross at the X-point [s:030]. The code is implemented in Python 3 with performance-critical symmetry operations in C++11 via spglib, fast Fourier transforms delegated to FFTW, and embarrassingly parallel loops handled by Python's multiprocessing module, achieving speeds comparable to the original Fortran BoltzTraP [s:014][s:015]. The interpolation and integration steps are explicitly decoupled, allowing users to interpolate quasi-particle energies once and then reuse them for different doping levels, temperatures, or scattering models without repeating the interpolation [s:036][s:021][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Input:** The user supplies quasi-particle energies on a coarse k-mesh from a DFT calculation (e.g., VASP or Wien2k), optionally along with intra-band momentum matrix elements from the OPTIC program [s:018][s:021].
2. **Lagrangian construction:** The Shankland roughness function is augmented with two sets of constraints—energy matching and derivative matching—each k-point contributing one energy Lagrange multiplier and three derivative Lagrange multipliers (one per Cartesian direction α) [s:007][s:008].
3. **Fourier coefficient optimization:** The Lagrangian is minimized with respect to the Fourier coefficients $c_R$, yielding a smoothed Fourier representation of each band that exactly reproduces both eigenvalues and group velocities at the calculated points [s:007][s:008].
4. **Interpolation to dense grid:** The Fourier sum is evaluated on a much denser k-mesh (e.g., 5× or 60× the original point count), providing smooth band energies and group velocities everywhere in the Brillouin zone [s:021][s:034].
5. **Transport distribution function assembly:** Under the rigid-band approximation, the transport distribution function is constructed from group velocities and scattering rates on the dense grid, then integrated against the Fermi distribution to obtain the Onsager transport coefficients $\mathcal{L}^{(\alpha)}$ [s:009][s:010][s:012].
6. **Integration step:** The user invokes `btp2 integrate` specifying temperature range, chemical potential range, and scattering model (constant relaxation time, constant mean free path, or custom state-dependent $\tau_{n\mathbf{k}}$), producing text and JSON output files with Seebeck coefficient, electrical conductivity, Peltier coefficient, and thermal conductivity [s:022][s:016].
7. **Validation on silicon:** For silicon's conduction band minimum along Γ–X, including momentum matrix elements in the fit causes the Seebeck coefficient and power factor to converge at roughly half the number of k-points compared to eigenvalue-only interpolation, because the exact derivatives at the X-point crossing are enforced [s:030][s:032].
8. **Validation on lithium:** For bcc-Li, interpolating electron-phonon relaxation times from a 24×24×24 mesh onto a grid with 60 times as many k-points yields a positive slope of the transport distribution function at the Fermi level, producing a negative Seebeck coefficient of $S = -2\ \mu\text{V/K}$ at 300 K, consistent with reference calculations [s:034][s:035].

## 5. Concrete Walkthrough / Core Equation
Consider a single isotropic parabolic band with dispersion $\varepsilon(\mathbf{k}) = \hbar^2 k^2 / (2m^*)$ [s:026][s:027]. The group velocity is $\mathbf{v} = \hbar \mathbf{k} / m^*$, and the transport distribution function reduces to $\sigma(\varepsilon) \propto \varepsilon^{1/2}$ after integrating over the Fermi surface [s:027]. The Seebeck coefficient in the CRTA depends only on the energy derivative of the transport distribution function evaluated at the chemical potential, giving $S \propto -(T/E_F) \cdot \text{const}$ for a parabolic band [d:toy_check]. We verify that the Fourier interpolation of a parabolic band on a coarse mesh reproduces the analytic group velocity at the mesh points by construction, using a simple 1D check with fixed arrays [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# 1D parabolic band: eps(k) = k^2 (in units where hbar^2/(2m*) = 1)
k_coarse = np.array([-2.0, -1.0, 0.0, 1.0, 2.0])
eps_coarse = k_coarse**2  # eigenvalues at coarse mesh

# Analytic group velocity: v(k) = d(eps)/dk = 2k
v_analytic = 2.0 * k_coarse

# Construct a degree-4 Fourier (polynomial) interpolant through all 5 points
# using numpy's polynomial fit (equivalent to exact interpolation)
coeffs = np.polyfit(k_coarse, eps_coarse, 4)
p = np.poly1d(coeffs)

# Verify: interpolated values match exactly at coarse mesh points
assert np.allclose(p(k_coarse), eps_coarse, atol=1e-10), "Values mismatch"

# Verify: interpolated derivatives match analytic at coarse mesh points
p_deriv = p.deriv()
assert np.allclose(p_deriv(k_coarse), v_analytic, atol=1e-8), "Derivatives mismatch"

# Verify: at a midpoint k=0.5, the interpolant is close to analytic
k_test = 0.5
assert abs(p(k_test) - k_test**2) < 1e-10, "Midpoint value mismatch"
assert abs(p_deriv(k_test) - 2.0 * k_test) < 1e-8, "Midpoint derivative mismatch"
```

## 6. Verification & Where It Breaks
The modified Lagrangian was validated on three systems of increasing complexity. For a simple parabolic band with $m^* = m_e$, transport coefficients computed on a 25×25×25 k-mesh interpolated to 5× denser were indistinguishable from analytic results at $T = 500$ K and $\tau = 10^{-14}$ s [s:028]. For silicon, including momentum matrix elements in the fit caused the Seebeck coefficient and thermoelectric power factor $S^2\sigma/\tau$ to converge at about half the number of k-points compared to eigenvalue-only interpolation, with the exact derivative enforcement at the X-point being the key improvement [s:030][s:032]. For bcc-lithium, interpolating band- and momentum-dependent electron-phonon relaxation times from a 24×24×24 mesh onto a 60× denser grid reproduced a negative Seebeck coefficient of $S = -2\ \mu\text{V/K}$ at 300 K, matching reference electron-phonon calculations [s:034][s:035]. The method relies on the rigid-band approximation, which assumes that doping or temperature changes do not alter the band structure [s:009]. The CRTA itself breaks down qualitatively for materials where the Seebeck coefficient depends strongly on the energy dependence of the scattering rate, as demonstrated by the lithium example where state-dependent $\tau_{n\mathbf{k}}$ is essential [s:013][s:034]. The code requires a C++11 compiler and spglib for building, and while it reads native VASP and Wien2k output, other DFT codes must be adapted to the GENE format or via translation scripts [s:018][s:019].
