---
id: OPEN-WORLD-PHYS-01
kind: whole_world_open_inquiry
stream: physics
title: "Testing Redshift-Bin H0 Drift & Within-Bin (H0, Omega_m) Degeneracy in Pantheon+SH0ES Supernovae"
epistemic_status: tested_on_public_observational_data
updated_utc: "2026-12-09T18:26:56Z"
---

# Testing Redshift-Bin H0 Drift & Within-Bin (H0, Omega_m) Degeneracy in Pantheon+SH0ES Supernovae

> **Epistemic Status:** `tested_on_public_observational_data` *(Reproducible empirical test on SHA-256-pinned public data under pre-registered 3-scale & confounder controls. Never claimed as 'solved'; contains zero clinical advice.)*

- **Pinned Public Data:** `Pantheon+SH0ES.dat` (`sha256:1cb0fc379ef066af`) + `1701x1701` `STAT+SYS.cov` (`sha256:abf806d966485e64`)

## Competing Hypotheses, Controls & Measured Findings
- **Competing Claims:** Several binned SN Ia analyses report a ~1.5–2 km/s/Mpc downward trend in $H_0$ with redshift $z$, whereas standard full-covariance cosmological analyses argue $H_0$ shows no significant evolution once correlated systematics and $(H_0, \Omega_m)$ coupling are controlled.
- **Measured Across 3 Redshift Scales (`0.01-0.07`, `0.07-0.30`, `0.30-2.30`):**
  1. Global full-covariance Cholesky GLS fit (`N=1,701`): $\Omega_m = 0.3315$, $H_0 = 73.535 \pm 1.007\text{ km/s/Mpc}$ ($\chi^2/\text{dof} = 0.877$).
  2. Joint 3-bin full-covariance fit holding $\Omega_m = 0.3315$ (estimated from the full Pantheon+ dataset): Low-$z$ `$73.413`, Mid-$z$ `$73.79`, High-$z$ `$73.276` -> **no detectable drift (`+0.137 km/s/Mpc`, `0.32 sigma`)**.
  3. **One Mechanism Capable of Producing Apparent Drift Reproduced:** Re-fitting $(H_0, \Omega_m)$ independently inside each narrow redshift slice allows $\Omega_m$ to trade off against $H_0$ (`Om = 0.544` low-$z$, `0.360` mid-$z$, `0.385` high-$z$), pulling apparent $H_0$ from `73.52` (mid-$z$) to `71.97` (high-$z$).
