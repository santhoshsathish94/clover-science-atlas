---
id: OPEN-WORLD-BIO-02
kind: whole_world_open_inquiry
stream: biology-genetics
title: "Replicating Convex Curvature & Taxon Divergence Against Universal 3/4 vs 2/3 Metabolic Scaling in AnAge"
epistemic_status: tested_on_public_observational_data
updated_utc: "2026-12-09T18:26:56Z"
---

# Replicating Convex Curvature & Taxon Divergence Against Universal 3/4 vs 2/3 Metabolic Scaling in AnAge

> **Epistemic Status:** `tested_on_public_observational_data` *(Reproducible empirical test on SHA-256-pinned public data under pre-registered 3-scale & confounder controls. Never claimed as 'solved'; contains zero clinical advice.)*

- **Pinned Public Data:** HAGR `AnAge` Public Database (`627` species, `0.76 g` to `3,672 kg`, `sha256:e3ddb66e32e973a7`)

## Competing Hypotheses, Controls & Measured Findings
- **Prior Art & Competing Claims:** West–Brown–Enquist predict a `3/4` exponent, Rubner predicts `2/3`, and Kolokotrones et al. (*Nature*, 2010) reported convex upward curvature in mammalian log-log metabolic scaling.
- **Measured Replication & Limitations Disclosed:**
  1. **Birds (`Aves`, `n=171`, `3 g - 100 kg`):** Linear slope = **`0.6549 ± 0.0097`** with no detectable curvature (`p = 0.616`), consistent with `2/3` (`ΔAIC` rejects `3/4` by `+73.9` AIC units).
  2. **Mammals (`Mammalia`, `n=422`, `2.4 g - 3,672 kg`):** **Replicates the Kolokotrones et al. (*Nature*, 2010) convex curvature** (`c_2 = +0.0365`, `p = 6.62e-11`, beating `3/4` by `+65.1` AIC, `2/3` by `+67.0` AIC, and linear by `+41.0` AIC), shifting across 3 mass scales from `0.583 ± 0.062` (`<50 g`) -> `0.690 ± 0.016` (`50 g - 5 kg`) -> `0.794 ± 0.049` (`>=5 kg`).
  3. **Methodological Limitations Disclosed:** Within-family demeaning (`0.724 ± 0.015` across `26` families, `n=296`) provides only a partial taxonomic control (not full tree-based phylogenetic GLS), and Boltzmann body-temperature normalization was not applied because temperature entries are missing for many species in AnAge.
