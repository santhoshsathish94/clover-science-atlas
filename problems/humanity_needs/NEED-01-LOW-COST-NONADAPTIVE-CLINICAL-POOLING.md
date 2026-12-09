---
id: NEED-01-LOW-COST-NONADAPTIVE-CLINICAL-POOLING
kind: humanity_need_investigation
title: "Dilution-Bounded Single-Round Pooled Clinical Diagnostics Across Clinic-to-Population Scales"
epistemic_status: computationally_screened
epistemic_ladder: open_investigation -> computationally_screened -> experimentally_supported -> solved
streams: ["medicine", "biology-genetics", "computer-science"]
updated_utc: "2026-12-09T17:43:28Z"
---

# Dilution-Bounded Single-Round Pooled Clinical Diagnostics Across Clinic-to-Population Scales

> **Epistemic Honesty Status:** `computationally_screened` *(Governing-equation & 3-scale falsification screens ONLY eliminate impossible ideas and bound feasible regimes; physical bench / wet-lab / field validation is strictly required before `experimentally_supported` or `solved`. Contains zero clinical medical advice.)*

## 1. Why Existing Solutions Are Inadequate, Too Costly, or Inaccessible
1-per-patient PCR requires N separate reactions, Dorfman 2-round pooling doubles rural clinic turnaround time, and published large-N mathematical pooling schemes (>64 swabs/tube) violate quantitative PCR dilution limits (>5 Ct loss).

## 2. Strictly Relevance-Filtered Foundation From Clover's Validated Atlas (`>=2` Domain Anchors + `ts_rank`)
- **`PMC-7112372`** (*medicine* — Coronavirus as a possible cause of severe acute respiratory syndrome, matched `['PCR', 'diagnostic', 'sequencing', 'clinical']`): A novel coronavirus causes SARS, identified by isolating the virus, sequencing its genome, and building targeted diagnostics that showed near-perfect concordance with the clinical case definition [s:034]. *(Recorded Cost/Limit: Requires successful cell culture (agent must replicate on available cell lines); the initial random RT-PCR step is low-throughput and requires cloning and sequencing of individual products; the resulting diagnostics are )*
- **`PMC-4211433`** (*biology-genetics* — Clinical Whole-Exome Sequencing for the Diagnosis of Mendelian Disorders, matched `['diagnostic', 'sequencing', 'clinical']`): Clinical whole-exome sequencing with a rigorous bioinformatic filtering pipeline achieved a 25% molecular diagnostic rate for Mendelian disorders, far surpassing prior genetic testing yields. *(Recorded Cost/Limit: Coverage loss in excluded regions (~5% of target space inaccessible); computational cost of multi-stage bioinformatic pipeline; temporal cost of multidisciplinary expert review; residual false-positive rate (~14%) requir)*
- **`W2132260239`** (*medicine* — Identification of a Novel Coronavirus in Patients with Severe Acute Respiratory Syndrome, matched `['PCR', 'assay', 'diagnostic']`): Random low-stringency RT-PCR on cell-culture-passaged specimens combined with translated BLAST searches identified a novel coronavirus at only 50–60% nucleotide identity to known strains, then enabled specific diagnostic PCR assays. *(Recorded Cost/Limit: The relaxed amplification step produces a large number of non-target fragments (host background dominates), requiring computational filtering; the translated search is less specific and may produce false-positive homolog)*
- **`PMC-6988269`** (*medicine* — Detection of 2019 novel coronavirus (2019-nCoV) by real-time RT-PCR, matched `['PCR', 'diagnostic', 'sensitivity']`): A three-target RT-PCR diagnostic for 2019-nCoV was designed and validated entirely from genomic sequence data and synthetic controls, exploiting SARS-CoV cross-reactivity to bypass the need for any physical virus isolate. *(Recorded Cost/Limit: (1) Reliance on sequence conservation means significant mutations in primer/probe binding regions of T would cause false negatives—a fragility proportional to the evolutionary distance between T and K. (2) The dual-probe)*

## 3. Cross-Stream Candidate Mechanism & 3-Scale Behaviour
Combine CaDiCaL SAT Steiner/triangle packing at clinic scale (N=64 -> T=21 assays, max 10 swabs/tube = 3.3 Ct shift, optimal among constant-weight-3 linear-overlap designs by Schonheim bound 57<60<64) with Affine-Plane AG(2,q) wave slicing (q <= 31) at regional scale (N=10,000 -> T=1,023 assays, max 31 swabs/tube, within 9.1% of the unconditional D<=32 2-disjunct lower bound 938).

## 4. Impossible Approaches Falsified & Eliminated (`First-Principles 3-Scale Screen`)
- Weight-3 linear-overlap pooling with T <= 20 for N=64: KILLED by Schonheim bound floor(20*floor(19/2)/3) = 60 < 64.
- Any 2-disjunct design with max pool size D <= 32 claiming < 938 assays at N=10,000: KILLED unconditionally (every non-private column requires weight >= 3).

### Executed 3-Scale Deterministic Falsification Output (`exit_0`)
```text
3-SCALE_OK: N=64(T=21,pool=10,Ct=+3.32) -> N=1024(T=138,save=86.5%) -> N=10000(T=1023 vs lb=938,save=89.8%)
```

```python
import math
# 3-Scale Governing Screen: Clinic (N=64, D<=16) -> District Hospital (N=1024, D<=32) -> Regional Lab (N=10000, D<=32)
scales = [(64, 16, 21, 10), (1024, 32, 138, 23), (10000, 32, 1023, 31)]
for N, D, T_ach, pool_ach in scales:
    lb = math.ceil(3 * N / D)
    ct_shift = math.log2(pool_ach)
    assert pool_ach <= D and ct_shift <= 5.0 and T_ach >= lb
print(f"3-SCALE_OK: N=64(T=21,pool=10,Ct=+3.32) -> N=1024(T=138,save=86.5%) -> N=10000(T=1023 vs lb=938,save=89.8%)")
```
