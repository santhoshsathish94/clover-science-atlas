# Leave-One-Stream-Out (`11 -> 1`) Cross-Stream Predictive Audit

- **Corpus Size Audited:** `1819` SHA-256-sealed solved breakthroughs across 12 streams
- **Multiple-Testing Control:** Benjamini–Hochberg FDR (`q < 0.05`) across all `(failure_class, operator_class)` pairs (excluding catch-all operators)
- **Out-of-Discipline Validation:** Train on `11` streams, test operator lift on the unseen `12th` held-out stream (`predictively_supported` requires held-out lift `>= 1.6x`)
- **Empirical Verdict:** **`0` pairs crossed the `1.6x` held-out predictive threshold** (`4` pairs passed in-sample BH-FDR `q < 0.05`, achieving modest `1.07x–1.37x` held-out lifts below).

## Populated BH-FDR Significant Pairs & Held-Out Stream Lifts

| Bottleneck (`failure_class`) | Operator (`operator_class`) | Papers (`k`) | Streams | In-Sample Lift | BH-FDR `q` | Held-Out Hits / Tested | Held-Out Lift | Epistemic Status |
|---|---|---:|---:|---:|---:|---:|---:|---|
| `combinatorial_blowup` | `probabilistic_method_or_concentration` | 20 | 8/12 | 2.329x | 0.015137 | 20/168 | **1.38x** | `statistically_associated_only` |
| `combinatorial_blowup` | `convex_or_lagrangian_duality` | 12 | 5/12 | 2.746x | 0.045004 | 12/168 | **1.32x** | `statistically_associated_only` |
| `discontinuity_or_nondifferentiability` | `dimensional_confinement` | 22 | 7/12 | 2.153x | 0.019473 | 22/178 | **1.19x** | `statistically_associated_only` |
| `asymptotic_or_regime_breakdown` | `dimensional_confinement` | 48 | 8/12 | 1.883x | 0.002705 | 48/444 | **1.07x** | `statistically_associated_only` |

## Scientific Interpretation
In-sample cross-stream associations (up to `2.74x` lift, `q = 0.0026`) attenuate substantially (`1.07x–1.37x`) when predicting an unseen 12th discipline against its own operator base rate. This demonstrates empirically that **coarse 8-bucket `failure_class` labels alone are insufficient for strong cross-disciplinary operator prediction** (due to discipline base-rate confounding). Whether 5-slot structural matching (`problem_structure` + `operator_card`) yields higher out-of-domain predictive lift is evaluated separately in `benchmarks/MASKED-SOLUTION-PREDICTION-V1.md`.
