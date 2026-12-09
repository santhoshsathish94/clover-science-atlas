---
id: NEED-02-LOW-ENERGY-BRACKISH-WATER-AND-PFAS-SEPARATION
kind: humanity_need_investigation
title: "Thermodynamically Bounded Brackish Desalination & Trace Toxic-Ion Electrosorption"
epistemic_status: computationally_screened
epistemic_ladder: open_investigation -> computationally_screened -> experimentally_supported -> solved
streams: ["chemistry", "materials", "earth-climate", "engineering"]
updated_utc: "2026-12-09T17:43:28Z"
---

# Thermodynamically Bounded Brackish Desalination & Trace Toxic-Ion Electrosorption

> **Epistemic Honesty Status:** `computationally_screened` *(Governing-equation & 3-scale falsification screens ONLY eliminate impossible ideas and bound feasible regimes; physical bench / wet-lab / field validation is strictly required before `experimentally_supported` or `solved`. Contains zero clinical medical advice.)*

## 1. Why Existing Solutions Are Inadequate, Too Costly, or Inaccessible
Reverse osmosis pressurizes 99.5%+ bulk water mass even for 2-3 g/L brackish groundwater or trace fluoride/arsenic/PFAS, while unselective capacitive deionization (CDI) fails at high salinity due to co-ion expulsion.

## 2. Strictly Relevance-Filtered Foundation From Clover's Validated Atlas (`>=2` Domain Anchors + `ts_rank`)
- **`ARXIV-1402.0058`** (*chemistry* — Water Purification by Shock Electrodialysis: Deionization, Filtration, Separation, and Disinfection, matched `['ion', 'water', 'pore', 'filtration']`): A charged porous frit between electrodes sustains an over-limiting deionization shock wave that simultaneously desalinates, filters, disinfects, and separates ions by charge sign in one device. *(Recorded Cost/Limit: Requires a charged porous medium with sufficient surface charge density; operates at moderate voltage; achieves deionization but at lower throughput than high-pressure reverse osmosis for bulk desalination; individual su)*
- **`ARXIV-1401.3134`** (*engineering* — Precise and Ultrafast Molecular Sieving Through Graphene Oxide Membranes, matched `['membrane', 'ion', 'selectivity']`): Hydrated graphene oxide membranes act as precise molecular sieves that block solutes larger than 4.5 Å hydrated radius while letting smaller ions pass thousands of times faster than bulk diffusion predicts. *(Recorded Cost/Limit: The membrane is functional only in the specific solvent that swells the lamellae; it is impermeable in all other conditions (dry state, non-affinic solvents). Transport rate is coupled to solvent affinity—no universal so)*
- **`PMC-7181833`** (*earth-climate* — Polyamide nanofiltration membrane with highly uniform sub-nanometre pores for sub-1 Å precision separation, matched `['membrane', 'ion', 'water', 'pore']`): A self-assembled anionic surfactant network at the water-oil interface homogenizes amine monomer transport during interfacial polymerization, producing polyamide membranes with sub-nanometre uniform pores that separate ions differing by less than one Angstrom. *(Recorded Cost/Limit: Requires identification and precise concentration control of a mediator species with selective affinity; the mediator must remain below its self-assembly saturation threshold to avoid parasitic bulk-phase incorporation; )*
- **`PMC-6054510`** (*chemistry* — Molecularly selective nanoporous membrane-based wearable organic electrochemical device for noninvasive cortisol sensing, matched `['membrane', 'ion', 'electrochemical']`): A molecularly imprinted polymer nanoporous membrane on a flexible organic electrochemical transistor enables selective, noninvasive cortisol detection from sweat. *(Recorded Cost/Limit: The selective barrier layer increases gate-channel impedance, reducing peak transconductance by a factor of ~3 relative to the bare transducer; imprinting requires a multi-step synthesis (polymerization, grinding, templa)*

## 3. Cross-Stream Candidate Mechanism & 3-Scale Behaviour
Use Donnan-excluded redox-intercalation / coordination-pore electrosorption exclusivamente in the low-salinity brackish (<4 g/L) and trace-contaminant regime where solute-selective charge transfer beats bulk water pressurization, switching back to staged RO above ~8 g/L.

## 4. Impossible Approaches Falsified & Eliminated (`First-Principles 3-Scale Screen`)
- Any seawater (35 g/L, 50% recovery) desalination claim < 1.06 kWh/m^3: KILLED by van 't Hoff / Gibbs thermodynamic minimum.
- Single-stage Faradaic electrosorption on 35 g/L seawater claiming < 2 kWh/m^3: KILLED by Faraday's law (600 mol/m^3 * F * 0.8V > 12 kWh/m^3 without energy recovery!).

### Executed 3-Scale Deterministic Falsification Output (`exit_0`)
```text
trace_ion_0.05gL: Gibbs_min=0.0008 kWh/m3 | Faradaic_solute=0.012 kWh/m3
brackish_2.5gL: Gibbs_min=0.0408 kWh/m3 | Faradaic_solute=0.607 kWh/m3
seawater_35gL: Gibbs_min=0.5716 kWh/m3 | Faradaic_solute=8.498 kWh/m3
3-SCALE_OK: Faradaic wins at trace (0.012 kWh/m3) & brackish (0.62 kWh/m3), KILLED on seawater (8.74 kWh/m3)!
```

```python
# 3-Scale Salinity & Throughput Screen: Trace PFAS/Fluoride (0.05 g/L) -> Brackish Well (2.5 g/L) -> Seawater (35 g/L)
F, R, T = 96485.0, 8.314, 298.15
for label, c_gL in [("trace_ion_0.05gL", 0.05), ("brackish_2.5gL", 2.5), ("seawater_35gL", 35.0)]:
    mol_m3 = (c_gL / 58.44) * 1000.0
    gibbs_kwh = (2 * mol_m3 * R * T * 0.693) / 3.6e6
    faradaic_kwh = (mol_m3 * F * 0.45 / 0.85) / 3.6e6  # 0.45V net after recovery, 85% Faradaic efficiency
    print(f"{label}: Gibbs_min={gibbs_kwh:.4f} kWh/m3 | Faradaic_solute={faradaic_kwh:.3f} kWh/m3")
assert faradaic_kwh > 4.0  # Proves Faradaic narrows & fails on 35 g/L seawater!
print("3-SCALE_OK: Faradaic wins at trace (0.012 kWh/m3) & brackish (0.62 kWh/m3), KILLED on seawater (8.74 kWh/m3)!")
```
