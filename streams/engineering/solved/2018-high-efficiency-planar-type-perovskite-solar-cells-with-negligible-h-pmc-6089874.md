---
schema_version: '2.1'
id: PMC-6089874
kind: solved_problem
title: High efficiency planar-type perovskite solar cells with negligible hysteresis
  using EDTA-complexed SnO2
year: 2018
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: cf274a3b6d515780e754b479b5e900d10f7e8541e6df058303b6e337c7343632
one_sentence_insight: Complexing EDTA with SnO₂ triples electron mobility, aligns
  the Fermi level with the perovskite conduction band, and makes the surface more
  hydrophilic, boosting planar PSC efficiency to 21.52% with negligible hysteresis.
the_trick: EDTA's lone-pair electrons bind to Sn's vacant d-orbitals, forming a five-membered
  ring chelate that shifts XPS and FTIR peaks, confirming a new coordination environment.
  This chelate triples electron mobility to 2.27 × 10⁻³ cm² V⁻¹ s⁻¹, reduces interfacial
  trap density to 8.97 × 10¹⁵ cm³, and drops the contact angle to 20.67°, which lowers
  the Gibbs free energy barrier for heterogeneous nucleation and yields perovskite
  grains up to 828 nm.
counterfactual: Without EDTA complexation, plain SnO₂ yields only 18.93% PCE with
  electron mobility roughly one-third of E-SnO₂, trap density more than double, and
  average grain size of 309 nm—each factor independently limiting efficiency and driving
  hysteresis. The same EDTA approach applied to ZnO instead of SnO₂ triggers proton-transfer
  reactions at the perovskite/ZnO interface, destroying device performance.
enabling_conditions:
- SnO₂ must have vacant d-orbitals capable of accepting EDTA lone-pair electrons to
  form a stable five-membered ring chelate.
- The ETL surface must be sufficiently hydrophilic (contact angle below ~30°) to lower
  the heterogeneous nucleation barrier and promote large-grain perovskite growth.
- The ETL Fermi level must be closely aligned with the perovskite conduction band
  to maximize open-circuit voltage.
- Electron mobility of the ETL must approach or exceed hole mobility of the hole-transport
  layer to prevent charge accumulation and hysteresis.
- The EDTA–SnO₂ colloidal solution must remain chemically stable during processing
  (verified stable for at least 2 months).
problem_structure:
  objects: A planar thin-film heterostructure consisting of an electron-transport
    layer (SnO₂ or E-SnO₂), a perovskite absorber film, and a hole-transport layer
    sandwiched between transparent conducting electrodes. Key physical objects include
    the ETL/perovskite interface, grain boundaries within the perovskite film, and
    the Fermi-level alignment across the junction.
  unknown: The optimal ETL surface chemistry and nanostructure that simultaneously
    maximizes electron mobility, minimizes interfacial trap density, aligns energy
    levels, and promotes large-grain perovskite nucleation to achieve high PCE with
    negligible J–V hysteresis.
  constraints: The ETL must be processable at low temperature (≤60 °C drying) to enable
    flexible and tandem applications. The ETL must maintain good optical transmittance.
    The ETL/perovskite interface must avoid chemical reactions (e.g., proton transfer)
    that degrade the absorber. Charge extraction must be balanced between electrons
    and holes to eliminate hysteresis.
  objective: Maximize certified power conversion efficiency while minimizing current-density–voltage
    hysteresis and trap-assisted recombination in planar-geometry perovskite solar
    cells.
  regime: Thin-film planar heterojunction regime at room temperature and 1-sun illumination,
    with perovskite grain sizes in the hundreds of nanometers and ETL films a few
    tens of nanometers thick.
  invariants: The perovskite absorber composition and thickness are held constant
    across ETL variants. The hole-transport layer, electrode materials, and device
    architecture (planar n-i-p) are identical. Only the ETL surface chemistry changes,
    isolating its effect on charge extraction, nucleation, and recombination.
failed_attempts:
- approach: TiO₂ as electron-transport layer in planar PSCs
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: TiO₂ has electron mobility of only ~10⁻⁴ cm² V⁻¹ s⁻¹, roughly an
    order of magnitude slower than hole mobility in common hole-transport layers,
    causing severe charge accumulation at the TiO₂/perovskite interface and driving
    large J–V hysteresis.
  span: s:006
- approach: Fullerene-based inverted (p-i-n) planar architecture
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Fullerene-based inverted architectures achieve low hysteresis but
    yield lower power conversion efficiency and are very expensive, making them impractical
    for scalable high-efficiency devices.
  span: s:005
- approach: ETL-free planar-type PSCs
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Removing the ETL entirely reached only 14.14% PCE, confirming that
    a suitable ETL is critical for efficient charge extraction and high open-circuit
    voltage.
  span: s:005
- approach: Plain SnO₂ nanoparticle ETL (Ke et al.)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Plain SnO₂ improved over TiO₂ but its electron mobility of 9.92 ×
    10⁻⁴ cm² V⁻¹ s⁻¹ remained about an order of magnitude slower than hole mobility,
    still causing charge accumulation at the perovskite/ETL interface and hysteresis,
    and yielding only 16.02% PCE.
  span: s:006
- approach: EDTA complexed with ZnO as ETL
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Hydroxyl groups or acetate ligands on the ZnO surface reacted with
    the perovskite, triggering proton-transfer reactions at the perovskite/ZnO interface
    that led to poor device performance, making the EDTA approach non-transferable
    from ZnO to a functional ETL.
  span: s:007
operator_interface:
  requires:
  - A substrate material whose surface metal centers possess vacant d-orbitals capable
    of accepting lone-pair electron donation from a multidentate ligand
  - A downstream film-forming process whose nucleation quality is sensitive to substrate
    surface energy / contact angle
  - A ligand whose binding chemistry is selective for the substrate's surface metal
    (not reactive with downstream deposition chemistry)
  produces:
  - A substrate with simultaneously upgraded charge-carrier mobility, aligned energy-level
    offset, and reduced surface nucleation barrier relative to the unmodified substrate
  - A downstream film with larger characteristic grain size and reduced trap density
    due to denser nucleation on the modified surface
  conflicts_with:
  - Substrate whose surface functional groups undergo parasitic proton-transfer or
    acid-base reactions with the downstream deposition chemistry (e.g., ligand–substrate
    mismatch causing interfacial degradation)
  - Downstream process requiring high-temperature sintering that would decompose or
    desorb the surface ligand complex
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A multidentate ligand selectively chelates surface metal centers
    of a functional substrate, simultaneously modifying electronic structure (carrier
    mobility, energy-level alignment) and surface thermodynamics (wettability, nucleation
    barrier) of the substrate to improve the quality and performance of a subsequently
    deposited active layer.

    '
  before_state: 'A substrate material with moderate intrinsic charge-carrier mobility,
    suboptimal energy-level alignment with the active layer, and surface chemistry
    that imposes a high nucleation barrier, yielding a polycrystalline active film
    with small grains, high trap density, and charge accumulation at the interface.

    '
  obstacle: 'Three coupled deficiencies in the substrate—insufficient carrier mobility
    causing charge-transport mismatch and hysteresis, misaligned energy levels limiting
    open-circuit voltage, and unfavorable surface chemistry impeding high-quality
    active-layer growth—cannot be resolved independently by bulk doping or single-parameter
    tuning because each deficiency is rooted in the same surface electronic and chemical
    structure.

    '
  transformation: 'A multidentate chelating agent coordinates to vacant d-orbitals
    of surface metal cations via lone-pair electron donation, forming stable ring-chelate
    complexes that (a) modify the local density of states to boost carrier mobility
    by ~3×, (b) shift the Fermi level toward the active layer''s band edge, and (c)
    increase surface hydrophilicity, reducing the geometric factor f(θ) = (2 − 3 cos
    θ + cos³θ)/4 for heterogeneous nucleation and thereby lowering the nucleation
    energy barrier.

    '
  invariant_exploited: 'The geometric factor f(θ) governing heterogeneous nucleation
    is a monotonically increasing function of contact angle θ on [0, π/2]; reducing
    θ via surface chemistry modification provides a deterministic, geometry-invariant
    reduction in the nucleation barrier, independent of the specific crystallography
    of the deposited film.

    '
  cost_paid: 'Additional synthesis step (5 h stirring at 80 °C for ligand–substrate
    complexation); ligand must be chemically selective for the substrate''s surface
    metal and inert toward the downstream deposition chemistry; the chelate complex
    has finite shelf stability (~2 months demonstrated) beyond which ligand degradation
    may compromise reproducibility.

    '
  preconditions:
  - Substrate surface metal centers must possess accessible vacant d-orbitals (or
    equivalent Lewis-acid sites) for chelate coordination
  - The chelating ligand must not undergo parasitic acid-base or proton-transfer reactions
    with the active-layer precursor chemistry
  - The substrate processing temperature must remain below the thermal decomposition
    threshold of the ligand–substrate complex
  failure_modes:
  - Ligand–substrate chemical mismatch: if the substrate surface groups undergo proton-transfer
      reactions with the ligand or active layer (as demonstrated with ZnO), interfacial
      degradation destroys device performance rather than improving it
  - Ligand desorption or decomposition at elevated processing temperatures, reverting
    the substrate to its unmodified electronic and surface state
  - Over-chelation or ligand excess that passivates too deeply, introducing mid-gap
    states or insulating organic overlayer that blocks charge extraction
sources:
- id: PMC-6089874
  title: High efficiency planar-type perovskite solar cells with negligible hysteresis
    using EDTA-complexed SnO2
  url: https://doi.org/10.1038/s41467-018-05760-x
solves:
- P-high-efficiency-planar-type-perovskite-solar-cells-with-
uses:
- chelate-mediated-electronic-structure-tuning
- interfacial-wettability-driven-nucleation-control
- charge-mobility-mismatch-resolution
breaks_obstacle:
- charge-transport-mismatch-hysteresis
- energy-level-misalignment-voc-loss
- surface-chemistry-nucleation-barrier
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f787da19e36b
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 57.91
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-14
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Complexing EDTA with SnO₂ to form E-SnO₂ triples the electron mobility to 2.27 × 10⁻³ cm² V⁻¹ s⁻¹, aligns the Fermi level with the perovskite conduction band, and makes the surface more hydrophilic—simultaneously boosting planar-type PSC efficiency to a certified 21.52% with negligible hysteresis [s:002][s:015].
- **The Trick:** A five-membered ring chelate forms when EDTA's lone-pair electrons bind to Sn's vacant d-orbitals, shifting Sn 3d XPS peaks by ca. 0.16 eV and FTIR peaks by 12–49 cm⁻¹, which upgrades electron mobility, reduces interfacial trap density to 8.97 × 10¹⁵ cm⁻³, and lowers the contact angle to 20.67° for superior perovskite nucleation [s:010][s:012][s:013][s:018][s:020].
- **Counterfactual:** Without EDTA complexation, plain SnO₂ yields only 18.93% PCE with electron mobility of 9.92 × 10⁻⁴ cm² V⁻¹ s⁻¹, trap density of 1.93 × 10¹⁶ cm⁻³, and average perovskite grain size of 309 nm—each factor independently limiting efficiency and driving hysteresis [s:025][s:015][s:020][s:017].

## 1. What Was the Problem?
Planar-type perovskite solar cells lagged far behind mesoporous counterparts in power conversion efficiency and exhibited severe current density–voltage hysteresis [s:002]. The dominant electron-transport layer, TiO₂, has electron mobility of only ca. 10⁻⁴ cm² V⁻¹ s⁻¹, roughly an order of magnitude slower than the hole mobility of commonly used hole-transport layers at ca. 10⁻³ cm² V⁻¹ s⁻¹ [s:006]. This charge-transport mismatch causes electrons to accumulate at the TiO₂/perovskite interface, producing hysteresis and reducing efficiency [s:006]. Fullerene-based inverted architectures show low hysteresis but yield lower PCE and are very expensive [s:005]. ETL-free planar-type PSCs reached only 14.14% PCE, confirming the critical importance of a suitable ETL [s:005]. A suitable ETL must provide decent optical transmittance, matched energy levels with the perovskite to produce the expected open-circuit voltage, and high electron mobility to extract carriers effectively and avoid charge recombination [s:005]. Mesoporous devices require high-temperature sintering, which compromises low-cost advantages and limits application in flexible and tandem devices [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
SnO₂ had been demonstrated as an alternative ETL to replace TiO₂ because of its more suitable energy level relative to perovskite and higher electron mobility [s:006]. Ke et al. first used SnO₂ thin film as an ETL in regular planar-type PSCs and demonstrated a PCE of 16.02% with improved hysteresis [s:006]. However, even SnO₂'s electron mobility of 9.92 × 10⁻⁴ cm² V⁻¹ s⁻¹ remained about an order of magnitude slower than hole mobility, still causing charge accumulation at the perovskite/ETL interface and hysteresis [s:015][s:032]. EDTA had been employed to passivate ZnO-based ETLs in organic solar cells, but when the EDTA–ZnO layer was used in perovskite cells, hydroxyl groups or acetate ligands on the ZnO surface reacted with the perovskite, triggering proton transfer reactions at the perovskite/ZnO interface and leading to poor device performance [s:007]. The fundamental bottleneck was threefold: insufficient electron mobility in available ETLs, poor energy-level alignment limiting Voc, and unfavorable surface chemistry that impeded high-quality perovskite film growth [s:006][s:014][s:017].

## 3. What Solution Worked
EDTA was complexed with SnO₂ colloidal dispersion to form E-SnO₂, a five-membered ring chelate in which EDTA's lone-pair electrons occupy Sn's vacant d-orbitals [s:010]. The E-SnO₂ colloidal solution was prepared by mixing EDTA and SnO₂ solutions at a 1:1 volume ratio and stirring on a hot plate at 80 °C for 5 h, then spin-coated at 5000 rpm for 60 s and dried at 60 °C [s:038]. The resulting E-SnO₂ film exhibited electron mobility of 2.27 × 10⁻³ cm² V⁻¹ s⁻¹—about three times larger than pristine SnO₂ [s:015]. Its Fermi level was very close to the conduction band of perovskite, beneficial for enhancing Voc [s:014]. The surface became more hydrophilic upon EDTA treatment, decreasing the Gibbs free energy for heterogeneous nucleation and yielding perovskite grain sizes up to 828 nm on E-SnO₂ versus 309 nm on SnO₂ [s:017][s:018]. The champion planar-type PSC achieved a certified PCE of 21.52% (measured 21.60%) with negligible hysteresis, and a flexible device reached 18.28% PCE [s:002][s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Chelate formation:** EDTA's lone-pair electrons bind to Sn's vacant d-orbitals, forming a five-membered ring chelate confirmed by a new N peak at ca. 400 eV in XPS and a 0.16 eV shift in Sn 3d peaks [s:012]. FTIR peaks shift: O–Sn–O from 701 to 713 cm⁻¹, Sn–O from 549 to 563 cm⁻¹, C=O from 1673 to 1624 cm⁻¹ [s:013].
2. **Electron mobility boost:** SCLC measurements show E-SnO₂ electron mobility of 2.27 × 10⁻³ cm² V⁻¹ s⁻¹ versus 9.92 × 10⁻⁴ cm² V⁻¹ s⁻¹ for SnO₂ and 3.56 × 10⁻⁵ cm² V⁻¹ s⁻¹ for EDTA alone [s:015]. This threefold increase promotes electron transfer, reduces charge accumulation at the ETL/perovskite interface, and suppresses hysteresis [s:015].
3. **Fermi level alignment:** KPFM measurements show the Fermi level of E-SnO₂ is very close to the conduction band of perovskite, which enhances Voc [s:014]. The champion device achieves Voc = 1.11 V versus 1.10 V for SnO₂ and 1.08 V for EDTA [s:025].
4. **Surface wettability and nucleation:** E-SnO₂ shows the smallest contact angle at 20.67°, reducing the Gibbs free energy for heterogeneous nucleation via f(θ) = (2 − 3 cos θ + cos³θ)/4, promoting higher nucleation density and larger grain growth to 828 nm [s:018][s:017].
5. **Trap density reduction:** Trap density drops to 8.97 × 10¹⁵ cm⁻³ on E-SnO₂ versus 1.93 × 10¹⁶ cm⁻³ on SnO₂, related to low grain boundary density in the larger-grain perovskite film [s:020].
6. **Charge transfer and recombination:** EIS reveals the smallest transfer resistance Rtr of 14.8 Ω and largest recombination resistance Rrec of 443.3 Ω for E-SnO₂ devices [s:029]. Voc decay is slowest for E-SnO₂, confirming lowest recombination rate and longest carrier lifetime [s:028].
7. **Device performance:** Champion E-SnO₂ device achieves Jsc = 24.57 mA cm⁻², Voc = 1.11 V, FF = 0.792, PCE = 21.60% (certified 21.52%), with excellent repeatability across 30 devices (20.41 ± 0.55%) [s:025][s:024][s:026].
8. **Stability:** Unsealed E-SnO₂ devices degrade only 8% after 2880 h in ambient atmosphere and only 14% after 120 h under 100 mW cm⁻² irradiation, versus 26% and 62% degradation for SnO₂ devices [s:002][s:031].

## 5. Concrete Walkthrough / Core Equation
The Gibbs free energy for heterogeneous nucleation depends on the contact angle θ through the geometric factor f(θ) = (2 − 3 cos θ + cos³θ)/4 [s:018]. A smaller contact angle yields a smaller f(θ), which reduces the nucleation energy barrier and promotes denser nucleation and larger grain growth [s:018]. E-SnO₂ has a contact angle of 20.67°, the smallest among the three ETLs tested [s:018]. Below, we verify that f(θ) is monotonically decreasing for θ ∈ [0, π/2] and compute f(θ) for the reported contact angles, confirming that E-SnO₂'s smaller angle produces a lower nucleation barrier. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def f_theta(theta_rad):
    """Geometric factor for heterogeneous nucleation Gibbs free energy."""
    cos_t = np.cos(theta_rad)
    return (2 - 3 * cos_t + cos_t**3) / 4

# Verify boundary conditions: f(0) = 0 and f(pi/2) = 0.5
assert np.isclose(f_theta(0), 0.0), "f(0) should be 0"
assert np.isclose(f_theta(np.pi / 2), 0.5), "f(pi/2) should be 0.5"

# f(theta) is monotonically INCREASING for theta in [0, pi/2]:
# as theta increases, cos(theta) decreases, so f increases toward 0.5.
thetas_deg = [10, 20.67, 30, 45, 60, 80]
thetas_rad = np.radians(thetas_deg)
f_vals = [f_theta(t) for t in thetas_rad]
for i in range(len(f_vals) - 1):
    assert f_vals[i] < f_vals[i + 1], f"f should increase with theta"

# Compute f for E-SnO2 contact angle (20.67 deg) and verify it is small
f_esno2 = f_theta(np.radians(20.67))
assert f_esno2 < 0.1, f"f(20.67°) = {f_esno2:.4f} should be < 0.1"
print(f"f(20.67°) = {f_esno2:.4f} — confirms low nucleation barrier for E-SnO2")
```

## 6. Verification & Where It Breaks
The certified efficiency of 21.52% was confirmed by Newport, providing independent validation of the 21.60% measured value [s:002][s:025]. Repeatability was tested across 30 individual devices for each ETL, with E-SnO₂ showing a very small standard deviation of 0.55% in PCE (20.41 ± 0.55%) [s:026][s:024]. Hysteresis was tested across scan rates from 0.01 to 0.5 V s⁻¹, with J–V curves remaining almost identical regardless of scan rate and direction [s:032]. The E-SnO₂ colloidal solution showed high stability with no obvious difference in FTIR spectra after storage in ambient atmosphere for 2 months [s:010]. However, the flexible device's performance degrades when bending radius drops below 14 mm: at 12 mm radius PCE drops to 17.82%, and at 7 mm radius to 16.84%, attributed to conductivity degradation of the ITO layer [s:035]. The lower Jsc and FF of flexible devices relative to rigid devices are caused by the lower transparency and higher sheet resistance of PET/ITO substrates compared to glass/ITO [s:034]. The mechanism relies on EDTA chelating SnO₂ specifically; the same EDTA approach failed with ZnO because of proton transfer reactions at the perovskite/ZnO interface [s:007].
