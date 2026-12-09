---
schema_version: '2.1'
id: PMC-5199616
kind: solved_problem
title: 'CHARMM36m: an improved force field for folded and intrinsically disordered proteins'
year: 2016
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 5f93ff580556e2108b05aa9f57195e74c995cf01e0ad81f694f5660d190f56e3
raw_observation:
  what_was_getting_in_the_way: CHARMM36's CMAP backbone correction still carried large negative energy
    values in the left-handed α-helix region, originally placed there to compensate for oversized van
    der Waals radii that were later reduced in C36, so the penalty no longer matched the weaker steric
    repulsion and αL conformations were over-sampled in disordered peptides [s:012].
  what_changed: The authors re-derived the CMAP potential for non-Gly, non-Pro residues using Monte Carlo
    simulated annealing with Boltzmann reweighting to find the minimal grid perturbation that reduces
    αL probability to ~5%, and added a pair-specific NBFIX correction increasing the guanidinium–carboxylate
    Rmin from 3.55 Å to 3.637 Å [s:015][s:017].
  what_moved: Average αL propensity of non-Gly, non-Pro residues across four IDPs dropped from 20.0% to
    5.7% (target 5.1%), and SAXS χ² for the RS peptide fell from 0.63 to 0.12 [s:004][s:023].
one_sentence_insight: A force field's backbone torsion correction can be systematically re-optimized via
  Boltzmann reweighting to fix a specific conformational bias without re-deriving the entire parameter
  set.
the_trick: Boltzmann reweighting lets you evaluate how a proposed CMAP grid change would alter αL probability
  on an existing MD ensemble, avoiding expensive new simulations for each trial. Monte Carlo simulated
  annealing then explores the high-dimensional CMAP grid space, applying small random perturbations (±0.01
  kcal/mol) and accepting or rejecting them based on a target function that balances αL reduction against
  the magnitude of CMAP modification, with a weighting factor w = 2kT controlling the trade-off. The result
  is the minimal perturbation to the existing energy landscape that hits the experimental target, preserving
  everything else the force field already gets right.
counterfactual: Without the CMAP reweighting, CHARMM36m would retain its predecessor's excessive αL sampling
  (e.g., ~80% αL probability for the RS peptide), producing disordered-state ensembles that contradict
  NMR scalar couplings and SAXS profiles. Ad-hoc manual tuning of individual CMAP grid points would be
  unreliable because there is no direct experimental target for the correct αL population at each grid
  location [s:013][s:024].
enabling_conditions:
- Boltzmann reweighting on an existing MD ensemble allows evaluation of CMAP modifications without new
  simulations, making the search over grid space computationally feasible.
- Protein coil libraries provide an external reference αL propensity (5.1% for non-Gly, non-Pro residues)
  that serves as a concrete optimization target.
- The CMAP correction is a separable additive grid on the backbone φ/ψ map, so modifying αL-region grid
  points does not perturb the rest of the energy landscape.
- The mismatch between CMAP and LJ parameters is localized to the αL region, so a targeted fix suffices
  rather than a full re-parameterization.
problem_structure:
  objects: A two-dimensional CMAP correction grid on the backbone (φ, ψ) Ramachandran map for non-Gly,
    non-Pro residues; a pre-existing MD trajectory ensemble of a short peptide (FG) under the old force
    field; binary conformational indicators h_i for αL presence per frame.
  unknown: The optimal set of additive energy corrections to CMAP grid points in the αL region that minimizes
    simulated αL probability toward the coil-library target while keeping the total perturbation magnitude
    small.
  constraints: CMAP modifications are restricted to the broadly defined αL region of the Ramachandran
    map; each grid point can only be shifted by small increments (±0.01 kcal/mol per MCSA step); Gly and
    Pro residues are excluded; the rest of the force field (LJ, bonds, angles, charges) is held fixed.
  objective: Minimize a target function that penalizes both the deviation of simulated αL probability
    from the 5.1% coil-library reference and the magnitude of CMAP grid modifications, weighted by w =
    2kT.
  regime: Finite-temperature condensed-phase MD of short disordered peptides (tens of residues) in explicit
    solvent, with ensemble sizes of ~10⁵ frames from existing trajectories; validation extends to folded
    proteins and longer IDPs.
  invariants: The CMAP correction is additive on the (φ, ψ) grid; Boltzmann reweighting preserves the
    underlying phase-space distribution of the original ensemble; folded-protein backbone φ/ψ distributions
    must remain consistent with the "top500" PDB Ramachandran reference after modification.
failed_attempts:
- approach: Relying on the inherited CMAP correction from CHARMM22 after CHARMM36 reduced van der Waals
    radii for aliphatic carbons, without re-deriving the αL region of the CMAP grid.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The CMAP αL penalty was originally calibrated to compensate for oversized LJ radii; when
    C36 adopted smaller radii that better reproduced alkane properties, the old CMAP penalty became a
    confounded correction for a steric effect that no longer existed, leaving αL conformations under-penalized
    and over-sampled in IDP simulations [s:012].
  span: s:012
- approach: Ad-hoc manual tuning of individual CMAP grid points to reduce αL population.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: There was no direct experimental target for the correct αL population at each grid location,
    making manual tuning unreliable and unable to systematically balance αL reduction against minimal
    perturbation of the rest of the energy landscape [s:013].
  span: s:013
operator_interface:
  requires:
  - A pre-existing equilibrium ensemble (trajectory frames with energies) from the unmodified model
  - A known target observable and its desired value (e.g., target conformational probability)
  - A parameter grid (CMAP-like) whose modifications can be evaluated via energy differences on existing
    frames
  - A scalar weighting factor balancing perturbation magnitude against observable change
  produces:
  - A minimally perturbed parameter grid that shifts a target observable toward a specified value
  - A corrected model whose observable statistics match experimental targets without full re-derivation
  conflicts_with:
  - When the existing ensemble does not adequately sample the conformational region being reweighted (reweighting
    variance explodes)
  - When multiple coupled parameter layers must be simultaneously re-derived (single-layer reweighting
    cannot resolve inter-layer degeneracy)
  - When the target observable requires new physics not captured by the existing Hamiltonian parameterization
operator_card:
  operator_class: randomized_or_monte_carlo_sampling
  abstract_form: 'A stochastic search over a correction grid, guided by Boltzmann reweighting of a pre-existing
    ensemble, finds the minimal perturbation to a secondary correction layer that shifts a target observable
    to a desired value without re-deriving the full parameter set.

    '
  before_state: 'A multi-layer empirical model where a secondary correction layer (CMAP grid) contains
    values calibrated to compensate for outdated parameters in a primary layer (LJ radii). The primary
    layer has been updated, but the secondary correction retains stale compensating values, causing a
    specific region of conformational space to be under-penalized and over-sampled.

    '
  obstacle: 'Two coupled parameter layers were historically co-calibrated; updating one layer without
    re-deriving the other leaves a residual compensation error. No direct experimental target exists for
    the correction grid values, making manual tuning unreliable, and full re-derivation of the entire
    parameter set is prohibitively expensive.

    '
  transformation: '(1) Define a scalar target function: minimize |P_observable − P_target| + w · ||ΔCMAP||,
    where w = 2kT balances observable shift against perturbation magnitude. (2) For each proposed grid
    modification, compute ΔE_i on every frame of a pre-existing ensemble and evaluate the reweighted observable
    via P_reweighted = Σ h_i exp(−βΔE_i) / Σ exp(−βΔE_i), avoiding new simulations. (3) Run Monte Carlo
    simulated annealing (10^5 steps) over grid modifications in the problematic region, accepting/rejecting
    via the target function, to find the minimal perturbation hitting the target.

    '
  invariant_exploited: 'The Boltzmann reweighting identity: the ensemble average of any observable under
    a modified Hamiltonian can be computed from an existing ensemble of the original Hamiltonian by reweighting
    each frame with exp(−βΔE_i), provided the original ensemble adequately samples the relevant phase
    space. This decouples the parameter search from expensive new MD sampling.

    '
  cost_paid: '(1) The reweighting is only reliable when the existing ensemble adequately samples the modified
    energy region; if ΔE is large relative to kT for most frames, the effective sample size collapses
    and the reweighted estimate becomes noisy. (2) The correction is applied to a single parameter layer
    (CMAP) while leaving other potential mismatches (e.g., overly compact IDP ensembles from water-model
    artifacts) uncorrected. (3) The annealing search is restricted to a predefined region of the grid,
    so corrections outside that region are not explored.

    '
  preconditions:
  - A pre-existing equilibrium ensemble from the unmodified model that adequately samples the conformational
    region being reweighted
  - A known experimental or library-derived target value for the observable to be corrected
  - The problematic parameter region must be identifiable (localizable to a sub-region of the correction
    grid)
  - The energy differences ΔE from proposed grid modifications must remain within a range where Boltzmann
    reweighting is statistically stable
  failure_modes:
  - If the existing ensemble does not adequately sample the target conformational region, reweighting
    variance explodes and the search converges to a spurious solution
  - If multiple parameter layers are simultaneously mismatched, correcting only one layer may shift the
    observable but leave other artifacts or introduce new ones
  - The method corrects a single scalar observable; multi-dimensional observable targets (e.g., simultaneously
    matching J-couplings, chemical shifts, and SAXS) may require iterative application or cannot be satisfied
    by a single-layer correction
sources:
- id: PMC-5199616
  title: 'CHARMM36m: an improved force field for folded and intrinsically disordered proteins'
  url: https://doi.org/10.1038/nmeth.4067
solves:
- P-charmm36m-an-improved-force-field-for-folded-and-intrins
uses:
- boltzmann-reweighting-from-existing-ensemble
- monte-carlo-simulated-annealing-over-parameter-grid
breaks_obstacle:
- stale-compensation-mismatch-in-coupled-parameter-layers
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 157717517ef8
  domain_engineer:
    role: eng-13
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 66.24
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
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-12
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-13
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** CHARMM36 generated a high population of left-handed α-helix (αL) in disordered peptides, inconsistent with NMR and SAXS measurements, because refined Lennard-Jones parameters for aliphatic carbons weakened the steric clash that previously suppressed αL, while the CMAP correction still carried large negative values in the αL region originally added to compensate for the older, larger vdW radii [s:012].
- **What Changed:** The authors re-derived the backbone CMAP potential by Monte Carlo simulated annealing combined with Boltzmann reweighting on an existing MD ensemble, and added a pair-specific NBFIX correction raising the guanidinium–carboxylate Rmin from 3.55 Å to 3.637 Å [s:003][s:015][s:017].
- **What Moved:** Average αL propensity of non-Gly, non-Pro residues across four IDPs dropped from 20.0% to 5.7%, close to the 5.1% protein coil-library value, and the SAXS nonweighted error function χ² for the RS peptide fell from 0.63 to 0.12 [s:004][s:013][s:023].
- **One-Sentence Insight:** A single backbone torsion correction term can be re-optimized against a conformational-probability target using reweighting on an existing trajectory, without re-deriving the whole force field [s:014].
- **The Trick:** Boltzmann reweighting lets you evaluate how a proposed CMAP grid change shifts αL probability from frames already sampled under the old force field, so the optimization loop costs no new molecular dynamics [s:014][s:015].
- **Counterfactual:** Without the CMAP reweighting, CHARMM36m would inherit its predecessor's αL over-sampling, such as the 80% ± 2% αL probability measured for the RS peptide, leaving disordered-state ensembles in conflict with NMR and SAXS observables [s:024][s:004].

## 1. What Was the Problem?
Intrinsically disordered peptides and proteins (IDPs) do not fold into a single well-defined three-dimensional structure but fluctuate between an ensemble of interconverting conformational states, which lets some of them interact with several different binding partners in protein-protein interaction networks [s:002]. Experimental characterization of these conformational ensembles is challenging because the number of degrees of freedom of an IDP far exceeds the number of available experimental observables, so assistance from computer simulations is often needed [s:002]. Recent hardware and software advances let simulations reach timescales relevant for sampling IDP conformations, but a major limiting factor is the accuracy of the underlying empirical force fields, which were mostly developed targeting folded proteins [s:002]. In a benchmark study on the structural ensembles of a disordered arginine/serine (RS) peptide, CHARMM36 was found to generate a high population of left-handed α-helix, inconsistent with NMR and small-angle X-ray scattering measurements [s:003]. Left-handed helices are very rare in peptides and proteins, and there is little qualitative experimental information on the probability or average length of left-handed helices, so the bias had no direct experimental target to tune against [s:012][s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The origin of the bias lies in a compensation chain across force field generations [s:012]. Left-handed helices are rare because of steric clash between amino acid side-chains and the bulkier CO groups, but that steric effect is weaker in CHARMM36 than in the C22/CMAP force field, because C36 adopted refined Lennard-Jones parameters for aliphatic carbon atoms that gave improved condensed-phase properties of alkanes [s:012]. Specifically, the van der Waals radius of alanine Cβ atoms changed from 2.06 Å in C22/CMAP to 2.04 Å in C36, for Cβ atoms in Ile, Thr and Val from 2.275 Å to 2.0 Å, and for Cβ atoms in the remaining non-Gly, non-Pro amino acids from 2.175 Å to 2.01 Å [s:012]. Those same changes improved intramolecular interaction treatment, but the CMAP corrections carried over from C22 still contained large negative values in the αL region, which had been added precisely because the larger vdW radii had overestimated the steric clash disfavoring αL [s:012]. With the smaller radii in place, that leftover penalty no longer matched the physics, so αL conformations were under-penalized and over-sampled [s:012]. Because experimental target data on the correct amount of αL population was lacking, the authors instead posed a more general question: what is the minimal perturbation of the current CMAP potential energy that reduces αL sampling to an approximate target value [s:013].

## 3. What Solution Worked
The authors present CHARMM36m as an improved C36 force field built on a refined backbone CMAP potential derived from reweighting calculation, plus a better description of specific salt bridge interactions [s:003]. For the CMAP, they combined Monte Carlo simulated annealing (MCSA) with the reweighting equation: 10⁵ MCSA steps were carried out with a starting MCSA temperature of 10 K, and random CMAP revisions between −0.01 kcal/mol and 0.01 kcal/mol were added to individual grid points in a broadly defined αL region at each MC step [s:015]. The full set of φ, ψ values of the FG peptide from the MD ensemble generated with the C36 force field at 298 K served as the input data, and optimizations were run with different weighting factor w [s:015]. Smaller w values led to more pronounced reduction of αL probability, showing that w balances the amount of αL against the magnitude of the CMAP modification; the predicted αL probability reduced to 1.1% with w = 2kT, and further decreases of w brought little improvement, so the CMAP from the 10⁵-step run with w = 2kT was adopted for non-Gly and non-Pro residues [s:015]. The second refinement added a pair-specific non-bonded LJ parameter (NBFIX term in CHARMM) between the guanidinium nitrogen in arginine and the carboxylate oxygen in glutamate, aspartate and the C terminus, increasing Rmin from the 3.55 Å based on the Lorentz-Berthelot rule to a larger value of 3.637 Å [s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The authors diagnosed that C36's CMAP correction retained large negative values in the αL region inherited from C22, where they had compensated for overestimated steric clash from larger vdW radii that C36 subsequently reduced [s:012].
2. They defined a target function whose terms include P, the probability of conformations in a structural ensemble containing a left-handed α-helix, and w, a weighting factor, so that the objective trades αL reduction against the size of the CMAP modification [s:013].
3. Protein coil libraries supplied the reference scale: an average αL propensity of 6.4% for all amino acids and 5.1% for non-Gly, non-Pro residues [s:013].
4. Reweighting made the loop cheap: given a well-converged ensemble from force field parameters λ, the ensemble average of a property under new parameters λ+Δλ is computed from the potential energy difference for each sampled conformation, with the αL probability evaluated as a sum over frames weighted by exp(−βΔE) using a binary indicator h_i that equals 1 if the i-th conformation contains a left helix and 0 if not [s:014].
5. Only the CMAP term was adjusted, since it is the only energy term in the force field that directly impacts backbone conformational sampling, which allows efficient evaluation of the target function [s:014].
6. MCSA explored CMAP grid revisions in the αL region, and w = 2kT was selected because it reduced predicted αL probability to 1.1% while further lowering w gave little additional improvement [s:015].
7. The NBFIX term was motivated by the guanidinium–carboxylate salt bridge being too favorable in CHARMM protein force fields, as indicated by overestimation of the equilibrium association constant of a guanidinium-acetate solution and underestimation of its osmotic pressure, and the added term was shown to improve agreement with the experimental osmotic pressure of guanidinium acetate solutions [s:017].
8. Validation covered 15 peptides and 20 proteins with cumulative simulation time of more than 500 μs, using temperature replica exchange in GROMACS for the RS peptide (0.63 μs × 34 replica), GB1 hairpin (0.8 μs × 32 replica), Nrf2 hairpin (1 μs × 28 replica), chignolin (6 μs × 29 replica) and CLN025 (6 μs × 29 replica), plus Hamiltonian replica exchange in CHARMM for polyQ biased along end-to-end distance [s:003][s:018].
9. Across the four IDPs FG peptide, RS peptide, HEWL19 and IN, the average αL propensity of non-Gly, non-Pro residues changed from 20.0% to 5.7%, much closer to the 5.1% value from protein coil libraries [s:004].
10. With the αL bias removed, C36m improved prediction of experimental observables, including NMR scalar couplings for the central alanine residues in HEWL19, and the RS peptide ensemble agreed significantly better with NMR J couplings, chemical shifts and hydrodynamic radius [s:004].
11. All 15 folded proteins tested were stable during 1 μs simulation, and their backbone φ, ψ dihedral distributions closely resembled the Ramachandran plot of the "top500" protein structures, indicating high quality in treating folded-protein backbone conformation [s:008].

## 5. Concrete Walkthrough / Core Equation
The reweighting identity from the paper computes how a CMAP modification shifts the αL probability without running new simulations [s:014]. Given n frames from an existing ensemble, each frame i carries a binary h_i that equals 1 if the i-th conformation contains a left helix and 0 if not, plus the potential energy change ΔE_i associated with the CMAP modification at that conformation, and β is the reciprocal of the thermodynamic temperature [s:014]. The reweighted αL probability is the Boltzmann-weighted sum of h_i over the Boltzmann-weighted sum of unity, which is exactly the ensemble-average formula applied to a binary observable [s:014]. The toy check below uses six fixed frames, three of them left-helix frames, with fixed ΔE values chosen so that the left-helix frames have lower energy and therefore gain weight; the vectorized result must equal the hand-computed ratio and must exceed the unweighted fraction 0.5 [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Six fixed frames; frames 0-2 contain a left-handed alpha helix (h=1)
h = np.array([1.0, 1.0, 1.0, 0.0, 0.0, 0.0])

# Fixed CMAP-induced potential energy changes (kcal/mol)
delta_E = np.array([-0.5, -0.3, -0.1, 0.0, 0.2, -0.1])

# Reciprocal thermodynamic temperature at 300 K (kT ~ 0.596 kcal/mol)
kT = 0.596
beta = 1.0 / kT

# Vectorized reweighted alphaL probability (Eq. 4 form)
w = np.exp(-beta * delta_E)
P_vec = np.sum(h * w) / np.sum(w)

# Explicit hand computation of the same ratio
num = np.exp(-beta * (-0.5)) + np.exp(-beta * (-0.3)) + np.exp(-beta * (-0.1))
den = (np.exp(-beta * (-0.5)) + np.exp(-beta * (-0.3)) + np.exp(-beta * (-0.1))
       + np.exp(-beta * 0.0) + np.exp(-beta * 0.2) + np.exp(-beta * (-0.1)))
P_manual = num / den

assert np.isclose(P_vec, P_manual, rtol=1e-12), "reweighting identity mismatch"
assert 0.0 < P_vec < 1.0, "probability outside (0,1)"
assert P_vec > np.mean(h), "expected reweighted P above unweighted fraction"
```
[d:toy_check]

## 6. Verification & Where It Breaks
C36m was validated on peptides, IDPs, unfolded states of proteins and globular proteins, all in high dilution such that the systems did not test the force fields with respect to aggregation, using the CHARMM-modified TIP3P water model unless noted [s:018]. For folded proteins, all 15 were stable during 1 μs simulation and NMR observables of ubiquitin computed from microsecond simulations correlated well with both the C36 results and experimental data [s:008]. For β-hairpins, native-like structures were sampled for GB1, chignolin, CLN025 and Nrf2 starting from unfolded, fully extended conformations, and GB1 ensembles were consistent with the NMR estimate of the folded state population, but the folded state populations of chignolin and CLN025 were significantly lower than NMR estimates, indicating C36m may underestimate the stability of some β-hairpins [s:005]. For the right-handed α helix, the fraction in Ac-(AAQAA)₃-NH₂ was 17% with C36m versus 13% with C36, closer to the NMR estimate of ~19% and ~21% at 300 K [s:005]. For polyQ, the 30-residue peptide was disordered during 98% of simulation time with 7% of φ/ψ torsion angles in the αL region, and the first major minimum at end-to-end distance of 25 Å compared favorably with FRET extrapolation [s:006]. Loop closure kinetics agreed with experiment for shorter C(AGQ)nW peptides (n = 1–2), but computed diffusion-limited rates for longer peptides (n = 3–4) were higher than experimental estimations, indicating the simulation ensembles being too collapsed [s:007]. That over-compaction persists: ensemble averaged radii of gyration for IN and CspTm with C36m are 13.8 ± 0.2 Å and 12.8 ± 0.2 Å, much smaller than experimental estimates of 24 Å and 15 Å inferred from FRET assuming a Gaussian chain model [s:010]. Increasing protein–water dispersion helps but is not universal: a scaling factor of 1.05 on protein–water VdW interactions gave more extended states, and setting the water hydrogen LJ well depth εH to −0.10 kcal/mol gave good agreement for CspTm, yet computed ⟨Rg⟩ values were larger than experiment for the RS peptide and smaller than experiment for IN, suggesting no universal εH applies to all IDP systems [s:020][s:011].
