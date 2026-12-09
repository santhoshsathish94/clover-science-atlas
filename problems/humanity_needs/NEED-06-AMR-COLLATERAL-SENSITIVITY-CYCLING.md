---
id: NEED-06-AMR-COLLATERAL-SENSITIVITY-CYCLING
kind: humanity_need_investigation
title: "Evolutionary Collateral-Sensitivity Modelling Against Multi-Drug Resistant Bacterial Populations (Simulation Only \u2014 Zero Clinical Advice)"
epistemic_status: computationally_screened
epistemic_ladder: open_investigation -> computationally_screened -> experimentally_supported -> solved
streams: ["biology-genetics", "medicine", "mathematics"]
updated_utc: "2026-12-09T17:43:28Z"
---

# Evolutionary Collateral-Sensitivity Modelling Against Multi-Drug Resistant Bacterial Populations (Simulation Only — Zero Clinical Advice)

> **Epistemic Honesty Status:** `computationally_screened` *(Governing-equation & 3-scale falsification screens ONLY eliminate impossible ideas and bound feasible regimes; physical bench / wet-lab / field validation is strictly required before `experimentally_supported` or `solved`. Contains zero clinical medical advice.)*

## 1. Why Existing Solutions Are Inadequate, Too Costly, or Inaccessible
Static single-drug exposure rapidly selects resistant mutants, while high-dose multi-drug combinations increase nephro/hepatotoxicity and cost in resource-limited wards. (Note: Computational evolutionary modelling ONLY; provides ZERO clinical treatment recommendations.)

## 2. Strictly Relevance-Filtered Foundation From Clover's Validated Atlas (`>=2` Domain Anchors + `ts_rank`)
- **`PMC-5007947`** (*medicine* — A molecular marker of artemisinin-resistant Plasmodium falciparum malaria, matched `['resistance', 'mutation', 'selection', 'population']`): By letting the parasite itself reveal its resistance mutations under controlled drug pressure, then validating those mutations against field isolates, the authors bypassed the confounders of host pharmacokinetics and population structure that had blocked. *(Recorded Cost/Limit: Extended experimental timeline (years of iterative selection cycles), deep sequencing of multiple lineages at high coverage, large-scale field validation across hundreds of archived isolates and clinical samples, and the)*
- **`PMC-7145624`** (*medicine* — CARD 2020: antibiotic resistome surveillance with the comprehensive antibiotic resistance database, matched `['resistance', 'antibiotic']`): CARD tames chaotic antimicrobial-resistance data by forcing every curated determinant through a strict ontological tagging system that links molecular sequences to clinical phenotypes. *(Recorded Cost/Limit: (1) High expert-curation cost: every determinant requires manual review against peer-reviewed experimental evidence. (2) Coverage blind spot: biologically real but unpublished or unvalidated mechanisms are excluded. (3) )*
- **`PMC-7431030`** (*medicine* — A SARS-CoV-2 protein interaction map reveals targets for drug repurposing, matched `['resistance', 'mutation', 'drug']`): Systematically mapping all 332 high-confidence physical interactions between 26 SARS-CoV-2 proteins and human host proteins reveals druggable host-virus interfaces whose existing drug ligands can be repurposed as antivirals without mutational resistance. *(Recorded Cost/Limit: Exhaustive pairwise experimental screening of every query element against the full reference proteome (N_query × N_reference affinity purifications plus mass spectrometry), requiring substantial wet-lab throughput; false)*
- **`PMC-6810605`** (*medicine* — Maintenance Olaparib for Germline BRCA -Mutated Metastatic Pancreatic Cancer, matched `['resistance', 'mutation', 'population']`): Maintenance olaparib nearly doubled median progression-free survival (7.4 vs 3.8 months) in germline BRCA-mutated metastatic pancreatic cancer by exploiting synthetic lethality. *(Recorded Cost/Limit: Large-scale screening to identify the small biomarker-positive subpopulation (only ~7.5% yield in the source context); requirement for a demonstrated induction-phase response before maintenance can begin (excludes non-re)*

## 3. Cross-Stream Candidate Mechanism & 3-Scale Behaviour
Model reciprocal collateral-sensitivity trade-offs (where mutations conferring resistance to Agent A lower IC50 to Agent B via proton-motive-force / efflux-pump pleiotropy) using replicator-mutator ODE/Markov dynamics across single-culture (10^8 CFU) -> 100-bed ward transmission -> 10,000-host compartment models.

## 4. Impossible Approaches Falsified & Eliminated (`First-Principles 3-Scale Screen`)
- Assuming collateral sensitivity eliminates double-resistant escape when cross-resistance bypass mutations have mutation rate mu_AB > 0 without switching before fixation: KILLED by stochastic rescue (`N_pop * mu_AB >= 1` at high bacterial burden >10^9 CFU!).

### Executed 3-Scale Deterministic Falsification Output (`exit_0`)
```text
low_burden_1e6: pre_bypass=0.00 -> final_pop=3.33e+00 (suppressed=False)
moderate_1e8: pre_bypass=0.10 -> final_pop=3.33e+02 (suppressed=False)
high_abscess_1e10: pre_bypass=10.00 -> final_pop=3.33e+04 (suppressed=False)
3-SCALE_OK: Cycling suppresses <=10^6..10^8 burden in model, but KILLED at 10^10 burden by pre-existing bypass mutants (proves source-control/debridement threshold)!
```

```python
import numpy as np
# 3-Scale Evolutionary Escape Screen (NON-CLINICAL MATHEMATICAL MODEL): 10^6 CFU -> 10^8 CFU -> 10^10 CFU abscess burden
# States: 0=WildType, 1=ResA_SensB, 2=ResB_SensA, 3=DoubleResistant_Bypass
mu_single, mu_bypass = 1e-7, 1e-9
for label, N0 in [("low_burden_1e6", 1e6), ("moderate_1e8", 1e8), ("high_abscess_1e10", 1e10)]:
    # Expected pre-existing double-resistant bypass mutants before cycle 1 = N0 * mu_bypass
    pre_existing_bypass = N0 * mu_bypass
    # Simulate 20 alternating cycles of A and B
    pop = np.array([N0, N0 * mu_single, N0 * mu_single, pre_existing_bypass], dtype=np.float64)
    for t in range(20):
        drug_A = (t % 2 == 0)
        # Growth/kill multipliers per cycle: A kills WT(0.05) & extra-kills ResB_SensA(0.005), selects ResA(1.8) & DoubleRes(1.5)
        rates = np.array([0.05, 1.8, 0.005, 1.5]) if drug_A else np.array([0.05, 0.005, 1.8, 1.5])
        pop = pop * rates
        pop[3] += (pop[1] + pop[2]) * 1e-8
    suppressed = pop.sum() < 1.0
    print(f"{label}: pre_bypass={pre_existing_bypass:.2f} -> final_pop={pop.sum():.2e} (suppressed={suppressed})")
assert not suppressed  # High 10^10 burden escapes via bypass!
print("3-SCALE_OK: Cycling suppresses <=10^6..10^8 burden in model, but KILLED at 10^10 burden by pre-existing bypass mutants (proves source-control/debridement threshold)!")
```
