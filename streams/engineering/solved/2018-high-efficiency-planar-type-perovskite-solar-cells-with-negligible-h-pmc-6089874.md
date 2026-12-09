---
schema_version: '2.1'
id: PMC-6089874
kind: solved_problem
title: High efficiency planar-type perovskite solar cells with negligible hysteresis using EDTA-complexed
  SnO2
year: 2018
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: cf274a3b6d515780e754b479b5e900d10f7e8541e6df058303b6e337c7343632
one_sentence_insight: Chelating EDTA onto SnO₂ triples electron mobility, aligns the Fermi level with
  the perovskite conduction band, and promotes larger grain growth, eliminating hysteresis in planar perovskite
  solar cells.
the_trick: EDTA's lone-pair electrons coordinate with Sn atoms in SnO₂ colloidal solution at 80 °C for
  5 hours, forming a five-membered ring chelate complex (E-SnO₂) that simultaneously triples electron
  mobility, shifts the Fermi level closer to the perovskite conduction band, and makes the surface more
  hydrophilic (contact angle 20.67°). The hydrophilic surface lowers the Gibbs free energy barrier for
  heterogeneous nucleation, driving perovskite grain growth from ~309 nm to ~828 nm, which cuts grain-boundary
  trap density by more than half and balances electron-hole transport to eliminate hysteresis.
counterfactual: Without EDTA complexation, bare SnO₂ has electron mobility of only 9.92 × 10⁻⁴ cm² V⁻¹
  s⁻¹—roughly an order of magnitude slower than hole mobility in the HTL—causing charge accumulation at
  the perovskite/ETL interface that produces severe J–V hysteresis and only 18.93% PCE. The Fermi-level
  mismatch and larger contact angle also prevent optimal perovskite nucleation, yielding smaller grains
  and higher trap density.
enabling_conditions:
- EDTA must form a stable five-membered ring chelate with SnO₂ (confirmed by XPS N peak at ~400 eV and
  Sn 3d shift of ~0.16 eV)
- The E-SnO₂ colloid must be prepared at 80 °C for 5 hours to ensure complete chelation before spin-coating
- Low-temperature processing (60 °C drying) must be used to avoid perovskite decomposition on top of the
  ETL
- The SnO₂ nanoparticle colloidal dispersion must remain stable long enough for spin-coating (confirmed
  stable for at least 2 months by FTIR)
problem_structure:
  objects: A thin-film electron-transport layer (SnO₂ or modified E-SnO₂) deposited on a transparent conductor,
    in contact with a halide perovskite absorber and a hole-transport layer, forming a planar heterojunction
    solar cell stack.
  unknown: The optimal ETL surface chemistry and nanostructure that simultaneously maximizes electron
    mobility, minimizes interfacial trap density, matches energy-level alignment, and promotes large-grain
    perovskite film growth to achieve high, hysteresis-free power conversion efficiency.
  constraints: Electron mobility in the ETL must be comparable to hole mobility in the HTL to prevent
    charge accumulation. The ETL must be processable at low temperature (≤60 °C) to avoid perovskite decomposition.
    The ETL surface chemistry must not trigger proton-transfer degradation reactions with the perovskite.
    The ETL must maintain good optical transmittance and provide sufficient Fermi-level offset with the
    HTL for high Voc.
  objective: Maximize certified power conversion efficiency of planar perovskite solar cells while eliminating
    J–V hysteresis across scan rates from 0.01 to 0.5 V s⁻¹ and improving operational stability.
  regime: Thin-film planar heterojunction regime with grain sizes in the hundreds of nanometers, trap
    densities in the 10¹⁵–10¹⁶ cm⁻³ range, and charge transport governed by drift-diffusion with significant
    ionic contribution to hysteresis.
  invariants: The perovskite absorber composition and thickness, the hole-transport layer identity, and
    the electrode stack remain fixed; only the ETL surface chemistry is modified. The total device architecture
    (planar n-i-p) is unchanged.
failed_attempts:
- approach: Bare TiO₂ as electron-transport layer with doping or chlorine modification
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: TiO₂'s electron mobility (~10⁻⁴ cm² V⁻¹ s⁻¹) remained roughly ten times lower than the
    hole mobility of common HTLs (~10⁻³ cm² V⁻¹ s⁻¹), so even after doping or chlorine modification pushing
    PCE to 20.1%, the fundamental mobility mismatch causing interfacial charge accumulation and hysteresis
    was never resolved.
  span: s:006
- approach: EDTA passivation applied to ZnO-based ETLs (borrowed from organic solar cells)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Hydroxyl groups and acetate ligands on the ZnO surface reacted with the perovskite, triggering
    proton-transfer reactions at the perovskite/ZnO interface that degraded device performance rather
    than improving it.
  span: s:007
- approach: Inverted device structure using fullerene-based ETL
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The inverted fullerene ETL achieved low hysteresis but yielded lower overall PCE and
    was prohibitively expensive, failing to provide a viable path to high-efficiency planar perovskite
    solar cells.
  span: s:005
- approach: Bare SnO₂ as electron-transport layer without surface modification
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Although SnO₂ had better energy-level alignment and higher electron mobility than TiO₂,
    its electron mobility (9.92 × 10⁻⁴ cm² V⁻¹ s⁻¹) was still insufficient to balance hole transport,
    yielding only 16.02% PCE with significant hysteresis from charge accumulation at the interface.
  span: s:006
operator_interface:
  requires:
  - A metal-oxide nanoparticle surface with accessible coordination sites for multidentate chelator binding
  - A downstream film-forming layer whose nucleation quality is sensitive to substrate surface energy
    / wettability
  - A charge-transport bottleneck where one carrier type has mobility at least ~3× slower than the other
  produces:
  - A surface-modified transport layer with ~3× carrier mobility, improved energy-level alignment, and
    reduced interfacial trap density
  - A substrate with lowered heterogeneous-nucleation barrier promoting larger downstream film grains
  conflicts_with:
  - Downstream layers whose surface chemistry is degraded by chelator functional groups (e.g., proton-transfer
    reactions with hydroxyl/acetate ligands on reactive substrates)
  - Substrates lacking stable colloidal dispersion of the metal-oxide nanoparticles needed for chelate
    complexation
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A multidentate chelating agent is coordinated onto a functional-particle surface via
    lone-pair-to-metal-site binding, simultaneously modifying the particle''s electronic transport properties,
    its surface energy landscape, and its energy-level alignment with an adjacent functional layer.

    '
  before_state: 'A nanoparticle-based transport layer with intrinsically low charge-carrier mobility,
    suboptimal energy-level alignment with the adjacent active layer, and a surface energy that yields
    high nucleation barriers for the downstream film, resulting in small grains, high trap density, and
    charge accumulation at the interface.

    '
  obstacle: 'A transport bottleneck where one carrier type moves ~10× slower than the other, causing interfacial
    charge accumulation, hysteresis, and recombination losses; prior surface modifications either failed
    to close the mobility gap or introduced reactive surface groups that degraded the adjacent layer.

    '
  transformation: 'Coordinate a multidentate chelator (with multiple lone-pair donor groups) onto surface
    metal sites of the transport-layer nanoparticles, forming a stable ring-chelate complex that (a) modifies
    the electronic structure to boost carrier mobility ~3×, (b) shifts the Fermi level toward the adjacent
    layer''s band edge, and (c) increases surface hydrophilicity to lower the heterogeneous-nucleation
    Gibbs free-energy barrier, thereby promoting larger grain growth and fewer grain-boundary traps.

    '
  invariant_exploited: 'The geometric factor f(θ) = (2 − 3 cos θ + cos³ θ)/4 governing heterogeneous nucleation
    is monotonically decreasing in contact angle θ, so any surface treatment that reduces θ strictly lowers
    the nucleation barrier—a thermodynamic invariant independent of the specific chemistry.

    '
  cost_paid: 'A 5-hour chelation reaction at elevated temperature (80 °C) to form the complex; the chelator
    adds a non-semiconducting molecular overlayer that must be thin enough not to impede charge transfer;
    long-term colloidal stability of the chelate-particle dispersion is finite (~2 months confirmed).

    '
  preconditions:
  - The transport-layer material must possess surface metal sites accessible for chelator coordination
    (e.g., Sn, Zn, Ti).
  - The chelator must bind without introducing surface groups that trigger adverse reactions with the
    downstream active layer.
  - The downstream film must be solution-processable so that substrate wettability directly influences
    nucleation and grain growth.
  failure_modes:
  - If the chelator's functional groups undergo proton-transfer or acid-base reactions with the downstream
    layer's surface, device performance degrades (as observed with ZnO-based ETLs).
  - If the chelate complex is too thick or insulating, it can impede charge extraction despite improved
    bulk mobility.
  - If the substrate cannot sustain a stable colloidal dispersion of the chelate-complexed particles,
    film uniformity and reproducibility collapse.
sources:
- id: PMC-6089874
  title: High efficiency planar-type perovskite solar cells with negligible hysteresis using EDTA-complexed
    SnO2
  url: https://doi.org/10.1038/s41467-018-05760-x
solves:
- P-high-efficiency-planar-type-perovskite-solar-cells-with-
uses:
- chelate_surface_passivation
- heterogeneous_nucleation_barrier_reduction
- carrier_mobility_balancing
breaks_obstacle:
- charge_transport_mobility_mismatch
- interfacial_charge_accumulation_hysteresis
- grain_boundary_trap_density
depends_on: []
combines_with:
- W2169328609
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 53.67
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-08
    box: BoxC
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Complexing EDTA with SnO₂ to form E-SnO₂ raises electron mobility threefold, improves Fermi-level alignment with the perovskite conduction band, and promotes larger perovskite grain growth, collectively eliminating hysteresis and pushing planar-type PSC efficiency to a certified 21.52% [s:002][s:008].
- **The Trick:** Mix EDTA and SnO₂ colloidal solutions at 80 °C for 5 hours to form a five-membered ring chelate complex, then spin-coat this E-SnO₂ colloid as the electron-transport layer at low temperature (60 °C), which simultaneously improves electron mobility, reduces interfacial trap density, and makes the surface more hydrophilic for better perovskite nucleation [s:010][s:038].
- **Counterfactual:** Without EDTA complexation, bare SnO₂ has electron mobility of only 9.92 × 10⁻⁴ cm² V⁻¹ s⁻¹—roughly an order of magnitude slower than hole mobility in the HTL—causing charge accumulation at the perovskite/ETL interface that produces severe hysteresis and only 18.93% PCE [s:006][s:015][s:025].

## 1. What Was the Problem?
Planar-type perovskite solar cells consistently underperformed their mesoporous counterparts in both efficiency and hysteresis [s:002]. The core bottleneck was the electron-transport layer (ETL): TiO₂, the most widely used ETL, had electron mobility around 10⁻⁴ cm² V⁻¹ s⁻¹, roughly ten times slower than the hole mobility of typical HTLs (~10⁻³ cm² V⁻¹ s⁻¹), causing charge accumulation at the TiO₂/perovskite interface that drove hysteresis and reduced efficiency [s:006]. Although SnO₂ had been explored as an alternative ETL with better energy-level alignment and higher electron mobility than TiO₂, its performance still fell short—early SnO₂-based planar PSCs achieved only 16.02% PCE [s:006]. The inverted device structure using fullerene ETL showed low hysteresis but yielded lower PCE and was prohibitively expensive [s:005]. A suitable ETL needed decent optical transmittance, matched energy levels with the perovskite to produce high open-circuit voltage, and high electron mobility to extract carriers effectively and avoid charge recombination [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was charge accumulation at the perovskite/ETL interface caused by mismatched electron and hole mobilities [s:006]. TiO₂'s electron mobility (~10⁻⁴ cm² V⁻¹ s⁻¹) was too low relative to the hole mobility of common HTLs (~10⁻³ cm² V⁻¹ s⁻¹), leading to interfacial capacitance from charge accumulation, ion migration, high trap density, and unbalanced charge transport—all sources of hysteresis [s:006][s:032]. Attempts to modify TiO₂ through doping and low-temperature chemical engineering (e.g., chlorine modification) improved PCE to 20.1% but did not eliminate the mobility mismatch [s:006]. EDTA had been successfully used to passivate ZnO-based ETLs in organic solar cells, but when applied to perovskite cells, the hydroxyl groups or acetate ligands on the ZnO surface reacted with the perovskite, triggering proton transfer reactions at the perovskite/ZnO interface that degraded device performance [s:007]. The key unsolved challenge was finding an ETL modification that simultaneously improved electron mobility, matched energy levels, and promoted high-quality perovskite film growth without introducing interfacial chemical degradation [s:005][s:007].

## 3. What Solution Worked
The solution was to complex EDTA with SnO₂ to form E-SnO₂, exploiting EDTA's strong chelation function to bind to SnO₂ via lone-pair electrons coordinating with Sn atoms, forming a five-membered ring chelate [s:008][s:010]. The E-SnO₂ ETL was prepared by mixing EDTA and SnO₂ colloidal solutions at 80 °C for 5 hours, then spin-coating at 5000 rpm and drying at 60 °C [s:038]. This modification tripled the electron mobility to 2.27 × 10⁻³ cm² V⁻¹ s⁻¹ (vs. 9.92 × 10⁻⁴ for bare SnO₂), shifted the Fermi level closer to the perovskite conduction band for higher Voc, and made the SnO₂ surface more hydrophilic (contact angle 20.67°), reducing Gibbs free energy for heterogeneous nucleation and promoting perovskite grain growth to ~828 nm average size [s:014][s:015][s:017][s:018]. The champion planar PSC achieved 21.60% PCE (certified 21.52% by Newport) with negligible hysteresis, and a flexible device reached 18.28% PCE [s:002][s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **EDTA–SnO₂ chelation:** EDTA's lone-pair electrons coordinate with Sn atoms in SnO₂, forming a five-membered ring chelate confirmed by XPS (new N peak at ~400 eV, Sn 3d shifted by ~0.16 eV) and FTIR (SnO₂ peaks shifted from 701→713 cm⁻¹ and 549→563 cm⁻¹) [s:012][s:013].
2. **Electron mobility boost:** SCLC measurements show E-SnO₂ electron mobility of 2.27 × 10⁻³ cm² V⁻¹ s⁻¹, roughly three times that of bare SnO₂ (9.92 × 10⁻⁴ cm² V⁻¹ s⁻¹), which promotes electron extraction and reduces charge accumulation at the ETL/perovskite interface [s:015].
3. **Fermi-level alignment:** KPFM measurements reveal the Fermi level of E-SnO₂ sits very close to the perovskite conduction band, maximizing the energy offset with the HTL and boosting Voc to 1.11 V [s:014][s:025].
4. **Improved perovskite nucleation:** The EDTA treatment makes the SnO₂ surface more hydrophilic (contact angle 20.67°), reducing Gibbs free energy for heterogeneous nucleation, which increases perovskite grain size from ~309 nm (on SnO₂) to ~828 nm (on E-SnO₂) [s:017][s:018].
5. **Trap density reduction:** Larger grains mean fewer grain boundaries, cutting trap density from 1.93 × 10¹⁶ cm⁻³ (SnO₂) to 8.97 × 10¹⁵ cm⁻³ (E-SnO₂), as measured by trap-filled limit voltage in electron-only devices [s:020].
6. **Hysteresis elimination:** The combination of high electron mobility (balanced with hole transport), low trap density, and reduced interfacial charge accumulation eliminates J–V hysteresis across scan rates from 0.01 to 0.5 V s⁻¹ [s:032].
7. **Stability enhancement:** The large grain size suppresses perovskite degradation at grain boundaries; unsealed E-SnO₂ devices retain 92% of initial PCE after 2880 h in ambient dark and 86% after 120 h of continuous 100 mW cm⁻² illumination [s:031].

## 5. Concrete Walkthrough / Core Equation
The Gibbs free energy for heterogeneous nucleation depends on the contact angle θ through the function f(θ) = (2 − 3 cos θ + cos³ θ)/4 [s:018]. A smaller contact angle yields a smaller f(θ), which lowers the nucleation barrier and promotes denser nucleation and larger grain growth. We verify this monotonicity numerically: as θ decreases from 90° to 0°, f(θ) must decrease from 0.5 to 0, confirming that E-SnO₂'s small contact angle (20.67°) produces a low nucleation barrier [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def f_theta(theta_deg):
    """Geometric factor for heterogeneous nucleation Gibbs free energy."""
    theta = np.radians(theta_deg)
    cos_t = np.cos(theta)
    return (2 - 3 * cos_t + cos_t**3) / 4

# Verify boundary values
assert np.isclose(f_theta(0), 0.0, atol=1e-12), "f(0) should be 0"
assert np.isclose(f_theta(90), 0.5, atol=1e-12), "f(90°) should be 0.5"

# Verify monotonic decrease: smaller angle → smaller f(θ)
angles = np.linspace(0, 90, 1000)
f_vals = np.array([f_theta(a) for a in angles])
assert np.all(np.diff(f_vals) > 0), "f(θ) must increase with θ (decrease with smaller θ)"

# Verify E-SnO2 contact angle gives lower f than SnO2 (hypothetical larger angle)
f_esno2 = f_theta(20.67)   # E-SnO2 contact angle from paper
f_snO2 = f_theta(45.0)     # hypothetical larger angle for comparison
assert f_esno2 < f_snO2, "Smaller contact angle must yield smaller f(θ)"
print(f"f(20.67°) = {f_esno2:.4f}, f(45°) = {f_snO2:.4f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The 21.60% PCE was independently certified at 21.52% by Newport, confirming the champion device result [s:002][s:025]. Reproducibility was validated across 30 individual devices showing a tight PCE distribution with standard deviation of ±0.55% for E-SnO₂ devices, far better than EDTA (±1.60%) or SnO₂ (±0.63%) [s:024][s:026]. Steady-state photocurrent measurements at the maximum power point confirmed stable output (21.67% stabilized PCE vs. 21.60% from J–V), ruling out transient artifacts [s:026]. EIS analysis independently confirmed the mechanism: E-SnO₂ devices showed the smallest transfer resistance (14.8 Ω) and largest recombination resistance (443.3 Ω) [s:029]. However, the approach has limits: the flexible device PCE (18.28%) is lower than rigid devices due to PET/ITO substrate limitations, and bending below 14 mm radius causes ITO cracking and PCE degradation to 16.84% at 7 mm radius [s:034][s:035]. The EDTA–SnO₂ solution's long-term stability was confirmed for at least 2 months by FTIR, but longer-term colloidal stability was not reported [s:010]. The E-SnO₂ approach addresses the ETL bottleneck but does not eliminate perovskite intrinsic degradation entirely—devices still degrade under illumination, retaining 86% after 120 h [s:031].
