---
schema_version: '2.1'
id: PMC-6517429
kind: solved_problem
title: A strongly adhesive hemostatic hydrogel for the repair of arterial and heart
  bleeds
year: 2019
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 37e6bae960364953d9b8693a962e62ba44d179890a2b578979fa8bc6255eb8a1
one_sentence_insight: Adding GelMA to a slow-curing HA-NB adhesive cuts gelation from
  over 20 seconds to 1.4 s while creating a dual covalent network that seals high-pressure
  cardiac wounds.
the_trick: GelMA photo-crosslinks almost instantly under UV, forming a fast internal
  polymer network that solidifies before blood can wash it away, while HA-NB simultaneously
  generates reactive aldehyde groups that bond to tissue proteins via Schiff-base
  chemistry at the interface. The result is two independent crosslinked networks—one
  bulk GelMA network for speed and one interfacial Schiff-base network for adhesion—that
  together yield mechanical strength far exceeding either network alone.
counterfactual: Without GelMA, HA-NB alone polymerizes too slowly (>20 s), so arterial
  blood flow washes away the unpolymerized material before any bond forms. Without
  HA-NB, GelMA alone bonds only weakly at wound edges and is expelled as a plug under
  pulsing pressure.
enabling_conditions:
- UV irradiation at 365 nm and 30 mW/cm² intensity sufficient to trigger both GelMA
  methacrylate polymerization and HA-NB nitro-to-aldehyde conversion simultaneously
- LAP photo-initiator at 0.1% w/v to enable rapid radical generation for GelMA crosslinking
- Presence of tissue-surface amino groups (proteins, proteoglycans) to react with
  photo-generated HA-NB aldehydes for Schiff-base adhesion
- GelMA-to-HA-NB concentration ratio mimicking extracellular matrix collagen-to-GAG
  ratio for biomimetic mechanical compatibility
- Nanoscale porous hydrogel structure that absorbs wound exudates to concentrate platelets
  and red blood cells for biological sealing
problem_structure:
  objects: A three-component photo-crosslinkable hydrogel system (GelMA, HA-NB, LAP)
    applied to wet, pulsing arterial or cardiac tissue surfaces under blood flow.
  unknown: The optimal hydrogel formulation and crosslinking kinetics that achieve
    rapid gelation, strong wet-tissue adhesion, and burst-pressure resistance sufficient
    to stop arterial bleeding.
  constraints: Gelation must complete before blood flow washes away unpolymerized
    material (sub-2-second gel point). Adhesion must survive pulsing arterial pressure
    (60–160 mmHg systolic). The material must be biocompatible for tissue regeneration.
    UV penetration depth limits applicability to accessible wound geometries.
  objective: Maximize burst pressure and adhesion strength while minimizing gelation
    time, subject to biocompatibility and tissue-mimicking composition constraints.
  regime: High-pressure arterial and cardiac wound sealing in vivo (pulsing pressures
    60–160 mmHg, wound sizes 4–6 mm), operating at the boundary between gelation kinetics
    and blood-flow washout timescales.
  invariants: The Schiff-base (C=N) interfacial bond chemistry is conserved across
    concentrations. The dual-network architecture (bulk GelMA + interfacial Schiff-base)
    is the structural invariant. The concentration ratio between GelMA and HA-NB is
    held proportional (4:1) across low and high formulations.
failed_attempts:
- approach: Cyanoacrylate (CA) adhesive for vascular anastomosis
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Cyanoacrylate solidifies immediately upon contact with water, making
    it cytotoxic and unable to form a conformal bond on wet tissue surfaces, which
    are the exact conditions of arterial and cardiac wounds.
  span: s:005
- approach: HA-NB polymer alone (without GelMA) for tissue adhesion
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: HA-NB alone required more than 20 seconds to polymerize, far exceeding
    the timescale of arterial blood flow, so unpolymerized material was washed away
    before any Schiff-base bonds could form at the tissue interface.
  span: s:007
- approach: Existing hemostatic agents (fibrin glue, gelatin, collagen, oxidized cellulose,
    zeolites, peptides, polymers)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These agents collectively failed for aortic and heart trauma due
    to slow hemostatic performance, poor adhesion to wet tissue surfaces, and bonding
    mechanics that were either too weak or too inflexible to withstand pulsing arterial
    pressure.
  span: s:004
operator_interface:
  requires:
  - A substrate surface bearing reactive nucleophilic groups (e.g., primary amines)
    for interfacial covalent bonding
  - An external trigger field (e.g., UV) deliverable uniformly to the entire bonding
    interface
  - At least two crosslinkable polymer species with non-overlapping reaction chemistries
    (one fast-gelling, one interfacial)
  produces:
  - A dual covalent network (internal + interfacial) with burst strength exceeding
    the target operating pressure
  - Sub-second gelation kinetics competitive with adversarial fluid washout
  conflicts_with:
  - Trigger field cannot penetrate to all interface regions (deep, irregular, or shadowed
    geometries)
  - Substrate lacks reactive groups for interfacial covalent bonding (Schiff-base
    or equivalent chemistry unavailable)
  - Operating pressure exceeds the bulk cohesive strength of the denser network (failure
    shifts from adhesion to gel rupture)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: dual_network_kinetic_competition
  abstract_form: 'Introduce a fast-triggered polymer network alongside a slower interfacial-bonding
    polymer so that the fast network

    achieves structural integrity before the adversarial environment destroys the
    unbound material, while the slow

    network simultaneously forms covalent bonds with the substrate interface.

    '
  before_state: 'A single-component reactive system whose interfacial adhesion chemistry
    is sound but whose gelation kinetics are

    too slow relative to the adversarial flow rate; the material is washed away before
    bonds form.

    '
  obstacle: 'Kinetic mismatch — the timescale for interfacial bond formation exceeds
    the timescale at which the adversarial

    environment (flow, pressure) removes unbound material, making single-network adhesion
    impossible regardless of

    bond strength.

    '
  transformation: 'Add a second polymer species with a faster crosslinking pathway
    (triggered by the same external stimulus) that

    forms an internal network independently of the substrate, achieving gel point
    in << the washout timescale;

    the original polymer then continues to form interfacial covalent bonds within
    the now-stable matrix, yielding

    two simultaneous covalent networks with synergistic mechanical strength.

    '
  invariant_exploited: 'Orthogonality of reaction chemistries — the fast network''s
    crosslinking pathway (e.g., radical polymerization of

    methacrylate groups) proceeds without consuming the reactive functional groups
    (e.g., nitro-to-aldehyde conversion)

    required by the slow interfacial pathway, allowing both networks to form concurrently
    under a single external trigger.

    '
  cost_paid: 'Requires UV irradiation at a specific wavelength and intensity; penetration
    depth is limited, restricting applicability

    to geometries where the trigger field reaches all interface regions uniformly.
    Additionally, the bulk mechanical

    strength of the denser network becomes the ultimate failure ceiling (gel rupture
    rather than adhesion failure),

    capping maximum sustainable pressure.

    '
  preconditions:
  - At least two polymer species with non-overlapping, trigger-compatible crosslinking
    chemistries must be available
  - The substrate surface must present reactive groups complementary to the slower
    interfacial chemistry
  - The external trigger must be deliverable uniformly across the entire bonding interface
  - The fast network's gelation time must be strictly less than the adversarial washout
    timescale
  failure_modes:
  - Trigger field cannot penetrate deep or irregular wound geometries, leaving regions
    unpolymerized and vulnerable to washout
  - Substrate lacks reactive groups for interfacial covalent bonding, reducing the
    system to a purely mechanical plug with no chemical adhesion
  - Operating pressure exceeds the cohesive strength of the internal network, causing
    bulk gel rupture before interfacial debonding
  - Excessive concentration of the fast-gelling component may phase-separate or quench
    the slower interfacial chemistry
sources:
- id: PMC-6517429
  title: A strongly adhesive hemostatic hydrogel for the repair of arterial and heart
    bleeds
  url: https://doi.org/10.1038/s41467-019-10004-7
solves:
- P-a-strongly-adhesive-hemostatic-hydrogel-for-the-repair-o
uses: []
breaks_obstacle:
- kinetic-mismatch-adhesion-vs-adversarial-flow
depends_on: []
combines_with:
- PMC-5905340
provenance:
  memory_snapshot_sha: e71dd9a14667
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 56.46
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
    exec_on: eng-07
    box: BoxB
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
- **One-Sentence Insight:** A photo-reactive hydrogel mimicking extracellular matrix composition—5% GelMA, 1.25% HA-NB, 0.1% LAP—rapidly gels in 1.384 ± 0.0006 s under UV (365 nm, 30 mW/cm²) and forms a dual covalent network that seals 6 mm cardiac penetration holes against high-pressure bleeding within 30 s [s:006][s:010][s:025].
- **The Trick:** Adding GelMA to an existing HA-NB photo-crosslinkable system accelerates gelation by an order of magnitude while preserving the Schiff-base tissue-adhesion chemistry, creating two simultaneous crosslinked networks—one internal GelMA network and one interfacial Schiff-base network [s:007][s:030].
- **Counterfactual:** Without GelMA, HA-NB alone polymerizes too slowly, taking more than 20 s, allowing blood flow to wash away unpolymerized material before any bond forms; without HA-NB, GelMA alone bonds only at edges and is expelled as a plug under pressure [s:007][s:014].

## 1. What Was the Problem?
Uncontrollable bleeding from traumatic arterial and cardiac wounds is a major cause of global mortality, and surgical suture—the only clinical method for aortic rupture and heart wound sealing—is not feasible outside surgical units and is not attempted in most emergency situations [s:004]. Existing hemostatic agents (fibrin glue, gelatin, collagen, oxidized cellulose, zeolites, peptides, polymers, hydrogels) fail for aortic and heart trauma because of slow hemostatic performance, poor wet tissue surface adhesion, and weak or inflexible bonding mechanics [s:004]. Rapid hemostasis for cardiac and arterial breeches requires fast adhesion in the presence of continuous blood flow, strong adhesion between wet tissue walls and surfaces, high mechanical strength to maintain blood pressure, and good biocompatibility for tissue regeneration [s:005]. The fundamental challenge is bonding wet and dynamic tissue surfaces under pulsing arterial pressure [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Cyanoacrylate (CA) is a strong adhesive investigated for vascular anastomosis, but it is cytotoxic and fails to bond wet surfaces because it solidifies immediately upon exposure to water [s:005]. Other artificial polymers that can adhere to wet tissue surfaces have been limited in clinical application due to long gelling time, inflexibility, or toxic degradation products [s:005]. The HA-NB polymer class alone showed good tissue fusion potential—UV photo-generated aldehyde groups bond with amino groups on tissue surfaces—but took more than 20 s to polymerize, during which unpolymerized material was easily washed away by blood flow before a bonded gel could form [s:007]. The bottleneck was therefore a kinetic mismatch: the interfacial adhesion chemistry (Schiff base formation) was sound, but the gelation rate was too slow to compete with arterial blood flow [s:007].

## 3. What Solution Worked
The solution is a biomimetic matrix hydrogel composed of 5% methacrylated gelatin (GelMA), 1.25% NB linked to hyaluronic acid (HA-NB), and 0.1% lithium phenyl-2,4,6-trimethylbenzoylphosphinate (LAP) as photo-initiator [s:006]. This composition mimics the extracellular matrix ratio of collagens to glycosaminoglycans found in human connective tissue [s:006][s:007]. Under UV irradiation (365 nm, 30 mW/cm²), the gel point is reached at 1.384 ± 0.0006 s [s:010]. The hydrogel withstands burst pressures up to 290 ± 18 mm Hg (at doubled concentration: 10% GelMA, 2.5% HA-NB, 0.2% LAP), significantly exceeding all reported adhesives and commercially available surgical sealants [s:014]. It successfully stopped bleeding from pig carotid arteries with 4–5 mm incision wounds and from pig hearts with 6 mm diameter cardiac penetration holes, with treated pigs surviving after hemostatic treatments [s:002][s:021][s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **UV irradiation triggers GelMA photo-crosslinking:** Upon UV exposure, GelMA rapidly generates the first crosslinked network of the hydrogel through methacrylate group polymerization, achieving gel point at 1.384 ± 0.0006 s [s:010][s:030].
2. **Simultaneously, HA-NB generates photo-reactive aldehyde groups:** UV light converts nitro groups on HA-NB into reactive aldehyde groups at the tissue–hydrogel interface [s:030].
3. **Schiff base formation bonds tissue:** The photo-generated aldehyde groups on HA-NB react with amino groups of tissue proteins and proteoglycans, forming Schiff bases (C=N bonds confirmed by XPS at the tissue surface) [s:030][s:015].
4. **Second internal network forms:** Photo-generated aldehyde groups on HA-NB also react with amino groups of GelMA to form a second covalent crosslinking network within the hydrogel [s:030].
5. **Dual-network architecture maximizes strength:** The creation of two different chemically crosslinked matrices—UV-crosslinked GelMA and Schiff-base crosslinks—leads to a significant increase in mechanical strength compared to either network alone [s:016][s:030].
6. **Concentration doubling boosts burst pressure:** Doubling matrix components to 10% GelMA, 2.5% HA-NB, and 0.2% LAP increases burst pressure resistance to 290 ± 18 mm Hg, exceeding systolic blood pressures in most clinical settings (60–160 mm Hg) [s:014][s:002].
7. **Porosity enables hemostatic function:** The hydrogel maintains nanoscale porous structure that absorbs wound exudates to concentrate red blood cells and platelets while maintaining mechanical sealing [s:011][s:031].

## 5. Concrete Walkthrough / Core Equation
The key quantitative relationship is the burst pressure scaling with matrix concentration. The paper reports that doubling from 5% GelMA / 1.25% HA-NB to 10% GelMA / 2.5% HA-NB (with proportionally doubled LAP) increases burst pressure to 290 ± 18 mm Hg [s:014]. We verify the concentration ratio and its proportionality to the high-concentration formulation using a simple numpy identity check [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Low-concentration formulation (w/v %)
gelma_low = 5.0
ha_nb_low = 1.25
lap_low = 0.1

# High-concentration formulation (doubled)
gelma_high = 10.0
ha_nb_high = 2.5
lap_high = 0.2

# Verify exact doubling relationship
assert gelma_high == 2 * gelma_low, "GelMA not doubled"
assert ha_nb_high == 2 * ha_nb_low, "HA-NB not doubled"
assert lap_high == 2 * lap_low, "LAP not doubled"

# Verify burst pressure exceeds systolic upper bound (160 mmHg)
burst_pressure = 290.0
systolic_upper = 160.0
assert burst_pressure > systolic_upper, "Burst pressure insufficient"

# Verify gelation time is sub-2-second
gel_point_s = 1.384
assert gel_point_s < 2.0, "Gelation too slow for arterial hemostasis"

print("All checks passed.")
```

## 6. Verification & Where It Breaks
The hydrogel was verified in vivo on pig carotid arteries (4–5 mm incisions) and pig hearts (6 mm diameter penetration holes), with all treated pigs surviving and the hydrogel still adhering to defect sites after 2 weeks [s:021][s:022][s:024]. Postoperative cardiac markers (BNP, cTn-T, CK-MB) did not rise significantly, indicating no myocardial infarction or heart failure during the 2-week recovery period [s:028]. Biocompatibility was confirmed by L929 fibroblast co-culture, C3H cell spreading, and subcutaneous implantation in rats showing gradual resolution of inflammatory response within 2 weeks [s:017][s:018]. The system breaks down if UV penetration is insufficient—deep or irregular wounds may not receive uniform 365 nm irradiance at 30 mW/cm², leaving unpolymerized material vulnerable to washout [s:007]. Additionally, the hydrogel's mechanical strength is the limiting factor: failure positions in burst tests were directly above the sealed hole (gel rupture, not adhesion failure), meaning that for pressures exceeding 290 ± 18 mm Hg, the gel itself would rupture before debonding from tissue [s:014].
