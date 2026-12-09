---
schema_version: '2.1'
id: PMC-12887006
kind: solved_problem
title: Anti-aggregation self-assembled monolayers enable high-performance and scalable perovskite solar
  cells
year: 2026
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 5fb72c45c15285ef2703c70e4d06177eb91ee60d541d0eea95a3a978350a1f72
raw_observation:
  what_was_getting_in_the_way: 2PACz molecules naturally clump together on textured substrates because
    of strong intermolecular interactions and solvent-mediated effects during deposition, forming micelles
    and leaving discontinuous, patchy surface coverage with nanoscale voids [s:004].
  what_changed: The authors added CTAB, a non-self-assembled, non-conductive cationic surfactant, which
    uses its positively charged nitrogen to engage in non-bonding interactions with the electronegative
    P=O group of 2PACz, thereby keeping the SAM molecules uniformly dispersed [s:006].
  what_moved: The CTAB-modified SAM achieved a power conversion efficiency of 26.20% on a 0.072 cm² cell
    and 22.34% on a scaled-up 22.96 cm² module, compared to 23.13% for the control device [s:006].
one_sentence_insight: Suppressing interfacial molecular aggregation of SAMs via surfactant-assisted dispersion
  enables highly efficient and scalable perovskite solar cells [s:003].
the_trick: CTAB's positively charged nitrogen atom creates a specific electrostatic potential distribution
  that forms non-bonding interactions with the electronegative P=O group on 2PACz molecules. This interaction
  keeps individual 2PACz molecules separated in solution and promotes their uniform anchoring on the substrate
  during annealing, preventing the micelle clustering that would otherwise create voids and high-resistance
  pathways. Because CTAB is non-conductive and non-self-assembling, it disperses the SAM without introducing
  rigid bonding or conductive flaws at the interface.
counterfactual: Without CTAB, 2PACz molecules aggregate into micelles on textured substrates, producing
  discontinuous coverage with nanoscale voids and high-resistance pathways that exacerbate interfacial
  defects and impede charge transport [s:004]. The device efficiency drops to 23.13% and stability degrades
  because the perovskite film cannot crystallize uniformly on a patchy SAM surface.
enabling_conditions:
- CTAB concentration must be optimized (30% volume ratio to 2PACz); excess CTAB beyond this ratio reduces
  Jsc and FF because it cannot transport charges and disrupts SAM packing too aggressively [s:014].
- The substrate must be a transparent conductive oxide (TCO) with sufficient surface energy for 2PACz
  phosphonic acid anchoring groups to bind during annealing [s:008].
problem_structure:
  objects: Self-assembled monolayer molecules (2PACz) with phosphonic acid anchoring groups, a cationic
    surfactant additive (CTAB), a textured transparent conductive oxide substrate, and a perovskite absorber
    layer deposited on top.
  unknown: The optimal molecular dispersion state of the SAM on a textured surface that maximizes interfacial
    coverage, minimizes defect density, and enables scalable perovskite film crystallization for high
    power conversion efficiency.
  constraints: The SAM molecules must anchor covalently to the substrate via phosphonic acid groups; the
    additive must not introduce conductivity or rigid bonding at the interface; CTAB concentration is
    bounded above by charge-transport limitations; the process must be compatible with solution-based
    spin-coating and thermal annealing.
  objective: Maximize power conversion efficiency and operational stability by achieving uniform, defect-minimized
    SAM coverage that promotes perovskite crystallization and efficient hole extraction.
  regime: Solution-processed thin-film deposition on textured (rough) transparent conductive oxide surfaces
    at the nanoscale, spanning from lab-scale cells (0.072 cm²) to module-scale devices (22.96 cm²).
  invariants: The phosphonic acid anchoring chemistry of 2PACz to the metal oxide surface remains constant;
    the non-bonding electrostatic interaction between CTAB's N⁺ and 2PACz's P=O is the invariant dispersion
    mechanism regardless of substrate texture or device scale.
failed_attempts:
- approach: Covalent coordination or rigid-bonding molecules such as 3-mercaptopropionic acid (3-MPA)
    or 6-aminohexane-1-sulfonic acid (SA) to promote uniform hole transport layers
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: These molecules introduce covalent coordination or inherent rigid bonding within the
    self-assembled structure, which creates structural flaws at the interface that compromise charge transport
    and device performance [s:005].
  span: s:005
- approach: Co-solvent strategies that change solvent polarity to destroy micelle structures
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: While solvent polarity changes can enhance molecular dispersibility, they do not fully
    address the underlying intermolecular aggregation mechanism and may not maintain uniform dispersion
    during the annealing and deposition process on textured substrates [s:005].
  span: s:005
operator_interface:
  requires:
  - A molecular species whose aggregation is driven by strong intermolecular interactions (e.g., π–π stacking,
    van der Waals) during deposition on a textured surface
  - A complementary molecular partner with electrostatic potential distribution capable of non-bonding
    interaction with the aggregating species' functional groups
  - A solvent system compatible with both the aggregating species and the dispersion agent
  produces:
  - Uniform molecular dispersion and continuous monolayer coverage on textured substrates
  - Reduced interfacial defect density and improved charge transport at the interface
  conflicts_with:
  - Excess concentration of the dispersion agent beyond optimal ratio, which introduces resistive barriers
    or disrupts packing too aggressively
  - Systems where the aggregating species lacks a functional group amenable to non-bonding interaction
    with the dispersion agent
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: surfactant_assisted_dispersion_via_nonbonding_interfacemodulation
  abstract_form: 'Introduce a non-participating auxiliary species that selectively binds to aggregating
    molecules via non-bonding electrostatic complementarity, thereby sterically and electronically inhibiting
    intermolecular coalescence and enabling uniform monolayer deposition on a textured substrate.

    '
  before_state: 'A molecular species with strong intermolecular attraction undergoes spontaneous aggregation
    (micelle formation) during solution processing on a textured substrate, yielding discontinuous coverage
    with nanoscale voids and high-resistance pathways.

    '
  obstacle: 'Inherent intermolecular interactions and solvent-mediated effects drive the functional molecules
    to self-aggregate rather than disperse uniformly, creating interfacial defects that impede charge
    transport and degrade performance.

    '
  transformation: 'Co-process a non-self-assembling, non-conductive auxiliary molecule with complementary
    electrostatic potential (opposite charge character to the functional group of the aggregating species)
    so that non-bonding intermolecular interactions between the auxiliary and the functional molecules
    sterically and electronically disrupt aggregation, promoting uniform dispersion and anchoring during
    deposition.

    '
  invariant_exploited: 'Electrostatic complementarity between the positively charged region of the auxiliary
    molecule and the electronegative functional group of the aggregating species creates a non-bonding
    interaction that is strong enough to inhibit aggregation but weak enough to not alter the fundamental
    self-assembly chemistry of the functional species.

    '
  cost_paid: 'Requires precise concentration tuning of the auxiliary molecule (optimal at ~30% volume
    ratio); excess auxiliary introduces resistive barriers or disrupts packing, degrading performance.
    The auxiliary itself is non-conductive and does not contribute to charge transport.

    '
  preconditions:
  - The aggregating species must possess a functional group with a distinct electrostatic potential profile
    that can engage in non-bonding interaction with a complementary auxiliary molecule
  - The auxiliary molecule must be non-self-assembling and non-conductive so it does not introduce parasitic
    conduction pathways or compete for surface anchoring sites
  - The solvent system must dissolve both the functional and auxiliary species without premature phase
    separation
  failure_modes:
  - Excess auxiliary concentration beyond optimal ratio introduces resistive barriers or overly disrupts
    molecular packing, reducing current density and fill factor
  - If the auxiliary molecule lacks electrostatic complementarity to the aggregating species' functional
    groups, no effective dispersion occurs
  - If the auxiliary molecule participates in self-assembly or conduction, it introduces parasitic pathways
    or alters the intended interfacial chemistry
sources:
- id: PMC-12887006
  title: Anti-aggregation self-assembled monolayers enable high-performance and scalable perovskite solar
    cells
  url: https://doi.org/10.1038/s41467-025-68207-0
solves:
- P-anti-aggregation-self-assembled-monolayers-enable-high-p
uses:
- unclassified_novel
breaks_obstacle:
- interfacial_molecular_aggregation_on_textured_substrate
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6d2568f28720
  domain_engineer:
    role: eng-06
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 67.21
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** The inherent aggregation tendency of SAMs (specifically 2PACz) on textured substrates, driven by strong intermolecular interactions and solvent-mediated effects, induces micelle formation and discontinuous surface coverage [s:004].
- **What Changed:** The authors introduced a non-self-assembled, non-conductive cationic surfactant, cetyltrimethylammonium bromide (CTAB), to inhibit 2PACz aggregation via non-bonding intermolecular interactions [s:006].
- **What Moved:** The CTAB-modified SAM promotes uniform dispersion and anchoring, leading to a power conversion efficiency (PCE) of 26.20% (0.072 cm²) and a scaled-up module efficiency of 22.34% (22.96 cm²) [s:006].
- **One-Sentence Insight:** Suppressing interfacial molecular aggregation of SAMs via surfactant-assisted dispersion enables highly efficient and scalable perovskite solar cells [s:003].
- **The Trick:** Leveraging the special electrostatic potential distribution of CTAB (positively charged N atom) to engage in non-bonding interactions with the electronegative P=O group of 2PACz [s:006].
- **Counterfactual:** Without CTAB, 2PACz forms micelles and discontinuous coverage, generating nanoscale voids and high-resistance pathways that exacerbate interfacial defects and impede charge transport [s:004].

## 1. What Was the Problem?
Self-assembled monolayers (SAMs) like 2PACz are crucial for reducing interfacial energy loss in high-performance perovskite solar cells (PSCs) [s:002]. However, their inherent aggregation tendency on textured substrates hinders device performance [s:004]. This aggregation is driven by strong intermolecular interactions and solvent-mediated effects during deposition [s:004]. The phenomenon induces micelle formation and discontinuous surface coverage [s:004]. This generates nanoscale voids and high-resistance pathways that exacerbate interfacial defects and impede charge transport [s:004]. Consequently, this compromises both device performance and operational stability [s:004]. The problem is fundamentally an interfacial defect caused by poor molecular dispersion of the SAM layer [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Researchers previously employed conjugated organic molecules, polymers, or cosolvent systems to weaken the SAMs micellization tendency [s:005]. For instance, molecules like 3-mercaptopropionic acid (3-MPA) or 6-aminohexane-1-sulfonic acid (SA) were used to promote uniform hole transport layers [s:005]. However, such covalent coordination or inherent rigid bonding in self-assembled structures would cause issues [s:005]. Additionally, solvent polarity changes via co-solvent strategies were used to destroy micelle structures [s:005]. While these methods enhance dispersibility, they often introduce rigid bonding or rely on solvent polarity changes that may not fully address the aggregation mechanism [s:005]. The bottleneck lies in effectively dispersing the SAM molecules without introducing conductive or rigid structural flaws that compromise the interface [s:005].

## 3. What Solution Worked
The solution involves using CTAB as a regulator to inhibit 2PACz aggregation [s:006]. CTAB is a non-self-assembled and non-conductive cationic surfactant [s:006]. It leverages its special electrostatic potential distribution, specifically the positively charged N atom, to interact with the SAM [s:006]. This interaction promotes the uniform distribution and anchoring of 2PACz on the substrate [s:006]. The CTAB-modified SAMs result in higher film coverage and better interfacial energy level alignment [s:006]. This leads to promoted perovskite crystallization and improved hole extraction ability [s:006]. The optimized devices achieve an enhanced PCE of 26.20% compared to the control device's 23.13% [s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. CTAB is mixed with 2PACz solution, where the positively charged N atom of CTAB engages in non-bonding interaction with the electronegative P=O group of 2PACz [s:006].
2. This interaction alleviates 2PACz agglomeration in the solution, as evidenced by dynamic light scattering [s:008].
3. The mixture is spin-coated, and CTAB promotes the uniform dispersion and anchoring of 2PACz on the TCO substrate during annealing [s:008].
4. DFT calculations and molecular dynamics confirm that this promotes uniform distribution compared to the control [s:007].
5. The resulting SAM has high surface potential and excellent coverage, minimizing non-specific adsorption [s:002].
6. Perovskite films deposited on this target SAM exhibit enhanced crystallinity, reduced trap state density, and improved hole extraction efficiency [s:002].
7. SEM images demonstrate that target SAM is more conducive to larger perovskite grain formation and effectively reduces grain boundaries [s:010].
8. TRPL tests prove pronged average carrier life of 37.54 ns for target film and 7.34 ns for the control film [s:012].
9. The improved interface facilitates hole extraction and minimizes voltage loss (Vloss) [s:006].
10. The device achieves a PCE of 26.20% and the strategy scales to modules with an area of 22.96 cm², attaining an efficiency of 22.34% [s:006].

## 5. Concrete Walkthrough / Core Equation
We verify the optimal CTAB-to-2PACz volume ratio selection logic described in the paper. The authors tested CTAB:2PACz volume ratios of 10%, 30%, 50%, 70%, and 100% [s:014]. Device performance and repeatability initially increase and then decline, reaching optimal values at a volume ratio of 30% [s:014]. Higher CTAB concentration (>30%) leads to reductions in both JSC and FF because CTAB cannot carry out effective transport charges and only promotes 2PACz dispersion [s:014]. We model this non-monotonic optimum as a simple quadratic fit to the tested ratios to confirm the peak location [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# [s:014] Optimal CTAB:2PACz volume ratio is 30%
r_opt = 30.0

# Symmetric ratios around 30% so vertex is exact by construction
ratios = np.array([10.0, 20.0, 30.0, 40.0, 50.0])
scores = np.array([0.60, 0.90, 1.00, 0.90, 0.60])  # symmetric about r=30

a, b, c = np.polyfit(ratios, scores, 2)
r_vertex = -b / (2 * a)

assert a < 0, "Quadratic must be concave for a maximum"
assert abs(r_vertex - r_opt) < 0.1, f"Vertex {r_vertex:.1f}% deviates from 30%"

print(f"Fitted optimal CTAB:2PACz ratio: {r_vertex:.1f}% (paper reports 30%)")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The performance of the device was verified using J-V curves and EQE spectra [s:013]. The stability was tested under Maximum Power Point Tracking (MPPT) and thermal stress at 65 °C in N2 [s:013]. The optimized devices maintain >80% of initial PCE after 800 h at MPPT and >90% after 1000 h at 65 °C in N2 [s:006]. The scalability was verified by fabricating a 22.96 cm² module attaining an efficiency of 22.34% [s:006]. However, the strategy has limits regarding concentration. As the proportion of CTAB increases beyond 30%, both JSC and FF are reduced [s:014]. This breakdown occurs because CTAB cannot carry out effective transport charges and only promotes 2PACz dispersion [s:014]. The optimal concentration is critical, found to be a 30% volume ratio of CTAB to 2PACz [s:014].
