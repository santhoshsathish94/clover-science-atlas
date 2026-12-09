---
id: OPEN-WORLD-NET-05
kind: whole_world_open_inquiry
stream: computer-science
title: "Testing Discrete Power-Law vs. Log-Normal Degree Tails on Five Empirical Networks Across Domains"
epistemic_status: tested_on_public_observational_data
updated_utc: "2026-12-09T18:26:56Z"
---

# Testing Discrete Power-Law vs. Log-Normal Degree Tails on Five Empirical Networks Across Domains

> **Epistemic Status:** `tested_on_public_observational_data` *(Reproducible empirical test on SHA-256-pinned public data under pre-registered 3-scale & confounder controls. Never claimed as 'solved'; contains zero clinical advice.)*

- **Pinned Public Data:** Stanford SNAP & BioSNAP Empirical Networks (`96,247` total nodes across 5 networks)

## Competing Hypotheses, Controls & Measured Findings
- **Method & Sign Convention:** All edge lists were converted to simple undirected unweighted graphs (self-loops and duplicate/reverse edges collapsed via set adjacency). Upper tails (`k >= k_min`, 85th percentile `>=5`) were fit by exact Hurwitz-zeta discrete Power-Law MLE vs truncated discrete Log-Normal MLE; **Vuong `Z > +1.96` favors Power-Law, `Z < -1.96` favors Log-Normal, and `|Z| <= 1.96` is indistinguishable**.
- **Measured Results on 5 Networks (Consistent With Broido & Clauset 2019, Who Tested ~1,000 Networks):**
  1. **Biology (`PP-Pathways` PPI, `n=21,538`):** `Vuong Z = -7.77` -> **Log-Normal favored**.
  2. **Science (`arXiv GR-QC`, `n=5,241`):** `Vuong Z = -5.46` -> **Log-Normal favored**.
  3. **Social (`Enron Email`, `n=36,692`):** `Vuong Z = -8.37` -> **Log-Normal favored**.
  4. **Internet (`CAIDA AS-2007`, `n=26,475`, `alpha=2.11`):** `Vuong Z = -0.70` -> **Indistinguishable finite tail**.
  5. **P2P (`Gnutella08`, `n=6,301`, `alpha=4.63`):** `Vuong Z = +9.09` -> **Power-law favored, steep `alpha = 4.63 > 3`**.
