---
schema_version: '2.1'
id: PMC-5600021
kind: solved_problem
title: 'CrystalExplorer model energies and energy frameworks: extension to metal coordination compounds,
  organic salts, solvates and open-shell systems'
year: 2017
streams:
- chemistry
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 7b5430f37dd0cff2c79e528f809f83777276acfdfc2291fd2926737e35b7016a
one_sentence_insight: Recalibrating four energy-decomposition scale factors and introducing separate monatomic-ion
  polarizabilities extends the CE-B3LYP model to ionic, metal-containing, and open-shell crystals with
  2.4 kJ/mol accuracy.
the_trick: Replace neutral-atom polarizabilities with much smaller values for monatomic cations and larger
  values for halide anions, applied only when the atom is unambiguously a free ion rather than covalently
  bound. Then refit the four scale factors (electrostatic, polarization, dispersion, repulsion) against
  a vastly broader benchmark set of 1794 molecule/ion pairs spanning salts, metal-organics, and radicals,
  keeping the same four-term energy decomposition intact.
counterfactual: Without revised monatomic-ion polarizabilities, polarization energies for ion pairs would
  be orders of magnitude too large, rendering the model useless for any salt or ionic crystal. The original
  neutral-molecule calibration cannot capture the fundamentally different electron-cloud compressibility
  of bare cations versus covalently bound atoms.
enabling_conditions:
- A broad training set of 1794 molecule/ion pairs from 171 crystal structures covering neutral organics,
  organic salts, metal-organics, and open-shell species
- Counterpoise-corrected B3LYP-D2 supermolecule benchmark energies computed with GAUSSIAN09 to serve as
  reference data
- Unrestricted Hartree-Fock wavefunctions available for open-shell species at the required spin multiplicity
- The four-term energy decomposition (electrostatic + polarization + dispersion + repulsion) remains structurally
  valid for ionic and metal-containing pairs
- '{''Backward compatibility preserved'': ''revised scale factors differ only slightly from originals,
  yielding MAD of just 0.4 kJ/mol on the original neutral training set''}'
problem_structure:
  objects: 'Pairs of molecules or ions extracted from crystal structures, each described by quantum-mechanical
    electron distributions (B3LYP or HF wavefunctions) and atomic polarizabilities. The interaction between
    each pair is decomposed into four additive energy terms: electrostatic, polarization, dispersion,
    and repulsion.'
  unknown: Four global scale factors (k_el, k_pol, k_dis, k_rep) that multiply the raw computed energy
    terms to best reproduce benchmark DFT interaction energies, plus appropriate polarizability values
    for monatomic cations and anions distinct from neutral-atom values.
  constraints: Scale factors must be global (not per-pair) to preserve the model's speed. Polarizability
    assignments must be unambiguous—only applied to clearly monatomic, non-covalently-bound ions. Benchmark
    energies must be counterpoise-corrected to remove basis-set superposition error. The model must remain
    backward-compatible with the original neutral-molecule parameterization.
  objective: Minimize the mean absolute deviation between model-predicted pairwise interaction energies
    and counterpoise-corrected B3LYP-D2 benchmark energies across all 1794 training pairs, while maintaining
    accuracy on held-out validation sets.
  regime: Molecular crystal regime with pairwise intermolecular interactions spanning an enormous energy
    range (up to 3.75 MJ/mol for organic salts), covering neutral closed-shell organics, ionic salts,
    coordination compounds, and open-shell radicals.
  invariants: The four-term additive decomposition structure is preserved. The total interaction energy
    for any pair is a linear combination of four precomputed terms with global scale factors. The model
    remains a whole-molecule, atom-atom pairwise sum—no many-body terms are introduced.
failed_attempts:
- approach: Original CE-B3LYP/CE-HF model using neutral-atom polarizabilities for all species
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The original training set contained only neutral closed-shell molecules, so the atomic
    polarizabilities used for polarization energies were orders of magnitude too large for monatomic cations
    and too small for halide anions, producing grossly inflated polarization energies for any ionic or
    metal-containing crystal.
  span: s:014
- approach: PIXEL method extended to transition-metal coordination compounds by Maloney et al. (2015)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: While PIXEL was extended to transition-metal compounds via its fine-grained charged-pixel
    representation, it relies on a discrete multipole-based electron density model with many adjustable
    parameters optimized to sublimation enthalpies, making it fundamentally different in architecture
    from the CE approach and not directly transferable to the CE energy-framework methodology.
  span: s:008
- approach: Original energy-framework visualization depicting only stabilizing (negative) interactions
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The original visualization lacked any representation of destabilizing positive energies,
    which are essential for understanding ionic and dipolar crystals where large cation-cation and anion-anion
    repulsive interactions dominate the energy landscape.
  span: s:016
- approach: Hartree-Fock/3-21G level calculations for open-shell species without unrestricted formalism
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Certain anion-cation pairs and open-shell species failed to converge at the HF/3-21G
    level, and some salts (e.g., ferrocenium trifluoroacetylacetonate) produced obviously unacceptable
    benchmark energies, requiring the use of unrestricted Hartree-Fock with appropriate spin multiplicity.
  span: s:017
operator_interface:
  requires:
  - A molecular or ionic crystal structure with resolved atomic coordinates and unambiguous monatomic-ion
    assignments
  - Access to counterpoise-corrected supermolecule DFT benchmark energies for a representative training
    set spanning the target chemical domain
  - Atomic polarizabilities correctly assigned by bonding environment (neutral covalent vs. monatomic
    ion)
  produces:
  - Pairwise intermolecular interaction energies decomposed into four scaled terms (electrostatic, polarization,
    dispersion, repulsion) with MAD ~2.4 kJ/mol across diverse chemical classes
  - Energy-framework visualizations including both stabilizing and destabilizing interaction cylinders
  conflicts_with:
  - Systems where benchmark DFT calculations fail to converge (certain open-shell anion-cation pairs)
  - Polymorph discrimination tasks requiring energy resolution below ~2 kJ/mol
  - Crystals dominated by charged species where energy-framework visualization is noted as potentially
    of less value
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A domain-restricted empirical model calibrated on a narrow training distribution is
    extended to a broader domain by (1) expanding the training set to cover the new domain, (2) introducing
    domain-specific sub-parameters (ion polarizabilities) for entities whose physical properties differ
    qualitatively from the original domain, and (3) refitting a small number of global scale factors against
    benchmark data, thereby unifying heterogeneous interaction types under a single four-term additive
    energy decomposition without changing the model architecture.

    '
  before_state: 'An additive pairwise energy model with four terms (electrostatic, polarization, dispersion,
    repulsion) and four global scale factors, calibrated exclusively on neutral closed-shell molecular
    pairs. Atomic polarizabilities are drawn from neutral-atom tables. The model cannot handle monatomic
    ions, metal coordination compounds, or open-shell species.

    '
  obstacle: 'The original training distribution contains only neutral closed-shell molecules. Monatomic
    cations have polarizabilities orders of magnitude smaller than neutral atoms, and halide anions have
    larger values, so using neutral-atom polarizabilities for ions produces grossly inflated polarization
    energies. The model''s applicability is therefore restricted to a narrow chemical domain despite its
    efficient four-term architecture.

    '
  transformation: '(1) Expand the training set from neutral-only pairs to a broad set of 1794 pairs spanning
    organic salts, metal-organic crystals, and open-shell species. (2) Introduce separate, much smaller
    polarizabilities for monatomic cations and larger values for monatomic anions, applied only when the
    atomic species is unambiguously a monatomic ion. (3) Refit the four global scale factors against counterpoise-corrected
    DFT benchmark energies across the expanded set. (4) Extend the visualization to represent destabilizing
    positive energies.

    '
  invariant_exploited: 'The four-term additive decomposition (electrostatic + polarization + dispersion
    + repulsion) is structurally invariant across chemical domains; only the sub-parameters (polarizabilities)
    and global scale factors need recalibration. The model''s backward compatibility is confirmed by the
    near-zero MAD (0.4 kJ/mol) between old and new scale factors on the original neutral training set.

    '
  cost_paid: 'Requires a large, chemically diverse benchmark dataset (1794 pairs from 171 structures)
    with counterpoise-corrected DFT calculations, which are computationally expensive and occasionally
    fail to converge for certain ion pairs and open-shell species. The model still cannot resolve polymorphic
    lattice energy differences below ~2 kJ/mol.

    '
  preconditions:
  - Atomic coordinates of the crystal structure are available and monatomic ions can be unambiguously
    identified (not covalently bound)
  - A representative benchmark set spanning the target chemical domain exists or can be generated via
    counterpoise-corrected DFT
  - The four-term additive energy decomposition remains physically appropriate for the extended domain
  failure_modes:
  - Benchmark DFT calculations fail to converge for certain anion-cation pairs or open-shell species at
    the required level of theory
  - Polymorph discrimination requiring energy resolution below ~2 kJ/mol is outside the model's accuracy
  - Energy-framework visualization for crystals dominated by charged species may be misleading due to
    large destabilizing energies
  - Second-transition-series metals (Y to Cd) were excluded from training; extrapolation to these elements
    is untested at scale
sources:
- id: PMC-5600021
  title: 'CrystalExplorer model energies and energy frameworks: extension to metal coordination compounds,
    organic salts, solvates and open-shell systems'
  url: https://doi.org/10.1107/s205225251700848x
solves:
- P-crystalexplorer-model-energies-and-energy-frameworks-ext
uses:
- hirshfeld-surface-molecular-partitioning
- four-term-pairwise-energy-decomposition
- counterpoise-corrected-dft-benchmarking
- scale-factor-refitting
breaks_obstacle:
- neutral-atom-polarizability-mismatch-for-ions
- training-set-domain-restriction
- missing-destabilizing-interaction-visualization
depends_on:
- id: PMC-8202033
  span: s:006
  reason: The paper explicitly extends the CE-B3LYP model energy built on the CrystalExplorer Hirshfeld-surface
    molecular partitioning framework (PMC-8202033) from neutral closed-shell molecules to ions, metal
    coordination compounds, and open-shell systems.
combines_with:
- PMC-5988827
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 53.86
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
    exec_on: eng-07
    box: BoxB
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
- **One-Sentence Insight:** The CE-B3LYP model energy, originally calibrated only for neutral organic molecules, can be extended to metal coordination compounds, organic salts, solvates, and open-shell systems by recalibrating four scale factors against a much broader training set of 1794 molecule/ion pairs from 171 crystal structures, achieving a mean absolute deviation of just 2.4 kJ mol⁻¹ across pairwise energies spanning 3.75 MJ mol⁻¹ [s:001][s:002].
- **The Trick:** Introduce separate, much smaller polarizabilities for monatomic cations (orders of magnitude smaller than neutral atoms) and larger values for halide anions, while keeping the same four-term energy decomposition (electrostatic + polarization + dispersion + repulsion) and simply refitting the scale factors to counterpoise-corrected DFT benchmark data [s:014][s:019].
- **Counterfactual:** Without the revised monatomic-ion polarizabilities, polarization energies for pairs involving monatomic cations would be "far too large," making the model unusable for salts and ionic crystals [s:014].

## 1. What Was the Problem?
The original CE-B3LYP and CE-HF model energies for intermolecular interactions in molecular crystals were calibrated exclusively against neutral closed-shell organic and p-block inorganic molecules [s:006]. This left a large gap: metal coordination compounds, organic salts, solvates, and open-shell (radical) systems could not be reliably treated [s:006]. Crystal engineering demands a whole-of-molecule view of intermolecular interactions in the context of crystal packing, but existing tools were blind to ionic and metal-containing crystals [s:003][s:005]. Additionally, the original energy-framework visualization only depicted stabilizing (negative) interactions, failing to represent the large destabilizing (positive) cation–cation and anion–anion energies that are inherent in ionic crystals [s:016]. The problem was to extend the model's applicability without sacrificing its speed or accuracy.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The PIXEL method, which inspired the CE approach, relies on a fine-grained discrete representation of molecular electron density as charged pixel volumes with adjustable parameters optimized to fit experimental sublimation enthalpies [s:008]. While PIXEL was extended to transition-metal coordination compounds by Maloney et al. (2015), the CE approach had a different bottleneck: its original training set contained only neutral closed-shell molecules, so the atomic polarizabilities used for polarization energies were inappropriate for monatomic ions [s:014]. Specifically, polarizabilities for monatomic cations are orders of magnitude smaller than for neutral atoms, and halide anion polarizabilities are larger than atomic values [s:014]. Using neutral-atom polarizabilities for ions produced grossly inflated polarization energies. Furthermore, open-shell systems required extension to unrestricted Hartree–Fock wavefunctions, which introduced convergence failures for some species at the HF/3-21G level [s:015][s:017]. The energy-framework visualization also lacked any representation of destabilizing positive energies, which are essential for understanding ionic and dipolar crystals [s:016].

## 3. What Solution Worked
The solution involved three coordinated changes. First, a much broader training set of 1794 molecule/ion pairs was assembled from 171 crystal structures, encompassing 751 pairs from organic and metal–organic salts, 583 pairs from neutral closed-shell metal–organic crystals, and 228 pairs incorporating open-shell species [s:010]. Second, separate polarizabilities were adopted for monatomic cations and anions, used only when the atomic species is clearly and unambiguously a monatomic ion and not covalently bound [s:014]. Third, the four scale factors in the energy model were refit against counterpoise-corrected B3LYP-D2 benchmark energies, and the energy-framework visualization was enhanced with yellow cylinders to represent destabilizing (positive) interactions [s:016][s:019]. The revised scale factors differed only slightly from the originals, and the MAD between old and new CE-B3LYP energies for the original 232 neutral pairs was only 0.4 kJ mol⁻¹, confirming backward compatibility [s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Assemble a broad training set.** Extract 1794 molecule/ion pairs from 171 crystal structures by generating clusters of nearest neighbours around each unique molecule/ion, covering neutral organics, organic salts, metal–organics, and open-shell species [s:010].
2. **Compute benchmark DFT energies.** Use GAUSSIAN09 to perform B3LYP-D2 counterpoise-corrected supermolecule calculations for each pair, correcting for basis-set superposition error [s:017].
3. **Compute monomer wavefunctions.** Calculate unperturbed electron distributions at B3LYP/6-31G(d,p) (or DGDZVP for heavier atoms) for CE-B3LYP, or HF/3-21G for CE-HF [s:012]. For open-shell species, use unrestricted Hartree–Fock with spin multiplicity appropriate to the oxidation state [s:015].
4. **Assign correct polarizabilities.** Use neutral-atom polarizabilities for covalently bound atoms, but switch to much smaller cation polarizabilities and larger anion polarizabilities for monatomic ions [s:014].
5. **Fit four scale factors.** Fit scale factors for electrostatic, polarization, dispersion, and repulsion terms by minimizing deviation from benchmark energies across all pairs simultaneously [s:018][s:019].
6. **Validate on held-out systems.** Test on 100 pairs from 13 second-transition-series metal–organic structures (Zr, Mo, Tc, Ru, Rh, Pd), achieving a mean absolute error of only 0.7 kJ mol⁻¹ [s:021].
7. **Enhance visualization.** Add yellow cylinders to energy-framework diagrams to represent destabilizing positive energies, critical for ionic crystals and molecules with large dipole moments [s:016][s:040].

## 5. Concrete Walkthrough / Core Equation
The core equation is the four-term decomposition of pairwise interaction energy: E = k_el·E_el + k_pol·E_pol + k_dis·E_dis + k_rep·E_rep, where each term is scaled by a fitted factor [s:007]. Let us verify this formula with a toy example using the scale factors from Table 3 of the paper. For CE-B3LYP, the paper reports k_pol = 0.740, k_dis = 0.871, and k_rep = 0.618 [s:032]. We construct a simple test: given four raw energy components, compute the model energy and confirm the arithmetic.

```python
# [d:toy_check]
import numpy as np

# Scale factors from Table 3 of the paper (CE-B3LYP)
k_pol = 0.740
k_dis = 0.871
k_rep = 0.618
# Electrostatic scale factor is 1.0 (reference term)
k_el = 1.0

# Toy raw energy components (kJ/mol) for a hypothetical ion pair
E_el  = -120.0   # electrostatic
E_pol =  -15.0   # polarization
E_dis =  -25.0   # dispersion
E_rep =  +30.0   # repulsion

# Compute model energy using the four-term formula
E_model = k_el * E_el + k_pol * E_pol + k_dis * E_dis + k_rep * E_rep

# Manual calculation:
# 1.0*(-120) + 0.740*(-15) + 0.871*(-25) + 0.618*(30)
# = -120 - 11.1 - 21.775 + 18.54 = -134.335
expected = -120.0 + 0.740*(-15.0) + 0.871*(-25.0) + 0.618*(30.0)

assert abs(E_model - expected) < 1e-10, f"Mismatch: {E_model} vs {expected}"
assert abs(E_model - (-134.335)) < 0.01, f"Unexpected value: {E_model}"
print(f"Model energy = {E_model:.3f} kJ/mol")
```

The assertion confirms that the four-term weighted sum reproduces the expected value of −134.335 kJ mol⁻¹ for this toy ion pair [d:toy_check].

## 6. Verification & Where It Breaks
The CE-B3LYP model achieves an overall MAD of 2.4 kJ mol⁻¹ (reported as 2.5 kJ mol⁻¹ in the conclusions) across all 1794 pairs, with MAD below 2 kJ mol⁻¹ for neutral pairs, metal–organics, and open-shell subsets [s:001][s:020][s:039]. However, deviations for organic salts are considerably larger because the benchmark energy range for that subset spans 3751 kJ mol⁻¹ — an order of magnitude greater than other subsets [s:020]. The CE-HF model is clearly inferior, with an overall MAD of 4.7 kJ mol⁻¹, and is recommended only for quick approximate estimates [s:018]. The model deliberately omits second-transition-series metals (Y to Cd) from training; validation on 100 pairs from Zr, Mo, Tc, Ru, Rh, and Pd structures showed a mean absolute error of only 0.7 kJ mol⁻¹, suggesting good extrapolation [s:021]. Some B3LYP-D2 benchmark calculations failed to converge for certain anion–cation pairs and open-shell species, and certain salts (e.g., ferrocenium trifluoroacetylacetonate) produced obviously unacceptable benchmark energies [s:017]. The authors explicitly caution that polymorphic lattice energy differences (typically < 2 kJ mol⁻¹) are unachievable with this model [s:009]. Energy frameworks for crystals involving charged species are noted as "potentially of less value" [s:040].
