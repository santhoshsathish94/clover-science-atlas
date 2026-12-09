---
schema_version: '2.1'
id: ARXIV-0708.1324
kind: solved_problem
title: Thermalization and its mechanism for generic isolated quantum systems
year: 2008
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: bb6d1ecb2ebddf357b2d6d1e0e99ac8de04e22a17817fccaeaaad63b8165b640
one_sentence_insight: Every individual energy eigenstate of a generic isolated quantum
  system already encodes the thermal prediction for local observables, so time evolution
  merely dephases away initial-state coherence hiding it.
the_trick: Expand the initial state in the Hamiltonian eigenbasis and compute the
  long-time average as a diagonal ensemble weighted by |C_alpha|^2; for nonintegrable
  systems, eigenstate expectation values A_{alpha,alpha} form a smooth function of
  energy, so the diagonal ensemble coincides with the microcanonical prediction. This
  reduces thermalization to a property of individual eigenstates rather than to dynamical
  chaos or trajectory exploration.
counterfactual: For an integrable system, eigenstate expectation values scatter as
  a broad cloud versus energy rather than forming a smooth curve, and correlations
  between |C_alpha|^2 and A_{alpha,alpha} prevent unbiased sampling, so thermal predictions
  fail and a generalized Gibbs ensemble is needed instead.
enabling_conditions:
- The system must be nonintegrable (no extra conserved quantities beyond energy) so
  that eigenstate expectation values form a smooth function of energy.
- The Hamiltonian must be fully diagonalizable so that the eigenbasis expansion and
  diagonal ensemble decomposition are exact.
- The observable must be few-body or local so that spatial averaging does not artificially
  smooth eigenstate-to-eigenstate fluctuations.
- The energy width of the diagonal ensemble must scale as Delta_epsilon ~ L^{(d_sigma
  - d_L)/2} and vanish in the thermodynamic limit, ensuring smoothness of A(E).
problem_structure:
  objects: Isolated many-body quantum system described by a Hamiltonian H with discrete
    spectrum, a few-body observable A-hat, and an initial pure state |psi(0)> expanded
    in the energy eigenbasis {|Psi_alpha>}.
  unknown: Whether and how local observables relax to thermal (microcanonical) expectation
    values under unitary time evolution, and what structural property of eigenstates
    guarantees this.
  constraints: Time evolution is strictly linear and unitary (no classical chaos);
    the spectrum is discrete; energy is the only generically independent conserved
    quantity for nondegenerate H; the Hilbert-space dimension is finite but large.
  objective: Prove or verify that the long-time average of <A-hat(t)> equals the microcanonical
    prediction at the mean energy, i.e., that the diagonal ensemble coincides with
    the thermal ensemble for generic (nonintegrable) systems.
  regime: Finite but large many-body quantum systems (tens of particles in a lattice);
    the thermodynamic limit where energy-shell width vanishes relative to total energy.
  invariants: Total energy (expectation value conserved under unitary evolution);
    the set of eigenstate expectation values A_{alpha,alpha} (fixed by the Hamiltonian
    and observable, independent of initial state); the overlap weights |C_alpha|^2
    (determined by initial state projection onto eigenbasis).
failed_attempts:
- approach: Classical dynamical chaos / ergodicity argument
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The classical explanation via nonlinear equations driving trajectories
    to explore the constant-energy manifold cannot transfer to quantum mechanics because
    time evolution is linear and the spectrum is discrete, so trajectories never diverge
    exponentially.
  span: s:002
- approach: Identifying the complete set of conserved quantities constraining relaxation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: For nondegenerate Hamiltonians, any operator commuting with H is
    functionally dependent on it, yet functionally dependent operators can have functionally
    independent expectation values, making the set of relevant conserved quantities
    ambiguous and preventing a clean classification of which constraints govern relaxation.
  span: s:004
- approach: Generalized Gibbs ensemble for integrable systems applied universally
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Integrable systems relax to a generalized Gibbs ensemble with many
    conserved quantities, but it was unclear which sets of conserved quantities constrain
    relaxation and which do not, and some numerical results even suggested thermalization
    might not occur at all for nonintegrable systems.
  span: s:006
operator_interface:
  requires:
  - A discrete, non-degenerate spectrum with a complete eigenbasis
  - An initial state expressible as a superposition over eigenstates with known overlap
    weights
  - An observable whose eigenstate-resolved expectation values are computable or estimable
  produces:
  - A smooth function mapping eigenstate energy to observable expectation value (ETH
    curve)
  - A diagonal-ensemble prediction indistinguishable from the microcanonical prediction
    in the thermodynamic limit
  - A criterion distinguishing thermalizing from non-thermalizing dynamics via smoothness
    of the ETH curve
  conflicts_with:
  - Systems with an extensive set of local conserved quantities (integrability) that
    prevent eigenstate expectation values from forming a smooth function of energy
operator_card:
  operator_class: spectral_or_eigen_relaxation
  abstract_form: 'Expand a time-evolving state in the Hamiltonian eigenbasis; dephasing
    of off-diagonal coherences causes long-time averages of local observables to converge
    to a diagonal-ensemble weighted by squared overlaps, which coincides with a smooth
    energy-resolved eigenvalue function in non-integrable systems.

    '
  before_state: 'A pure state in a many-body Hilbert space with discrete spectrum,
    prepared in a coherent superposition of energy eigenstates, evolving unitarily
    under a linear (non-ergodic-classical) Hamiltonian flow.

    '
  obstacle: 'Linear unitary evolution on a discrete spectrum cannot produce classical
    chaotic trajectory divergence, so there is no a priori mechanism guaranteeing
    that local observables relax to thermal values; conserved quantities beyond energy
    may constrain the long-time state to a non-thermal ensemble.

    '
  transformation: 'Decompose the initial state into eigenstates, evolve each component
    with its own phase, and compute the long-time average of any observable as a weighted
    sum of its diagonal matrix elements in the eigenbasis (the diagonal ensemble).
    Show that for non-integrable systems the diagonal matrix elements form a smooth
    function of energy, making the diagonal ensemble coincide with the microcanonical
    prediction.

    '
  invariant_exploited: 'Orthonormality of the eigenbasis causes all off-diagonal coherence
    terms to dephase upon time averaging, leaving only diagonal matrix elements; the
    smoothness of these diagonal elements as a function of energy (ETH) is the key
    regularity that replaces classical ergodicity.

    '
  cost_paid: 'Full diagonalization of the Hamiltonian (exponential in system size
    for generic many-body systems); finite-size energy width of the diagonal ensemble
    scales as a power of system size and vanishes only in the thermodynamic limit,
    so finite systems show residual deviations from exact thermal predictions.

    '
  preconditions:
  - The Hamiltonian must have a discrete, non-degenerate spectrum with a complete
    eigenbasis
  - The system must be non-integrable (no extensive set of additional local conserved
    quantities)
  - The observable of interest must be few-body or local enough that its eigenstate
    expectation values vary smoothly with energy
  failure_modes:
  - Integrable systems possess additional conserved quantities that cause eigenstate
    expectation values to scatter as a broad cloud versus energy, breaking the smoothness
    condition and preventing thermalization
  - Many-body localization (strong disorder) can prevent eigenstate expectation values
    from approaching thermal values even without integrability
  - Finite system size introduces energy-width corrections that make diagonal-ensemble
    predictions measurably differ from microcanonical ones
sources:
- id: ARXIV-0708.1324
  title: Thermalization and its mechanism for generic isolated quantum systems
  url: https://doi.org/10.1038/nature06838
solves:
- P-thermalization-and-its-mechanism-for-generic-isolated-qu
uses:
- eigenbasis-expansion-dephasing
- diagonal-ensemble-weighting
breaks_obstacle:
- classical-chaos-reliance-for-quantum-thermalization
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 4d6b4708b56f
  domain_engineer:
    role: eng-04
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 61.46
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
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
    exec_on: eng-12
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In a generic isolated quantum system, every individual energy eigenstate already encodes the thermal prediction for local observables, so time evolution merely dephases away the initial-state coherence that was hiding it, revealing the thermal state already present in each eigenstate [s:015] [s:027].
- **The Trick:** Expand the initial state in the Hamiltonian eigenbasis, compute the long-time average as a "diagonal ensemble" weighted by $|C_\alpha|^2$, and show that for nonintegrable systems this diagonal ensemble coincides with the microcanonical prediction because eigenstate expectation values $A_{\alpha\alpha}$ form a smooth function of energy [s:010] [s:012] [s:016].
- **Counterfactual:** For an integrable system, eigenstate expectation values scatter as a broad cloud versus energy rather than forming a smooth curve, and correlations between $|C_\alpha|^2$ and $A_{\alpha\alpha}$ prevent unbiased sampling, so thermal predictions fail and a generalized Gibbs ensemble is needed instead [s:020] [s:022].

## 1. What Was the Problem?
Time dynamics of isolated many-body quantum systems has long been an elusive subject, and it was unclear what feature of many-body quantum mechanics makes thermalization possible, since dynamical chaos cannot occur in an isolated quantum system where time evolution is linear and the spectrum is discrete [s:002]. In classical physics, nonlinear equations drive trajectories to explore ergodically the constant-energy manifold, covering it uniformly with respect to the microcanonical measure, which explains thermodynamical universality [s:003]. No analogous mechanism was established for quantum systems, and despite numerous studies of specific models there was no consensus on how or even if relaxation to usual thermal values occurs for nonintegrable systems [s:006]. The problem was urgent because high levels of isolation and control in ultracold quantum gas experiments made meaningful studies finally possible [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The classical explanation via dynamical chaos cannot transfer to quantum mechanics because time evolution is linear and the spectrum is discrete, so trajectories never diverge exponentially [s:002] [s:003]. For nondegenerate Hamiltonians, any operator commuting with the Hamiltonian is functionally dependent on it, meaning energy conservation is the only independent constraint, yet even functionally dependent operators can have expectation values that are functionally independent, making the set of relevant conserved quantities ambiguous [s:004]. Integrable systems relax to a generalized Gibbs ensemble rather than a standard thermal state, with conserved quantities far fewer than the Hilbert-space dimension but still much more than one, and it was unclear which sets of conserved quantities constrain relaxation and which do not [s:005] [s:006]. Some recent numerical results even suggested that thermalization might not occur at all, either under certain conditions or in general [s:006].

## 3. What Solution Worked
The Eigenstate Thermalization Hypothesis (ETH), proposed independently by Deutsch (1991) and Srednicki (1994), states that the expectation value of a few-body observable $\widehat{A}$ in an eigenstate $|\Psi_\alpha\rangle$ with energy $E_\alpha$ equals the thermal microcanonical average $\langle A\rangle_{\text{microcan.}}(E_\alpha)$ [s:016]. The authors verified this by fully diagonalizing a 20,349-dimensional Hamiltonian for five hard-core bosons on a 21-site two-dimensional lattice with nearest-neighbor repulsion $U = 0.1J$, then monitoring the marginal momentum distribution $n(k_x)$ and its central component $n(k_x=0)$ during relaxation dynamics [s:008] [s:029]. They showed that eigenstate expectation values $A_{\alpha\alpha}$ form a smooth curve versus energy, confirming the ETH, and that the diagonal ensemble predictions are indistinct from microcanonical predictions [s:011] [s:018]. They also demonstrated that the ETH fails for an integrable one-dimensional system, where $n(k_x=0)$ as a function of energy is a broad cloud of points [s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Initialize and evolve:** Five hard-core bosons are prepared in the ground state of a confined sub-lattice on a 21-site 2D lattice, then released by opening a single link; the initial state is expanded as $|\psi(0)\rangle = \sum_\alpha C_\alpha |\Psi_\alpha\rangle$ and evolved as $|\psi(t)\rangle = \sum_\alpha C_\alpha e^{-iE_\alpha t}|\Psi_\alpha\rangle$ [s:008] [s:031].
2. **Compute the long-time average:** The long-time average of $\langle\widehat{A}(t)\rangle$ equals $\sum_\alpha |C_\alpha|^2 A_{\alpha\alpha}$, which is the prediction of a "diagonal ensemble" where each eigenstate $|\Psi_\alpha\rangle$ carries weight $|C_\alpha|^2$ [s:009] [s:010].
3. **Verify ETH numerically:** For the nonintegrable system, eigenstate expectation values $n(k_x=0)$ plotted against eigenstate energy form a smooth curve, and two eigenstates with energies close to $E_0$ give momentum distributions identical to the microcanonical result [s:018] [s:021].
4. **Confirm diagonal ≈ microcanonical:** The diagonal ensemble and microcanonical ensemble predictions for $n(k_x=0)$ are indistinct from each other, while canonical predictions are close but measurably different, indicating finite-size effects [s:011].
5. **Rule out scenario (ii):** The eigenstate occupation numbers $|C_\alpha|^2$ fluctuate significantly between eigenstates close in energy, so the coincidence of diagonal and microcanonical results is not due to smooth occupation weights [s:018] [s:021].
6. **Test a local observable:** The occupation of the central lattice site—a manifestly local observable—also satisfies the ETH with 3% relative standard deviation of eigenstate-to-eigenstate fluctuations, ruling out spatial averaging as the mechanism [s:019].
7. **Demonstrate ETH failure in integrable case:** For an integrable 1D system of five hard-core bosons on an 8-site chain coupled to a 13-site chain, $n(k_x=0)$ versus energy is a broad cloud, and correlations between $|C_\alpha|^2$ and $n(k_x=0)$ prevent unbiased sampling, so thermal predictions fail [s:020] [s:022].
8. **Explain small temporal fluctuations:** Diagonal matrix elements of $n(k_x=0)$ dominate over off-diagonal ones, so temporal fluctuations are much smaller than quantum fluctuations, making thermal predictions work well at every instant after relaxation [s:024] [s:025].

## 5. Concrete Walkthrough / Core Equation
We verify the core identity: the long-time average of $\langle\widehat{A}(t)\rangle$ equals $\sum_\alpha |C_\alpha|^2 A_{\alpha\alpha}$, i.e., the diagonal ensemble prediction. We construct a small 4×4 Hamiltonian, diagonalize it, expand a random initial state, evolve in time, and confirm that the time-averaged expectation value of an observable matches the diagonal ensemble formula exactly [d:toy_check].

```python
# [d:toy_check]
import numpy as np

np.random.seed(42)
# Build a small 4x4 Hamiltonian (non-degenerate)
H = np.array([
    [2.0, 0.1, 0.0, 0.0],
    [0.1, 1.0, 0.2, 0.0],
    [0.0, 0.2, 1.5, 0.1],
    [0.0, 0.0, 0.1, 3.0]
])
# Observable: diagonal matrix in position basis
A = np.diag([1.0, 2.0, 3.0, 4.0])

# Diagonalize
eigvals, eigvecs = np.linalg.eigh(H)

# Initial state: superposition of eigenstates
psi0 = np.array([1.0, 1.0, 0.5, 0.3])
psi0 /= np.linalg.norm(psi0)

# Expand in eigenbasis
C = eigvecs.T @ psi0  # coefficients C_alpha
C_sq = C**2

# Eigenstate expectation values A_{alpha,alpha}
A_eig = eigvecs.T @ A @ eigvecs  # full matrix
A_aa = np.diag(A_eig)  # diagonal elements

# Diagonal ensemble prediction
diag_avg = np.sum(C_sq * A_aa)

# Time evolution: compute long-time average numerically
times = np.linspace(0, 1000, 200000)
vals = []
for t in times:
    phases = np.exp(-1j * eigvals * t)
    psi_t = eigvecs @ (phases * C)
    vals.append(np.real(psi_t @ A @ psi_t.conj()))
time_avg = np.mean(vals)

# Verify identity: long-time avg ≈ diagonal ensemble
assert abs(time_avg - diag_avg) < 1e-3, f"Mismatch: {time_avg} vs {diag_avg}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The ETH was verified for a nonintegrable system of five hard-core bosons on a 21-site 2D lattice by checking that eigenstate expectation values of both a global observable ($n(k_x=0)$) and a local observable (central site occupation) form smooth curves versus energy, with 3% relative standard deviation for the local case [s:018] [s:019] [s:021]. The diagonal ensemble and microcanonical ensemble predictions agree, while canonical predictions show small deviations attributable to finite-size effects [s:011]. The energy width of the diagonal ensemble scales as $\Delta\epsilon \sim L^{(d_\sigma - d_L)/2}$ and vanishes in the thermodynamic limit, ensuring the smoothness condition on $A(E)$ is satisfied for large systems [s:039] [s:040]. The ETH breaks down for integrable systems: in a 1D integrable chain, eigenstate expectation values scatter as a broad cloud versus energy, and correlations between occupation numbers and observable values prevent the diagonal ensemble from matching thermal predictions [s:020] [s:022]. In that case, a generalized Gibbs ensemble with additional conserved quantities is required [s:005] [s:022].
