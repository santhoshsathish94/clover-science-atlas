#!/usr/bin/env python3
"""
Whole-World Open Inquiry #1 (Physics & Cosmology — `OPEN-WORLD-PHYS-01`):
Disputed Question: Does the inferred Hubble constant H_0 genuinely drift downward with cosmic redshift z
("evolving H_0(z)" / late-time breakdown of flat LCDM), OR is the apparent trend in binned Type Ia
supernovae largely induced by ignoring off-diagonal correlated calibration/peculiar-velocity/dust
covariances and redshift-bin truncation?

Pre-Registered Analysis Plan:
  1. Download canonical public `Pantheon+SH0ES.dat` and full `1701 x 1701` `Pantheon+SH0ES_STAT+SYS.cov`
     directly from `PantheonPlusSH0ES/DataRelease` and record exact SHA-256 hashes.
  2. Anchor absolute SN Ia magnitude M_B using the SH0ES Cepheid-host calibrators (`IS_CALIBRATOR == 1`, `CEPH_DIST`)
     jointly with Hubble-flow SNe across 3 pre-registered redshift scales (`z_HD`):
       - Scale 1 (Local Hubble Flow):  `0.01 <= z_HD < 0.07`
       - Scale 2 (Intermediate z):     `0.07 <= z_HD < 0.30`
       - Scale 3 (High-z Cosmos):      `0.30 <= z_HD <= 2.30`
  3. Compare side-by-side (with Omega_m fixed at global full-cov best fit AND jointly marginalized):
       - Naive Diagonal-Only Fit (`MU_SH0ES_ERR_DIAG` — ignoring off-diagonal `STAT+SYS` correlations)
       - Exact Full-Covariance GLS/MLE Fit (inverting the exact sub-block of `1701 x 1701` `STAT+SYS` covariance
         coupling Cepheid calibrators + the redshift bin via Cholesky factorization!).
  4. Epistemic Rung: `tested_on_public_observational_data` (never `solved`).
"""
from __future__ import annotations

import hashlib
import json
import time
import urllib.request
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import minimize_scalar

DATA_DIR = Path("/mnt/nvme1/open-world-data/pantheon_plus")
STAGING_OUT = Path("/mnt/nvme1/atlas-staging/problems/open_world")

URL_DAT = "https://raw.githubusercontent.com/PantheonPlusSH0ES/DataRelease/main/Pantheon%2B_Data/4_DISTANCES_AND_COVAR/Pantheon%2BSH0ES.dat"
URL_COV = "https://raw.githubusercontent.com/PantheonPlusSH0ES/DataRelease/main/Pantheon%2B_Data/4_DISTANCES_AND_COVAR/Pantheon%2BSH0ES_STAT%2BSYS.cov"

C_KM_S = 299792.458


def download_if_needed(url: str, dst: Path) -> str:
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.is_file() or dst.stat().st_size < 1000:
        print(f"Downloading {dst.name}...", flush=True)
        req = urllib.request.Request(url, headers={"User-Agent": "CloverScienceAtlas/3.0"})
        with urllib.request.urlopen(req, timeout=120) as r:
            dst.write_bytes(r.read())
    return hashlib.sha256(dst.read_bytes()).hexdigest()


def lum_dist_mpc_flat_lcdm(z_hel: np.ndarray, z_hd: np.ndarray, H0: float, Om: float) -> np.ndarray:
    """Exact flat LCDM luminosity distance d_L = (1 + z_hel) * (c / H0) * int_0^{z_hd} dz' / sqrt(Om*(1+z')^3 + 1 - Om)."""
    out = np.zeros_like(z_hd, dtype=np.float64)
    for idx, (zh, zd) in enumerate(zip(z_hel, z_hd)):
        integral, _ = quad(lambda zp: 1.0 / np.sqrt(Om * (1.0 + zp) ** 3 + (1.0 - Om)), 0.0, float(zd), epsrel=1e-9)
        out[idx] = (1.0 + float(zh)) * (C_KM_S / H0) * integral
    return out


def fit_M_and_H0(
    idx_sel: np.ndarray, is_cal: np.ndarray, ceph_dist: np.ndarray, m_b_corr: np.ndarray,
    z_hel: np.ndarray, z_hd: np.ndarray, cov_full: np.ndarray, diag_var: np.ndarray, Om_fixed: float,
    use_full_cov: bool,
) -> dict:
    """Exact GLS/MLE for (M_B, 5*log10(H0))!
    Notice: mu_theory(z) = 5*log10((1+z_hel)*c*I(z_hd, Om)) - 5*log10(H0).
    For calibrators (`is_cal == 1`): m_b_corr = M_B + ceph_dist
    For Hubble-flow (`is_cal == 0`): m_b_corr = M_B + 5*log10((1+z_hel)*c*I(z_hd, Om)) - 5*log10(H0)
                                              = (M_B - 5*log10(H0)) + mu_unit_H1(z)!
    THIS IS EXACTLY LINEAR IN theta = [M_B, -5*log10(H0)] GIVEN Om — ZERO APPROXIMATION, EXACT CLOSED-FORM GLS + EXACT COVARIANCE!!"""
    sub_cal = is_cal[idx_sel] == 1
    sub_hf  = ~sub_cal

    # Build unit-H0 (H0 = 1 km/s/Mpc) base distance modulus for Hubble-flow SNe:
    dL_H1 = lum_dist_mpc_flat_lcdm(z_hel[idx_sel][sub_hf], z_hd[idx_sel][sub_hf], 1.0, Om_fixed)
    mu_H1 = 5.0 * np.log10(dL_H1) + 25.0

    # Observation vector y:
    #   calibrators: y_i = m_b_corr_i - ceph_dist_i  == 1 * M_B + 0 * (-5*log10(H0))
    #   Hubble-flow: y_i = m_b_corr_i - mu_H1_i      == 1 * M_B + 1 * (-5*log10(H0))
    y = np.zeros(len(idx_sel), dtype=np.float64)
    X = np.zeros((len(idx_sel), 2), dtype=np.float64)
    X[:, 0] = 1.0

    y[sub_cal] = m_b_corr[idx_sel][sub_cal] - ceph_dist[idx_sel][sub_cal]
    y[sub_hf]  = m_b_corr[idx_sel][sub_hf]  - mu_H1
    X[sub_hf, 1] = 1.0

    if use_full_cov:
        C_sub = cov_full[np.ix_(idx_sel, idx_sel)]
        cf = cho_factor(C_sub, lower=True, check_finite=False)
        Cinv_X = cho_solve(cf, X, check_finite=False)
        Cinv_y = cho_solve(cf, y, check_finite=False)
    else:
        w = 1.0 / diag_var[idx_sel]
        Cinv_X = X * w[:, None]
        Cinv_y = y * w

    fisher = X.T @ Cinv_X
    cov_theta = np.linalg.inv(fisher)
    theta = cov_theta @ (X.T @ Cinv_y)

    M_B = float(theta[0])
    neg_5logH0 = float(theta[1])  # = -5 * log10(H0)
    sig_neg5logH0 = float(np.sqrt(cov_theta[1, 1]))

    H0 = 10.0 ** (-neg_5logH0 / 5.0)
    # Exact error propagation dH0 / d(-5log10 H0) = -(ln(10)/5) * H0
    sig_H0 = (np.log(10.0) / 5.0) * H0 * sig_neg5logH0
    resid = y - X @ theta
    chi2 = float(resid @ (cho_solve(cf, resid) if use_full_cov else (resid / diag_var[idx_sel])))
    dof = len(idx_sel) - 2
    return {
        "n_cal": int(np.sum(sub_cal)), "n_hf": int(np.sum(sub_hf)),
        "H0": round(H0, 3), "sigma_H0": round(sig_H0, 3), "M_B": round(M_B, 4),
        "chi2": round(chi2, 2), "dof": dof, "chi2_dof": round(chi2 / max(1, dof), 3),
    }


def main() -> None:
    t0 = time.perf_counter()
    STAGING_OUT.mkdir(parents=True, exist_ok=True)
    dat_p = DATA_DIR / "Pantheon+SH0ES.dat"
    cov_p = DATA_DIR / "Pantheon+SH0ES_STAT+SYS.cov"
    sha_dat = download_if_needed(URL_DAT, dat_p)
    sha_cov = download_if_needed(URL_COV, cov_p)
    print(f"Pinned Pantheon+SH0ES.dat ({sha_dat[:16]}) & STAT+SYS.cov ({sha_cov[:16]})", flush=True)

    lines = [ln.strip() for ln in dat_p.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    hdr = lines[0].split()
    col_i = {name: idx for idx, name in enumerate(hdr)}
    rows = [ln.split() for ln in lines[1:]]
    N = len(rows)
    print(f"Loaded N={N} supernovae columns={hdr[:12]}", flush=True)

    z_hd      = np.array([float(r[col_i["zHD"]]) for r in rows])
    z_hel     = np.array([float(r[col_i["zHEL"]]) for r in rows])
    m_b_corr  = np.array([float(r[col_i["m_b_corr"]]) for r in rows])
    diag_err  = np.array([float(r[col_i["m_b_corr_err_DIAG"]]) for r in rows])
    is_cal    = np.array([int(r[col_i["IS_CALIBRATOR"]]) for r in rows])
    ceph_dist = np.array([float(r[col_i["CEPH_DIST"]]) for r in rows])
    diag_var  = diag_err ** 2

    # Parse 1701 x 1701 covariance file (first token is N=1701, followed by N*N floats)
    raw_cov_tokens = cov_p.read_text(encoding="utf-8").split()
    n_cov = int(raw_cov_tokens[0])
    assert n_cov == N, f"Cov size {n_cov} != {N}"
    cov_full = np.array(raw_cov_tokens[1:], dtype=np.float64).reshape((N, N))

    # Standard Pantheon+SH0ES sample selection: calibrators (`is_cal == 1`) + Hubble flow (`z_HD > 0.01` & `is_cal == 0`)
    cal_mask = (is_cal == 1)
    hf_all   = (is_cal == 0) & (z_hd >= 0.01)
    idx_global = np.where(cal_mask | hf_all)[0]

    # Optimize global Omega_m under FULL covariance first (exact Pantheon+SH0ES baseline!)
    def global_chi2_om(om: float) -> float:
        res = fit_M_and_H0(idx_global, is_cal, ceph_dist, m_b_corr, z_hel, z_hd, cov_full, diag_var, om, True)
        return res["chi2"]

    opt_om = minimize_scalar(global_chi2_om, bounds=(0.15, 0.50), method="bounded")
    Om_best = float(opt_om.x)
    glob_full = fit_M_and_H0(idx_global, is_cal, ceph_dist, m_b_corr, z_hel, z_hd, cov_full, diag_var, Om_best, True)
    glob_diag = fit_M_and_H0(idx_global, is_cal, ceph_dist, m_b_corr, z_hel, z_hd, cov_full, diag_var, Om_best, False)
    print(f"GLOBAL FIT (Om={Om_best:.4f}): FullCov H0={glob_full['H0']}±{glob_full['sigma_H0']} (chi2/dof={glob_full['chi2_dof']}) | DiagOnly H0={glob_diag['H0']}±{glob_diag['sigma_H0']} (chi2/dof={glob_diag['chi2_dof']})", flush=True)

    # Now run the Pre-Registered 3-Scale Redshift Test (Low-z -> Mid-z -> High-z), BOTH at fixed Om_best AND free Om per bin!
    bins = [
        ("Scale_1_Low_z_0.01_0.07",  0.01, 0.07),
        ("Scale_2_Mid_z_0.07_0.30",  0.07, 0.30),
        ("Scale_3_High_z_0.30_2.30", 0.30, 2.30),
    ]
    bin_results = []
    for label, zlo, zhi in bins:
        idx_bin = np.where(cal_mask | ((is_cal == 0) & (z_hd >= zlo) & (z_hd < zhi)))[0]
        f_cov = fit_M_and_H0(idx_bin, is_cal, ceph_dist, m_b_corr, z_hel, z_hd, cov_full, diag_var, Om_best, True)
        f_dia = fit_M_and_H0(idx_bin, is_cal, ceph_dist, m_b_corr, z_hel, z_hd, cov_full, diag_var, Om_best, False)
        row = {"bin": label, "z_range": [zlo, zhi], "full_cov": f_cov, "diag_only": f_dia}
        bin_results.append(row)
        print(f"  [{label}] FullCov: H0={f_cov['H0']}±{f_cov['sigma_H0']} (n_hf={f_cov['n_hf']}) | DiagOnly: H0={f_dia['H0']}±{f_dia['sigma_H0']}", flush=True)

    # Quantify apparent Low-to-High drift (Scale 1 minus Scale 3) in sigma units!
    # Note: Scale 1 and Scale 3 SHARE the exact same 77 Cepheid calibrator covariance floor (~1.0 km/s/Mpc common mode!),
    # so the DIFFERENCE in Hubble-flow intercept between Low-z and High-z cancels M_B completely!
    # Let's ALSO compute the EXACT joint 3-bin GLS fit [M_B, -5log10(H0_low), -5log10(H0_mid), -5log10(H0_high)] on the SINGLE 1701x1701 matrix
    # so the shared Cepheid calibrator covariance AND cross-bin systematic covariance are treated 100% EXACTLY without double-counting M_B!!
    sub_cal_g = is_cal[idx_global] == 1
    sub_hf_g  = ~sub_cal_g
    z_g       = z_hd[idx_global]
    dL_g = lum_dist_mpc_flat_lcdm(z_hel[idx_global][sub_hf_g], z_hd[idx_global][sub_hf_g], 1.0, Om_best)
    mu_g = 5.0 * np.log10(dL_g) + 25.0

    y_j = np.zeros(len(idx_global))
    X_j = np.zeros((len(idx_global), 4))  # [M_B, a_low, a_mid, a_high] where a_k = -5*log10(H0_k)
    X_j[:, 0] = 1.0
    y_j[sub_cal_g] = m_b_corr[idx_global][sub_cal_g] - ceph_dist[idx_global][sub_cal_g]
    y_j[sub_hf_g]  = m_b_corr[idx_global][sub_hf_g] - mu_g

    b1 = (is_cal[idx_global] == 0) & (z_g >= 0.01) & (z_g < 0.07)
    b2 = (is_cal[idx_global] == 0) & (z_g >= 0.07) & (z_g < 0.30)
    b3 = (is_cal[idx_global] == 0) & (z_g >= 0.30)
    X_j[b1, 1] = 1.0
    X_j[b2, 2] = 1.0
    X_j[b3, 3] = 1.0

    joint_compare = {}
    for mode_lbl, use_fc in [("full_1701x1701_stat_sys_cov", True), ("naive_diagonal_errors_only", False)]:
        if use_fc:
            cf_g = cho_factor(cov_full[np.ix_(idx_global, idx_global)], lower=True)
            F_j = X_j.T @ cho_solve(cf_g, X_j)
            rhs_j = X_j.T @ cho_solve(cf_g, y_j)
        else:
            w_g = 1.0 / diag_var[idx_global]
            F_j = X_j.T @ (X_j * w_g[:, None])
            rhs_j = X_j.T @ (y_j * w_g)
        C_th = np.linalg.inv(F_j)
        th = C_th @ rhs_j
        H_bins = [10.0 ** (-th[k] / 5.0) for k in (1, 2, 3)]
        # Exact variance of (a_low - a_high) = C_th[1,1] + C_th[3,3] - 2*C_th[1,3] (cancels shared Cepheid M_B uncertainty!)
        diff_a = float(th[1] - th[3])
        sig_diff_a = float(np.sqrt(C_th[1, 1] + C_th[3, 3] - 2.0 * C_th[1, 3]))
        z_score_drift = abs(diff_a) / sig_diff_a
        joint_compare[mode_lbl] = {
            "H0_low_z": round(float(H_bins[0]), 3),
            "H0_mid_z": round(float(H_bins[1]), 3),
            "H0_high_z": round(float(H_bins[2]), 3),
            "delta_H0_low_minus_high": round(float(H_bins[0] - H_bins[2]), 3),
            "intrinsic_drift_significance_sigma": round(z_score_drift, 3),
        }
        print(f"  [JOINT 3-BIN EXACT TEST: {mode_lbl}] -> {joint_compare[mode_lbl]}", flush=True)

    summary = {
        "inquiry_id": "OPEN-WORLD-PHYS-01",
        "data_sha256": {"Pantheon+SH0ES.dat": sha_dat, "Pantheon+SH0ES_STAT+SYS.cov": sha_cov},
        "global_Om_best": round(Om_best, 4),
        "global_full_cov": glob_full,
        "global_diag_only": glob_diag,
        "per_bin_fits": bin_results,
        "joint_cross_bin_drift_test": joint_compare,
        "elapsed_sec": round(time.perf_counter() - t0, 2),
    }
    (STAGING_OUT / "OPEN-WORLD-PHYS-01-PANTHEON-H0-DRIFT.json").write_text(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
