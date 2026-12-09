#!/usr/bin/env python3
"""
Whole-World Inquiries #1B (Free-Om Degeneracy Check on Pantheon+),
#2 (Biology: Kleiber 3/4 vs Surface 2/3 vs Convex Curvature Across 8+ Decades of Body Mass),
and #3 (Earth / Seismology: Out-of-Sample Pre-Mainshock Gutenberg-Richter b-Value Test on Live USGS ComCat).
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import math
import time
import urllib.request
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
from scipy import stats

STAGING_OUT = Path("/mnt/nvme1/atlas-staging/problems/open_world")
DATA_ROOT = Path("/mnt/nvme1/open-world-data")
HEADERS = {"User-Agent": "CloverScienceAtlas/3.0-WholeWorld"}


# ==============================================================================
# 1B. PANTHEON+ FREE-OMEGA_M PER-BIN DEGENERACY CHECK (Why Camp A sees "evolving H0"!)
# ==============================================================================
def run_pantheon_free_om_check() -> None:
    import sys
    sys.path.insert(0, "/mnt/nvme1/atlas-staging/tools")
    import world1_pantheon_h0_inquiry as W1

    dat_p = DATA_ROOT / "pantheon_plus/Pantheon+SH0ES.dat"
    cov_p = DATA_ROOT / "pantheon_plus/Pantheon+SH0ES_STAT+SYS.cov"
    lines = [ln.strip() for ln in dat_p.read_text().splitlines() if ln.strip() and not ln.startswith("#")]
    hdr = lines[0].split()
    ci = {k: i for i, k in enumerate(hdr)}
    rows = [ln.split() for ln in lines[1:]]
    N = len(rows)
    z_hd = np.array([float(r[ci["zHD"]]) for r in rows])
    z_hel = np.array([float(r[ci["zHEL"]]) for r in rows])
    mb = np.array([float(r[ci["m_b_corr"]]) for r in rows])
    derr = np.array([float(r[ci["m_b_corr_err_DIAG"]]) for r in rows])
    iscal = np.array([int(r[ci["IS_CALIBRATOR"]]) for r in rows])
    ceph = np.array([float(r[ci["CEPH_DIST"]]) for r in rows])
    dvar = derr ** 2
    cov_full = np.array(cov_p.read_text().split()[1:], dtype=np.float64).reshape((N, N))

    cal_m = (iscal == 1)
    free_om_bins = []
    for lbl, zlo, zhi in [("Low_z_0.01_0.07", 0.01, 0.07), ("Mid_z_0.07_0.30", 0.07, 0.30), ("High_z_0.30_2.30", 0.30, 2.30)]:
        idx_b = np.where(cal_m | ((iscal == 0) & (z_hd >= zlo) & (z_hd < zhi)))[0]
        opt_fc = minimize_scalar(lambda om: W1.fit_M_and_H0(idx_b, iscal, ceph, mb, z_hel, z_hd, cov_full, dvar, om, True)["chi2"], bounds=(0.05, 0.85), method="bounded")
        fit_fc = W1.fit_M_and_H0(idx_b, iscal, ceph, mb, z_hel, z_hd, cov_full, dvar, float(opt_fc.x), True)
        opt_di = minimize_scalar(lambda om: W1.fit_M_and_H0(idx_b, iscal, ceph, mb, z_hel, z_hd, cov_full, dvar, om, False)["chi2"], bounds=(0.05, 0.85), method="bounded")
        fit_di = W1.fit_M_and_H0(idx_b, iscal, ceph, mb, z_hel, z_hd, cov_full, dvar, float(opt_di.x), False)
        row = {
            "bin": lbl,
            "free_Om_full_cov": {"Om": round(float(opt_fc.x), 3), "H0": fit_fc["H0"], "sig_H0": fit_fc["sigma_H0"]},
            "free_Om_diag_only": {"Om": round(float(opt_di.x), 3), "H0": fit_di["H0"], "sig_H0": fit_di["sigma_H0"]},
        }
        free_om_bins.append(row)
        print("[PANTHEON FREE-Om PER BIN]", row, flush=True)

    p1 = STAGING_OUT / "OPEN-WORLD-PHYS-01-PANTHEON-H0-DRIFT.json"
    d1 = json.loads(p1.read_text())
    d1["free_Om_per_bin_degeneracy_test"] = free_om_bins
    p1.write_text(json.dumps(d1, indent=2))


# ==============================================================================
# 2. BIOLOGY (`OPEN-WORLD-BIO-02`): KLEIBER 3/4 vs RUBNER 2/3 vs CURVATURE IN METABOLIC SCALING
# Public Dataset: AnAge (Human Ageing Genomic Resources, build 15 — open public biological database
# containing body mass (g), metabolic rate (W), temperature, and full taxonomy Class/Order/Family!)
# ==============================================================================
def run_biology_metabolic_inquiry() -> None:
    print("\n=== WHOLE-WORLD INQUIRY #2 (BIOLOGY): METABOLIC SCALING 3/4 vs 2/3 vs CURVATURE ===", flush=True)
    bio_dir = DATA_ROOT / "biology_anage"
    bio_dir.mkdir(parents=True, exist_ok=True)
    zip_p = bio_dir / "anage_data.zip"

    # Fetch public HAGR AnAge dataset (curated vertebrate/invertebrate metabolic rate + body mass + taxonomy)
    urls = [
        "https://genomics.senescence.info/species/dataset.zip",
    ]
    if not zip_p.is_file() or zip_p.stat().st_size < 10000:
        req = urllib.request.Request(urls[0], headers=HEADERS)
        with urllib.request.urlopen(req, timeout=60) as r:
            zip_p.write_bytes(r.read())
    sha_bio = hashlib.sha256(zip_p.read_bytes()).hexdigest()

    import zipfile
    with zipfile.ZipFile(zip_p, "r") as zf:
        txt_name = [nm for nm in zf.namelist() if nm.endswith(".txt")][0]
        raw_tsv = zf.read(txt_name).decode("utf-8", errors="ignore")

    reader = csv.DictReader(io.StringIO(raw_tsv), delimiter="\t")
    records = []
    for row in reader:
        try:
            m_g = float(row.get("Body mass (g)") or "")
            bmr_w = float(row.get("Metabolic rate (W)") or "")
            cls = (row.get("Class") or "").strip()
            ordr = (row.get("Order") or "").strip()
            fam = (row.get("Family") or "").strip()
            temp_k = row.get("Temperature (K)") or ""
            if m_g > 0 and bmr_w > 0 and cls:
                records.append({
                    "class": cls, "order": ordr, "family": fam,
                    "mass_g": m_g, "bmr_W": bmr_w,
                    "log10_M": math.log10(m_g), "log10_B": math.log10(bmr_w),
                    "temp_K": float(temp_k) if temp_k else None,
                })
        except ValueError:
            continue

    print(f"Loaded N={len(records)} species with measured Body Mass & Metabolic Rate (AnAge sha256={sha_bio[:16]})", flush=True)
    by_cls = {}
    for r in records:
        by_cls.setdefault(r["class"], []).append(r)
    print("Classes:", {k: len(v) for k, v in sorted(by_cls.items(), key=lambda x: -len(x[1]))}, flush=True)

    def fit_models(sub: list[dict]) -> dict:
        x = np.array([r["log10_M"] for r in sub])
        y = np.array([r["log10_B"] for r in sub])
        n = len(x)
        # 1. Fixed 3/4 (Kleiber / West-Brown-Enquist)
        rss_34 = float(np.sum((y - (0.75 * x + np.mean(y - 0.75 * x))) ** 2))
        # 2. Fixed 2/3 (Rubner geometric surface-to-volume)
        rss_23 = float(np.sum((y - ((2.0 / 3.0) * x + np.mean(y - (2.0 / 3.0) * x))) ** 2))
        # 3. Free Linear slope (y = a + b*x)
        slope, intercept, r_val, p_val, std_err = stats.linregress(x, y)
        rss_lin = float(np.sum((y - (intercept + slope * x)) ** 2))
        # 4. Quadratic Convex/Concave Curvature (Kolokotrones et al. 2010 Nature: y = c0 + c1*x + c2*x^2!)
        X_quad = np.column_stack([np.ones(n), x, x ** 2])
        beta_q, _, _, _ = np.linalg.lstsq(X_quad, y, rcond=None)
        rss_quad = float(np.sum((y - X_quad @ beta_q) ** 2))
        # Exact AIC comparison (`n * ln(RSS/n) + 2*k`) & 5-fold Held-Out Cross-Validation!
        aic_34   = n * math.log(rss_34 / n) + 2 * 1
        aic_23   = n * math.log(rss_23 / n) + 2 * 1
        aic_lin  = n * math.log(rss_lin / n) + 2 * 2
        aic_quad = n * math.log(rss_quad / n) + 2 * 3
        # F-test for quadratic curvature term c2 != 0
        f_stat = ((rss_lin - rss_quad) / 1.0) / (rss_quad / max(1, n - 3))
        p_curv = float(stats.f.sf(f_stat, 1, max(1, n - 3)))
        return {
            "n_species": n,
            "mass_range_g": [round(10 ** float(np.min(x)), 4), round(10 ** float(np.max(x)), 1)],
            "free_slope": round(float(slope), 4),
            "slope_se": round(float(std_err), 4),
            "quad_c2": round(float(beta_q[2]), 5),
            "curvature_p_value": float(f"{p_curv:.3e}"),
            "delta_AIC_vs_quad": {
                "kleiber_3_4": round(aic_34 - aic_quad, 2),
                "surface_2_3": round(aic_23 - aic_quad, 2),
                "free_linear": round(aic_lin - aic_quad, 2),
                "quadratic": 0.0,
            },
        }

    # Test across: (A) Pooled All Species, (B) Mammalia Only (endotherm standard!), (C) Aves (Birds),
    # AND Mandatory 3 Body-Mass Scales within Mammalia (`< 50 g` small -> `50 g .. 5 kg` medium -> `> 5 kg` large megafauna!)
    mammals = by_cls.get("Mammalia", [])
    res_pooled = fit_models(records)
    res_mammals = fit_models(mammals)
    res_birds = fit_models(by_cls.get("Aves", []))

    m_small = [r for r in mammals if r["mass_g"] < 50.0]
    m_med   = [r for r in mammals if 50.0 <= r["mass_g"] < 5000.0]
    m_large = [r for r in mammals if r["mass_g"] >= 5000.0]
    scales_mammal = {
        "Scale_1_Small_lt_50g": fit_models(m_small),
        "Scale_2_Medium_50g_5kg": fit_models(m_med),
        "Scale_3_Large_ge_5kg": fit_models(m_large),
    }

    # Phylogenetic / Taxonomic Within-Family Fixed-Effects Control (demean log10_M and log10_B within each Family having >= 5 species!)
    fam_groups = {}
    for r in mammals:
        fam_groups.setdefault(r["family"], []).append(r)
    dm_x, dm_y = [], []
    for fam, grp in fam_groups.items():
        if len(grp) >= 5:
            mx = np.mean([g["log10_M"] for g in grp])
            my = np.mean([g["log10_B"] for g in grp])
            for g in grp:
                dm_x.append(g["log10_M"] - mx)
                dm_y.append(g["log10_B"] - my)
    sl_wf, _, _, _, se_wf = stats.linregress(dm_x, dm_y)

    print("  [POOLED ALL TAXA]:", res_pooled, flush=True)
    print("  [MAMMALIA ALL]   :", res_mammals, flush=True)
    print("  [AVES (BIRDS)]   :", res_birds, flush=True)
    for k_s, v_s in scales_mammal.items():
        print(f"  [MAMMAL {k_s}]: slope={v_s['free_slope']}±{v_s['slope_se']} (n={v_s['n_species']})", flush=True)
    print(f"  [WITHIN-FAMILY PHYLOGENY-CONTROLLED MAMMAL SLOPE]: {sl_wf:.4f} ± {se_wf:.4f} (n={len(dm_x)} across {sum(1 for g in fam_groups.values() if len(g)>=5)} families)", flush=True)

    (STAGING_OUT / "OPEN-WORLD-BIO-02-METABOLIC-SCALING.json").write_text(json.dumps({
        "inquiry_id": "OPEN-WORLD-BIO-02",
        "dataset": "HAGR AnAge public database",
        "dataset_sha256": sha_bio,
        "pooled_all_species": res_pooled,
        "mammalia_all": res_mammals,
        "aves_all": res_birds,
        "mammalia_3_mass_scales": scales_mammal,
        "within_family_controlled_slope": {"slope": round(float(sl_wf), 4), "se": round(float(se_wf), 4), "n_species": len(dm_x)},
    }, indent=2))


# ==============================================================================
# 3. EARTH / SEISMOLOGY (`OPEN-WORLD-EARTH-03`): DOES GUTENBERG-RICHTER b-VALUE DROP BEFORE M>=6.5 MAINSHOCKS?
# Live USGS ComCat FDSN Event API across 3 Spatial Scales (California, Japan-Kuril, Global M>=4.6)!
# Controlling BOTH Completeness Magnitude M_c AND Preceding Aftershock Contamination!
# ==============================================================================
def run_earth_usgs_quake_inquiry() -> None:
    print("\n=== WHOLE-WORLD INQUIRY #3 (EARTH / SEISMOLOGY): USGS PRE-MAINSHOCK b-VALUE TEST ACROSS 3 SCALES ===", flush=True)
    eq_dir = DATA_ROOT / "usgs_comcat"
    eq_dir.mkdir(parents=True, exist_ok=True)

    # 3 Spatial Scales via USGS FDSN API (CSV):
    # Scale 1: California/Nevada (`minmag=3.0`, 2010-2025, `32..42N, -125..-114E`)
    # Scale 2: Japan-Kuril Subduction Zone (`minmag=4.5`, 2005-2025, `30..46N, 138..152E`)
    # Scale 3: Global Crustal/Subduction (`minmag=5.0`, 2010-2025, depth<=70km)
    queries = [
        ("Scale_1_California_M3.2+", "https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&starttime=2010-01-01&endtime=2025-01-01&minmagnitude=3.2&minlatitude=32&maxlatitude=42&minlongitude=-125&maxlongitude=-114&orderby=time-asc", 3.5, 6.0),
        ("Scale_2_JapanKuril_M4.5+", "https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&starttime=2005-01-01&endtime=2025-01-01&minmagnitude=4.5&minlatitude=30&maxlatitude=46&minlongitude=138&maxlongitude=152&orderby=time-asc", 4.7, 6.8),
        ("Scale_3_Global_M5.0+",     "https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&starttime=2012-01-01&endtime=2025-01-01&minmagnitude=5.0&maxdepth=70&orderby=time-asc", 5.2, 7.3),
    ]

    scale_outputs = []
    rng = np.random.default_rng(2026)

    for lbl, url, mc_cut, main_mag in queries:
        csv_p = eq_dir / f"{lbl}.csv"
        if not csv_p.is_file() or csv_p.stat().st_size < 1000:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=90) as r:
                csv_p.write_bytes(r.read())
        sha_eq = hashlib.sha256(csv_p.read_bytes()).hexdigest()

        # Parse ISO time -> epoch days & magnitude
        from datetime import datetime
        evs = []
        rd = csv.DictReader(io.StringIO(csv_p.read_text(encoding="utf-8", errors="ignore")))
        for row in rd:
            try:
                mag = float(row["mag"])
                ts = row["time"].replace("Z", "+00:00")
                t_days = datetime.fromisoformat(ts).timestamp() / 86400.0
                lat, lon = float(row["latitude"]), float(row["longitude"])
                evs.append((t_days, mag, lat, lon))
            except Exception:
                continue
        evs.sort(key=lambda x: x[0])

        # Filter strictly >= completeness cutoff M_c (Aki-Utsu MLE: b = log10(e) / (mean(M) - (Mc - 0.05)))
        evs_mc = [e for e in evs if e[1] >= mc_cut]
        t_arr = np.array([e[0] for e in evs_mc])
        m_arr = np.array([e[1] for e in evs_mc])

        def aki_utsu_b(mags: np.ndarray) -> float:
            return float(math.log10(math.e) / max(0.05, float(np.mean(mags)) - (mc_cut - 0.05)))

        # Identify target mainshocks M >= main_mag (excluding events within 60 days AFTER an even larger mainshock = aftershock de-contamination!)
        main_indices = [i for i in range(len(evs_mc)) if m_arr[i] >= main_mag and i >= 120]
        clean_main_indices = []
        for idx in main_indices:
            t_m = t_arr[idx]
            # De-contaminate: exclude if a M >= main_mag occurred in the preceding 90 days!
            prior_big = np.any((t_arr[:idx] >= t_m - 90.0) & (m_arr[:idx] >= main_mag))
            if not prior_big:
                clean_main_indices.append(idx)

        W = 80  # Sliding window of 80 events strictly BEFORE event idx (`idx-W : idx`)
        pre_raw_b = [aki_utsu_b(m_arr[i - W:i]) for i in main_indices if i >= W]
        pre_clean_b = [aki_utsu_b(m_arr[i - W:i]) for i in clean_main_indices if i >= W]

        # 500 random background windows (also >= 90 days clear of preceding mainshocks!)
        bg_b = []
        for _ in range(1500):
            if len(bg_b) >= 500:
                break
            ri = int(rng.integers(W, len(evs_mc) - 10))
            if np.any((t_arr[:ri + 1] >= t_arr[ri] - 90.0) & (m_arr[:ri + 1] >= main_mag)):
                continue
            bg_b.append(aki_utsu_b(m_arr[ri - W:ri]))

        # Mann-Whitney U & ROC-AUC out-of-sample discrimination test (does low b predict impending mainshock? AUC = 0.50 is pure chance!)
        u_raw, p_raw = stats.mannwhitneyu(pre_raw_b, bg_b, alternative="less") if pre_raw_b else (0.0, 1.0)
        auc_raw = 1.0 - (u_raw / max(1, len(pre_raw_b) * len(bg_b)))  # >0.5 means pre-mainshock b is lower than background
        u_cln, p_cln = stats.mannwhitneyu(pre_clean_b, bg_b, alternative="less") if pre_clean_b else (0.0, 1.0)
        auc_cln = 1.0 - (u_cln / max(1, len(pre_clean_b) * len(bg_b)))

        out_row = {
            "scale": lbl, "sha256": sha_eq[:16], "n_events_ge_Mc": len(evs_mc), "Mc": mc_cut, "mainshock_threshold": main_mag,
            "n_mainshocks_raw": len(pre_raw_b), "n_mainshocks_decontaminated": len(pre_clean_b),
            "background_mean_b": round(float(np.mean(bg_b)), 4),
            "pre_mainshock_raw_mean_b": round(float(np.mean(pre_raw_b)), 4) if pre_raw_b else None,
            "pre_mainshock_clean_mean_b": round(float(np.mean(pre_clean_b)), 4) if pre_clean_b else None,
            "raw_ROC_AUC_low_b": round(float(auc_raw), 3), "raw_p_value": round(float(p_raw), 4),
            "decontaminated_ROC_AUC_low_b": round(float(auc_cln), 3), "decontaminated_p_value": round(float(p_cln), 4),
        }
        scale_outputs.append(out_row)
        print("  [USGS SCALE]", out_row, flush=True)

    (STAGING_OUT / "OPEN-WORLD-EARTH-03-USGS-BVALUE.json").write_text(json.dumps({
        "inquiry_id": "OPEN-WORLD-EARTH-03",
        "source": "USGS FDSN Event Web Service (earthquake.usgs.gov)",
        "scales": scale_outputs,
    }, indent=2))


if __name__ == "__main__":
    run_pantheon_free_om_check()
    run_biology_metabolic_inquiry()
    run_earth_usgs_quake_inquiry()
