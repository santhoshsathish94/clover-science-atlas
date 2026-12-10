#!/usr/bin/env python3
"""FROZEN PRE-REGISTERED OUT-OF-SAMPLE REPLICATION SCRIPT
Committed to public GitHub main BEFORE downloading CDC NHANES 2011-2016 (Waves G, H, I).
Zero post-hoc edits permitted."""
import datetime as dt, hashlib, json, math, platform, subprocess, urllib.request
from pathlib import Path
import numpy as np
import pandas as pd
import scipy
from scipy.optimize import minimize
from scipy.stats import pearsonr

REPO_ROOT = Path("/opt/clover-atlas/repo")
OUT_DIR = Path("/mnt/nvme1/open-world-data/cdc_nhanes_2011_2016")
REPORT_JSON = Path("/mnt/nvme1/atlas-staging/problems/open_world/PREREGISTERED-REPLICATION-RESULTS-NHANES-2011-2016.json")
HDR = {"User-Agent": "CloverScienceAtlas/1.0"}

CDC_WAVES = [
    ("G", "2011_2012", "2011", "NHANES_2011_2012_MORT_2019_PUBLIC.dat"),
    ("H", "2013_2014", "2013", "NHANES_2013_2014_MORT_2019_PUBLIC.dat"),
    ("I", "2015_2016", "2015", "NHANES_2015_2016_MORT_2019_PUBLIC.dat"),
]

def download_all() -> list[dict]:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    manifest = []
    for code, wtag, yr_dir, mort_fn in CDC_WAVES:
        for mod in ("DEMO", "BMX", "SMQ"):
            fn = f"{mod}_{code}.xpt"
            url = f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{yr_dir}/DataFiles/{fn}"
            fp = OUT_DIR / fn
            raw = urllib.request.urlopen(urllib.request.Request(url, headers=HDR), timeout=60).read()
            fp.write_bytes(raw)
            manifest.append({
                "file": fn, "url": url,
                "downloaded_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
                "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
            })
        murl = f"https://ftp.cdc.gov/pub/Health_Statistics/NCHS/datalinkage/linked_mortality/{mort_fn}"
        mfp = OUT_DIR / mort_fn
        raw_m = urllib.request.urlopen(urllib.request.Request(murl, headers=HDR), timeout=60).read()
        mfp.write_bytes(raw_m)
        manifest.append({
            "file": mort_fn, "url": murl,
            "downloaded_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
            "bytes": len(raw_m), "sha256": hashlib.sha256(raw_m).hexdigest(),
        })
    return manifest

def fit_survey_cox(df: pd.DataFrame, include_both: bool, single_col: str = "") -> dict:
    t_m = (df["permth_int"] - 24).to_numpy(dtype=np.float64)
    ev  = df["mortstat"].to_numpy(dtype=np.int32)
    wt6 = df["WTMEC2YR"].to_numpy(dtype=np.float64) / 3.0
    sw  = wt6 / np.mean(wt6)
    psu_key = (df["SDMVSTRA"].astype(int).astype(str) + "_" + df["SDMVPSU"].astype(int).astype(str)).to_numpy()
    order = np.argsort(-t_m, kind="mergesort")
    t_m, ev, sw, psu_key = t_m[order], ev[order], sw[order], psu_key[order]

    bmi_ob = (df["BMXBMI"].to_numpy()[order] >= 30.0).astype(np.float64)
    wh_sev = (df["WHtR"].to_numpy()[order] >= 0.65).astype(np.float64)
    age_z  = (df["RIDAGEYR"].to_numpy()[order] - 50.0) / 10.0
    sex    = (df["RIAGENDR"].to_numpy()[order] == 2.0).astype(np.float64)
    w_2013 = (df["wave"].to_numpy()[order] == "2013_2014").astype(np.float64)
    w_2015 = (df["wave"].to_numpy()[order] == "2015_2016").astype(np.float64)

    if include_both:
        cols = [bmi_ob, wh_sev, age_z, age_z ** 2, sex, w_2013, w_2015]
    elif single_col == "bmi":
        cols = [bmi_ob, age_z, age_z ** 2, sex, w_2013, w_2015]
    else:
        cols = [wh_sev, age_z, age_z ** 2, sex, w_2013, w_2015]

    X = np.column_stack(cols)
    n, p = X.shape
    last = np.arange(n)
    for i in range(n - 2, -1, -1):
        if t_m[i] == t_m[i + 1]:
            last[i] = last[i + 1]
    ev_i = np.where(ev == 1)[0]
    rk_i = last[ev_i]

    def loss_and_grad(b):
        eta = np.clip(X @ b, -20.0, 20.0)
        whr = sw * np.exp(eta)
        cw  = np.cumsum(whr)
        cwX = np.cumsum(X * whr[:, None], axis=0)
        mX  = cwX[rk_i] / cw[rk_i, None]
        nll = -float(np.sum(sw[ev_i] * (eta[ev_i] - np.log(cw[rk_i]))))
        grad = -np.sum(sw[ev_i, None] * (X[ev_i] - mX), axis=0)
        return nll, grad

    res = minimize(loss_and_grad, np.zeros(p), jac=True, method="L-BFGS-B", options={"ftol": 1e-12, "gtol": 1e-9})
    b = res.x
    eta = np.clip(X @ b, -20.0, 20.0)
    whr = sw * np.exp(eta)
    cw  = np.cumsum(whr)
    cwX = np.cumsum(X * whr[:, None], axis=0)
    cwXX = np.cumsum(whr[:, None, None] * (X[:, :, None] * X[:, None, :]), axis=0)
    mX  = cwX[rk_i] / cw[rk_i, None]
    mXX = cwXX[rk_i] / cw[rk_i, None, None]
    H   = np.sum(sw[ev_i, None, None] * (mXX - mX[:, :, None] * mX[:, None, :]), axis=0)
    invH = np.linalg.inv(H)

    haz_jump = np.zeros(n)
    haz_jump_mX = np.zeros((n, p))
    for k_pos, (idx_e, r_e) in enumerate(zip(ev_i, rk_i)):
        hj = sw[idx_e] / cw[r_e]
        haz_jump[r_e] += hj
        haz_jump_mX[r_e] += hj * mX[k_pos]
    cum_hj = np.cumsum(haz_jump[::-1])[::-1]
    cum_hj_mX = np.cumsum(haz_jump_mX[::-1], axis=0)[::-1]

    U = np.zeros((n, p))
    U[ev_i] += sw[ev_i, None] * (X[ev_i] - mX)
    U -= whr[:, None] * (X * cum_hj[:, None] - cum_hj_mX)

    uniq_psu = np.unique(psu_key)
    meat = np.zeros((p, p))
    for pk in uniq_psu:
        g_u = np.sum(U[psu_key == pk], axis=0)
        meat += np.outer(g_u, g_u)
    V_rob = invH @ meat @ invH

    sch = X[ev_i] - mX
    lt = np.log(np.maximum(1.0, t_m[ev_i]))

    def fmt(j):
        se = math.sqrt(V_rob[j, j])
        z  = abs(b[j] / se)
        pv = float(2.0 * (1.0 - 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))))
        _, sch_p = pearsonr(sch[:, j], lt)
        lo = math.exp(b[j] - 1.96 * se)
        hi = math.exp(b[j] + 1.96 * se)
        return {
            "HR": round(math.exp(b[j]), 3),
            "CI95": [round(lo, 3), round(hi, 3)],
            "ci_ratio_hi_over_lo": round(hi / lo, 3),
            "p_value": round(pv, 5),
            "schoenfeld_ph_p": round(float(sch_p), 4),
        }

    if include_both:
        return {
            "n": int(n), "deaths": int(ev.sum()), "psu_clusters": int(len(uniq_psu)), "converged": bool(res.success),
            "BMI_ge_30_holding_WHtR": fmt(0),
            "WHtR_ge_0.65_holding_BMI": fmt(1),
        }
    return {"n": int(n), "deaths": int(ev.sum()), "converged": bool(res.success), "single_predictor": fmt(0)}

def main():
    prereg_head_sha = subprocess.check_output(["git", "-C", str(REPO_ROOT), "rev-parse", "HEAD"], text=True).strip()
    prereg_commit_utc = subprocess.check_output(["git", "-C", str(REPO_ROOT), "show", "-s", "--format=%cI", "HEAD"], text=True).strip()
    dl_manifest = download_all()

    mort = []
    for _, _, _, mfn in CDC_WAVES:
        with open(OUT_DIR / mfn) as fh:
            for ln in fh:
                if len(ln) >= 46 and ln[14:15] == "1" and ln[42:45].strip().isdigit():
                    mort.append((int(ln[0:6]), int(ln[15:16]), int(ln[42:45].strip())))
    df_m = pd.DataFrame(mort, columns=["SEQN", "mortstat", "permth_int"])

    waves = []
    for code, wname, _, _ in CDC_WAVES:
        dm = pd.read_sas(OUT_DIR / f"DEMO_{code}.xpt", format="xport", encoding=None)[["SEQN", "RIDAGEYR", "RIAGENDR", "WTMEC2YR", "SDMVPSU", "SDMVSTRA"]]
        bx = pd.read_sas(OUT_DIR / f"BMX_{code}.xpt", format="xport", encoding=None)[["SEQN", "BMXBMI", "BMXWAIST", "BMXHT"]]
        sm = pd.read_sas(OUT_DIR / f"SMQ_{code}.xpt", format="xport", encoding=None)[["SEQN", "SMQ020"]]
        w = dm.merge(bx, on="SEQN").merge(sm, on="SEQN")
        w["wave"] = wname
        waves.append(w)

    # Complete-case handling on pre-specified required columns
    req_cols = ["RIDAGEYR", "RIAGENDR", "WTMEC2YR", "SDMVPSU", "SDMVSTRA", "BMXBMI", "BMXWAIST", "BMXHT", "SMQ020", "mortstat", "permth_int"]
    nh = pd.concat(waves, ignore_index=True).merge(df_m, on="SEQN").dropna(subset=req_cols)
    nh = nh[(nh["RIDAGEYR"] >= 20) & (nh["RIDAGEYR"] <= 79) & (nh["BMXBMI"] >= 18.5) & (nh["BMXBMI"] <= 60.0) & (nh["SMQ020"] == 2.0) & (nh["permth_int"] > 24) & (nh["WTMEC2YR"] > 0)].copy()
    nh["WHtR"] = nh["BMXWAIST"] / nh["BMXHT"]

    single_bmi  = fit_survey_cox(nh, include_both=False, single_col="bmi")
    single_whtr = fit_survey_cox(nh, include_both=False, single_col="whtr")
    joint       = fit_survey_cox(nh, include_both=True)

    b_est = joint["BMI_ge_30_holding_WHtR"]
    w_est = joint["WHtR_ge_0.65_holding_BMI"]

    if not joint["converged"]:
        verdict = "MODEL_NONCONVERGENCE"
    elif joint["deaths"] < 150 or b_est["ci_ratio_hi_over_lo"] > 2.50:
        verdict = "INCONCLUSIVE_UNDERPOWERED"
    else:
        p1_ok = (w_est["HR"] > 1.25) and (w_est["p_value"] < 0.05)
        p2_ok = (b_est["CI95"][0] <= 1.00 <= b_est["CI95"][1]) and (b_est["CI95"][1] < 1.50) and (b_est["HR"] < w_est["HR"])
        ph_flag = "_WITH_PH_VIOLATION_WARNING" if (w_est["schoenfeld_ph_p"] < 0.01 or b_est["schoenfeld_ph_p"] < 0.01) else ""
        verdict = ("CONFIRMED" if (p1_ok and p2_ok) else "FALSIFIED") + ph_flag

    out = {
        "protocol": "PREREGISTERED-OUT-OF-SAMPLE-REPLICATION-NHANES-2011-2016",
        "disclaimer": "Strictly observational epidemiological methodology replication on public archival CDC NHANES 2011-2016 + NCHS 2019 Mortality; ZERO clinical or medical advice.",
        "prereg_git_head_sha": prereg_head_sha,
        "prereg_git_commit_utc": prereg_commit_utc,
        "runtime_environment": {
            "python": platform.python_version(),
            "numpy": np.__version__, "pandas": pd.__version__, "scipy": scipy.__version__,
        },
        "download_manifest_post_commit": dl_manifest,
        "single_ruler_BMI_ge_30_alone": single_bmi,
        "single_ruler_WHtR_ge_0.65_alone": single_whtr,
        "joint_multi_version_triangulation": joint,
        "verdict": verdict,
    }
    REPORT_JSON.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
