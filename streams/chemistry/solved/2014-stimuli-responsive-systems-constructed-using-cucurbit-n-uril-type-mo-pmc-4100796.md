---
schema_version: '2.1'
id: PMC-4100796
kind: solved_problem
title: Stimuli Responsive Systems Constructed Using Cucurbit[n]uril-Type Molecular Containers
year: 2014
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: ce02610e33ebd351b51c027f6e4a8f7a6a91ce11b6b4c06a4a7727463b77a6c3
one_sentence_insight: Ultra-high-affinity cucurbit[n]uril containers act as thermodynamic "fuels" whose
  picomolar-to-attomolar binding drives reversible reconfiguration of multicomponent supramolecular systems
  on demand.
the_trick: Exploit the enormous free energy of CB[n]–guest complex formation (up to Ka = 10^17 M^-1) to
  drive otherwise unfavorable conformational changes, guest swaps, or enzymatic regulation. Simply add
  a second CB[n] container that selectively sequesters a key guest, shifting the entire equilibrium landscape
  because the affinity ratio (KB/KA) provides a large negative ΔΔG sufficient to overcome pre-existing
  assembly stability.
counterfactual: Without CB[n]'s picomolar-to-attomolar affinity, the free energy available to drive conformational
  switching or competitive displacement would be insufficient to overcome the thermodynamic stability
  of pre-existing assemblies, rendering all stimuli-responsive control impossible.
enabling_conditions:
- CB[n] homologues (CB[6], CB[7], CB[8], CB[10]) with cavity-size-differentiated binding affinities spanning
  orders of magnitude
- Homologue-selective guest recognition enabling one container to outcompete another for a shared guest
- Large pKa shifts induced by encapsulation (e.g., ~2 units) enabling pH-triggered guest release
- Amphiphilic or bifunctional guest design allowing simultaneous engagement of a CB[n] cavity and a biological
  target
- Aqueous compatibility of both host and guest components for biologically relevant operation
problem_structure:
  objects: Multicomponent supramolecular assemblies in water composed of CB[n] macrocyclic hosts, cyclodextrins,
    and organic guest molecules (adamantane derivatives, azobenzenes, sulfonamides) that bind via hydrophobic
    inclusion, ion-dipole interactions, and hydrogen bonding.
  unknown: The equilibrium distribution of guest molecules among competing host containers as a function
    of stimulus concentration, pH, or enzymatic context—specifically, which host–guest complex forms under
    given conditions and how it reconfigures upon stimulus addition.
  constraints: Cavity-size complementarity between CB[n] homologues and guest dimensions; electrostatic
    compatibility (cationic guests with carbonyl-lipped portals); aqueous medium enforcing hydrophobic
    driving forces; stoichiometric 1:1 or 1:2 host–guest ratios dictated by cavity geometry.
  objective: Achieve predictable, reversible, stimulus-triggered reconfiguration of supramolecular architecture—maximizing
    the fraction of guest transferred to the thermodynamically favored host upon stimulus addition.
  regime: Dilute aqueous solution (micromolar to millimolar concentrations), room temperature, near-neutral
    to basic pH, where hydrophobic effects dominate and CB[n] binding constants span 10^5 to 10^17 M^-1.
  invariants: Total guest and host mass balance is conserved; CB[n] cavity volume and portal geometry
    are fixed for each homologue; the intrinsic binding affinity hierarchy between a given guest and each
    CB[n] homologue is thermodynamically fixed at a given temperature and ionic strength.
failed_attempts:
- approach: Hydrogen-bonded self-assembly in CDCl3 (Isaacs molecular clips 7–9)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These systems achieved high-fidelity self-sorting even in ten-component mixtures but
    operated exclusively in CDCl3 and produced static thermodynamic products with no mechanism for external
    stimulus-responsive switching, making reversible reconfiguration impossible.
  span: s:010
- approach: Lehn's oligobipyridine–Cu+ helicates and Sanders' transesterification macrocycles
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These systems demonstrated high-fidelity self-sorting but were limited to static thermodynamic
    products with no pathway for external control or reconfiguration upon stimulus addition.
  span: s:007
- approach: Cyclodextrin and simpler aqueous host–guest systems
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: In water, host–guest systems based on cyclodextrins or simpler containers had binding
    constants orders of magnitude too weak to drive conformational changes in included guests or to outcompete
    biological macromolecules for their targets, lacking the thermodynamic driving force needed for stimulus-responsive
    switching.
  span: s:015
operator_interface:
  requires:
  - A multicomponent equilibrium system with at least two binding partners of unequal affinity
  - A high-affinity sequestering agent whose binding constant exceeds that of the target complex by ≥10^3-fold
  - Aqueous-compatible recognition elements that self-sort without cross-reactivity
  produces:
  - Reversible, stimulus-triggered reconfiguration of multicomponent assemblies via competitive sequestration
  - Quantitative guest transfer driven by ΔΔG = −RT ln(K_B / K_A) with near-complete displacement when
    K_B / K_A ≫ 1
  - Orthogonal control channels (pH, competitive binding, enzymatic activity) on the same molecular scaffold
  conflicts_with:
  - Guest whose affinity to the sequestering agent is comparable to or weaker than the original host (K_B
    / K_A < 10^2)
  - Steric or electrostatic incompatibility between the sequestering agent and the ternary transition-state
    complex
  - Systems where the switching window (e.g., pKa shift) is too narrow for practical external control
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: competitive_sequestration_equilibrium_shift
  abstract_form: 'Introduce a high-affinity competitor into a multicomponent equilibrium to selectively
    sequester one component, exploiting a large binding-constant ratio (K_B / K_A ≫ 1) to drive a thermodynamically
    favorable reconfiguration of the entire system.

    '
  before_state: 'A multicomponent equilibrium in which components are bound in specific pairings governed
    by moderate-affinity interactions, with no external mechanism to selectively disrupt any single pairing.

    '
  obstacle: 'The existing binding interactions are thermodynamically stable enough that no mild external
    stimulus can selectively break one pairing without disrupting all, leaving the system static and unresponsive.

    '
  transformation: 'Add a third component (sequestering agent) that binds one member of an existing pair
    with an association constant orders of magnitude larger than the original partner, shifting the equilibrium
    so that the sequestered member is quantitatively transferred, thereby reconfiguring the remaining
    components'' binding states.

    '
  invariant_exploited: 'The logarithmic relationship between binding-constant ratio and free-energy difference
    (ΔΔG = −RT ln(K_B / K_A)): even a 10^4-fold affinity ratio yields ~26 kJ/mol of driving force, sufficient
    to overcome moderate binding energies and achieve near-quantitative displacement at equilibrium.

    '
  cost_paid: 'Requires synthesis and availability of a sequestering agent with sufficiently high and selective
    affinity; the sequestering agent is consumed stoichiometrically (not catalytic); the affinity gap
    must be large enough that the displacement is quantitative at practical concentrations, imposing a
    lower bound on K_B / K_A.

    '
  preconditions:
  - A pre-existing equilibrium with at least two binding partners of measurably different affinity
  - A sequestering agent whose affinity for the target component exceeds the original partner by ≥10^3-fold
    under the operating conditions
  - Mutual orthogonality of binding interactions (no cross-reactivity that would scramble the equilibrium)
  - Aqueous or compatible solvent medium in which all components remain soluble and self-sorted
  failure_modes:
  - Sequestering agent affinity is insufficient (K_B / K_A < 10^2), yielding only partial displacement
    and incomplete reconfiguration
  - Steric clash or electrostatic repulsion in the ternary transition-state complex prevents the sequestering
    agent from engaging the target component
  - The switching stimulus (e.g., pH window) is too narrow or imprecise for reliable external control
  - Competitive binding is non-selective, causing the sequestering agent to disrupt multiple equilibria
    simultaneously rather than one specific pairing
sources:
- id: PMC-4100796
  title: Stimuli Responsive Systems Constructed Using Cucurbit[n]uril-Type Molecular Containers
  url: https://doi.org/10.1021/ar500075g
solves:
- P-stimuli-responsive-systems-constructed-using-cucurbit-n-
uses:
- competitive-binding-equilibrium-shift
- host-guest-self-sorting-in-water
- pka-shift-via-encapsulation
breaks_obstacle:
- static-supramolecular-assembly-no-external-control
- insufficient-binding-affinity-in-aqueous-media
- irreversible-inhibition-of-biological-targets
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d1694e09dd81
  domain_engineer:
    role: eng-12
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 61.78
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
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

- **One-Sentence Insight:** Cucurbit[n]uril molecular containers achieve binding affinities up to $K_a = 10^{17}\ \text{M}^{-1}$ and exquisite selectivity ($\Delta\Delta G$) toward their guests in water, providing a massive thermodynamic driving force that can be exploited as a chemical stimulus to reconfigure multicomponent supramolecular systems on demand [s:003].
- **The Trick:** Exploit the enormous free energy of CB[n]–guest complex formation to drive otherwise unfavorable conformational changes, guest swaps, or enzymatic regulation—simply by adding a second CB[n] container that sequesters a key guest, thereby shifting the entire equilibrium landscape [s:003][s:031].
- **Counterfactual:** Without CB[n]'s picomolar-to-attomolar affinity (e.g., CB[7]·adamantaneammonium $K_a = 4.2 \times 10^{12}\ \text{M}^{-1}$), the free energy available to drive conformational switching or competitive displacement would be insufficient to overcome the thermodynamic stability of the pre-existing assemblies, rendering stimuli-responsive control impossible [s:003][s:041].

## 1. What Was the Problem?

Supramolecular chemistry in aqueous media faced a fundamental challenge: constructing multicomponent systems whose architecture could be reversibly reconfigured in response to external chemical stimuli [s:005]. Prior self-assembly work, such as Lehn's oligobipyridine–Cu⁺ helicates and Sanders' transesterification macrocycles, demonstrated high-fidelity self-sorting but was limited to static thermodynamic products with no mechanism for external control [s:007]. The Isaacs group's earlier molecular clips (7–9) showed that hydrogen-bonded systems could self-sort with high fidelity even in ten-component mixtures, but these operated in CDCl₃ and lacked any stimulus-responsive switching capability [s:010][s:011]. The core problem was therefore threefold: (1) achieving self-sorting in biologically relevant water rather than organic solvents, (2) identifying a recognition element with sufficiently high affinity and selectivity to serve as a controllable "switch," and (3) designing systems where the addition of a chemical stimulus could trigger predictable, reversible reconfiguration of the entire mixture [s:002][s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was thermodynamic: conventional supramolecular hosts lacked the binding affinity needed to serve as powerful chemical stimuli. Hydrogen-bonded assemblies in CDCl₃, while capable of self-sorting, produced systems that were static and non-responsive because no component could selectively sequester another to shift equilibria [s:011]. In water, host–guest systems based on cyclodextrins or simpler containers had binding constants orders of magnitude too weak to drive conformational changes in included guests or to outcompete biological macromolecules for their targets [s:015]. The key insight that unblocked progress was the discovery that CB[7] and CB[8] bind certain guests with affinities reaching $K_a = 10^{17}\ \text{M}^{-1}$—comparable to or exceeding protein–ligand complexes—and with dramatic selectivity between homologues (e.g., CB[8]·24 is >5000-fold weaker than CB[7]·24, while CB[8]·26 is >10⁷-fold tighter than CB[7]·26) [s:003][s:015]. This homologue-selective, ultra-high-affinity binding meant that adding a second CB[n] container could selectively strip a guest from one complex and form a new one, providing the free energy to drive otherwise inaccessible conformational or constitutional changes [s:017][s:021].

## 3. What Solution Worked

The solution was to use CB[n] containers as both structural recognition elements and thermodynamic "fuels" for stimulus-responsive reconfiguration [s:003]. The Isaacs group demonstrated this across multiple system types: (1) **Conformational control of included guests**—CB[10]·cone-32·19 forms upon adding adamantane derivative 19, and adding CB[7] to sequester 19 reverses the conformational change, enabling cyclic folding/unfolding of calixarene 32 [s:017]. (2) **pH-controlled guest swapping**—exploiting large pKa shifts within CB[n] complexes (e.g., CB[7]·37·H⁺ pKa = 5.55 vs. free 37·H⁺ pKa = 3.54), a four-component system of CB[6], β-CD, and two guests undergoes complete guest redistribution between pH 7 and pH 13 [s:021][s:023]. (3) **Enzymatic regulation**—CB[7] sequesters two-faced inhibitor 42a from bovine carbonic anhydrase's active site, turning catalysis back on [s:031]. (4) **Intracellular nanoparticle activation**—adamantaneammonium 24 strips CB[7] from gold nanoparticle surfaces, triggering cytotoxicity [s:033]. (5) **Drug solubilization and reversal agents**—acyclic CB[n]-type containers 45/46 enhance drug solubility 23-fold to 2750-fold and reverse neuromuscular blockade with 300-fold higher affinity than sugammadex [s:035][s:039].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Establish self-sorting in water:** Mix CB[6]·6ₙ, CB[8]·17·18, β-CD·19, and other host–guest pairs in one pot; ¹H NMR confirms the 12-component mixture is a superposition of individual complex spectra, proving social self-sorting works in H₂O [s:013].
2. **Quantify CB[n] affinity and selectivity:** Use ¹H NMR competition experiments referenced to absolute $K_a$ values from direct UV/vis titrations to map binding affinities; CB[7]·adamantaneammonium reaches $K_a = 4.2 \times 10^{12}\ \text{M}^{-1}$, while CB[8]·26 is >10⁷-fold tighter than CB[7]·26 [s:015].
3. **Exploit homologue selectivity as a stimulus:** Add CB[7] to a CB[10]·cone-32·19 complex; CB[7] sequesters guest 19 ($K_a = 3.2 \times 10^{8}\ \text{M}^{-1}$), providing free energy to reverse the conformation of 32 from 1,3-alt back to cone [s:017].
4. **Exploit pKa shifts for pH switching:** CB[7] binding raises the pKa of azobenzene 37 by ~2 units (e.g., 37·H⁺ pKa 3.54 → CB[7]·37·H⁺ pKa 5.55), enabling pH-triggered trans-to-cis isomerization and guest release [s:023].
5. **Outcompete biological targets:** Design two-faced inhibitor 42a with a benzenesulfonamide face (binds BCA Zn-cofactor, $K_a \approx 10^{7}\text{–}10^{8}\ \text{M}^{-1}$) and an adamantaneammonium face (binds CB[7], $K_a \sim 10^{12}\ \text{M}^{-1}$); CB[7] addition quantitatively strips 42a from BCA, restoring enzymatic activity [s:031].
6. **Trigger intracellular cargo release:** Decorate gold nanoparticles with hexanediammonium·CB[7] to cloak cytotoxicity; add adamantaneammonium 24 intracellularly to sequester CB[7], exposing naked nanoparticles and triggering endosomal release and cytotoxicity [s:033].

## 5. Concrete Walkthrough / Core Equation

The core thermodynamic principle is that a high-affinity host (CB[7]) can quantitatively sequester a guest from a lower-affinity complex, driving an equilibrium shift. Consider a simplified competitive binding scenario: Guest G is initially bound to Host A with association constant $K_A$, and we add Host B which binds G with a much larger constant $K_B$. The fraction of G transferred to Host B at equilibrium depends on the ratio $K_B / K_A$ and the concentration of Host B [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Model: G initially bound to A, then B competes for G
# K_A = 1e8 M^-1 (e.g., CB[7]·19 from s:017)
# K_B = 4.2e12 M^-1 (e.g., CB[7]·adamantaneammonium from s:003)
K_A = 1e8   # M^-1, lower-affinity host
K_B = 4.2e12  # M^-1, higher-affinity host (CB[7]·24)

# Concentration of competing host B added
B_total = 1e-6  # 1 µM excess CB[7]

# At equilibrium, fraction of G bound to B:
# f_B = K_B * [B_free] / (K_A * [A_free] + K_B * [B_free])
# Assuming [A_free] ≈ [A_total] (excess A) and [B_free] ≈ B_total (excess B):
A_free = 1e-6  # 1 µM free lower-affinity host
B_free = B_total

f_B = (K_B * B_free) / (K_A * A_free + K_B * B_free)

# With these values, f_B should be essentially 1.0 (>99.99%)
assert f_B > 0.9999, f"Expected near-quantitative transfer, got f_B = {f_B:.6f}"

# Verify: the free energy difference drives the transfer
# ΔΔG = -RT ln(K_B / K_A)
R, T = 8.314, 298.15  # J/(mol·K)
delta_delta_G = -R * T * np.log(K_B / K_A)  # in J/mol
# Should be large and negative (favorable)
assert delta_delta_G < -20000, f"Expected ΔΔG < -20 kJ/mol, got {delta_delta_G:.0f} J/mol"
print(f"Fraction G bound to B: {f_B:.6f}")
print(f"ΔΔG = {delta_delta_G/1000:.1f} kJ/mol")
```

The calculation confirms that with $K_B / K_A = 4.2 \times 10^{4}$, the free energy difference ($\Delta\Delta G \approx -26\ \text{kJ/mol}$) is more than sufficient to drive near-quantitative guest transfer, consistent with the experimental observation that CB[7] addition reverses conformational changes in CB[10] complexes [s:017][d:toy_check].

## 6. Verification & Where It Breaks

The system's performance was verified through ¹H NMR spectroscopy (monitoring species distribution in real time), UV/vis titrations (extracting pKa values and binding isotherms), ITC competition experiments (confirming absolute $K_a$ values), X-ray crystallography (confirming bound conformations), DOSY (confirming assembly stoichiometry), and ESI-MS (confirming complex masses) [s:015][s:023][s:029]. The CB[7]·adamantaneammonium $K_a = 4.2 \times 10^{12}\ \text{M}^{-1}$ was independently confirmed by Inoue, Kim, and Kaifer via ITC [s:015]. The system breaks down in specific ways: (1) Guest 42c with a hexylammonium face ($K_a \sim 10^{6}\ \text{M}^{-1}$ toward CB[7]) is NOT sequestered by CB[7], so enzymatic regulation fails for this variant [s:031]. (2) Cationic adamantane 24 is a poor stimulus for CB[10]·cone-32 conformational switching due to unfavorable electrostatic interactions in the ternary complex [s:017]. (3) Methyl substitution on guests dramatically destabilizes CB[7] complexes due to steric clash between the convex guest surface and concave host cavity, limiting the range of activatable guests [s:015]. (4) The pKa-responsive system requires precise pH control—the switching window is narrow and depends on the magnitude of the pKa shift induced by encapsulation [s:023].
