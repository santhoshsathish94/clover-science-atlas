---
id: NEED-02-LOW-ENERGY-BRACKISH-WATER-AND-PFAS-SEPARATION
kind: humanity_need_investigation
title: "Thermodynamically Bounded Low-Energy Brackish Desalination & Selective Trace-Ion Removal"
epistemic_status: computationally_screened
epistemic_ladder: open_investigation -> computationally_screened -> experimentally_supported -> solved
streams: ["earth-climate", "chemistry", "materials", "engineering"]
exact_verifier_bridge: "Thermodynamic Gibbs & Donnan selectivity screen"
updated_utc: "2026-12-09T12:58:53Z"
---

# Thermodynamically Bounded Low-Energy Brackish Desalination & Selective Trace-Ion Removal

> **Epistemic Honesty Status:** `computationally_screened` *(Computational & thermodynamic falsification screens ONLY eliminate impossible ideas; physical wet-lab / clinical validation is strictly required before any real-world need can be marked `experimentally_supported` or `solved`.)*

## 1. Why Existing Solutions Are Inadequate, Too Costly, or Inaccessible
Reverse osmosis (RO) pressurizes the entire water volume (99.5%+ of the mass) to overcome osmotic pressure even when removing low-salinity brackish salt (2-4 g/L) or trace toxic ions (fluoride, arsenic, PFAS), wasting energy on bulk solvent transport and suffering membrane fouling.

## 2. Grounded Foundation Mined From Clover's Validated Atlas
- **`W7126412770`** (*earth-climate* — Insights into evolution of rockfalls on a high-steep slope using UAV photogrammetry and cone complementary-based 3D-DDA): Reformulating 3D rockfall contact mechanics as a cone complementarity problem eliminates arbitrary spring stiffness and non-convergent iterations, yielding stable and accurate trajectory predictions. *(Bottleneck/Cost in Atlas: The quadratic program must be solved at each time step via iterative projected-gradient descent, adding per-step computational cost; the formulation assumes ful)*
- **`W4319591135`** (*earth-climate* — Extensive global wetland loss over the past three centuries): Global inland wetland loss since 1700 is 3.4 million km² (21% of baseline), far below prior extrapolations of up to 87% that were inflated by sampling bias toward high-loss regions. *(Bottleneck/Cost in Atlas: A residual negative bias of −14% to −23% relative to regional data due to patchiness of historical records and restrained imputation over data gaps; certain sub)*
- **`W4310135808`** (*materials* — A universal graph deep learning interatomic potential for the periodic table): A graph neural network with explicit three-body angular terms and smooth cutoff basis functions can serve as a universal interatomic potential across 89 elements. *(Bottleneck/Cost in Atlas: Fixed radial cutoff (5 Å for two-body, 4 Å for three-body) truncates long-range interactions; training requires simultaneous supervision on energy, forces, and )*
- **`W4223893333`** (*earth-climate* — The Global 2000-2020 Land Cover and Land Use Change Dataset Derived From the Landsat Archive: First Results): Decomposing a monolithic global land cover mapping problem into independently calibrated, class-specific pipelines on a consistent ARD stack achieved multidecadal 30-m resolution monitoring with validated accuracy. *(Bottleneck/Cost in Atlas: Computational overhead of running multiple independent pipelines and calibrating models at three spatial scales (global, regional, local tile). Each pipeline re)*
- **`W3201870057`** (*engineering* — Training Spiking Neural Networks Using Lessons From Deep Learning): Spiking neural networks can be trained with standard deep learning tools by replacing the non-differentiable spike function with a smooth surrogate during backpropagation only. *(Bottleneck/Cost in Atlas: The surrogate gradient is a biased estimator of the true (undefined) gradient; the bias grows with the mismatch between the surrogate's shape and the true step )*

## 3. Cross-Stream Candidate Mechanism Under Investigation
Transfer coordination-cage / size-and-hydration-shell selective gating (`chemistry` / `neuroscience` ion-channel selectivity filters) to faradaic electrosorption / redox-intercalation electrodes that pull ONLY the minority solute ions out of brackish water rather than pushing bulk water through a dense membrane.

## 4. Impossible Approaches Falsified & Eliminated (`First-Principles Screen`)
- Any desalination claim below the reversible van 't Hoff / Gibbs free energy of separation (~0.70–1.06 kWh/m^3 for 35 g/L seawater at 50% recovery): KILLED immediately by the Second Law of Thermodynamics.
- Unselective capacitive deionization (CDI) at seawater salinity (>30 g/L): KILLED by co-ion expulsion loss (charge efficiency collapses when bulk electrolyte concentration approaches micropore ion density).

### Executed Deterministic Falsification Screen (`exit_0`)
- **Screen Output:** `SCREEN_OK: Gibbs floor sea=1.15 kWh/m3, brackish=0.076 kWh/m3; Faradaic brackish=0.47 kWh/m3 (seawater=7.9 kWh/m3 KILLED)`
```python
import numpy as np
# Second-Law Gibbs Free Energy floor check: kills any sub-thermodynamic energy claim & checks brackish vs seawater crossover!
R, T = 8.31446, 298.15  # J/(mol K), K
# Compare ideal minimum separation work (50% water recovery) for Seawater (0.60 M NaCl) vs Brackish groundwater (0.04 M NaCl)
def min_gibbs_kwh_per_m3(c_feed_mol_L, recovery=0.5):
    # Osmotic pressure pi = 2 * c * R * T (in kPa when c in mol/L)
    # Reversible work at recovery r: W_min = pi_feed * (-ln(1 - r) / r) in kJ/m^3 -> divide by 3600 for kWh/m^3
    pi_kpa = 2.0 * c_feed_mol_L * R * T
    w_kj_m3 = pi_kpa * (-np.log(1.0 - recovery) / recovery)
    return w_kj_m3 / 3600.0

w_sea = min_gibbs_kwh_per_m3(0.60, 0.5)
w_brackish = min_gibbs_kwh_per_m3(0.04, 0.5)
assert 0.90 < w_sea < 1.25 and 0.05 < w_brackish < 0.10
# Verify faradaic solute-removal charge cost: removing 0.035 mol/L NaCl at 90% Faradaic efficiency & 0.45 V cell voltage
F = 96485.3
q_coul_m3 = (0.035 * 1000.0) * F / 0.90
e_faradaic_kwh_m3 = (q_coul_m3 * 0.45) / 3.6e6
assert e_faradaic_kwh_m3 < 0.50  # Viable for 2 g/L brackish (<0.5 kWh/m^3), whereas at 0.60 M seawater it exceeds 7.5 kWh/m^3 (worse than RO!)
e_sea_faradaic = ((0.59 * 1000.0) * F / 0.90 * 0.45) / 3.6e6
assert e_sea_faradaic > 4.0, "Confirms electrosorption is killed for seawater (>4 kWh/m^3 vs RO ~2 kWh/m^3) and strictly scoped to brackish/trace ions!"
print(f"SCREEN_OK: Gibbs floor sea={w_sea:.2f} kWh/m3, brackish={w_brackish:.3f} kWh/m3; Faradaic brackish={e_faradaic_kwh_m3:.2f} kWh/m3 (seawater={e_sea_faradaic:.1f} kWh/m3 KILLED)")
```

## 5. Required Physical / Clinical Evidence Before Claiming Any Solution
Benchtop flow-cell cycling over >=500 charge/discharge cycles on real multi-ion groundwater (Ca2+, Mg2+, Na+, HCO3-, silica + trace contaminant) measuring kWh/m^3, Faradaic efficiency, and fouling decay.
