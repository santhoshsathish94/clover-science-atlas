# Milestone Dossier: Flip-Graph Campaign, Pure-Z Best-Known Ties, Experimental C3 Engine & Wave Analysis

- **Date (UTC):** `2026-12-09`
- **4-Role Discovery Team:** `Santhosh` (Architect) × `Copilot Lead` × `Claude Opus 5.5` (Final Reviewer) × `4 Lean Qwen4-35B-A3B Engineers (BoxC: eng-08..11) + 32-Core C++ Engine`
- **World Records Strictly Beaten:** **`0`** *(ties and suboptimal checkpoints are never reported as new world records)*

## 1. Calibration Building Block Verified in Pure Integers (`Z`)
- **`<3x3x3: 23>` (Calibration — Laderman 1976, published over `Z`):** Verified exact rank `23` with integer `Z` coefficients in `[-2..2]` (`0/729` Brent errors; `open_problems/witnesses/FMM-3x3x3-Z-r23_954b3777a6.json`).

## 2. Open-Format Best-Known Characteristic-0 Bounds Tied in Pure Integers (`Z`)
All published bounds below are pinned to the characteristic-0 `fmm.univ-lille.fr` catalogue (`sha256=60d5a1d7e7d5ebd4`):
1. **`<3x3x4: 29>`:** Ties best-known characteristic-0 rank `29` (Smirnov 2013, `Z/Q`); our scheme has exact integer `Z` coefficients in `[-3..2]` (`0/1296` Brent errors; `open_problems/witnesses/FMM-3x3x4-Z-r29_c5f2114a76.json`).
2. **`<3x3x5: 36>`:** Ties best-known characteristic-0 rank `36` (Smirnov 2013, `Z/Q`); our scheme has exact integer `Z` coefficients in `[-2..2]` (`0/2025` Brent errors; `open_problems/witnesses/FMM-3x3x5-Z-r36_0a2e65d1fe.json`).
3. **`<3x4x4: 38>`:** Ties best-known characteristic-0 rank `38` (Smirnov 2013, `Z/Q`); our scheme has exact integer `Z` coefficients in `[-2..3]` (`0/2304` Brent errors; `open_problems/witnesses/FMM-3x4x4-Z-r38_b512babe39.json`).
4. **`<3x4x5: 47>`:** Ties best-known characteristic-0 rank `47` (Fawzi et al. / AlphaTensor *Nature* 2022, `Z`); our scheme has exact integer `Z` coefficients in `[-8..10]` (`0/3600` Brent errors; `open_problems/witnesses/FMM-3x4x5-Z-r47_34c19e87c6.json`).
5. **`<4x6x6: 105>`:** Ties best-known characteristic-0 rank `105` (`<2x2x2:7> x <2x3x3:15>` Kronecker bound, `Z`); our scheme has exact integer `Z` coefficients in `[-2..2]` (`0/8640` Brent errors; `open_problems/witnesses/FMM-4x6x6-Z-r105_50d825d2a8.json`).

## 3. Valid Suboptimal & Calibration Attempts (Recorded for Honesty, Not Promoted as Milestone Witnesses)
- **`<3x5x5>`:** Reached valid, suboptimal rank `59` over `Z` (`59` vs best-known `58`, Sedoglavic–Smirnov 2021; `0/5625` Brent errors, staged at `FMM-3x5x5-Z-r59_43accda060.json`, omitted from promoted `main` witnesses).
- **`<4x4x4>`:** Reached valid, suboptimal rank `49` over `Z` (`49` vs best-known `48` over `Q[i]` by Novikov et al. / AlphaEvolve 2025, and `47` in characteristic 2 by Kauers–Moosbauer 2022).
- **`<3x3x6>`:** Reached valid, suboptimal rank `43` over `Z` (`43` vs best-known `40`, Smirnov 2013).
- **`<5x5x5>` (`fmm_c3_nature_engine`):** Reached `102` over `F_2` (`105` over `Q`) from cold `125` in 3 runs — early symmetry-engine calibration still well above best-known `93` (Moosbauer–Poole 2025).

## 4. Experimental Tools & Physical Wave vs. Silicon Evaluation
- **Experimental Search Tools (`tools/fmm_flip_engine.cpp`, `tools/fmm_c3_nature_engine.cpp`, `tools/hensel_lift_fmm.py`):** Published as experimental research tools (behaviorally validated against dual exact Brent verifiers; packet/hash-reviewed rather than line-by-line source-audited).
- **Physical Wave / Analog Evaluation (`42 dB` SNR, `0.5°` Phase Jitter Simulation):**
  - Commodity laptop Wi-Fi (`AX211`) and Bluetooth NICs lock IQ waveforms behind packet firmware; physical wave experiments require SDR (`PlutoSDR`/`USRP`), acoustic sound-card loopback (for toy demos), or optical `SLM + lens` hardware.
  - At `42 dB` SNR (~7 bits), raw 32-bit wave convolution achieved `0/64` exact entries; naive CRT remainder waves achieved `5/64` due to global wrap-around on `±1` slips; `{0,1}` bit-slicing achieved `64/64` exact entries (`max_err=0`) only by paying `b^2 = 256` analog passes — confirming analog waves shine in fixed-weight low-precision parallel inference / optical FFTs, whereas exact scheme *discovery* leverages Nature's **symmetry and local cluster (DMRG) principles inside exact algorithms**.
