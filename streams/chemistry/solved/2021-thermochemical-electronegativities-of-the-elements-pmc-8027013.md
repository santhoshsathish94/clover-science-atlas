---
schema_version: '2.1'
id: PMC-8027013
kind: solved_problem
title: Thermochemical electronegativities of the elements
year: 2021
streams:
- chemistry
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 4a0466937e26835d91fbdb23e1df6408bcefdce3b70881ae77104797ca6e1a85
raw_observation:
  what_was_getting_in_the_way: Pauling's formula treated ionic stabilization as an absolute additive term
    in eV, but shorter bonds (like Li–F) have larger ionic stabilization simply because of bond length,
    not because the partner atom is more electronegative—this made alkali metal electronegativities come
    out inverted relative to chemical intuition [s:009][s:011].
  what_changed: 'The authors replaced the additive ionic term with a multiplicative enhancement factor:
    the ionic contribution is divided by the covalent contribution, making the electronegativity difference
    dimensionless and bond-length-independent [s:011][s:012].'
  what_moved: RMSD for atomization energies dropped from 1.21 eV/atom (Pauling) to 0.17 eV/atom; for exchange
    reactions from 5.1 eV to 0.9 eV; and all metals now correctly fall below boron and hydrogen in electronegativity
    [s:020][s:023][s:014].
one_sentence_insight: The ionic stabilization of a bond scales with the covalent bond energy, so the correct
  measure of electronegativity difference is the ratio of ionic to covalent contributions, not their absolute
  difference [s:019].
the_trick: Divide the ionic part of bond dissociation energy by the covalent part (geometric mean of homonuclear
  bond energies), take the square root, and you get a dimensionless electronegativity difference that
  works across all 118 elements [s:012]. The key insight is that both ionic and covalent contributions
  scale with bond length, so their ratio cancels the geometric confound and isolates the purely chemical
  electronegativity difference.
counterfactual: Had the authors kept the additive form, Pauling's inverted alkali-metal ordering and the
  eV^(1/2) dimensional oddity would have persisted, and predictions for reaction enthalpies would remain
  off by factors of 5–6 [s:009][s:023].
enabling_conditions:
- Experimental heteronuclear and homonuclear bond dissociation energies available for all 118 elements
- Covalent part modeled as arithmetic mean of homonuclear bond energies, enabling ratio extraction
- Self-consistent iterative procedure to solve individual electronegativity values from pairwise differences
problem_structure:
  objects: Pairwise bond dissociation energies D(A–B) for heteronuclear bonds and D(A–A), D(B–B) for homonuclear
    bonds, decomposed into covalent and ionic contributions; electronegativity values χ for each element.
  unknown: A set of 118 dimensionless electronegativity values χ_i, one per element, such that all pairwise
    electronegativity differences are consistent with measured bond dissociation energies.
  constraints: Electronegativity differences must be dimensionless (no eV^(1/2) units); the scale must
    reproduce correct periodic trends (metals below non-metals, correct group ordering); values must be
    self-consistent across multiple reference molecules per element.
  objective: Minimize RMSD between predicted and experimental atomization energies and reaction enthalpies
    while producing physically sensible periodic trends across all 118 elements.
  regime: Ground-state diatomic and polyatomic molecules at standard conditions; experimental bond dissociation
    energies in the range ~0.1–10 eV; all 118 elements including superheavy ones with relativistic effects.
  invariants: The covalent contribution to a bond energy is the arithmetic mean of the two homonuclear
    bond energies; the ionic contribution is the remainder; their ratio is bond-length-independent and
    purely chemical.
failed_attempts:
- approach: Pauling's additive ionic stabilization formula (1932)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Pauling's formula assumed ionic stabilization is an absolute additive energy term in
    eV, but shorter bonds inherently have larger ionic contributions regardless of which atoms are involved—the
    Li–F bond is shorter than Cs–F, so its ionic stabilization is larger purely from electrostatics of
    the shorter distance, not because Li is more electronegative than Cs [s:010][s:011]. This confounds
    bond length with electronegativity, producing inverted alkali-metal ordering and nonsensical values
    for transition metals.
  span: s:004
- approach: Mulliken electronegativity scale (average of ionization potential and electron affinity)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Mulliken's scale has meaningful units of eV but suffers from poorly known electron affinities
    for many elements, making it impossible to compute reliable electronegativity values across the full
    periodic table [s:006].
  span: s:006
- approach: Allen electronegativity scale (average valence electron energy)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Allen's scale has ambiguity about which electrons count as valence for d- and f-block
    elements, making the definition ill-defined for a significant portion of the periodic table [s:007].
  span: s:007
operator_interface:
  requires:
  - A measurable quantity decomposable into an additive component and a multiplicative component that
    both scale with a common nuisance parameter (e.g., bond length)
  - A well-defined reference baseline (e.g., homonuclear average) to isolate the multiplicative component
  - Experimental or computed values for both the heteronuclear and homonuclear quantities for all pairs
    of interest
  produces:
  - A dimensionless pairwise-difference quantity free of the confounding scale parameter
  - A self-consistent set of per-element scalar values extractable from pairwise measurements via averaging
  conflicts_with:
  - When the additive and multiplicative components do not share a common scaling nuisance parameter,
    the ratio does not cancel the confound
  - When homonuclear reference values are unavailable or ill-defined (e.g., unstable dimers), the covalent
    baseline cannot be constructed
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: multiplicative_ratio_reparameterization
  abstract_form: 'Replace an additive decomposition of a measured quantity into signal + nuisance with
    a multiplicative (ratio) decomposition, so that the signal becomes dimensionless and invariant to
    the nuisance parameter that scales both components proportionally.

    '
  before_state: 'A measured pairwise quantity Q(A,B) is modeled as Q_cov(A,B) + Q_ion(A,B), where both
    Q_cov and Q_ion scale with a shared nuisance parameter (e.g., bond length). The additive signal term
    Q_ion is confounded by the nuisance scaling, producing incorrect rankings and dimensionally inconsistent
    derived quantities.

    '
  obstacle: 'The additive signal term grows with the nuisance parameter even when the underlying signal
    (electronegativity difference) is unchanged, causing systematic ordering errors and dimensional inconsistency
    (units of eV^(1/2) instead of dimensionless).

    '
  transformation: 'Redefine the squared signal as the ratio S² = Q_ion / Q_cov instead of the difference
    S² = Q_ion. Because both numerator and denominator scale with the same nuisance parameter, the ratio
    cancels it, yielding a dimensionless, nuisance-invariant signal measure.

    '
  invariant_exploited: 'Proportional co-scaling: both the additive signal and the baseline scale with
    the same nuisance parameter, so their ratio is invariant to it. This is a scale-invariance (ratio-invariance)
    property, not an orthogonality or group-theoretic symmetry.

    '
  cost_paid: 'Requires reliable homonuclear reference values to construct the covalent baseline; introduces
    ~0.2 uncertainty in extracted per-element values depending on which reference pair is used; does not
    improve correlation with solid-state properties (work function) that depend on structural context
    beyond pairwise bonding.

    '
  preconditions:
  - The measured quantity must decompose into two parts that both scale with a common nuisance parameter
  - A reference baseline (e.g., homonuclear average) must be computable for all element pairs
  - The signal must be genuinely multiplicative in nature (ratio-stable across the nuisance parameter
    range)
  failure_modes:
  - If the two components do not scale proportionally with the nuisance parameter, the ratio does not
    fully cancel the confound
  - If the homonuclear reference is zero or ill-defined, the ratio diverges or is undefined
  - If the underlying physics is genuinely additive rather than multiplicative, the ratio reparameterization
    introduces systematic bias
sources:
- id: PMC-8027013
  title: Thermochemical electronegativities of the elements
  url: https://doi.org/10.1038/s41467-021-22429-0
solves:
- P-thermochemical-electronegativities-of-the-elements
uses:
- homonuclear-bond-energy-reference
- ionic-covalent-energy-partition
breaks_obstacle:
- additive-term-confounded-by-scale
- dimensional-inconsistency-of-derived-quantity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f308044f7870
  domain_engineer:
    role: eng-12
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 68.25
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

- **What Was Getting In The Way:** Pauling's formula treated ionic stabilization as an absolute additive term in eV, but shorter bonds (like Li–F) have larger ionic stabilization simply because of bond length, not because the partner atom is more electronegative—this made alkali metal electronegativities come out inverted relative to chemical intuition [s:009][s:011].
- **What Changed:** The authors replaced the additive ionic term with a multiplicative enhancement factor: the ionic contribution is divided by the covalent contribution, making the electronegativity difference dimensionless and bond-length-independent [s:011][s:012].
- **What Moved:** RMSD for atomization energies dropped from 1.21 eV/atom (Pauling) to 0.17 eV/atom; for exchange reactions from 5.1 eV to 0.9 eV; and all metals now correctly fall below boron and hydrogen in electronegativity [s:020][s:023][s:014].
- **One-Sentence Insight:** The ionic stabilization of a bond scales with the covalent bond energy, so the correct measure of electronegativity difference is the *ratio* of ionic to covalent contributions, not their absolute difference [s:019].
- **The Trick:** Divide the ionic part of bond dissociation energy by the covalent part (geometric mean of homonuclear bond energies), take the square root, and you get a dimensionless electronegativity difference that works across all 118 elements [s:012].
- **Counterfactual:** Had the authors kept the additive form, Pauling's inverted alkali-metal ordering and the eV^(1/2) dimensional oddity would have persisted, and predictions for reaction enthalpies would remain off by factors of 5–6 [s:009][s:023].

## 1. What Was the Problem?

Electronegativity, the tendency of an atom to attract electron density in a bond, is one of chemistry's most fundamental concepts, yet its most widely used quantitative scale—Pauling's—produces physically nonsensical values for many elements [s:002][s:005]. Pauling defined electronegativity in 1932 by assuming that extra stabilization of a heteronuclear bond beyond the covalent average is an additive ionic contribution measured in eV, giving electronegativities with strange units of eV^(1/2) [s:004][s:005]. This leads to concrete failures: metals like Ru, Rh, Pd, Os, Ir, Pt, Au, W, and Mo end up with higher electronegativities than boron and hydrogen, implying impossible negative charges on metal atoms in their borides and hydrides [s:005][s:018]. The alkali metals are even worse—applying Pauling's formula to their highly ionic fluorides gives X(Li) = 1.85, X(Na) = 1.96, X(K) = 1.99, X(Rb) = 2.00, X(Cs) = 1.93, which is the reverse of the accepted order and contradicts all chemical experience [s:009]. The problem is not the concept but the mathematical form of the definition.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Pauling's formula (1) assumes ionic stabilization is an absolute additive energy term: the extra bond energy beyond the covalent average equals (χ_A − χ_B)² in eV [s:004]. This breaks down because shorter bonds inherently have larger ionic contributions regardless of which atoms are involved—the Li–F bond is shorter than Cs–F, so its ionic stabilization (4.621 eV) is larger than Cs–F's (4.288 eV) purely from electrostatics of the shorter distance, not because Li is more electronegative than Cs [s:010][s:011]. The covalent part is also larger in LiF (1.380 eV) than CsF (1.039 eV), so the *ratio* of ionic to covalent is actually smaller for LiF, correctly indicating Li is less electronegative than Cs [s:010][s:011]. Spectroscopic alternatives like Mulliken's scale (average of ionization potential and electron affinity) have meaningful units of eV but suffer from poorly known electron affinities for many elements [s:006]. Allen's scale (average valence electron energy) has ambiguity about which electrons count as valence for d- and f-block elements [s:007]. No existing scale simultaneously gave correct periodic trends, dimensionless values, and predictive thermochemical power.

## 3. What Solution Worked

The authors reformulated the definition by making the ionic contribution a *multiplicative* factor rather than an additive one [s:011]. Their formula (2) defines the square of the electronegativity difference as the ratio of ionic to covalent bond energy: (χ_A − χ_B)² = Δ_ionic / Δ_covalent, where Δ_covalent is modeled as the arithmetic mean of homonuclear dissociation energies [s:012]. This makes electronegativities dimensionless numbers—no more strange eV^(1/2) units [s:012][s:014]. Applied to experimental dissociation energies of all 118 elements, the scale recovers correct periodic trends: all metals fall below boron and hydrogen, alkali metals are correctly ordered (Li < Na < K < Rb < Cs), and oganesson is predicted to be a reactive metal with electronegativity 2.59, similar to Pb (2.62) [s:014][s:015]. The scale also improves prediction of bond ionicity (RMSD 9.5% vs Pauling's 9.8% for dipole moments), metal/non-metal separation, atomization energies (0.17 eV/atom RMSD vs 1.21 for Pauling), and reaction enthalpies (0.9 eV RMSD vs 5.1 for Pauling) [s:017][s:020][s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify the flaw in Pauling's additive form:** For alkali fluorides, the ionic stabilization energy is largest for LiF (4.621 eV) not because Li is most electronegative, but because the Li–F bond is shortest—shorter bonds amplify ionic contributions geometrically [s:010][s:011].
2. **Recognize the covalent part also scales with bond length:** LiF has covalent energy 1.380 eV vs CsF's 1.039 eV, so the *ratio* ionic/covalent correctly orders the alkali metals [s:010][s:011].
3. **Adopt the multiplicative formula:** Define (χ_A − χ_B)² = Δ_ionic / Δ_covalent, where Δ_covalent = arithmetic mean of D(A–A) and D(B–B) [s:012].
4. **Extract electronegativities self-consistently:** Use experimental dissociation energies and homonuclear bond energies to solve for individual element values, averaging over multiple measurements where available [s:014].
5. **Validate across the periodic table:** All 118 elements show correct trends—metals below non-metals, correct group ordering, relativistic effects captured for superheavy elements like oganesson [s:014][s:015].
6. **Test predictive power on thermochemistry:** Atomization energies of molecules like ethanol (34.67 eV predicted vs 33.94 eV experimental, 2% error) and reaction enthalpies of 25 exchange reactions (0.9 eV RMSD) dramatically outperform Pauling's scale [s:021][s:023][s:024].
7. **Improve ionicity prediction:** Using the squared electronegativity difference as the exponent in the ionicity formula with recalibrated k = 0.67 gives RMSD 9.5% for dipole moments and 25.0% for Bader charges, beating Pauling's k = 0.25 (9.8% and 30.1% respectively) [s:017].

## 5. Concrete Walkthrough / Core Equation

Let's verify the core formula using the LiF data from Table 1. The formula states that (χ_Li − χ_F)² = Δ_ionic / Δ_covalent, where Δ_covalent = arithmetic mean of D(Li–Li) and D(F–F) homonuclear bond energies, and Δ_ionic = D(Li–F) − Δ_covalent [s:012]. From the paper's data: D(Li–F) = 6.001 eV, covalent part = 1.380 eV, so ionic part = 4.621 eV [s:010]. The covalent part equals (D(Li–Li) + D(F–F))/2 = 1.380 eV. We can verify the ratio and extract the electronegativity difference. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Data from Table 1 [s:010]
D_LiF = 6.001       # dissociation energy of Li-F, eV
D_cov_LiF = 1.380   # covalent part, eV
D_ion_LiF = 4.621   # ionic part, eV

# Verify: ionic + covalent = total
assert np.isclose(D_cov_LiF + D_ion_LiF, D_LiF, atol=0.001), "Energy balance"

# Core formula: (chi_A - chi_B)^2 = ionic / covalent
chi_diff_sq = D_ion_LiF / D_cov_LiF  # = 4.621 / 1.380
chi_diff = np.sqrt(chi_diff_sq)

# The covalent part is arithmetic mean of homonuclear bonds:
# D_cov = (D(Li-Li) + D(F-F)) / 2 = 1.380
# So D(Li-Li) + D(F-F) = 2.760 eV
D_homonuclear_sum = 2 * D_cov_LiF
assert np.isclose(D_homonuclear_sum, 2.760, atol=0.001)

# chi_diff should be sqrt(4.621/1.380) ≈ 1.832
assert np.isclose(chi_diff, np.sqrt(4.621 / 1.380), atol=0.001)
assert chi_diff_sq > 3.0  # large ratio confirms high ionicity of LiF
print(f"(chi_F - chi_Li)^2 = {chi_diff_sq:.4f}, |delta chi| = {chi_diff:.4f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The scale was validated against multiple independent benchmarks: atomization energies of simple molecules (RMSD 0.17 eV/atom vs 1.21 for Pauling), 25 exchange reaction enthalpies (RMSD 0.9 eV vs 5.1 for Pauling), and bond ionicity from dipole moments (RMSD 9.5% vs 9.8%) [s:020][s:023][s:017]. For ethanol, the predicted atomization energy is 34.67 eV vs experimental 33.94 eV (2% error), while Pauling gives 34.32 eV and Matcha's correction gives 33.64 eV [s:021]. For NaCl formation, the predicted reaction energy is −6.31 eV vs experimental −5.27 eV, far better than Pauling's −9.85 eV [s:022]. The scale correctly predicts bond polarity where Pauling fails—e.g., W is positive (+0.69) and B is negative (−0.69) in WB₂ per Bader charges, matching the new scale's ordering [s:018]. However, the correlation with work function (a solid-state property) is only 65%, worse than Pauling's 91%, because work function depends on crystal structure and surface orientation effects not captured by any atomic electronegativity [s:025]. The scale also has an uncertainty of ~0.2 in electronegativity values depending on which reference molecule is used (e.g., Na extracted from NaF gives 2.15, from NaCl 2.28, from NaBr 2.13, from NaI 1.94) [s:014].
