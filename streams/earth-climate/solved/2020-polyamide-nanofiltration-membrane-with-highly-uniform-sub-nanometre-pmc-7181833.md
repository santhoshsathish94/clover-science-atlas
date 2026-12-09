---
schema_version: '2.1'
id: PMC-7181833
kind: solved_problem
title: Polyamide nanofiltration membrane with highly uniform sub-nanometre pores for
  sub-1 Å precision separation
year: 2020
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 6b3ad61e3b29fd07e7288b04dbfeaec4d9ad7023c4744b0ae2b0c9e50206b637
one_sentence_insight: A self-assembled anionic surfactant network at the water-oil
  interface homogenizes amine monomer transport during interfacial polymerization,
  producing polyamide membranes with sub-nanometre uniform pores that separate ions
  differing by less than one Angstrom.
the_trick: Adding SDS to the aqueous amine solution creates a dynamic, negatively
  charged network at the water/hexane interface that electrostatically attracts positively
  charged PIP molecules and lowers the Gibbs free energy barrier for their trans-interface
  diffusion. This dual effect—accelerating transport and homogenizing the diffusive
  flux spatially—yields a spatially uniform polymerization rate, which translates
  directly into a narrow pore size distribution in the resulting polyamide active
  layer.
counterfactual: Without SDS regulation, conventional interfacial polymerization produces
  a spatially heterogeneous pore size distribution because amine diffusion across
  the interface is slow, uneven, and rate-limiting. Ions with nearly identical hydrated
  radii (e.g., Li⁺ at 2.4 Å and Ba²⁺ at 2.9 Å) show virtually indistinguishable rejection
  rates (19% vs. 17%), making sub-Angstrom precision separation impossible.
enabling_conditions:
- SDS concentration must remain below its critical micelle concentration to prevent
  micelle formation and SDS integration into the polymer network
- The surfactant must be anionic (negatively charged) to electrostatically attract
  positively charged piperazine molecules; cationic or zwitterionic surfactants do
  not work
- The amine monomer (PIP) must be only weakly partitioned into the organic phase so
  that trans-interface diffusion is genuinely rate-limiting
- The organic solvent (hexane) must permit fast reaction between the amine and acyl
  chloride once they meet at the interface
problem_structure:
  objects: A thin-film-composite polyamide selective layer formed at a liquid-liquid
    interface via interfacial polymerization, characterized by a distribution of free-volume
    pore sizes; amine monomers (PIP) diffusing across a water/hexane interface; an
    interfacial surfactant assembly (SDS network) modulating the diffusion energy
    landscape.
  unknown: The pore size distribution function of the polyamide active layer, specifically
    its width (homogeneity) and mean radius, which together determine whether two
    solutes whose hydrated radii differ by less than 1 Å can be resolved by size-exclusion
    rejection.
  constraints: PIP partitions only weakly from water into hexane, making trans-interface
    diffusion the rate-limiting step. The reaction between PIP and TMC in hexane is
    fast relative to diffusion. SDS must stay below CMC to avoid bulk micellization.
    The surfactant charge must be anionic to attract cationic PIP. The PA layer thickness
    is constrained to roughly 30–40 nm.
  objective: Maximize the rejection difference between two solutes whose hydrated
    radii differ by less than 1 Å, achieving a step-wise transition from low to near-perfect
    rejection over a solute size window smaller than 0.5 Å (sub-1 Å precision selectivity).
  regime: Sub-nanometre pore regime in pressure-driven nanofiltration; solute hydrated
    radii in the 2–5 Å range; thin-film composite polyamide layers of 30–40 nm thickness;
    interfacial polymerization at a planar water/hexane boundary.
  invariants: The Schotten-Baumann reaction stoichiometry between amine and acyl chloride
    is fixed. The crosslinking degree of the PA network (76% conventional, 81% SARIP)
    is an intrinsic structural property. The SDS areal density at the interface (~1.1
    nm⁻²) is set by its surface excess concentration. The fundamental rate-limiting
    step (trans-interface amine diffusion) is invariant unless the energy barrier
    is modified.
failed_attempts:
- approach: Conventional interfacial polymerization without interfacial regulation
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Uncontrolled and spatially non-uniform diffusion of PIP across the
    water/organic interface produces a polyamide layer with multiscale heterogeneity
    and a wide pore size distribution, so solutes of nearly identical size experience
    nearly identical rejection with no sharp sieving transition.
  span: s:005
- approach: Increasing PIP concentration to accelerate polymerization kinetics
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Higher PIP concentration increases crosslinking density and reduces
    the molecular weight cut-off, but it does not narrow the pore size distribution
    or improve the ability to differentiate monovalent from divalent ions because
    the fundamental heterogeneity of the diffusion-limited polymerization process
    remains unchanged.
  span: s:021
- approach: Adding surfactants solely to promote support wetting or water/oil interface
    spreading
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior surfactant use targeted macroscopic wetting and spreading rather
    than regulating the molecular-scale trans-interface diffusion of amine monomers,
    so the pore size heterogeneity of the polyamide layer was never addressed and
    sub-Angstrom selectivity was never achieved.
  span: s:010
operator_interface:
  requires:
  - A rate-limiting transport step whose bottleneck is a high free-energy barrier
    for a reactant crossing a phase boundary
  - A mediator species that self-assembles into a dynamic interfacial network with
    selective electrostatic or chemical affinity for the rate-limiting reactant
  - The mediator concentration must remain below its self-assembly saturation threshold
    (e.g., CMC) to avoid bulk-phase integration
  - The downstream reaction at the interface must be fast relative to the transport
    step so that homogenized flux translates into uniform product distribution
  produces:
  - Spatially uniform product distribution with narrow size or property dispersion
  - Sharp threshold-like transition in selectivity over a sub-unit-width input parameter
    range
  - Reduced variance in local reaction rate across the interface
  conflicts_with:
  - Mediator concentration exceeding self-assembly saturation threshold causes bulk
    integration and loss of interfacial regulation
  - Absence of selective affinity between mediator and rate-limiting reactant (e.g.,
    wrong charge sign) eliminates the transport-homogenization mechanism
  - Systems where the reaction step (not transport) is rate-limiting, since homogenizing
    an already-fast step does not improve uniformity
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Introduce a self-assembled interfacial mediator network that selectively
    lowers the free-energy barrier for a rate-limiting reactant''s phase-boundary
    crossing, thereby homogenizing the spatial flux profile and converting a heterogeneous
    stochastic process into a spatially uniform one.

    '
  before_state: 'A reactant must cross a phase boundary to reach a fast reaction zone,
    but its partition coefficient is low, producing a high free-energy barrier, slow
    and spatially heterogeneous flux, and a resulting product with broad, non-uniform
    property distribution.

    '
  obstacle: 'The rate-limiting transport step has a high and spatially variable free-energy
    barrier, causing stochastic fluctuations in local reactant supply that compound
    into macroscopic heterogeneity in the product''s structural or functional properties.

    '
  transformation: 'A mediator species self-assembles into a dynamic network at the
    phase boundary. The network''s selective affinity (electrostatic, chemical) for
    the rate-limiting reactant creates a lower-energy transport pathway along the
    mediator, reducing the free-energy barrier and simultaneously homogenizing the
    spatial distribution of the diffusive flux. The fast downstream reaction then
    converts this uniform flux into a uniform product.

    '
  invariant_exploited: 'The free-energy landscape of the rate-limiting transport step
    is the sole determinant of both the mean rate and the spatial variance of the
    flux; lowering the barrier uniformly across the interface reduces both simultaneously,
    exploiting the coupling between mean-field energetics and fluctuation homogeneity.

    '
  cost_paid: 'Requires identification and precise concentration control of a mediator
    species with selective affinity; the mediator must remain below its self-assembly
    saturation threshold to avoid parasitic bulk-phase incorporation; the mechanism
    is specific to systems where transport (not reaction) is rate-limiting.

    '
  preconditions:
  - A phase-boundary transport step with a high free-energy barrier that is rate-limiting
    relative to the downstream reaction
  - A mediator species capable of forming a self-assembled dynamic network at the
    interface with selective affinity for the rate-limiting reactant
  - Mediator concentration strictly below the self-assembly saturation threshold
  - Downstream reaction kinetics fast enough that homogenized flux translates into
    uniform product
  failure_modes:
  - Mediator concentration exceeds saturation threshold, causing bulk-phase integration
    that reverses the homogenization benefit
  - Mediator lacks selective affinity for the rate-limiting reactant (e.g., wrong
    charge sign), yielding no barrier reduction
  - The reaction step rather than transport is rate-limiting, making flux homogenization
    irrelevant to product uniformity
  - Mediator network is too rigid or disordered to provide a uniform lowered-energy
    pathway
sources:
- id: PMC-7181833
  title: Polyamide nanofiltration membrane with highly uniform sub-nanometre pores
    for sub-1 Å precision separation
  url: https://doi.org/10.1038/s41467-020-15771-2
solves:
- P-polyamide-nanofiltration-membrane-with-highly-uniform-su
uses:
- interfacial-electrostatic-attraction-mediated-transport
- free-energy-barrier-lowering-for-diffusion-homogenization
- self-assembled-dynamic-network-as-flux-regulator
breaks_obstacle:
- heterogeneous-diffusion-flux-causing-nonuniform-product-distribution
- rate-limiting-trans-interface-transport-of-reactant
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: db0a67b22061
  domain_engineer:
    role: eng-07
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 56.81
  clarity_editor:
    role: eng-08
    exec_on: eng-17
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Adding a self-assembled anionic surfactant network (SDS) at the water/hexane interface during interfacial polymerization regulates amine monomer transport, producing polyamide membranes with highly uniform sub-nanometre pores that achieve sub-1 Å precision separation [s:002].
- **The Trick:** The SDS network accelerates and homogenizes the rate-limiting trans-interface diffusion of PIP by reducing the Gibbs free energy barrier, yielding spatially uniform polymerization and a narrow pore size distribution [s:017][s:020].
- **Counterfactual:** Without SDS regulation, conventional IP produces a heterogeneous pore size distribution where solutes of similar size (e.g., Li⁺ at 2.4 Å and Ba²⁺ at 2.9 Å) show nearly identical rejection (19% vs. 17%), making precise separation impossible [s:012].

## 1. What Was the Problem?
Separating molecules or ions with sub-Angstrom scale precision is technically challenging but transformative for energy, water, chemical, and pharmaceutical industries [s:004]. Membranes capable of such precise separation require highly uniform pore sizes to obtain precise molecular sieving and solute differentiation [s:004]. While approaches such as stacking 2D nanomaterials or integrating aligned synthetic or biological channels have been attempted, no study had reported sub-Angstrom precision for separating sub-nanometer sized solutes in membrane filtration under applied pressure and crossflow [s:004]. Nanofiltration based on thin-film-composite polyamide membranes is a mature and energy-efficient technology, but the selective layer formed by interfacial polymerization has multiscale heterogeneity and non-uniform pore sizes [s:005]. Achieving precise separation of ions and small molecules using PA membranes requires enhancing pore size homogeneity, which entails a paradigm shift in how the polymerization process is controlled [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
In conventional interfacial polymerization, amine monomers in aqueous solution diffuse into an organic solvent phase where they vigorously react with acyl chlorides at the water/organic interface via a Schotten-Baumann reaction [s:005]. The uncontrolled diffusion and fast polymerization form a polyamide layer with multiscale heterogeneity and non-uniform pore sizes [s:005]. The trans-interface diffusion of PIP is the rate-limiting step because PIP only weakly partitions from water into hexane, whereas the reaction between PIP and TMC in hexane is fast [s:017]. This uncontrolled, heterogeneous diffusion leads to spatially non-uniform polymerization, producing a PA active layer with a wide range of pore sizes [s:010][s:011]. While surfactants had been explored in previous studies, they were added only to promote wetting of the support layer or spreading of the water/oil interface; the achievement of sub-1 Å level precision of solute-solute separation via surfactant addition had not been reported before [s:010]. Increasing IP kinetics alone (e.g., higher PIP concentration) can increase crosslinking and reduce MWCO but cannot result in more uniform pore size or precise differentiation of monovalent and divalent ions [s:021].

## 3. What Solution Worked
The authors developed surfactant-assembly regulated interfacial polymerization (SARIP), where sodium dodecyl sulfate (SDS) is added to the aqueous PIP solution to form a self-assembled dynamic network at the water/hexane interface [s:008]. This well-organized and flexible interfacial network regulates the transport of PIP across the interface, forming a PA active layer with a highly uniform pore size distribution [s:008]. The TFC-PA membrane formed via SARIP exhibits highly size-dependent sieving of solutes, yielding a step-wise transition from low rejection to near-perfect rejection over a solute size range smaller than half Angstrom [s:002]. For example, the rejections of Li⁺ (rₛ = 2.4 Å) and Ba²⁺ (rₛ = 2.9 Å) are 30% and 93%, respectively, with the PA membrane obtained using SARIP [s:012]. The membrane also exhibits a sharp, step-wise transition at rₛ ~ 2.7 Å, separating monovalent and divalent cations with remarkable precision [s:012]. SARIP requires minimal alteration of established techniques for fabricating conventional TFC-PA NF membranes and can be readily implemented for scalable fabrication [s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. SDS molecules added to the aqueous phase form a self-assembled dynamic network at the water/hexane interface with an areal density of ~1.1 nm⁻², consistent with experimentally measured surface excess concentration [s:019].
2. The negatively charged sulfonic group of SDS electrostatically attracts the slightly positively charged PIP molecules, promoting their accumulation near the water/hexane interface [s:019].
3. DFT simulation shows that mediated transport of a PIP molecule along the SDS chain is energetically favorable from the sulfonic head toward the dodecyl tail [s:020].
4. MD simulation of binding free energy shows that the presence of SDS substantially reduces the binding energy penalty for a single PIP molecule to transport from the water phase to the hexane phase [s:020].
5. At the ensemble level, elevated PIP concentration at the interface and fast reaction in hexane induce a large concentration gradient, enhancing trans-interface transport of PIP [s:020].
6. The lower energy barrier leads to both faster diffusion and a more homogeneous distribution of diffusive flux, as demonstrated by Monte Carlo simulations of particles passing through a grid with Maxwell-Boltzmann distributed kinetic energy [s:040][s:042].
7. Spatially more uniform diffusion of PIP across the interface results in spatially more homogeneous polymerization, leading to a more uniform pore size distribution of the PA active layer [s:021].
8. PALS measurements confirm that SARIP yields pores that are both smaller and more uniform compared to conventional IP [s:015].
9. XPS analysis reveals degrees of crosslinking of 76% for conventional IP and 81% for SARIP, contributing to the smaller pore size [s:016].
10. The effectiveness extends to other monomer systems: applying SARIP to PEI/TMC also resulted in smaller pore size and improved uniformity compared to conventional IP with PEI and TMC [s:026].

## 5. Concrete Walkthrough / Core Equation
The paper demonstrates that SARIP achieves sub-1 Å selectivity defined as: the rejections of two ions with a size difference smaller than 1 Å have a difference of at least 60% [s:012]. We verify this selectivity criterion using the reported rejection values for Li⁺ and Ba²⁺ from the SARIP membrane [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Reported rejections from [s:012] for SARIP membrane
R_Li = 30.0   # % rejection for Li+ (rs = 2.4 Å)
R_Ba = 93.0   # % rejection for Ba2+ (rs = 2.9 Å)

# Size difference
delta_rs = 2.9 - 2.4  # 0.5 Å, which is < 1 Å

# Rejection difference
delta_R = R_Ba - R_Li  # 63 percentage points

# Verify sub-1 Å selectivity criterion: delta_rs < 1 Å AND delta_R >= 60%
assert delta_rs < 1.0, f"Size difference {delta_rs} Å should be < 1 Å"
assert delta_R >= 60.0, f"Rejection difference {delta_R}% should be >= 60%"

# Verify conventional IP fails this criterion (from [s:012])
R_Li_conv = 19.0  # % rejection for Li+ with conventional IP
R_Ba_conv = 17.0  # % rejection for Ba2+ with conventional IP
delta_R_conv = abs(R_Ba_conv - R_Li_conv)  # 2 percentage points
assert delta_R_conv < 60.0, f"Conventional IP rejection diff {delta_R_conv}% should be < 60%"
```

## 6. Verification & Where It Breaks
The SARIP mechanism is verified through multiple complementary techniques: PALS confirms smaller and more uniform free volume distribution [s:015], neutral solute rejection curves yield consistent pore size distributions [s:015], and cross-sectional TEM confirms PA layer thickness between 30 and 40 nm [s:015]. The mechanism requires the surfactant to be negatively charged to attract positively charged PIP molecules; cationic CTAB and zwitterionic SB 3-14 do not achieve the same uniformity enhancement [s:025]. The process breaks down above 1 CMC SDS concentration, where micelle formation leads to SDS integration into the PA layer, reversing the rejection improvement trend [s:028]. XPS confirms sulfur incorporation only at 1.5 CMC and above [s:028]. The effectiveness depends on maintaining SDS below its critical micelle concentration to prevent integration into the polymer network while still providing interfacial regulation [s:016][s:028].
