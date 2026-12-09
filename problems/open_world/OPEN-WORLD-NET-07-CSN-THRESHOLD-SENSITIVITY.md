# OPEN-WORLD-NET-07: CSN KS-Optimal Tail-Threshold Bias & Empirical Sensitivity (Autonomous Tension Follow-Up)

- **Origin:** Spawned autonomously by `BoxC` tension card `ARXIV-2611.16817` (*Fitting Heavy-Tailed Distributions: Problems and Prospects of the Clauset-Shalizi-Newman Framework*) following `OPEN-WORLD-NET-05`'s fixed `p85` sensitivity disclosure.
- **Method:** Exact discrete Hurwitz-zeta MLE + Vuong log-likelihood ratio (`Power-Law` vs truncated `Log-Normal`) under Clauset–Shalizi–Newman (`CSN`, *SIAM Rev.* 2009) `KS`-minimizing `k_min*`, reporting tail sample size `n_tail` on every fit.

## 1. Synthetic Ground-Truth Preferential Attachment Across 3 Scales (`m = 3`, True Asymptotic `alpha = 3.0`)
- **`N = 2,000` nodes (`k_min* = 4`, `n_tail = 1220`, `KS = 0.0141`):** `alpha_MLE = 2.722` (`bias = -0.278`), `Vuong Z = -0.877` -> **`INDISTINGUISHABLE`**.
- **`N = 20,000` nodes (`k_min* = 5`, `n_tail = 8008`, `KS = 0.0088`):** `alpha_MLE = 2.776` (`bias = -0.224`), `Vuong Z = -1.41` -> **`INDISTINGUISHABLE`**.
- **`N = 100,000` nodes (`k_min* = 8`, `n_tail = 16782`, `KS = 0.0054`):** `alpha_MLE = 2.857` (`bias = -0.143`), `Vuong Z = -1.212` -> **`INDISTINGUISHABLE`**.
- **Mechanism:** Finite-size maximum-degree truncation (`k_max ~ sqrt(N)`) bends the empirical upper tail slightly downward, causing pure unbounded power-law MLE to underestimate `alpha` (`2.72 -> 2.86`) and preventing Vuong's test from separating a finite BA graph from a curved Log-Normal even at `N = 100,000`.

## 2. Re-Test of All 5 Empirical Real-World Networks (`CSN KS-Optimal k_min*` vs Fixed `p85`)
- **`Scale1_Bio_Yeast_Interactome`:** `p85` (`k>=55`, `n_tail=3278`): `LOGNORMAL_FAVORED` (`alpha=2.39`, `Z=-7.769`) -> `CSN KS` (`k_min*=237`, `n_tail=418`, `KS=0.0431`): **`INDISTINGUISHABLE`** (`alpha=3.581`, `Z=-0.745`, `changed=True`)
- **`Scale1_Tech_P2P_Gnutella08`:** `p85` (`k>=13`, `n_tail=956`): `POWER_LAW_FAVORED` (`alpha=4.631`, `Z=9.089`) -> `CSN KS` (`k_min*=11`, `n_tail=1890`, `KS=0.0666`): **`POWER_LAW_FAVORED`** (`alpha=4.741`, `Z=6.785`, `changed=False`)
- **`Scale2_Collab_Physics_GrQc`:** `p85` (`k>=9`, `n_tail=835`): `LOGNORMAL_FAVORED` (`alpha=2.489`, `Z=-5.462`) -> `CSN KS` (`k_min*=3`, `n_tail=2929`, `KS=0.0441`): **`LOGNORMAL_FAVORED`** (`alpha=2.113`, `Z=-7.688`, `changed=False`)
- **`Scale2_Tech_Internet_AS2007`:** `p85` (`k>=5`, `n_tail=2536`): `INDISTINGUISHABLE` (`alpha=2.111`, `Z=-0.701`) -> `CSN KS` (`k_min*=9`, `n_tail=1252`, `KS=0.0114`): **`LOGNORMAL_FAVORED`** (`alpha=2.095`, `Z=-2.455`, `changed=True`)
- **`Scale3_Social_Email_Enron`:** `p85` (`k>=11`, `n_tail=5777`): `LOGNORMAL_FAVORED` (`alpha=1.998`, `Z=-8.368`) -> `CSN KS` (`k_min*=8`, `n_tail=7853`, `KS=0.0326`): **`LOGNORMAL_FAVORED`** (`alpha=1.973`, `Z=-8.335`, `changed=False`)

## Honest Verdict & Power Caveat
- **`2 / 5` empirical networks changed categorical Vuong verdict** between `p85` and `CSN KS-optimal k_min*`:
  - `Bio_Yeast_Interactome` shifted from `LOGNORMAL_FAVORED (Z = -7.77, n_tail = 3,278)` at `k >= 55` to `INDISTINGUISHABLE (Z = -0.75, n_tail = 418)` at `k_min* = 237` (where the `7.8x` reduction in tail size `n_tail = 418` lowers statistical power to distinguish functional forms).
  - `Tech_Internet_AS2007` shifted from `INDISTINGUISHABLE (Z = -0.70, n_tail = 2,536)` at `k >= 5` to `LOGNORMAL_FAVORED (Z = -2.46, n_tail = 1,252)` at `k_min* = 9`.
- **Invariant Finding:** Across both `p85` and `CSN KS-optimal` selection rules, **`0 / 5` empirical networks fall in the canonical `2 < alpha < 3` `POWER_LAW_FAVORED` regime** (`Gnutella` remains super-steep `alpha = 4.94` at `k_min* = 11`).
