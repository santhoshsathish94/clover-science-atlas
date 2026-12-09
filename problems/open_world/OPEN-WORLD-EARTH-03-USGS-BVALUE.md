---
id: OPEN-WORLD-EARTH-03
kind: whole_world_open_inquiry
stream: earth-climate
title: "Testing Pre-Mainshock Gutenberg-Richter b-Value Drops Under Cascade Decontamination on USGS Catalogs"
epistemic_status: tested_on_public_observational_data
updated_utc: "2026-12-09T18:26:56Z"
---

# Testing Pre-Mainshock Gutenberg-Richter b-Value Drops Under Cascade Decontamination on USGS Catalogs

> **Epistemic Status:** `tested_on_public_observational_data` *(Reproducible empirical test on SHA-256-pinned public data under pre-registered 3-scale & confounder controls. Never claimed as 'solved'; contains zero clinical advice.)*

- **Pinned Public Data:** USGS ComCat FDSN Catalogs: California `M>=3.5` (`n=2,721`), Japan-Kuril `M>=4.7` (`n=5,453`), Global Crustal `M>=5.2` (`n=10,387`)

## Competing Hypotheses, Controls & Measured Findings
- **Method & Completeness Cutoff:** Conservative fixed completeness thresholds (`Mc = 3.5` California, `4.7` Japan-Kuril, `5.2` Global shallow `<=70 km`, chosen `0.2-0.3` mag units above the API fetch floor) with Aki–Utsu MLE (`b = log10(e) / (mean(M) - (Mc - 0.05))`) on strictly causal `80`-event windows preceding each mainshock.
- **Measured Across 3 Spatial Scales:**
  1. **California (`M>=6.0`):** Raw `ROC-AUC = 0.469 (p = 0.613, n=7)` -> Decontaminated `ROC-AUC = 0.388 (p = 0.828, n=6)`.
  2. **Japan-Kuril (`M>=6.8`):** Raw `ROC-AUC = 0.575 (p = 0.107, n=24)` -> Decontaminated `ROC-AUC = 0.426 (p = 0.808, n=12)`.
  3. **Global (`M>=7.3`):** Naive raw windows show **`p = 0.0005` (`ROC-AUC = 0.627`, `n=67`)**, **because `46/67` events occur within 90 days after a preceding `M>=7.3` mainshock!** Removing 90-day cascade events leaves `n=21` independent mainshocks where the drop is **not statistically significant (`p = 0.122`, `ROC-AUC = 0.575`; low statistical power at `n=21` rather than proof of zero effect)**.
