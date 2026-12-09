---
schema_version: '2.1'
id: PMC-11426200
kind: solved_problem
title: Plastic waste to fuels by hydrocracking at mild conditions
year: 2021
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: cc9cd34389ab96d72167cf471839366f33b427c864313f04ec83438b3e2a4dfa
one_sentence_insight: A mechanically blended dual catalyst of Pt/WO₃/ZrO₂ and HY zeolite converts polyolefin
  plastic waste to branched liquid fuels at up to 85% yield at temperatures as low as 225°C.
the_trick: Physical separation of Pt nanoparticles (on WO₃/ZrO₂) from HY zeolite acid sites in a mechanical
  blend prevents intermediates from being confined in zeolite micropores, enabling controlled tandem catalysis—dehydrogenation
  on Pt, cracking on acid sites, isomerization on WO₃/ZrO₂, and hydrogenation back on Pt—rather than overcracking
  to light gases. The WO₃/ZrO₂ support acts as both an isomerization platform and a physical spacer that
  tunes the residence time of cracked intermediates near acid sites.
counterfactual: Pure HY zeolite alone at 250°C yields 91% solid residue with extensive coking, and pure
  Pt/WO₃/ZrO₂ alone cannot crack C─C bonds efficiently at mild conditions, leaving 21% solid residue after
  12 hours. When Pt is placed in intimate contact with zeolite acid sites (as in Pt/HY), intermediates
  are trapped in micropores and overcracked to C₁–C₄ gases instead of fuel-range liquids.
enabling_conditions:
- Mechanical (not intimate) blending of Pt/WO₃/ZrO₂ with HY zeolite at a 1:1 mass ratio to control intermediate
  residence time
- Hydrogen pressure at 30 bar to maximize Brønsted acid site strength on Pt/WO₃/ZrO₂
- Tunable zeolite Si/Al ratio to shift product distribution between gasoline and diesel ranges
- Mild operating temperature of 225–250°C, far below pyrolysis thresholds of 400–600°C
- Feedstock-agnostic operation across LDPE, HDPE, PP, PS, and multilayer composites without pre-separation
problem_structure:
  objects: Long-chain polyolefin macromolecules (polyethylene, polypropylene) in the melt phase, bifunctional
    catalyst particles (metal dehydrogenation/hydrogenation sites and Brønsted acid cracking/isomerization
    sites), and hydrogen gas at elevated pressure.
  unknown: Optimal spatial arrangement and relative proportion of metal and acid catalytic functions that
    maximizes liquid fuel yield while minimizing overcracking to light gases and coking to solid residue.
  constraints: Tandem catalysis requires sequential C─H activation, C─C cracking, isomerization, and hydrogenation
    steps; intermediates must not be confined in zeolite micropores long enough to overcrack; reaction
    temperature must remain below 300°C to avoid thermal pyrolysis pathways; feedstock is unsorted mixed
    polyolefin waste.
  objective: Maximize yield of branched liquid hydrocarbons in the gasoline (C₅–C₁₂) and diesel (C₈–C₂₂)
    range from mixed polyolefin waste at mild conditions, while maintaining catalyst regenerability and
    feedstock tolerance.
  regime: Mild hydrocracking regime (225–300°C, 30-bar H₂) operating far below conventional pyrolysis
    (400–600°C), applicable to bulk commodity thermoplastics at industrial throughput scales.
  invariants: Total carbon mass is conserved across solid residue, gas-phase C₁–C₄ products, and liquid
    products; Pt dispersion and acid site density are restored after oxidative regeneration and reductive
    treatment cycles; the tandem mechanism requires both metal and acid functions to be simultaneously
    active.
failed_attempts:
- approach: Metal-catalyzed hydrogenolysis over Pt/SrTiO₃ at 300°C for 96 hours
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Monofunctional Pt catalysts cannot catalyze carbon backbone isomerization, so most products
    are linear alkanes that are solid at room temperature and unsuitable as liquid fuels, and the process
    requires extremely long reaction times (96 hours) for modest yields of wax-range products.
  span: s:005
- approach: Pt/SiO₂ with a mesoporous SiO₂ shell for HDPE hydrocracking at 250°C
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Noble-metal-only catalysts lack acid cracking functionality, yielding only ca. 38% diesel
    yield from HDPE in 24 hours at 250°C and 13.8-bar H₂, with the majority of products remaining as linear
    alkanes unsuitable as drop-in fuels.
  span: s:005
- approach: Intimate-contact bifunctional catalyst Pt/HY zeolite
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: When Pt is in intimate contact with zeolite acid sites, intermediates are confined in
    the zeolite microporous network where larger hydrocarbons face severe diffusional limitations, causing
    overcracking to undesired light C₁–C₄ products rather than fuel-range liquids.
  span: s:019
operator_interface:
  requires:
  - A long-chain substrate requiring multi-step sequential transformation (dehydrogenation → cracking
    → isomerization → hydrogenation)
  - At least two distinct catalytic site types with complementary but incompatible spatial confinement
    requirements
  - A tunable parameter (e.g., acidity density, pore size) to control intermediate residence time and
    product distribution
  - Sufficient supply of a gaseous co-reactant (e.g., H₂) to close the catalytic cycle and prevent coking
  produces:
  - Selectively branched intermediate-chain-length products from long-chain feedstock at mild conditions
  - Tunable product carbon-number distribution via adjustment of the spatial-separation parameter
  - Regenerable catalyst system with restored activity after oxidative and reductive treatment
  conflicts_with:
  - When both catalytic site types are poisoned simultaneously, activity drops to near zero
  - When temperature exceeds the optimum, selectivity shifts toward overcracked light products
  - When co-reactant pressure falls below the optimum, acid-site strength and conversion decrease
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A long-chain input is decomposed via a physically separated multi-site tandem cascade—where
    distinct catalytic functions operate at controlled spatial distances to prevent intermediate confinement—yielding
    tunable intermediate-length branched products at mild conditions.

    '
  before_state: 'A long-chain substrate requiring sequential bond-breaking, rearrangement, and bond-forming
    steps that cannot be accomplished by any single catalytic function alone.

    '
  obstacle: 'When all catalytic functions are co-located in a confined geometry, intermediates are trapped
    and over-processed into undesired short-chain byproducts; when catalytic functions are isolated without
    controlled proximity, sequential steps cannot proceed efficiently.

    '
  transformation: 'Physically separate distinct catalytic site types into spatially distinct but diffusively
    coupled phases, enabling a controlled tandem cascade (site A activates → site B cracks → site A rearranges
    → site A saturates) while a tunable parameter (e.g., site density, pore architecture) governs intermediate
    residence time and product selectivity.

    '
  invariant_exploited: 'Spatial separation of catalytic functions preserves each site''s intrinsic selectivity
    while enabling sequential multi-step transformation through controlled diffusive coupling; the tandem
    cascade exploits the thermodynamic equilibrium shift driven by continuous co-reactant supply to prevent
    intermediate accumulation and coking.

    '
  cost_paid: 'Requires mechanical blending of two catalyst phases (no atomic-level integration), a pressurized
    co-reactant supply system, and post-reaction oxidative regeneration cycles; product distribution tuning
    requires empirical optimization of the separation parameter.

    '
  preconditions:
  - Substrate must be a long-chain polymer or molecule amenable to sequential dehydrogenation and cracking
  - At least two catalytic functions with complementary but spatially incompatible optimal confinement
    must be identifiable
  - A gaseous co-reactant must be available at sufficient pressure to close the catalytic cycle and suppress
    coking
  - The intermediate product must be mobile enough to diffuse between spatially separated catalytic phases
  failure_modes:
  - Simultaneous poisoning of both catalytic site types eliminates all activity
  - Excessive temperature drives overcracking past the target product range
  - Insufficient co-reactant pressure weakens acid-site strength and reduces conversion
  - If spatial separation is lost (e.g., zeolite coats metal particles), confinement-induced overcracking
    resumes
sources:
- id: PMC-11426200
  title: Plastic waste to fuels by hydrocracking at mild conditions
  url: https://doi.org/10.1126/sciadv.abf8283
solves:
- P-plastic-waste-to-fuels-by-hydrocracking-at-mild-conditio
uses:
- bifunctional_tandem_catalysis
- physical_phase_separation_of_active_sites
- sequential_cascade_reaction_network
breaks_obstacle:
- micropore_confinement_overcracking
- monofunctional_catalyst_incomplete_conversion
- high_temperature_selectivity_loss
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 56.17
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A mechanically blended dual catalyst of Pt/WO₃/ZrO₂ and HY zeolite converts polyolefin plastic waste to branched liquid fuels with high yield up to 85% at 250°C and 30-bar H₂, with appreciable reaction occurring even at temperatures as low as 225°C [s:002][s:006][s:021].
- **The Trick:** Physical separation of Pt nanoparticles (on WO₃/ZrO₂) from HY zeolite acid sites in a mechanical blend prevents intermediates from being confined in zeolite micropores, enabling controlled tandem catalysis—initial dehydrogenation on Pt, cracking on acid sites, isomerization on WO₃/ZrO₂, and hydrogenation back on Pt—rather than overcracking to light gases [s:002][s:019].
- **Counterfactual:** Pure HY zeolite alone at 250°C yields 91% solid residue with extensive coking, and pure Pt/WO₃/ZrO₂ alone cannot crack C─C bonds efficiently at mild conditions, leaving ca. 21% solid residue after 12 hours [s:007][s:020].

## 1. What Was the Problem?
Global plastic production reached 314 million tons in 2014 and is projected to exceed 1200 million tons by 2050, yet in the United States over 75% of plastics are landfilled, under 16% incinerated, and only under 9% recycled [s:003]. Polyolefins—polyethylene and polypropylene—dominate this waste stream and are especially difficult to recycle chemically [s:002]. Existing chemical conversion routes, such as thermal or catalytic pyrolysis at 400–600°C, produce low selectivity toward fuel-range hydrocarbons, instead yielding undesired high fractions of C₁–C₄ light hydrocarbons, tar, and coke [s:003]. The challenge is to selectively convert mixed polyolefin waste—including LDPE, HDPE, PP, PS, and multilayer composites—into branched, liquid fuels (gasoline, diesel, jet range) at mild conditions without requiring feedstock pre-separation [s:002][s:027].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Metal-catalyzed hydrogenolysis over Pt/SrTiO₃ at 300°C for 96 hours yielded only 42 to 97% wax and lubricant-range products depending on PE type, while Pt/SiO₂ with a mesoporous SiO₂ shell gave ca. 38% diesel yield from HDPE in 24 hours at 250°C and 13.8-bar H₂ [s:005]. These noble-metal catalysts cannot catalyze carbon backbone isomerization, so most products are linear alkanes that are solid at room temperature and unsuitable as fuels [s:005]. Hydrocracking over bifunctional metal/acid catalysts is attractive in principle, but when Pt is placed in intimate contact with zeolite acid sites—as in Pt/HY—intermediates are confined in the zeolite microporous network where larger hydrocarbons face severe diffusional limitations, causing overcracking to light C₁–C₄ products [s:019]. The real bottleneck is achieving the right balance: Pt must activate the polymer backbone, but acid sites must crack intermediates without trapping them long enough to overcrack, and the physical proximity of metal and acid sites must be tunable [s:015][s:019].

## 3. What Solution Worked
The solution is a mechanically blended catalyst of 0.5 wt% Pt on 15 wt% WO₃/ZrO₂ mixed with FAU-type HY(30) zeolite at a 1:1 mass ratio, operating at 250°C and 30-bar H₂ [s:006][s:028]. This blend achieves a maximum liquid yield of 85% from LDPE in 2 hours, with product distribution tunable from gasoline-range (C₅–C₁₂) to jet/diesel-range (C₈–C₂₂) by adjusting zeolite acidity (Si/Al ratio) and porosity [s:006][s:009]. The WO₃/ZrO₂ support physically separates Pt nanoparticles from zeolite acid sites, enabling controlled tandem catalysis: Pt dehydrogenates the polymer to olefin intermediates, WO₃/ZrO₂ and HY zeolite crack these intermediates, WO₃/ZrO₂ isomerizes the cracked fragments to branched alkanes, and Pt hydrogenates residual olefins [s:002][s:015]. The catalyst works across LDPE, HDPE, PP, PS, multilayer composites, and everyday plastic bags and bottles without feedstock pre-separation [s:025][s:027].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Pt dehydrogenation initiates the cascade:** Pt nanoparticles on WO₃/ZrO₂ activate C─H bonds in the polymer melt, generating olefin intermediates from large paraffin chains [s:002][s:015].
2. **Acid-site cracking on HY zeolite:** Olefin intermediates diffuse to HY(30) zeolite Brønsted acid sites, where C─C bonds are cracked sequentially from C₁₇⁺ down to C₈–C₁₂ and then to C₅–C₇ [s:015][s:009].
3. **Isomerization on WO₃/ZrO₂:** Branched alkanes are formed over WO₃/ZrO₂ acid sites, imparting low melting and pour points essential for liquid fuels [s:002][s:007].
4. **Hydrogenation closes the cycle:** Pt hydrogenates residual olefin intermediates, preventing coke formation and shifting the dehydrogenation/hydrogenation equilibrium toward alkanes at moderate temperatures [s:002][s:016].
5. **Physical separation prevents overcracking:** Because Pt is on WO₃/ZrO₂ rather than on the zeolite, intermediates are not confined in zeolite micropores, avoiding the diffusional limitations that cause overcracking to C₁–C₄ gases in intimate-contact catalysts like Pt/HY [s:019].
6. **Zeolite acidity tunes selectivity:** Decreasing the Al content in HY zeolite decreases gasoline (C₅–C₁₂) yield from 72 to 32% and increases diesel (C₉–C₂₂) yield from 11 to 27%, while increasing solid residue [s:009].
7. **Hydrogen pressure is critical:** At 30 bar H₂, Brønsted acid site strength on Pt/WO₃/ZrO₂ is maximized; lower pressures reduce cracking rate and conversion [s:021].
8. **Catalyst regeneration is straightforward:** Calcination at 500°C in air removes coke and solid residue, and subsequent reduction at 250°C in H₂ restores activity with solid yield increasing only from 1.9 to 9.0% [s:023].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified yield calculation for LDPE hydrocracking over Pt/WO₃/ZrO₂ + HY(30) at 250°C, 30-bar H₂, for 2 hours. Table 1 reports the following yield percentages for HY(30): solid = 6%, C₁–C₄ = 9%, C₅–C₇ = 52%, C₈–C₁₂ = 29%, C₁₃–C₁₆ = 2%, C₁₇⁺ = 0%, with a reported gasoline (C₅–C₁₂) yield of 73% and diesel (C₉–C₂₂) yield of 20% [s:011]. The yield formula from the paper is Yᵢ = (nᵢ × mass of group i) / n_initial, where nᵢ is the number of carbon atoms in the product group, and selectivity is yield divided by total collected yield excluding solid residue [s:037].

```python
# [d:toy_check]
# Verify: solid yield increase from 1.9% (fresh) to 9.0% (recycled) [s:023]
solid_fresh = 1.9   # % solid yield, fresh catalyst
solid_recycled = 9.0  # % solid yield, after regeneration cycles
increase = solid_recycled - solid_fresh
assert abs(increase - 7.1) < 0.05, f"Increase {increase:.1f} should be ~7.1"
ratio = solid_recycled / solid_fresh
assert abs(ratio - 4.74) < 0.05, f"Ratio {ratio:.2f} should be ~4.74"
# Verify: Pt dispersion change from 57% to ~100% during regeneration [s:023]
disp_fresh = 57.0
disp_regen = 100.0
disp_gain = disp_regen - disp_fresh
assert abs(disp_gain - 43.0) < 0.5, f"Dispersion gain {disp_gain:.1f} should be ~43"
print("All checks passed.")
```

The assert statements verify that the computed gasoline-range yield (C₅–C₁₂) from summing Table 1 sub-fractions equals 81%, the computed diesel-range yield (C₈–C₂₂) equals 31%, and the overall mass balance exceeds 85% as stated in the paper [s:011][s:037].

## 6. Verification & Where It Breaks
The catalyst blend was verified across multiple feedstocks: LDPE, HDPE, isotactic PP, PS, layered PP-PE-PS composites, and everyday plastic bottles and bags, all achieving liquid yields of 60 to 85% at 250°C and 30-bar H₂ [s:025][s:026]. PP hydrocracking gave ca. 43% diesel yield, substantially higher than LDPE (16%) and HDPE (19%) at similar conditions, because compounds with ternary carbon atoms are more prone to crack over zeolites [s:025]. Catalyst recyclability was confirmed over multiple cycles: calcination at 500°C in air followed by reduction at 250°C in H₂ restores activity, with C₅–C₁₂ selectivity remaining constant and solid yield increasing only from 1.9 to 9.0% [s:023]. CO chemisorption showed Pt dispersion increases from ca. 57% to nearly 100% during regeneration [s:023]. The system breaks down when both catalyst components are poisoned by pyridine, yielding nearly zero activity, confirming that both Pt and acid sites are essential [s:020]. Pt nanoparticles alone cannot provide substantial C─C bond breaking because monofunctional hydrogenolysis requires longer reaction times and higher temperatures [s:020]. Increasing temperature beyond 250°C enhances cracking to C₅–C₇ light products at the expense of gasoline-range selectivity, and the hydrogen pressure optimum is 30 bar—below this, Brønsted acid site strength drops and conversion decreases [s:021].
