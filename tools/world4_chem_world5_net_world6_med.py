#!/usr/bin/env python3
"""
Reproducible Whole-World Inquiries #4 (Chemistry: DTU/SUNCAT CatApp + RPA+EXX),
#5 (Empirical Networks: SNAP/BioSNAP Discrete Power-Law vs Log-Normal),
and #6 (Epidemiology: Public CDC NHEFS Smoker Teaching Cohort Pilot — Zero Clinical Advice).
"""
from __future__ import annotations

import gzip
import hashlib
import json
import math
import sqlite3
import urllib.request
from pathlib import Path
import numpy as np
from scipy import stats
from scipy.optimize import minimize, minimize_scalar
from scipy.special import zeta
import causaldata

STAGING_OUT = Path("/mnt/nvme1/atlas-staging/problems/open_world")
DATA_ROOT = Path("/mnt/nvme1/open-world-data")


def run_chemistry_catalysis() -> dict:
    d = DATA_ROOT / "dtu_cmr"
    cat_p, ads_p = d / "catapp.db", d / "adsorption.db"
    sha_cat = hashlib.sha256(cat_p.read_bytes()).hexdigest()
    sha_ads = hashlib.sha256(ads_p.read_bytes()).hexdigest()

    con = sqlite3.connect(str(cat_p))
    kv_rows = [json.loads(r[0]) for r in con.execute("SELECT key_value_pairs FROM systems").fetchall()]
    bep_dissoc = [r for r in kv_rows if r.get("ea") is not None and r.get("er") is not None and abs(float(r["ea"]) - float(r["er"])) > 1e-3]

    def fit_bep(sub: list[dict]) -> dict:
        x = np.array([float(r["er"]) for r in sub])
        y = np.array([float(r["ea"]) for r in sub])
        sl, ic, rv, _, _ = stats.linregress(x, y)
        res = np.abs(y - (ic + sl * x))
        return {
            "n_reactions": len(sub), "slope": round(float(sl), 3), "intercept_eV": round(float(ic), 3),
            "r_squared": round(float(rv ** 2), 4), "MAE_eV": round(float(np.mean(res)), 3),
            "outliers_gt_0.4eV_frac": round(float(np.mean(res > 0.40)), 4),
        }

    by_rx_xc: dict[tuple, list[dict]] = {}
    for r in bep_dissoc:
        key = (r.get("a", ""), r.get("b", ""), r.get("ab", ""), r.get("xc", ""), r.get("facet", ""))
        by_rx_xc.setdefault(key, []).append(r)

    matched_subset: list[dict] = []
    insample_resids: list[float] = []
    loo_resids: list[float] = []
    strata_sizes: list[int] = []
    for key, grp in sorted(by_rx_xc.items()):
        if len(grp) >= 8:
            xg = np.array([float(g["er"]) for g in grp])
            yg = np.array([float(g["ea"]) for g in grp])
            if np.std(xg) > 0.05:
                matched_subset.extend(grp)
                strata_sizes.append(len(grp))
                X = np.column_stack([np.ones(len(grp)), xg])
                H_hat = X @ np.linalg.inv(X.T @ X) @ X.T
                yhat = H_hat @ yg
                h_diag = np.diag(H_hat)
                insample_resids.extend(np.abs(yg - yhat).tolist())
                loo_resids.extend(np.abs((yg - yhat) / np.maximum(1e-6, 1.0 - h_diag)).tolist())

    pooled_all_963 = fit_bep(bep_dissoc)
    pooled_same_625 = fit_bep(matched_subset)

    con2 = sqlite3.connect(str(ads_p))
    ads_kv = [json.loads(r[0]) for r in con2.execute("SELECT key_value_pairs FROM systems").fetchall()]
    pbe_err  = [float(r["PBE_adsorp"])  - float(r["RPA_EXX_adsorp"]) for r in ads_kv if "PBE_adsorp" in r and "RPA_EXX_adsorp" in r]
    rpbe_err = [float(r["RPBE_adsorp"]) - float(r["RPA_EXX_adsorp"]) for r in ads_kv if "RPBE_adsorp" in r and "RPA_EXX_adsorp" in r]
    lda_rpbe = [float(r["RPBE_adsorp"]) - float(r["LDA_adsorp"])     for r in ads_kv if "RPBE_adsorp" in r and "LDA_adsorp" in r]

    terrace_111 = [r for r in bep_dissoc if any(f in str(r.get("facet", "")) for f in ("111", "0001"))]
    open_100    = [r for r in bep_dissoc if any(f in str(r.get("facet", "")) for f in ("100", "110"))]
    stepped_211 = [r for r in bep_dissoc if any(f in str(r.get("facet", "")) for f in ("211", "311", "532"))]

    res = {
        "inquiry_id": "OPEN-WORLD-CHEM-04",
        "sources": {"catapp.db_sha256": sha_cat, "adsorption.db_sha256": sha_ads},
        "n_total_catapp": len(kv_rows),
        "n_dissociation_all": len(bep_dissoc),
        "n_excluded_sparse_strata_lt_8": len(bep_dissoc) - len(matched_subset),
        "naive_pooled_all_963": pooled_all_963,
        "naive_pooled_same_625": pooled_same_625,
        "three_surface_geometry_scales": {
            "Scale_1_Terrace_111_0001": fit_bep(terrace_111),
            "Scale_2_Open_100_110": fit_bep(open_100),
            "Scale_3_Stepped_211_Defect": fit_bep(stepped_211),
        },
        "strictly_stratified_same_625": {
            "n_reactions": len(matched_subset),
            "n_strata": len(strata_sizes),
            "min_max_median_stratum_n": [int(min(strata_sizes)), int(max(strata_sizes)), int(np.median(strata_sizes))],
            "insample_MAE_eV": round(float(np.mean(insample_resids)), 3),
            "insample_outliers_gt_0.4eV_frac": round(float(np.mean(np.array(insample_resids) > 0.40)), 4),
            "LOO_CV_heldout_MAE_eV": round(float(np.mean(loo_resids)), 3),
            "LOO_CV_heldout_outliers_gt_0.4eV_frac": round(float(np.mean(np.array(loo_resids) > 0.40)), 4),
        },
        "dft_functional_artifact_check_vs_gold_RPA_EXX": {
            "n_benchmark_systems": len(pbe_err),
            "PBE_minus_RPA_EXX_MAE_eV": round(float(np.mean(np.abs(pbe_err))), 3),
            "RPBE_minus_RPA_EXX_MAE_eV": round(float(np.mean(np.abs(rpbe_err))), 3),
            "RPBE_minus_LDA_cross_functional_spread_eV": round(float(np.mean(np.abs(lda_rpbe))), 3),
        },
    }
    (STAGING_OUT / "OPEN-WORLD-CHEM-04-CATALYSIS-SCALING.json").write_text(json.dumps(res, indent=2))
    return res


def run_networks_scale_free() -> dict:
    net_dir = DATA_ROOT / "empirical_networks"
    net_dir.mkdir(parents=True, exist_ok=True)
    real_nets = [
        ("Scale1_Bio_Yeast_Interactome", "biology",     "https://snap.stanford.edu/biodata/datasets/10000/files/PP-Pathways_ppi.csv.gz", "csv"),
        ("Scale1_Tech_P2P_Gnutella08",   "technology",  "https://snap.stanford.edu/data/p2p-Gnutella08.txt.gz", "ws"),
        ("Scale2_Collab_Physics_GrQc",   "science_net", "https://snap.stanford.edu/data/ca-GrQc.txt.gz", "ws"),
        ("Scale2_Tech_Internet_AS2007",  "technology",  "https://snap.stanford.edu/data/as-caida20071105.txt.gz", "ws"),
        ("Scale3_Social_Email_Enron",    "social",      "https://snap.stanford.edu/data/email-Enron.txt.gz", "ws"),
    ]
    out_nets = []
    for name, dom, url, sep_mode in real_nets:
        lp = net_dir / f"{name}.gz"
        if not lp.is_file() or lp.stat().st_size < 500:
            req = urllib.request.Request(url, headers={"User-Agent": "CloverScienceAtlas/3.0"})
            with urllib.request.urlopen(req, timeout=60) as r:
                lp.write_bytes(r.read())
        sha_n = hashlib.sha256(lp.read_bytes()).hexdigest()
        adj: dict[str, set[str]] = {}
        for ln in gzip.decompress(lp.read_bytes()).decode("utf-8", errors="ignore").splitlines():
            ln = ln.strip()
            if not ln or ln.startswith("#"):
                continue
            parts = ln.split(",") if sep_mode == "csv" else ln.split()
            if len(parts) < 2 or parts[0].lower() in ("node1", "protein1"):
                continue
            u, v = parts[0], parts[1]
            if u != v:
                adj.setdefault(u, set()).add(v)
                adj.setdefault(v, set()).add(u)
        degs = sorted([len(nb) for nb in adj.values() if len(nb) >= 1])
        arr = np.array(degs, dtype=np.float64)
        k_min = max(5, int(np.percentile(arr, 85)))
        tail = arr[arr >= k_min]
        n_t = len(tail)
        opt_pl = minimize_scalar(lambda a: float(n_t * math.log(zeta(a, k_min)) + a * np.sum(np.log(tail))), bounds=(1.15, 6.0), method="bounded")
        alpha_h = float(opt_pl.x)
        ll_pl = -alpha_h * np.log(tail) - math.log(float(zeta(alpha_h, k_min)))

        k_grid = np.arange(k_min, int(max(tail) * 3) + 500, dtype=np.float64)
        lg, lt = np.log(k_grid), np.log(tail)

        def neg_ll_ln(p: np.ndarray) -> float:
            mu, ls = float(p[0]), float(p[1])
            s = math.exp(ls)
            if s < 0.05 or s > 10.0:
                return 1e18
            lw = -lg - ((lg - mu) ** 2) / (2.0 * s * s)
            mm = float(np.max(lw))
            lz = mm + math.log(float(np.sum(np.exp(lw - mm))))
            return -float(np.sum(-lt - ((lt - mu) ** 2) / (2.0 * s * s) - lz))

        opt_ln = minimize(neg_ll_ln, x0=np.array([float(np.mean(lt)), math.log(max(0.2, float(np.std(lt))))]), method="Nelder-Mead")
        mu_h, s_h = float(opt_ln.x[0]), math.exp(float(opt_ln.x[1]))
        lw = -lg - ((lg - mu_h) ** 2) / (2.0 * s_h * s_h)
        mm = float(np.max(lw))
        lz = mm + math.log(float(np.sum(np.exp(lw - mm))))
        ll_ln = -lt - ((lt - mu_h) ** 2) / (2.0 * s_h * s_h) - lz

        diff_i = ll_pl - ll_ln
        vuong_R = (math.sqrt(n_t) * float(np.mean(diff_i))) / (float(np.std(diff_i, ddof=1)) + 1e-12)
        verdict = "POWER_LAW_FAVORED" if vuong_R > 1.96 else ("LOGNORMAL_FAVORED" if vuong_R < -1.96 else "INDISTINGUISHABLE_FINITE_TAIL")
        out_nets.append({
            "network": name, "domain": dom, "sha256": sha_n[:16],
            "n_nodes": len(degs), "max_deg": int(max(degs)), "k_min": int(k_min), "n_tail": n_t,
            "alpha_mle": round(alpha_h, 3), "vuong_Z_pl_vs_ln": round(vuong_R, 3), "verdict": verdict,
        })
    res = {"inquiry_id": "OPEN-WORLD-NET-05", "networks": out_nets}
    (STAGING_OUT / "OPEN-WORLD-NET-05-SCALEFREE-DEBATE.json").write_text(json.dumps(res, indent=2))
    return res


def run_medicine_nhefs_pilot() -> dict:
    df = causaldata.nhefs.load_pandas().data
    csv_bytes = df.to_csv(index=False).encode("utf-8")
    med_dir = DATA_ROOT / "cdc_nhefs"
    med_dir.mkdir(parents=True, exist_ok=True)
    (med_dir / "nhefs_complete.csv").write_bytes(csv_bytes)
    sha_med = hashlib.sha256(csv_bytes).hexdigest()

    cohort = []
    for _, r in df.iterrows():
        try:
            wt, ht_cm, age, death = float(r["wt71"]), float(r["ht"]), float(r["age"]), int(r["death"])
            smk_yrs = float(r["smokeyrs"]) if not np.isnan(r["smokeyrs"]) else 0.0
            smk_int = float(r["smokeintensity"]) if not np.isnan(r["smokeintensity"]) else 0.0
            yrdth = int(r["yrdth"]) if not np.isnan(r["yrdth"]) else 999
            tumor = int(r["tumor"]) if ("tumor" in r and not np.isnan(r["tumor"])) else 0
            hf = int(r["hf"]) if ("hf" in r and not np.isnan(r["hf"])) else 0
            bronch = int(r["bronch"]) if ("bronch" in r and not np.isnan(r["bronch"])) else 0
            bmi = wt / ((ht_cm / 100.0) ** 2)
            if 14.0 <= bmi <= 60.0:
                cohort.append({
                    "bmi": bmi, "age": age, "death": death, "yrdth": yrdth, "smk_yrs": smk_yrs,
                    "heavy_smoker": (smk_int >= 20 or smk_yrs >= 25),
                    "baseline_ill": (tumor > 0 or hf > 0 or bronch > 0),
                })
        except Exception:
            continue

    def fit_logit_or(sub: list[dict], adjust_age_smoke: bool) -> dict:
        s = [p for p in sub if p["bmi"] >= 18.5]
        y = np.array([p["death"] for p in s], dtype=np.float64)
        ovw = np.array([1.0 if 25.0 <= p["bmi"] < 30.0 else 0.0 for p in s])
        obe = np.array([1.0 if p["bmi"] >= 30.0 else 0.0 for p in s])
        if adjust_age_smoke:
            age_z = (np.array([p["age"] for p in s]) - 50.0) / 10.0
            smk_z = np.array([p["smk_yrs"] for p in s]) / 20.0
            X = np.column_stack([np.ones(len(s)), ovw, obe, age_z, smk_z])
        else:
            X = np.column_stack([np.ones(len(s)), ovw, obe])
        beta = np.zeros(X.shape[1])
        for _ in range(25):
            p_hat = 1.0 / (1.0 + np.exp(-np.clip(X @ beta, -20, 20)))
            W = p_hat * (1.0 - p_hat) + 1e-9
            H = X.T @ (X * W[:, None]) + 1e-6 * np.eye(X.shape[1])
            beta += np.linalg.solve(H, X.T @ (y - p_hat))
        cov_b = np.linalg.inv(H)
        se_ovw, se_obe = float(np.sqrt(cov_b[1, 1])), float(np.sqrt(cov_b[2, 2]))
        return {
            "n": len(s), "deaths": int(np.sum(y)),
            "OR_overweight_vs_normal": round(math.exp(float(beta[1])), 3),
            "OR_overweight_95CI": [round(math.exp(float(beta[1] - 1.96 * se_ovw)), 3), round(math.exp(float(beta[1] + 1.96 * se_ovw)), 3)],
            "OR_obese_vs_normal": round(math.exp(float(beta[2])), 3),
            "OR_obese_95CI": [round(math.exp(float(beta[2] - 1.96 * se_obe)), 3), round(math.exp(float(beta[2] + 1.96 * se_obe)), 3)],
        }

    adj_sub = [p for p in cohort if not (p["death"] == 1 and p["yrdth"] <= 85) and not p["baseline_ill"]]
    res = {
        "inquiry_id": "OPEN-WORLD-MED-06",
        "disclaimer": "Pilot methodological illustration on public CDC NHEFS smoker cohort ONLY; ZERO clinical or medical advice.",
        "dataset_sha256": sha_med,
        "crude_unadjusted": fit_logit_or(cohort, False),
        "adjusted_lag_illness_age_smoke": fit_logit_or(adj_sub, True),
        "light_smokers_subset": fit_logit_or([p for p in adj_sub if not p["heavy_smoker"]], True),
        "three_age_scales": {
            "Scale_1_Under_50": fit_logit_or([p for p in adj_sub if p["age"] < 50], True),
            "Scale_2_Age_50_64": fit_logit_or([p for p in adj_sub if 50 <= p["age"] < 65], True),
            "Scale_3_Age_65_Plus_Uninformative_Small_N": fit_logit_or([p for p in adj_sub if p["age"] >= 65], True),
        },
    }
    (STAGING_OUT / "OPEN-WORLD-MED-06-NHEFS-PILOT.json").write_text(json.dumps(res, indent=2))
    return res


if __name__ == "__main__":
    c4 = run_chemistry_catalysis()
    run_networks_scale_free()
    run_medicine_nhefs_pilot()
    print("CHEM-04 SAME-625 POOLED vs LOO-CV:", c4["naive_pooled_same_625"], "->", c4["strictly_stratified_same_625"])
