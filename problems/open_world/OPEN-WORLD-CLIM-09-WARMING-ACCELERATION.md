# OPEN-WORLD-CLIM-09: Post-2010 Global Surface Warming Rate Change After ENSO & Major Volcanic Cooling Checks

- **Disputed Scientific Question & Literature Knot Origin:** Has global mean surface warming steepened after `~2010` — the specific inflection knot proposed in the literature by **Hansen et al. (*Oxford Open Climate Change*, 2023)**, debated against **Rahmstorf, Foster & Cazenave (2017 / 2024)** and **Samset et al. (*Commun. Earth Environ.*, 2024)** — once interannual ENSO variability (`2023–2024` El Niño) and pre-2010 stratospheric volcanic cooling (`1982` El Chichón, `1991` Mt. Pinatubo) are accounted for?
- **Official Public Data & Time Resolution:** **Annual (`Jan–Dec` calendar-year mean)** NASA GISS Surface Temperature Analysis v4 (`GLB.Ts+dSST.csv`) paired with **annual-mean** NOAA CPC Oceanic Niño Index (`oni.ascii.txt`; SHA-256 prefixes recorded in JSON).
- **Statistical Method:** Piecewise-linear hinge regression at the literature-defined `2010` knot (`max(0, year - 2010)`) on **annual** observations with **Newey–West HAC (`max_lag = 3 years`)** autocorrelation-robust standard errors.

## Nested Baseline-Start Sensitivity Windows (`1970–2025`, `1975–2025`, `1980–2025` — Overlapping Sensitivity Checks, Not Independent Samples)
- **Nested Window `1970–2025` (Annual `J-D` means):**
  - Raw annual GISS: `0.1729 -> 0.3285 °C/dec` (`delta = +0.155 °C/dec`, `HAC p = 0.0007`)
  - Annual ENSO-adjusted: `0.1719 -> 0.3243 °C/dec` (`delta = +0.152 °C/dec`, `HAC p = 0.0004`)
  - Annual ENSO-adjusted + stratospheric volcanic years masked (`1982–1983` El Chichón, `1991–1993` Mt. Pinatubo): `0.1714 -> 0.3151 °C/dec` (**`delta = +0.144 °C/dec`, `HAC p = 0.0005`**)
- **Nested Window `1975–2025` (Annual `J-D` means):**
  - Raw annual GISS: `0.1734 -> 0.3278 °C/dec` (`delta = +0.154 °C/dec`, `HAC p = 0.0021`)
  - Annual ENSO-adjusted: `0.1762 -> 0.3194 °C/dec` (`delta = +0.143 °C/dec`, `HAC p = 0.002`)
  - Annual ENSO-adjusted + stratospheric volcanic years masked (`1982–1983` El Chichón, `1991–1993` Mt. Pinatubo): `0.1745 -> 0.3115 °C/dec` (**`delta = +0.137 °C/dec`, `HAC p = 0.0026`**)
- **Nested Window `1980–2025` (Annual `J-D` means):**
  - Raw annual GISS: `0.1617 -> 0.3383 °C/dec` (`delta = +0.176 °C/dec`, `HAC p = 0.0009`)
  - Annual ENSO-adjusted: `0.1671 -> 0.3279 °C/dec` (`delta = +0.161 °C/dec`, `HAC p = 0.0019`)
  - Annual ENSO-adjusted + stratospheric volcanic years masked (`1982–1983` El Chichón, `1991–1993` Mt. Pinatubo): `0.1588 -> 0.3237 °C/dec` (**`delta = +0.165 °C/dec`, `HAC p = 0.0011`**)

## Honest Verdict & Disclosed Limitations
- **Finding:** On annual GISS v4 means, the post-2010 linear slope change at the Hansen et al. (2023) `2010` knot remains positive (`+0.137` to `+0.165 °C/dec`, annual `Newey–West HAC lag-3 p = 0.0005..0.0026`) after both NOAA ONI ENSO regression and masking the `1982–1983` (El Chichón) and `1991–1993` (Mt. Pinatubo) volcanic cooling years.
- **Limitations:**
  1. The three start-year windows (`1970+`, `1975+`, `1980+`) share `46–56` overlapping annual observations and are **nested sensitivity checks**, not independent confirmations.
  2. Total solar irradiance (`~11-year` solar cycle, e.g., Foster & Rahmstorf 2011) and continuous stratospheric aerosol optical depth (`SAOD`, e.g., `2022` Hunga Tonga water-vapor / moderate volcanic perturbations) are not explicitly regressed here.
  3. Statistical slope steepening depends on a piecewise-linear hinge vs continuous quadratic / `ARFIMA` long-memory noise specification and cannot by itself separate **anthropogenic aerosol unmasking** (East Asian `SO2` reductions + `2020` IMO marine fuel sulfur cap) from **internal multidecadal Pacific/Atlantic variability**.
