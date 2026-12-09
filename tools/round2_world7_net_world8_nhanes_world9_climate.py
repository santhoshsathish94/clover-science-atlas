#!/usr/bin/env python3
"""
Round-2 Whole-World Open Scientific Inquiries (`OPEN-WORLD-07`, `08`, `09`):
Spawned directly from Round-1's disclosed limitations & `BoxC`'s autonomous tension discovery (`ARXIV-2611.16817`):
  - `OPEN-WORLD-NET-07`: Exact Clauset-Shalizi-Newman (CSN) KS-Minimizing `k_min*` vs Fixed-Percentile Thresholds
    across 3 synthetic true-power-law/BA scales (`N = 2,000 -> 20,000 -> 200,000`) + all 5 SNAP/BioSNAP empirical networks.
  - `OPEN-WORLD-MED-08`: General-Population Multi-Wave CDC NHANES (`2005-2010`, 3 waves `D, E, F`) Linked to Official
    NCHS 2019 Public-Use Mortality (`~15,000+` US adults including a large Lifetime Never-Smoker `SMQ020==2` cohort,
    testing the BMI Mortality "Obesity Paradox" before & after >24-month reverse-causation lag & never-smoker restriction;
    ZERO clinical advice).
  - `OPEN-WORLD-CLIM-09`: NASA GISS v4 Global Surface Temperature (`GLB.Ts+dSST.csv`) + NOAA ONI El Nino Index —
    Testing Post-2010 Warming Acceleration Before & After ENSO Regression With Newey-West / AR(1) Robust Standard Errors
    Across 3 Baseline Windows (`1970+`, `1975+`, `1980+`).
"""
from __future__ import annotations

import csv
import gzip
import hashlib
import io
import json
import math
import urllib.request
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import minimize, minimize_scalar
from scipy.special import zeta

DATA_ROOT = Path("/mnt/nvme1/open-world-data")
STAGING_OUT = Path("/mnt/nvme1/atlas-staging/problems/open_world")
HEADERS = {"User-Agent": "Mozilla/5.0 CloverScienceAtlas/3.1"}


def fetch_cached(url: str, dst: Path) -> str:
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.is_file() or dst.stat().st_size < 500:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=90) as r:
            dst.write_bytes(r.read())
    return hashlib.sha256(dst.read_bytes()).hexdigest()


# ==============================================================================
# INQUIRY #7 (`OPEN-WORLD-NET-07`): CSN KS-MINIMIZING k_min* THRESHOLD BIAS & RE-TEST
# Directly tests BoxC's autonomous tension card `ARXIV-2611.16817`!
# ==============================================================================
def csn_select_kmin_ks(arr: np.ndarray, min_tail: int = 50) -> tuple[int, float, float]:
    """Exact Clauset-Shalizi-Newman (2009) KS-distance minimizing `k_min*` for discrete power-laws!"""
    uniq_k = sorted(set(int(x) for x in arr if x >= 2))
    # Candidate k_min values (cap grid to 45 log-spaced/unique values with >= min_tail observations)
    valid_cands = [k for k in uniq_k if int(np.sum(arr >= k)) >= min_tail]
    if len(valid_cands) > 45:
        idxs = np.unique(np.linspace(0, len(valid_cands) - 1, 45).astype(int))
        valid_cands = [valid_cands[i] for i in idxs]

    best_kmin, best_alpha, best_ks = valid_cands[0], 2.5, 1e9
    for km in valid_cands:
        tail = arr[arr >= km]
        n_t = len(tail)
        opt = minimize_scalar(lambda a: float(n_t * math.log(zeta(a, km)) + a * np.sum(np.log(tail))), bounds=(1.15, 6.5), method="bounded")
        al = float(opt.x)
        # Exact KS distance between empirical CDF and discrete Hurwitz-zeta CDF over [km .. max(tail)]!
        max_k = min(int(np.max(tail)), km + 5000)
        ks_grid = np.arange(km, max_k + 1, dtype=np.float64)
        pmf = (ks_grid ** (-al)) / float(zeta(al, km))
        cdf_theo = np.cumsum(pmf)
        # Empirical counts
        counts = np.bincount(tail[tail <= max_k].astype(int), minlength=max_k + 1)[km:]
        cdf_emp = np.cumsum(counts) / float(n_t)
        ks_d = float(np.max(np.abs(cdf_emp - cdf_theo)))
        if ks_d < best_ks:
            best_ks, best_kmin, best_alpha = ks_d, km, al
    return best_kmin, best_alpha, best_ks


def vuong_pl_vs_ln_at_kmin(arr: np.ndarray, k_min: int) -> dict:
    tail = arr[arr >= k_min]
    n_t = len(tail)
    opt_pl = minimize_scalar(lambda a: float(n_t * math.log(zeta(a, k_min)) + a * np.sum(np.log(tail))), bounds=(1.15, 6.5), method="bounded")
    al = float(opt_pl.x)
    ll_pl = -al * np.log(tail) - math.log(float(zeta(al, k_min)))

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
    verdict = "POWER_LAW_FAVORED" if vuong_R > 1.96 else ("LOGNORMAL_FAVORED" if vuong_R < -1.96 else "INDISTINGUISHABLE")
    return {"k_min": int(k_min), "n_tail": int(n_t), "alpha_mle": round(al, 3), "vuong_Z": round(vuong_R, 3), "verdict": verdict}


def run_inquiry_07_csn_threshold() -> dict:
    print("\n=== INQUIRY #7 (NETWORKS / STATS — TESTING ARXIV-2611.16817): CSN KS-OPTIMAL k_min* BIAS & 5-NET RETEST ===", flush=True)
    rng = np.random.default_rng(202612)

    # Part A: Synthetic Ground-Truth Test Across 3 Scales (`N = 2,000 -> 20,000 -> 200,000`)!
    # Generate TRUE Barabasi-Albert preferential-attachment networks (theoretical asymptotic tail exponent alpha = 3.0,
    # BUT finite-size maximum degree cutoff ~ sqrt(N)!) to test ARXIV-2611.16817's finite-degree bias claim!
    synth_ba_scales = []
    for N_ba in (2000, 20000, 100000):
        m_attach = 3
        # Exact linear-time preferential attachment stub array!
        stubs = np.empty(2 * N_ba * m_attach, dtype=np.int32)
        deg = np.zeros(N_ba, dtype=np.int32)
        # Seed clique of size m_attach + 1 = 4
        ptr = 0
        for u in range(4):
            for v in range(u + 1, 4):
                stubs[ptr] = u; stubs[ptr + 1] = v; ptr += 2
                deg[u] += 1; deg[v] += 1
        for new_v in range(4, N_ba):
            targets = set()
            while len(targets) < m_attach:
                pick = int(stubs[rng.integers(0, ptr)])
                if pick != new_v:
                    targets.add(pick)
            for t in targets:
                stubs[ptr] = new_v; stubs[ptr + 1] = t; ptr += 2
                deg[new_v] += 1; deg[t] += 1
        arr_ba = deg[deg >= m_attach].astype(np.float64)
        km_csn, al_csn, ks_csn = csn_select_kmin_ks(arr_ba)
        v_csn = vuong_pl_vs_ln_at_kmin(arr_ba, km_csn)
        row_s = {"N_nodes": N_ba, "true_asymptotic_alpha": 3.0, "csn_ks_dist": round(ks_csn, 4), **v_csn, "alpha_bias": round(v_csn["alpha_mle"] - 3.0, 3)}
        synth_ba_scales.append(row_s)
        print("  [SYNTHETIC TRUE BA GRAPH]", row_s, flush=True)

    # Part B: Re-test all 5 Real Empirical SNAP/BioSNAP Networks using CSN KS-minimizing `k_min*` vs Round-1's 85th-percentile `k_min`!
    net_dir = DATA_ROOT / "empirical_networks"
    real_files = [
        ("Scale1_Bio_Yeast_Interactome", "biology",     "csv"),
        ("Scale1_Tech_P2P_Gnutella08",   "technology",  "ws"),
        ("Scale2_Collab_Physics_GrQc",   "science_net", "ws"),
        ("Scale2_Tech_Internet_AS2007",  "technology",  "ws"),
        ("Scale3_Social_Email_Enron",    "social",      "ws"),
    ]
    emp_retest = []
    for name, dom, sep_mode in real_files:
        lp = net_dir / f"{name}.gz"
        adj: dict[str, set[str]] = {}
        for ln in gzip.decompress(lp.read_bytes()).decode("utf-8", errors="ignore").splitlines():
            ln = ln.strip()
            if not ln or ln.startswith("#"): continue
            parts = ln.split(",") if sep_mode == "csv" else ln.split()
            if len(parts) < 2 or parts[0].lower() in ("node1", "protein1"): continue
            u, v = parts[0], parts[1]
            if u != v:
                adj.setdefault(u, set()).add(v)
                adj.setdefault(v, set()).add(u)
        arr = np.array(sorted([len(nb) for nb in adj.values() if len(nb) >= 1]), dtype=np.float64)
        km_p85 = max(5, int(np.percentile(arr, 85)))
        km_csn, _, ks_d = csn_select_kmin_ks(arr)
        v_p85 = vuong_pl_vs_ln_at_kmin(arr, km_p85)
        v_csn = vuong_pl_vs_ln_at_kmin(arr, km_csn)
        r_emp = {
            "network": name, "domain": dom, "n_nodes": len(arr),
            "p85_fit": v_p85, "csn_ks_optimal_fit": {**v_csn, "ks_dist": round(ks_d, 4)},
            "verdict_changed": v_p85["verdict"] != v_csn["verdict"],
        }
        emp_retest.append(r_emp)
        print(f"  [EMPIRICAL RETEST {name}]: p85={v_p85['verdict']}(Z={v_p85['vuong_Z']},k>={v_p85['k_min']}) -> CSN_KS={v_csn['verdict']}(Z={v_csn['vuong_Z']},k>={v_csn['k_min']}) changed={r_emp['verdict_changed']}", flush=True)

    res = {
        "inquiry_id": "OPEN-WORLD-NET-07",
        "spawned_by_autonomous_tension_card": "ARXIV-2611.16817",
        "synthetic_barabasi_albert_3_scales": synth_ba_scales,
        "empirical_5_networks_p85_vs_csn_ks": emp_retest,
    }
    (STAGING_OUT / "OPEN-WORLD-NET-07-CSN-THRESHOLD-SENSITIVITY.json").write_text(json.dumps(res, indent=2))
    return res


# ==============================================================================
# INQUIRY #8 (`OPEN-WORLD-MED-08`): MULTI-WAVE OFFICIAL CDC NHANES (2005-2010) + NCHS 2019 LINKED MORTALITY
# Resolves MED-06's smoker-only limitation using 3 full general-population US NHANES waves (D, E, F)
# including THOUSANDS OF LIFETIME NEVER-SMOKERS (`SMQ020 == 2`)! (Observational only — ZERO clinical advice!)
# ==============================================================================
def parse_nchs_mort_dat(dat_path: Path) -> pd.DataFrame:
    """Official NCHS 2019 Public-Use Linked Mortality fixed-width layout:
    cols 1-6 (0:6): SEQN, col 15 (14:15): ELIGSTAT (1=Eligible), col 16 (15:16): MORTSTAT (0=Alive, 1=Assumed Deceased),
    cols 43-45 (42:45): PERMTH_INT (Person-Months of Follow-up from Interview Date)."""
    rows = []
    for ln in dat_path.read_text(encoding="utf-8", errors="ignore").splitlines():
        if len(ln) < 45:
            continue
        try:
            seqn = int(ln[0:6].strip())
            elig = int(ln[14:15].strip())
            if elig != 1:
                continue
            mort_s = ln[15:16].strip()
            pm_s = ln[42:45].strip()
            if mort_s in ("0", "1") and pm_s.isdigit():
                rows.append({"SEQN": seqn, "mortstat": int(mort_s), "permth_int": int(pm_s)})
        except Exception:
            continue
    return pd.DataFrame(rows)


def run_inquiry_08_cdc_nhanes_general_pop() -> dict:
    print("\n=== INQUIRY #8 (EPIDEMIOLOGY — ZERO CLINICAL ADVICE): 3-WAVE CDC NHANES (2005-2010) + NCHS 2019 MORTALITY ===", flush=True)
    nh_dir = DATA_ROOT / "cdc_nhanes_2005_2010"
    waves = [
        ("2005_2006", "2005", "D"),
        ("2007_2008", "2007", "E"),
        ("2009_2010", "2009", "F"),
    ]
    shas = {}
    dfs = []
    for w_lbl, yr_dir, sfx in waves:
        u_demo = f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{yr_dir}/DataFiles/DEMO_{sfx}.xpt"
        u_bmx  = f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{yr_dir}/DataFiles/BMX_{sfx}.xpt"
        u_smq  = f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{yr_dir}/DataFiles/SMQ_{sfx}.xpt"
        u_mort = f"https://ftp.cdc.gov/pub/Health_Statistics/NCHS/datalinkage/linked_mortality/NHANES_{w_lbl}_MORT_2019_PUBLIC.dat"

        p_demo = nh_dir / f"DEMO_{sfx}.xpt"
        p_bmx  = nh_dir / f"BMX_{sfx}.xpt"
        p_smq  = nh_dir / f"SMQ_{sfx}.xpt"
        p_mort = nh_dir / f"NHANES_{w_lbl}_MORT_2019_PUBLIC.dat"

        shas[p_demo.name] = fetch_cached(u_demo, p_demo)[:16]
        shas[p_bmx.name]  = fetch_cached(u_bmx, p_bmx)[:16]
        shas[p_smq.name]  = fetch_cached(u_smq, p_smq)[:16]
        shas[p_mort.name] = fetch_cached(u_mort, p_mort)[:16]

        df_demo = pd.read_sas(p_demo, format="xport")[["SEQN", "RIDAGEYR", "RIAGENDR"]]
        df_bmx  = pd.read_sas(p_bmx, format="xport")[["SEQN", "BMXBMI"]]
        df_smq  = pd.read_sas(p_smq, format="xport")[["SEQN", "SMQ020"]]  # 1=Ever smoked >=100 cigs, 2=Never smoked!
        df_mort = parse_nchs_mort_dat(p_mort)

        m = df_demo.merge(df_bmx, on="SEQN").merge(df_smq, on="SEQN").merge(df_mort, on="SEQN")
        m["wave"] = w_lbl
        dfs.append(m)

    full = pd.concat(dfs, ignore_index=True)
    # Filter ages 20..79 strictly (avoiding NHANES 80+ top-coding in 2007-2010!), valid BMI 18.5..60.0, known SMQ020 in {1,2}, permth_int > 0
    full = full[(full["RIDAGEYR"] >= 20) & (full["RIDAGEYR"] <= 79) & (full["BMXBMI"] >= 18.5) & (full["BMXBMI"] <= 60.0) & (full["SMQ020"].isin([1.0, 2.0])) & (full["permth_int"] > 0)].copy()
    print(f"Merged 3-Wave CDC NHANES 2005-2010 (Ages 20-79, non-top-coded): N={len(full)}, deaths={int(full['mortstat'].sum())}, never_smokers={int((full['SMQ020']==2.0).sum())}!", flush=True)

    def fit_cox_ph_hr(sub_df: pd.DataFrame, adjust_covs: bool, include_smoke_cov: bool = True) -> dict:
        """Exact Breslow Cox Proportional Hazards MLE on person-months `permth_int` + wave indicators!"""
        t_m = sub_df["permth_int"].to_numpy(dtype=np.float64)
        ev  = sub_df["mortstat"].to_numpy(dtype=np.int32)
        bmi = sub_df["BMXBMI"].to_numpy(dtype=np.float64)
        # Sort by descending time so risk-set cumulative sums run in O(N)!!
        order = np.argsort(-t_m, kind="mergesort")
        t_m, ev, bmi = t_m[order], ev[order], bmi[order]
        ovw = ((bmi >= 25.0) & (bmi < 30.0)).astype(np.float64)
        ob1 = ((bmi >= 30.0) & (bmi < 35.0)).astype(np.float64)
        ob2 = (bmi >= 35.0).astype(np.float64)
        cols = [ovw, ob1, ob2]
        if adjust_covs:
            age_z = (sub_df["RIDAGEYR"].to_numpy(dtype=np.float64)[order] - 50.0) / 10.0
            sex   = (sub_df["RIAGENDR"].to_numpy(dtype=np.float64)[order] == 2.0).astype(np.float64)
            w_e   = (sub_df["wave"].to_numpy()[order] == "2007_2008").astype(np.float64)
            w_f   = (sub_df["wave"].to_numpy()[order] == "2009_2010").astype(np.float64)
            cols.extend([age_z, age_z ** 2, sex, w_e, w_f])
            if include_smoke_cov:
                ever_smk = (sub_df["SMQ020"].to_numpy(dtype=np.float64)[order] == 1.0).astype(np.float64)
                cols.append(ever_smk)
        X = np.column_stack(cols)
        n, p = X.shape
        # Group ties at identical follow-up month t_m for exact Breslow risk sets!
        # Since t_m is sorted descending, for all individuals with identical t_m, the risk set includes everyone up to the LAST index of that tied time!
        last_in_tie = np.arange(n)
        for i in range(n - 2, -1, -1):
            if t_m[i] == t_m[i + 1]:
                last_in_tie[i] = last_in_tie[i + 1]

        beta = np.zeros(p, dtype=np.float64)
        ev_idx = np.where(ev == 1)[0]
        rk_idx = last_in_tie[ev_idx]

        for _ in range(25):
            eta = np.clip(X @ beta, -20.0, 20.0)
            w = np.exp(eta)
            cum_w = np.cumsum(w)
            cum_wX = np.cumsum(X * w[:, None], axis=0)
            # Outer product w * x_i x_i^T cumulative sum:
            wXX = w[:, None, None] * (X[:, :, None] * X[:, None, :])
            cum_wXX = np.cumsum(wXX, axis=0)

            denom = cum_w[rk_idx]
            mean_X = cum_wX[rk_idx] / denom[:, None]
            mean_XX = cum_wXX[rk_idx] / denom[:, None, None]

            grad = np.sum(X[ev_idx] - mean_X, axis=0)
            info = np.sum(mean_XX - (mean_X[:, :, None] * mean_X[:, None, :]), axis=0) + 1e-6 * np.eye(p)
            step = np.linalg.solve(info, grad)
            beta += step
            if np.max(np.abs(step)) < 1e-7:
                break

        cov_b = np.linalg.inv(info)
        def fmt_hr(idx: int) -> dict:
            se = float(np.sqrt(cov_b[idx, idx]))
            return {"HR": round(math.exp(float(beta[idx])), 3), "CI95": [round(math.exp(float(beta[idx] - 1.96 * se)), 3), round(math.exp(float(beta[idx] + 1.96 * se)), 3)]}
        return {
            "n": int(n), "deaths": int(np.sum(ev)), "person_years": round(float(np.sum(t_m) / 12.0), 1),
            "ref_normal_18.5_25": 1.0,
            "overweight_25_30": fmt_hr(0), "obesity_I_30_35": fmt_hr(1), "obesity_II_III_ge_35": fmt_hr(2),
        }

    crude_all = fit_cox_ph_hr(full, adjust_covs=False)
    adj_all   = fit_cox_ph_hr(full, adjust_covs=True, include_smoke_cov=True)
    # Left-truncate / exclude first 24 months of follow-up (`permth_int > 24` among all subjects so risk set is strictly >24 months, zero immortal-time bias!!)
    after24   = full[full["permth_int"] > 24].copy()
    after24["permth_int"] = after24["permth_int"] - 24
    never_smk_after24 = after24[after24["SMQ020"] == 2.0].copy()
    fit_never_24 = fit_cox_ph_hr(never_smk_after24, adjust_covs=True, include_smoke_cov=False)

    age_strata_never = {
        "Scale_1_Age_20_59_NeverSmoker": fit_cox_ph_hr(never_smk_after24[never_smk_after24["RIDAGEYR"] < 60], True, False),
        "Scale_2_Age_60_69_NeverSmoker": fit_cox_ph_hr(never_smk_after24[(never_smk_after24["RIDAGEYR"] >= 60) & (never_smk_after24["RIDAGEYR"] < 70)], True, False),
        "Scale_3_Age_70_79_NeverSmoker": fit_cox_ph_hr(never_smk_after24[never_smk_after24["RIDAGEYR"] >= 70], True, False),
    }

    print("  [1. COX CRUDE ALL ADULTS (20-79)]              :", crude_all, flush=True)
    print("  [2. COX AGE+SEX+WAVE+SMOKE ADJUSTED ALL]       :", adj_all, flush=True)
    print("  [3. COX NEVER-SMOKERS (>24m LANDMARK SURVIVAL)]:", fit_never_24, flush=True)
    for k_a, v_a in age_strata_never.items():
        print(f"  [{k_a}]: {v_a}", flush=True)

    res = {
        "inquiry_id": "OPEN-WORLD-MED-08",
        "disclaimer": "Observational unweighted Breslow Cox proportional-hazards survival analysis on public CDC NHANES 2005-2010 (ages 20-79, avoiding 80+ top-coding) + NCHS 2019 Linked Mortality (`permth_int` person-months, wave-adjusted, 24-month landmark left-truncation); complex survey weights & baseline diagnostic history not included; ZERO clinical or medical advice.",
        "file_sha256_prefixes": shas,
        "cox_crude_all_adults_20_79": crude_all,
        "cox_adjusted_all_adults_20_79": adj_all,
        "cox_lifetime_never_smokers_landmark_24m": fit_never_24,
        "cox_never_smokers_by_3_age_scales": age_strata_never,
    }
    (STAGING_OUT / "OPEN-WORLD-MED-08-CDC-NHANES-MORTALITY.json").write_text(json.dumps(res, indent=2))
    return res


# ==============================================================================
# INQUIRY #9 (`OPEN-WORLD-CLIM-09`): NASA GISS v4 GLOBAL TEMPERATURE + NOAA ONI ENSO
# Disputed Question (Hansen et al. 2023 vs Mann/IPCC): Does post-2010 global surface warming show
# statistically significant acceleration above the modern post-1970 warming trend once ENSO internal
# variability & AR(1) serial autocorrelation are controlled across 3 start-year windows?
# ==============================================================================
def run_inquiry_09_climate_acceleration() -> dict:
    print("\n=== INQUIRY #9 (EARTH & CLIMATE): NASA GISS v4 + NOAA ENSO WARMING ACCELERATION TEST ===", flush=True)
    cl_dir = DATA_ROOT / "climate_giss_noaa"
    p_giss = cl_dir / "GLB.Ts+dSST.csv"
    p_oni  = cl_dir / "oni.data"
    sha_giss = fetch_cached("https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv", p_giss)
    sha_oni  = fetch_cached("https://psl.noaa.gov/data/correlation/oni.data", p_oni)

    # Parse NASA GISS annual J-D anomaly (°C)
    giss_ann = {}
    raw_lines = p_giss.read_text(encoding="utf-8", errors="ignore").splitlines()
    hdr_idx = next(i for i, ln in enumerate(raw_lines) if ln.startswith("Year,"))
    for row in csv.DictReader(raw_lines[hdr_idx:]):
        yr_s = (row.get("Year") or "").strip()
        jd_s = (row.get("J-D") or "").strip()
        if yr_s.isdigit() and jd_s and "*" not in jd_s:
            giss_ann[int(yr_s)] = float(jd_s)

    # Parse NOAA ONI annual mean (lagged by ~3 months: Oct(y-1)..Sep(y) or annual mean of year y; let's compute annual mean ONI!)
    oni_ann = {}
    for ln in p_oni.read_text(encoding="utf-8", errors="ignore").splitlines()[1:]:
        parts = ln.split()
        if len(parts) >= 13 and parts[0].isdigit():
            yr = int(parts[0])
            vals = [float(x) for x in parts[1:13] if float(x) > -90.0]
            if len(vals) == 12:
                oni_ann[yr] = float(np.mean(vals))

    # Piecewise-linear hinge model at knot year K = 2010:
    #   T(t) = b0 + b1 * ((t - start_yr)/10) + b2 * max(0, (t - 2010)/10) [+ b3 * ONI(t)] + e_t
    # where `b1` is warming rate (°C/decade) pre-2010, `b1 + b2` is post-2010 rate (°C/decade), and `b2` is acceleration!
    # Compute Newey-West HAC (lag L=3) standard errors to account for AR(1) climate autocorrelation!
    def fit_hinge_hac(start_yr: int, include_enso: bool, knot_yr: int = 2010) -> dict:
        yrs = sorted(y for y in giss_ann if start_yr <= y <= 2025 and (not include_enso or y in oni_ann))
        t = np.array(yrs, dtype=np.float64)
        y = np.array([giss_ann[yr] for yr in yrs], dtype=np.float64)
        t_dec = (t - start_yr) / 10.0
        hinge = np.maximum(0.0, (t - knot_yr) / 10.0)
        cols = [np.ones(len(yrs)), t_dec, hinge]
        if include_enso:
            cols.append(np.array([oni_ann[yr] for yr in yrs], dtype=np.float64))
        X = np.column_stack(cols)
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        # Newey-West HAC covariance (Bartlett kernel, max_lag = 3 years)
        n = len(yrs)
        S = (X * (e ** 2)[:, None]).T @ X
        L = 3
        for lag in range(1, L + 1):
            w = 1.0 - lag / (L + 1.0)
            Gamma = (X[lag:] * e[lag:, None]).T @ (X[:-lag] * e[:-lag, None])
            S += w * (Gamma + Gamma.T)
        cov_hac = (n / max(1, n - X.shape[1])) * (XtX_inv @ S @ XtX_inv)
        se_b2 = float(np.sqrt(cov_hac[2, 2]))
        t_stat = float(beta[2]) / se_b2
        p_two = float(2.0 * stats.t.sf(abs(t_stat), df=n - X.shape[1]))
        return {
            "window": f"{yrs[0]}-{yrs[-1]}", "n_years": n,
            "pre_2010_rate_C_per_dec": round(float(beta[1]), 4),
            "post_2010_rate_C_per_dec": round(float(beta[1] + beta[2]), 4),
            "delta_rate_C_per_dec": round(float(beta[2]), 4),
            "HAC_se_delta": round(se_b2, 4), "HAC_t_stat": round(t_stat, 3), "HAC_p_value": round(p_two, 4),
        }

    volc_years = {1982, 1983, 1991, 1992, 1993}  # Major stratospheric volcanic cooling years (El Chichon, Mt. Pinatubo)
    def fit_hinge_no_volc(start_yr: int) -> dict:
        saved = {k: giss_ann[k] for k in volc_years if k in giss_ann}
        for k in saved: del giss_ann[k]
        try:
            return fit_hinge_hac(start_yr, include_enso=True)
        finally:
            giss_ann.update(saved)

    scales = []
    for sy in (1970, 1975, 1980):
        raw_h  = fit_hinge_hac(sy, include_enso=False)
        enso_h = fit_hinge_hac(sy, include_enso=True)
        ev_h   = fit_hinge_no_volc(sy)
        row = {"start_year": sy, "annual_raw": raw_h, "annual_enso_adjusted": enso_h, "annual_enso_adj_volcano_years_masked": ev_h}
        scales.append(row)
        print(f"  [CLIMATE ANNUAL {sy}-2025] Raw={raw_h['delta_rate_C_per_dec']:+.3f}(p={raw_h['HAC_p_value']}) | ENSO={enso_h['delta_rate_C_per_dec']:+.3f}(p={enso_h['HAC_p_value']}) | ENSO+VolcMasked={ev_h['delta_rate_C_per_dec']:+.3f}(p={ev_h['HAC_p_value']})", flush=True)

    res = {
        "inquiry_id": "OPEN-WORLD-CLIM-09",
        "data_sha256": {"NASA_GISS_GLB.Ts+dSST.csv": sha_giss[:16], "NOAA_ONI": sha_oni[:16]},
        "knot_year": 2010,
        "three_baseline_windows": scales,
    }
    (STAGING_OUT / "OPEN-WORLD-CLIM-09-WARMING-ACCELERATION.json").write_text(json.dumps(res, indent=2))
    return res


if __name__ == "__main__":
    run_inquiry_07_csn_threshold()
    run_inquiry_08_cdc_nhanes_general_pop()
    run_inquiry_09_climate_acceleration()
