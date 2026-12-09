# Clover Whole-World Open Scientific Inquiries (`Physics`, `Biology`, `Earth`, `Chemistry`, `Networks`, `Medicine`)

- **Updated (UTC):** `2026-12-09T18:26:56Z`
- **Guiding Principle (`GOLDEN_RULE.md`):** Test disputed questions across nature on SHA-256-pinned public data across 3 scales, disclosing limitations and prior art plainly.

| ID | Field | Question Tested | Measured Finding & Disclosed Scope (`tested_on_public_observational_data`) |
|---|---|---|---|
| `OPEN-WORLD-PHYS-01` | Physics / Cosmology | Redshift-bin $H_0$ drift in `Pantheon+` (`1,701` SNe) | **No detectable drift (`0.32 sigma`)** under full `1701x1701` covariance with $\Omega_m=0.3315$ fixed from full data; reproduces one mechanism (within-bin $(H_0,\Omega_m)$ trade-off) that creates apparent `73.52 -> 71.97` drift. |
| `OPEN-WORLD-BIO-02` | Biology (`AnAge` `627` spp.) | `3/4` vs `2/3` vs curvature in metabolic scaling | **Replicates Kolokotrones et al. (*Nature*, 2010) convex curvature in mammals (`p = 6.6e-11`)** (`0.58 -> 0.69 -> 0.79` across mass scales) while birds follow `0.655 ± 0.010` (`~2/3`). *(Partial family demeaning only; no temperature normalization.)* |
| `OPEN-WORLD-EARTH-03` | Earth (`18,561` USGS quakes) | Pre-mainshock Gutenberg-Richter $b$-value drop | Naive global `M>=7.3` signal (`p = 0.0005`, `n=67`) reflects `46/67` 90-day cascade events; after decontamination (`n=21`), **`p = 0.122` (not significant; low statistical power at `n=21`)**; Japan `p=0.81`, CA `p=0.83`. |
| `OPEN-WORLD-CHEM-04` | Chemistry (`catapp.db` + `adsorption.db`) | Family-specific BEP linearity vs XC/pooling scatter | On the exact same `625` reactions (`60` strata `n=8..14`, `338` in `<8` strata disclosed), pooled `MAE=0.721 eV` (`61.92% > 0.4 eV`) drops **`8.41x`** to **held-out `LOO-CV MAE = 0.134 eV` (`7.36% > 0.4 eV`)**; `|RPBE - LDA|` spread averages `0.866 eV`. |
| `OPEN-WORLD-NET-05` | Networks (`96,247` nodes) | Power-law vs Log-Normal tails (on 5 networks) | Consistent with Broido & Clauset (2019, ~1,000 networks) on 5 simple undirected graphs: Biology PPI (`Z=-7.77`), GR-QC (`Z=-5.46`), Email (`Z=-8.37`) favor Log-Normal (`Z<-1.96`); AS-2007 indistinguishable (`Z=-0.70`). |
| `OPEN-WORLD-MED-06` | Epidemiology (`NHEFS` `1,629` smokers) | Pilot adjustment illustration on NHEFS teaching cohort | All-smoker ~10-yr cohort (cannot test never-smoker general-population paradox); adjusted Under-50 Obese OR = `2.61` (`[1.21, 5.64]`), while `65+` (`n=54`) is statistically uninformative (`[0.21, 3.18]`). *(Zero clinical advice.)* |
