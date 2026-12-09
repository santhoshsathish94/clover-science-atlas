---
id: OPEN-WORLD-CHEM-04
kind: whole_world_open_inquiry
stream: chemistry
title: "Separating Family/Functional Scatter From Held-Out Outliers in Brønsted-Evans-Polanyi Surface Catalysis"
epistemic_status: tested_on_public_observational_data
updated_utc: "2026-12-09T18:31:16Z"
---

# Separating Family/Functional Scatter From Held-Out Outliers in Brønsted-Evans-Polanyi Surface Catalysis

> **Epistemic Status:** `tested_on_public_observational_data` *(Reproducible empirical test on SHA-256-pinned public data under pre-registered 3-scale & confounder controls. Never claimed as 'solved'; contains zero clinical advice.)*

- **Pinned Public Data:** DTU CAMD / SUNCAT `catapp.db` (`3,269` reactions, `sha256:11bfc2a2f5563035`) + `adsorption.db` (`200` `RPA+EXX` benchmarks, `sha256:2ea151bbf599868f`)

## Competing Hypotheses, Controls & Measured Findings
- **Prior Art & Data Hygiene:** Brønsted–Evans–Polanyi (BEP) linear relations are well known in surface catalysis to be reaction-family and geometry specific (Nørskov, Bligaard et al.). In `adsorption.db`, column `RPA_adsorp` omits exact exchange `EXX_adsorp`; `RPA_EXX_adsorp` is total `RPA+EXX`.
- **Apples-to-Apples Matched Comparison on Identical `n = 625` Reactions (`338` of `963` activated dissociations sit in sparse strata `n < 8` and are excluded from both sides of the matched comparison; full-`963` pooled `MAE = 0.649 eV`, `56.28% > 0.40 eV`):**
  1. **Naive Cross-Family / Cross-Functional Pooled Fit on Same `n = 625`:** `MAE = 0.721 eV`, with **`61.92%`** exceeding `0.40 eV`.
  2. **Matched `(reaction, XC functional, facet)` Strata on Same `n = 625` (`60` strata, size range `8..14`, median `n = 10`):** In-sample `MAE = 0.105 eV` (`3.20% > 0.40 eV`); **exact Leave-One-Out held-out `LOO-CV MAE = 0.134 eV` (`5.38x` lower MAE) and held-out `>0.40 eV` outliers = `7.36%` (`8.41x` reduction from `61.92%` on the exact same `625` reactions)**.
  3. **DFT Functional Spread vs Gold-Standard `RPA+EXX` (`n = 200`):** `MAE(PBE - RPA_EXX) = 0.189 eV`, `MAE(RPBE - RPA_EXX) = 0.212 eV`, while `|RPBE - LDA|` on the *same* surface averages **`0.866 eV`**.
