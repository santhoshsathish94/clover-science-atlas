---
schema_version: '2.1'
id: ARXIV-1703.07789
kind: solved_problem
title: 'WannierTools: An open-source software package for novel topological materials'
year: 2017
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: bc874577991bc7a4a93301ffceec1e5cce04183b339e8e901f940e45916b6241
one_sentence_insight: WannierTools unifies bulk topological classification, surface-state
  spectra, and nodal-point search into a single MPI-parallelized Fortran 90 package
  operating on tight-binding Hamiltonians.
the_trick: 'The package exploits the bulk-edge correspondence principle: topological
  invariants (Wilson loops, Z₂ indices, Chern numbers) are computed entirely from
  the bulk band structure, then slab or semi-infinite surface Hamiltonians are constructed
  to recover the protected d−1-dimensional edge states without any surface-specific
  input. A single Fortran 90 code consumes the Wannier90 tight-binding file and delivers
  all three outputs—bulk classification, surface spectra via iterative Green''s functions,
  and nodal-point coordinates via Nelder-Mead minimization—eliminating the need to
  chain incompatible separate packages.'
counterfactual: Without a unified tool chaining Wannier90 MLWF construction through
  Wilson-loop classification to iterative Green's-function surface spectra, each step
  required separate packages (Z2pack for WCCs, PythTB for TB models) with no MPI parallelization
  and no integrated nodal-line search, making systematic high-throughput topological
  materials screening impractical.
enabling_conditions:
- Orthogonal-basis tight-binding Hamiltonian from Wannier90 MLWF construction (wannier90_hr.dat
  format)
- Bulk-edge correspondence linking bulk topological invariants to protected surface
  states
- Iterative Green's function method with principal-layer self-energy recursion for
  efficient surface spectral computation
- MPI parallelization enabling large k-mesh scans and band diagonalizations across
  many cores
- LAPACK linear algebra library for SVD-based unitarization of overlap matrices in
  Wilson loop construction
problem_structure:
  objects: Tight-binding Hamiltonians H_mn(R) in real space on a lattice, their Fourier
    transforms H(k) on discrete Brillouin-zone k-meshes, overlap matrices M_mn^(j)
    between Bloch states at adjacent k-points, and surface Green's functions G_surf(k_parallel,
    omega) for semi-infinite or slab geometries.
  unknown: The Z₂ topological indices (ν₀; ν₁ν₂ν₃), Chern numbers, Wannier charge
    center trajectories, surface-state spectral functions A(k_parallel, ω), and coordinates
    of Weyl/Dirac points or nodal-line segments in the 3D Brillouin zone.
  constraints: Tight-binding basis must be orthogonal (non-orthogonal bases unsupported).
    Time-reversal symmetry constrains Z₂ indices to be computable on time-reversal
    invariant momentum planes. The iterative Green's function recursion must converge,
    which requires the slab to be thick enough that next-nearest-layer hoppings are
    negligible. Nodal-point searches require sufficiently dense initial k-mesh to
    avoid missing nodes.
  objective: Classify bulk topology (trivial vs. non-trivial Z₂ or Chern phase), locate
    gapless nodes (Weyl points, Dirac points, nodal lines) by minimizing the energy
    gap function, and compute the surface spectral function to predict ARPES/STM observables.
  regime: 3D crystalline solids described by multi-band (up to 112+ bands) orthogonal
    tight-binding models derived from density-functional theory, operating on discrete
    uniform k-meshes in the full 3D Brillouin zone at arbitrary energies within the
    tight-binding bandwidth.
  invariants: Wilson loop eigenvalue phases (Wannier charge centers) are gauge-invariant
    modulo 2π. Z₂ indices are discrete (0 or 1) and robust to continuous deformations
    that do not close the bulk gap. Chern numbers are integers preserved under continuous
    bulk-gap-preserving deformations. Surface spectral function poles correspond to
    topologically protected states guaranteed by bulk-edge correspondence.
failed_attempts:
- approach: Z2pack for Wannier charge center computation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Z2pack could compute Wannier charge centers from tight-binding or
    first-principles inputs but offered no surface-state calculation capability, leaving
    researchers unable to predict ARPES or STM observables within the same workflow.
  span: s:006
- approach: PythTB for tight-binding model construction and Berry phase computation
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: PythTB provided a Python implementation for building and solving
    tight-binding models but was not parallelized with MPI and ran slower than a compiled
    Fortran 90 alternative, making large-scale k-mesh scans and high-band-count calculations
    computationally expensive.
  span: s:007
- approach: Transfer-matrix method for surface spectra (1970s era)
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The 1970s transfer-matrix approaches for surface spectra converged
    slowly near singularities, motivating the 1980s iterative Green's function improvement,
    but this superior method had not been packaged into a user-friendly tool accessible
    to the broader topological materials community.
  span: s:022
- approach: Custom multidimensional minimization scripts for nodal-point search
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Nodal-point searches required custom multidimensional minimization
    scripts because no standard tool systematically scanned the full 3D Brillouin
    zone with a uniform mesh of initial points for the Nelder-Mead Downhill Simplex
    Method, making nodal-line and Weyl-point discovery ad hoc and error-prone.
  span: s:026
operator_interface:
  requires:
  - A tight-binding Hamiltonian in an orthogonal localized-orbital basis (e.g., maximally
    localized Wannier functions) with real-space hopping matrices H_mn(R)
  - A discrete k-mesh or Wilson-loop string over the Brillouin zone sufficient to
    resolve band inversions and gap closings
  - Time-reversal or other crystalline symmetry data to assign topological indices
    (Z2, Chern) when applicable
  produces:
  - Gauge-invariant bulk topological invariants (Z2 index, Chern number, Wilson-loop
    winding) from bulk band data alone
  - Surface/edge spectral function A(k_parallel, omega) for d-1 dimensional boundary
    states via iterative Green's function or slab diagonalization
  - Coordinates of gapless nodes (Weyl/Dirac points, nodal lines) located by Nelder-Mead
    minimization of the energy gap on a uniform BZ mesh
  conflicts_with:
  - Non-orthogonal tight-binding basis sets (the package only handles orthogonal basis
    functions)
  - Very thin slabs where next-nearest-layer inter-layer hopping invalidates the iterative
    Green's function convergence criterion
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A unified computational pipeline that ingests a single reduced-basis
    Hamiltonian representation and simultaneously dispatches three distinct topological
    characterization tasks—bulk invariant extraction, boundary spectral computation,
    and gapless-node localization—by exploiting the bulk-edge correspondence to derive
    all three from the same input without task-specific re-parameterization.

    '
  before_state: 'A fragmented computational landscape where each topological characterization
    task (bulk invariant, surface spectrum, nodal-point search) requires a separate
    incompatible code, each with its own input format, parallelization strategy, and
    no shared data pipeline, making end-to-end materials classification a manual multi-code
    integration problem.

    '
  obstacle: 'No single tool can take a compact real-space Hamiltonian and simultaneously
    deliver bulk topological classification, boundary-state spectra, and nodal-point
    coordinates; existing tools each solve one sub-problem in isolation, and the bulk-edge
    correspondence—which guarantees that bulk invariants determine boundary spectra—is
    not operationalized in any existing workflow.

    '
  transformation: 'Unify three distinct task schemas (Wilson-loop / SVD-based invariant
    extraction, iterative self-energy recursion for surface Green''s functions, and
    Nelder-Mead gap minimization for node search) into a single program that consumes
    one tight-binding input file and dispatches all three computations via a shared
    Fourier-transformed k-space Hamiltonian, exploiting the bulk-edge correspondence
    so that bulk-only data suffices to predict d-1 dimensional boundary physics.

    '
  invariant_exploited: 'Bulk-edge correspondence: the topological invariant computed
    from the bulk band structure (Wilson-loop winding, Z2 index, or Chern number)
    uniquely determines the existence and structure of protected boundary states,
    allowing surface spectra to be derived from bulk Hamiltonians alone without surface-specific
    input parameters.

    '
  cost_paid: 'Requires construction of a tight-binding Hamiltonian in an orthogonal
    localized-orbital basis (e.g., via maximally localized Wannier functions) as a
    prerequisite; the iterative Green''s function method incurs a convergence cost
    that grows with the number of layers and can fail for thin slabs; nodal-point
    search cost scales with the density of the initial uniform BZ mesh used to seed
    local minimization.

    '
  preconditions:
  - The Hamiltonian must be expressible in an orthogonal tight-binding basis with
    real-space hopping matrices
  - The system must possess a well-defined bulk band structure with a Brillouin zone
    amenable to discrete k-mesh sampling
  - For Z2 classification, time-reversal symmetry must be preserved; for Chern number,
    a broken or engineered broken TRS with a well-defined Fermi level
  failure_modes:
  - Non-orthogonal basis sets cannot be ingested, requiring an external Löwdin or
    generalized-to-orthogonal transformation before use
  - Iterative Green's function surface computation diverges or converges too slowly
    when inter-layer hopping range is large relative to the slab thickness
  - Coarse initial BZ meshes in nodal-point search can miss small-gap or weakly dispersing
    nodes, yielding false-negative topological classifications
sources:
- id: ARXIV-1703.07789
  title: 'WannierTools: An open-source software package for novel topological materials'
  url: https://doi.org/10.1016/j.cpc.2017.09.033
solves:
- P-wanniertools-an-open-source-software-package-for-novel-t
uses:
- spin-orbit-driven-band-inversion
- wilson-loop-gauge-invariant-phase
breaks_obstacle:
- fragmented-topological-code-infrastructure
depends_on: []
combines_with:
- ARXIV-0908.3513
provenance:
  memory_snapshot_sha: f787da19e36b
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 58.71
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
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

- **One-Sentence Insight:** WannierTools unifies bulk topological classification (Wilson loops, $\mathbb{Z}_2$ indices, Chern numbers), surface-state spectrum via iterative Green's functions, and nodal-point/line search into a single open-source Fortran 90 package operating on tight-binding Hamiltonians generated by Wannier90 [s:001][s:007].
- **The Trick:** The package exploits the bulk-edge correspondence principle—computing topological invariants from bulk band structure alone, then constructing slab or semi-infinite surface Hamiltonians to recover the protected $d{-}1$-dimensional edge states without requiring any surface-specific input [s:005][s:013].
- **Counterfactual:** Without a unified tool chaining Wannier90 MLWF construction through Wilson-loop classification to iterative Green's-function surface spectra, each step required separate packages (Z2pack for WCCs, PythTB for TB models) with no MPI parallelization and no integrated nodal-line search [s:006][s:007].

## 1. What Was the Problem?

Novel topological materials—3D topological insulators, Dirac and Weyl semimetals, nodal-line semimetals, and nodal chain metals—were proliferating rapidly after the 2005 prediction and 2007 realization of the quantum spin Hall effect [s:004]. Researchers needed to classify whether a given crystalline system (insulator, semimetal, or metal) harbors non-trivial topology, locate Weyl/Dirac points or nodal-line structures in the Brillouin zone, and compute the surface-state spectrum detectable by ARPES and STM experiments [s:001][s:005]. The bottleneck was not theoretical understanding but computational infrastructure: existing tools like Z2pack could compute Wannier charge centers but could not produce surface states, and PythTB could build tight-binding models but lacked MPI parallelization and was slower [s:006][s:007]. No single package could take a Wannier90 tight-binding Hamiltonian and simultaneously deliver bulk topological invariants, surface spectra, Berry curvature maps, and nodal-point coordinates [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Before WannierTools, the workflow for topological materials characterization was fragmented across multiple incompatible codes [s:006]. Z2pack computed Wannier charge centers from tight-binding or first-principles inputs (VASP, ABINIT, Quantum ESPRESSO) but offered no surface-state calculation capability [s:006]. PythTB provided a Python implementation for building and solving tight-binding models of arbitrary-dimensional systems and computing Berry phases, but it was not parallelized with MPI and ran slower than a compiled Fortran 90 alternative [s:007]. The iterative Green's function method for surface spectra—developed in the 1980s as an improvement over 1970s transfer-matrix approaches that converged slowly near singularities—had not been packaged into a user-friendly tool accessible to the broader topological materials community [s:022]. Nodal-point searches required custom multidimensional minimization scripts because no standard tool systematically scanned the full 3D Brillouin zone with a uniform mesh of initial points for the Nelder-Mead Downhill Simplex Method [s:026].

## 3. What Solution Worked

WannierTools solves the fragmentation problem by providing a single Fortran 90 program, parallelized with MPI, that consumes the `wannier90_hr.dat` tight-binding file and delivers: (a) bulk topological classification via Wilson loops and $\mathbb{Z}_2$ / Chern number calculations, (b) surface-state spectra via the iterative Green's function method or explicit slab Hamiltonian diagonalization, (c) Weyl/Dirac point and nodal-line search via a uniform-mesh Nelder-Mead minimization of the energy gap function, and (d) Berry phase and Berry curvature computations on discrete $k$-meshes [s:001][s:007][s:027]. The distributed program contains 17118 lines and 7421589 bytes, runs on any architecture with a Fortran 90 compiler under Unix, Linux, or Mac OS X, and depends on LAPACK for linear algebra [s:002]. The package was released under GPL 3.0 on GitHub and has been applied to WTe₂, MoTe₂, ZrTe, TaN, IrF₄, InAs₁₋ₓSbₓ, and the ternary silicide/germanide family [s:033].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Input ingestion:** The user supplies a `wannier90_hr.dat` file (orthogonal-basis tight-binding Hamiltonian from MLWF construction) and a `wt.in` master input file specifying which calculations to perform [s:031][s:010].
2. **Fourier transform to $k$-space:** The real-space hopping matrices $H_{mn}(\boldsymbol{R})$ are Fourier-transformed using the second convention (periodic part of Bloch functions), which is essential for correct Berry phase and Wannier center calculations [s:011][s:012].
3. **Bulk topology via Wilson loops:** Hybrid Wannier centers $\bar{y}_n(k_x)$ are computed by performing singular value decomposition $M = V\Sigma W^\dagger$ of overlap matrices $M_{mn}^{(j)} = \langle u_{m,k_x,k_{y_j}} | u_{n,k_x,k_{y_{j+1}}} \rangle$, setting $\tilde{M}^{(j)} = VW^\dagger$, and extracting eigenvalue phases of $\Lambda = \prod_j \tilde{M}^{(j)}$ [s:018]. The $\mathbb{Z}_2$ index is read from the winding of WCCs across time-reversal invariant planes [s:042].
4. **Surface states via iterative Green's function:** The principal-layer self-energy is iterated as $\varepsilon_n = H_{00} + \alpha_{n-1}(\omega - \tilde{\varepsilon}_{n-1}^s)^{-1}\beta_{n-1}$ until convergence, then the surface spectral function $A(\boldsymbol{k}_\parallel, \omega)$ is extracted from the imaginary part of the surface Green's function [s:022][s:023][s:024].
5. **Nodal-point search:** A uniform mesh of the 1st Brillouin zone provides initial points for the Nelder-Mead Downhill Simplex Method to minimize the energy gap function; converged local minima below a threshold are identified as Weyl/Dirac points or nodal-line segments [s:026].
6. **Validation on HfPtGe:** A 112-band MLWF tight-binding model (Hf 5d, Pt 6s 5d, Ge 4p projectors) was constructed from VASP calculations with an $8\times13\times7$ Gamma-centered $k$-mesh and 360 eV energy cutoff; WannierTools identified a $\mathbb{Z}_2$ index of $(1,000)$, confirming HfPtGe as a strong topological material [s:036][s:042].

## 5. Concrete Walkthrough / Core Equation

We verify the gauge-invariant Wilson loop eigenvalue construction from [s:018]: given a sequence of overlap matrices $M^{(j)}$, the unitarized matrices $\tilde{M}^{(j)} = VW^\dagger$ (from SVD $M = V\Sigma W^\dagger$) are multiplied, and the eigenvalues of the product $\Lambda = \prod_j \tilde{M}^{(j)}$ must all have unit modulus—a necessary condition for the Wilson loop to yield well-defined Wannier charge centers [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy 2-band overlap matrices for 3 k-points along a k_x string
# Each M^(j) is a 2x2 complex matrix (gauge-dependent)
M1 = np.array([[0.9+0.1j, 0.05+0.02j],
               [0.05-0.02j, 0.9-0.1j]])
M2 = np.array([[0.85+0.2j, 0.1+0.05j],
               [0.1-0.05j, 0.85-0.2j]])
M3 = np.array([[0.88-0.15j, 0.08-0.03j],
               [0.08+0.03j, 0.88+0.15j]])

def unitarize(M):
    """SVD-based unitarization: M = V @ Sigma @ W^dagger -> V @ W^dagger"""
    U, S, Wh = np.linalg.svd(M)
    return U @ Wh

# Build Wilson loop product
W = unitarize(M1) @ unitarize(M2) @ unitarize(M3)

# All eigenvalues must have unit modulus (gauge-invariant Wilson loop)
eigenvalues = np.linalg.eigvals(W)
moduli = np.abs(eigenvalues)
assert np.allclose(moduli, 1.0, atol=1e-10), "Wilson loop eigenvalues must lie on unit circle"
```

## 6. Verification & Where It Breaks

WannierTools has been validated against first-principles calculations on multiple materials: WTe₂ (type-II Weyl semimetal), MoTe₂, ZrTe and TaN (triple-point metals), IrF₄ (nodal chain metal), InAs₁₋ₓSbₓ (topological phase transition), and the ternary silicide/germanide family TiPtSi, ZrPtSi, ZrPtGe, HfPtSi, HfPtGe [s:033]. For HfPtGe, the MLWF tight-binding band structure fitted well to VASP first-principles results, and the tool identified six nodes crossing the Fermi level with compensated electron and hole pockets, predicting extremely large positive magnetoresistance [s:038][s:039]. The $\mathbb{Z}_2$ index $(1,000)$ was confirmed through Wilson loop calculations on all six time-reversal invariant planes [s:042]. The method breaks down when: (1) the tight-binding basis is non-orthogonal, since WannierTools only handles orthogonal basis functions [s:010]; (2) the iterative Green's function fails to converge for very thin slabs where next-nearest-layer hoppings are not negligible [s:022]; or (3) nodal-point searches miss nodes if the initial-point mesh is too coarse, though convergence can be checked by refining the mesh [s:026].
