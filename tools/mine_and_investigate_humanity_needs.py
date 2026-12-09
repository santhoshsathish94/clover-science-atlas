#!/usr/bin/env python3
"""
Clover Track-2 Needs & Open-Problem Selector (`mine_and_investigate_humanity_needs.py`).
Mines Section-6 (`Where It Breaks`), `cost_paid`, `raw_observation`, and `failed_attempts`
across the 2,575+ SHA-256-sealed Atlas papers in PostgreSQL 16 (with strict dual-use safety filtering),
executes deterministic thermodynamic / stoichiometric / assay-cost / kinetics falsification scripts
(which ONLY kill physically impossible ideas — never claim wet-lab validation!),
and writes `problems/humanity_needs/*.md`, `problems/open/*.md`, `problems/HUMANITY_NEEDS_LEDGER.md`,
and `README.md`.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

sys.path.insert(0, "/opt/clover-atlas/repo/tools")
import pg_atlas as PG

REPO_ROOT = Path("/opt/clover-atlas/repo")
NEEDS_DIR = REPO_ROOT / "problems" / "humanity_needs"
OPEN_DIR = REPO_ROOT / "problems" / "open"

# Strict dual-use safety filter: exclude any pathogen enhancement, toxin synthesis, or weapon-relevant query
BANNED_DUAL_USE = ("gain-of-function", "bioweapon", "nerve agent", "toxin synthesis", "virulence enhancement", "explosive")


def _mine_atlas_anchors(keywords: list[str], streams: list[str], limit: int = 5) -> list[dict[str, str]]:
    with PG.ro_conn() as conn:
        cur = conn.cursor()
        cond = " OR ".join(["title ILIKE %s OR one_sentence_insight ILIKE %s OR (operator_json::jsonb)->>'cost_paid' ILIKE %s"] * len(keywords))
        params: list[Any] = []
        for kw in keywords:
            pat = f"%{kw}%"
            params.extend([pat, pat, pat])
        params.append(streams)
        rows = cur.execute(f"""
            SELECT id, title, (streams_json::jsonb)->>0 AS st, one_sentence_insight,
                   COALESCE((operator_json::jsonb)->>'cost_paid', '') AS cost_p,
                   COALESCE((operator_json::jsonb)->>'transformation', '') AS tr_p
            FROM nodes
            WHERE kind='solved_problem' AND ({cond})
              AND ((streams_json::jsonb)->>0) = ANY(%s)
            ORDER BY id DESC LIMIT {int(limit * 3)}
        """, params).fetchall()
    out = []
    for r in rows:
        blob = " ".join(str(x) for x in r).lower()
        if any(b in blob for b in BANNED_DUAL_USE):
            continue
        out.append({
            "id": r[0], "title": r[1], "stream": r[2],
            "insight": r[3], "cost_paid": r[4], "transformation": r[5],
        })
        if len(out) >= limit:
            break
    return out


def _run_falsification_script(code: str) -> tuple[bool, str]:
    with tempfile.TemporaryDirectory(prefix="clover_need_chk_") as td:
        sp = Path(td) / "falsify.py"
        sp.write_text(code, encoding="utf-8")
        r = subprocess.run(["/opt/clover-atlas/venv/bin/python", str(sp)], capture_output=True, text=True, timeout=12.0)
        out = ((r.stdout or "") + "\n" + (r.stderr or "")).strip()
        return (r.returncode == 0), (out.splitlines()[-1] if out else "exit_0")


NEEDS_SPECS: list[dict[str, Any]] = [
    {
        "slug": "NEED-01-LOW-COST-NONADAPTIVE-CLINICAL-POOLING",
        "title": "Single-Round Pooled Clinical Diagnostics to Cut Assay Cost >60% in Low-Resource Clinics",
        "domain_streams": ["medicine", "biology-genetics", "computer-science", "mathematics"],
        "keywords": ["antimicrobial", "diagnostic", "immunoassay", "PCR", "screening", "linear code"],
        "epistemic_rung": "computationally_screened",
        "exact_arena_link": "NEED-DIAG-POOL-2DISJUNCT-64 (Live in Arena 1 on eng-12..14)",
        "why_inadequate_today": (
            "Individual 1-per-patient PCR, susceptibility, and immunoassay workflows require N=64 separate reagent reactions "
            "to screen 64 patients, while Dorfman 2-stage adaptive pooling forces a second laboratory round (doubling turnaround time "
            "in rural clinics where patients travel hours for results)."
        ),
        "candidate_transfer": (
            "Transfer binary superimposed coding / d-disjunct covering matrices from Coding Theory (`computer-science` / `mathematics`) "
            "into single-round non-adaptive clinical pooling: construct a T x 64 binary matrix where no column is contained in the union "
            "of any 2 other columns, guaranteeing 100% exact single-round identification of up to 2 positive patients while accounting for "
            "physical dilution limits (max pool size <= 16 samples per well so Ct shifts by at most log2(16) = 4.0 PCR cycles)."
        ),
        "killed_impossible_ideas": [
            "Information-theoretic naive bound ceil(log2(C(64,2)+65)) = 11 tests: KILLED by Ruszinko/Erdos-Frankl-Furedi combinatorial obstruction (2-disjunctness requires T >= 16+ for N=64).",
            "Unbounded dense pools (>32 patient swabs per well): KILLED by quantitative PCR limit-of-detection dilution (>5 Ct loss drops borderline viral/bacterial loads below LoD).",
        ],
        "required_wetlab_validation": (
            "Bench validation on 64 spiked clinical/contrived samples (0, 1, and 2 low-copy positives near 3x LoD) using liquid-handling or "
            "colour-coded manual pipetting guides in a community hospital microbiology lab, measuring sensitivity, false-masking rate, and pipetting error rate."
        ),
        "falsification_py": """import numpy as np
# First-principles combinatorial + qPCR dilution feasibility screen (kills impossible bounds; does NOT replace wet-lab validation!)
N = 64
max_dilution_per_well = 16  # <= 4.0 Ct shift in qPCR
max_ct_shift = np.log2(max_dilution_per_well)
assert max_ct_shift <= 4.01, "Dilution exceeds 4.0 Ct safety margin"

# Construct baseline Kautz-Singleton 2-disjunct matrix over true finite field GF(8) = GF(2)[a]/(a^3 + a + 1): q=8 -> q^2=64 columns, w=3, T = 3*8 = 24 tests!
def gf8_mul(u, v):
    p = 0
    for _ in range(3):
        if v & 1: p ^= u
        hi = u & 4
        u = (u << 1) & 7
        if hi: u ^= 3  # a^3 = a + 1 (0b011)
        v >>= 1
    return p

q = 8
rows = np.zeros((3 * q, q * q), dtype=np.uint8)
col = 0
for a in range(q):
    for b in range(q):
        for x in range(3):
            y = gf8_mul(a, x) ^ b
            rows[x * q + y, col] = 1
        col += 1
# Verify exact 2-disjunctness AND dilution constraint (each well pools exactly q=8 <= 16 samples!)
assert int(rows.sum(axis=1).max()) == 8 <= max_dilution_per_well
col_masks = [sum(int(rows[r, c]) << r for r in range(24)) for c in range(64)]
for i in range(64):
    for j in range(64):
        if j == i: continue
        for k in range(j + 1, 64):
            if k == i: continue
            assert (col_masks[i] & ~(col_masks[j] | col_masks[k])) != 0
print(f"SCREEN_OK: T=24 assays screen N=64 patients (62.5% reagent cut, well_dilution=8 samples = {np.log2(8):.1f} Ct shift; Arena-1 searching T<=21!)")
""",
    },
    {
        "slug": "NEED-02-LOW-ENERGY-BRACKISH-WATER-AND-PFAS-SEPARATION",
        "title": "Thermodynamically Bounded Low-Energy Brackish Desalination & Selective Trace-Ion Removal",
        "domain_streams": ["earth-climate", "chemistry", "materials", "engineering"],
        "keywords": ["water", "membrane", "ion", "osmotic", "desalination", "adsorption", "selectivity"],
        "epistemic_rung": "computationally_screened",
        "exact_arena_link": "Thermodynamic Gibbs & Donnan selectivity screen",
        "why_inadequate_today": (
            "Reverse osmosis (RO) pressurizes the entire water volume (99.5%+ of the mass) to overcome osmotic pressure even when removing "
            "low-salinity brackish salt (2-4 g/L) or trace toxic ions (fluoride, arsenic, PFAS), wasting energy on bulk solvent transport and suffering membrane fouling."
        ),
        "candidate_transfer": (
            "Transfer coordination-cage / size-and-hydration-shell selective gating (`chemistry` / `neuroscience` ion-channel selectivity filters) "
            "to faradaic electrosorption / redox-intercalation electrodes that pull ONLY the minority solute ions out of brackish water rather than pushing bulk water through a dense membrane."
        ),
        "killed_impossible_ideas": [
            "Any desalination claim below the reversible van 't Hoff / Gibbs free energy of separation (~0.70–1.06 kWh/m^3 for 35 g/L seawater at 50% recovery): KILLED immediately by the Second Law of Thermodynamics.",
            "Unselective capacitive deionization (CDI) at seawater salinity (>30 g/L): KILLED by co-ion expulsion loss (charge efficiency collapses when bulk electrolyte concentration approaches micropore ion density).",
        ],
        "required_wetlab_validation": (
            "Benchtop flow-cell cycling over >=500 charge/discharge cycles on real multi-ion groundwater (Ca2+, Mg2+, Na+, HCO3-, silica + trace contaminant) measuring kWh/m^3, Faradaic efficiency, and fouling decay."
        ),
        "falsification_py": """import numpy as np
# Second-Law Gibbs Free Energy floor check: kills any sub-thermodynamic energy claim & checks brackish vs seawater crossover!
R, T = 8.31446, 298.15  # J/(mol K), K
# Compare ideal minimum separation work (50% water recovery) for Seawater (0.60 M NaCl) vs Brackish groundwater (0.04 M NaCl)
def min_gibbs_kwh_per_m3(c_feed_mol_L, recovery=0.5):
    # Osmotic pressure pi = 2 * c * R * T (in kPa when c in mol/L)
    # Reversible work at recovery r: W_min = pi_feed * (-ln(1 - r) / r) in kJ/m^3 -> divide by 3600 for kWh/m^3
    pi_kpa = 2.0 * c_feed_mol_L * R * T
    w_kj_m3 = pi_kpa * (-np.log(1.0 - recovery) / recovery)
    return w_kj_m3 / 3600.0

w_sea = min_gibbs_kwh_per_m3(0.60, 0.5)
w_brackish = min_gibbs_kwh_per_m3(0.04, 0.5)
assert 0.90 < w_sea < 1.25 and 0.05 < w_brackish < 0.10
# Verify faradaic solute-removal charge cost: removing 0.035 mol/L NaCl at 90% Faradaic efficiency & 0.45 V cell voltage
F = 96485.3
q_coul_m3 = (0.035 * 1000.0) * F / 0.90
e_faradaic_kwh_m3 = (q_coul_m3 * 0.45) / 3.6e6
assert e_faradaic_kwh_m3 < 0.50  # Viable for 2 g/L brackish (<0.5 kWh/m^3), whereas at 0.60 M seawater it exceeds 7.5 kWh/m^3 (worse than RO!)
e_sea_faradaic = ((0.59 * 1000.0) * F / 0.90 * 0.45) / 3.6e6
assert e_sea_faradaic > 4.0, "Confirms electrosorption is killed for seawater (>4 kWh/m^3 vs RO ~2 kWh/m^3) and strictly scoped to brackish/trace ions!"
print(f"SCREEN_OK: Gibbs floor sea={w_sea:.2f} kWh/m3, brackish={w_brackish:.3f} kWh/m3; Faradaic brackish={e_faradaic_kwh_m3:.2f} kWh/m3 (seawater={e_sea_faradaic:.1f} kWh/m3 KILLED)")
""",
    },
    {
        "slug": "NEED-03-FLUORINE-AND-COBALT-FREE-HIGH-SAFETY-GRID-ELECTROLYTES",
        "title": "Non-Flammable, PFAS-Free & Scarce-Metal-Free Electrolytes for Safe Stationary & Clinic Backup Storage",
        "domain_streams": ["materials", "chemistry", "physics", "engineering"],
        "keywords": ["electrolyte", "battery", "anode", "solvation", "catalytic", "hydrogel", "ionic"],
        "epistemic_rung": "computationally_screened",
        "exact_arena_link": "Electrochemical stability window + mass/cost floor screen",
        "why_inadequate_today": (
            "Conventional Li-ion carbonate electrolytes are flammable (thermal runaway hazard in hospitals/homes), while 'water-in-salt' "
            "aqueous electrolytes (21 m LiTFSI) rely on costly, persistent fluorinated imide salts (PFAS-class TFSI-) that cost >$50/kg and pose environmental persistence hazards."
        ),
        "candidate_transfer": (
            "Transfer sequential hydrogen-bond / co-solvent crowding (`materials` hydrogel sequential solvent substitution & solvation-sheath "
            "displacement) using non-fluorinated polyols/urea/acetate/sulfate eutectics to lock free water activity a_w << 1 and widen the aqueous electrochemical window without fluorinated salts."
        ),
        "killed_impossible_ideas": [
            "Dilute 1 M aqueous Na2SO4/ZnSO4 claiming >2.5 V thermodynamic stability without kinetic passivation: KILLED by Nernst water electrolysis window (1.23 V thermodynamic, ~1.8-2.0 V practical on non-passivated carbon).",
            "Any grid electrolyte formulation exceeding $15/kWh in raw salt + solvent materials cost: KILLED for long-duration (>8h) stationary storage.",
        ],
        "required_wetlab_validation": (
            "Linear sweep voltammetry (LSV) on realistic porous high-surface-area electrodes (not just glassy carbon!), Karl Fischer / Raman free-O-H quantification, and 200-cycle pouch-cell gas-evolution measurements."
        ),
        "falsification_py": """import numpy as np
# Nernst water-activity shift + raw $/kWh electrolyte cost ceiling check
R, T, F = 8.31446, 298.15, 96485.3
E0_water = 1.229  # V
# Even reducing free water activity from a_w=1.0 to a_w=0.05 shifts pure Nernst equilibrium by -(R*T/(2*F))*ln(a_w^2) ~ +0.077 V;
# therefore widening beyond 1.35 V REQUIRES interfacial kinetic overpotential / SEI passivation, NOT bulk Nernst shift alone!
nernst_shift_only = -(R * T / (2 * F)) * np.log(0.05 ** 2)
assert nernst_shift_only < 0.15, "Kills false belief that water activity alone gives +1.5 V purely thermodynamically without interfacial passivation!"
# Cost check: 21 m LiTFSI (~6 kg salt per kg water, ~$60/kg) vs non-fluorinated Zn/Na acetate-glycerol eutectic (~$2.50/kg, 2.5 L/kWh)
cost_litfsi_per_kwh = 2.0 * 0.85 * 60.0
cost_nonfluor_per_kwh = 2.5 * 1.2 * 2.50
assert cost_litfsi_per_kwh > 50.0 and cost_nonfluor_per_kwh < 10.0
print(f"SCREEN_OK: Pure Nernst shift={nernst_shift_only:.3f} V (proves kinetic SEI required); LiTFSI ~${cost_litfsi_per_kwh:.0f}/kWh KILLED vs non-fluorinated ~${cost_nonfluor_per_kwh:.1f}/kWh")
""",
    },
    {
        "slug": "NEED-04-COLD-CHAIN-FREE-THERMOSTABLE-DIAGNOSTIC-REAGENTS",
        "title": "Ambient-Stable (40 °C) Lyophilized / Sugar-Glass Reagents Eliminating -20 °C Cold Chains",
        "domain_streams": ["medicine", "chemistry", "biology-genetics", "materials"],
        "keywords": ["protein", "stability", "hydrogel", "crystal", "enzyme", "folding"],
        "epistemic_rung": "computationally_screened",
        "exact_arena_link": "Arrhenius / Williams-Landel-Ferry Tg glass-transition kinetics screen",
        "why_inadequate_today": (
            "Diagnostic enzymes, antibodies, and mRNA/protein standards degrade within days at 35-40 °C in tropical ambient clinics, "
            "forcing continuous -20 °C / -80 °C cold chains that account for a major share of rural diagnostic & immunization delivery failures."
        ),
        "candidate_transfer": (
            "Transfer vitrified glass-transition arrest (`Tg >> T_ambient` via trehalose/pullulan/ionic-crosslinked matrices from `materials` & `chemistry`) "
            "where structural alpha-relaxation viscosity rises >10^12 Pa·s, decoupling protein unfolding rates from aqueous diffusion."
        ),
        "killed_impossible_ideas": [
            "High-moisture matrices whose glass transition Tg drops below 45 °C at >3% residual water (Gordon-Taylor plasticization): KILLED because T_ambient (40 °C) approaches Tg, restoring Williams-Landel-Ferry molecular mobility.",
        ],
        "required_wetlab_validation": (
            "Accelerated + real-time 90-day stability assay at 40 °C / 75% RH (ICH Q1A Zone IVb) with DSC Tg measurement, Karl Fischer moisture, and enzymatic activity retention vs -20 °C control."
        ),
        "falsification_py": """import numpy as np
# Gordon-Taylor plasticization check: Tg_mix = (w1*Tg1 + k*w2*Tg2) / (w1 + k*w2)
# Dry trehalose Tg1 = 388 K (115 C), water Tg2 = 136 K (-137 C), k ~ 5.2
def tg_celsius(water_mass_frac, tg1=388.0, tg2=136.0, k=5.2):
    w2 = water_mass_frac
    w1 = 1.0 - w2
    return (w1 * tg1 + k * w2 * tg2) / (w1 + k * w2) - 273.15

tg_dry_1pct = tg_celsius(0.01)
tg_wet_12pct = tg_celsius(0.12)
assert tg_dry_1pct > 95.0, "1% moisture keeps Tg > 95 C (55 C safety margin above 40 C tropical ambient)"
assert tg_wet_12pct < 25.0, "12% moisture collapses Tg below 25 C — KILLS unsealed hygroscopic formulations without moisture-barrier packaging!"
print(f"SCREEN_OK: Tg(1% H2O)={tg_dry_1pct:.1f} C (viable) vs Tg(12% H2O)={tg_wet_12pct:.1f} C (KILLED without hermetic desiccant barrier)")
""",
    },
    {
        "slug": "NEED-05-LOW-FIELD-FAST-MEDICAL-IMAGING-WITHOUT-HEAVY-COMPUTE",
        "title": "Sub-Minute, Motion-Tolerant Reconstruction for Low-Cost Portable MRI & Low-Dose CT",
        "domain_streams": ["medicine", "neuroscience", "computer-science", "physics", "mathematics"],
        "keywords": ["imaging", "tractography", "cryo-microscopy", "sparse", "conic", "tomography"],
        "epistemic_rung": "computationally_screened",
        "exact_arena_link": "Physics-anchored k-space / Radon consistency + RIP sparsity screen",
        "why_inadequate_today": (
            "1.5-3 T superconducting MRI requires liquid helium, shielded rooms, and >$1M capex inaccessible to most district hospitals, "
            "while portable low-field (<0.1 T) MRI suffers low SNR requiring long scans where patient motion blurs images — and pure black-box generative AI 'denoising' risks hallucinating or erasing small lesions."
        ),
        "candidate_transfer": (
            "Combine motion-corrected frame alignment (`PMC-4078027` cryo-EM dose-fractionated motion correction) with hard measurement-subspace "
            "projection (`Ax = y` data-consistency anchor from `computer-science` / `mathematics` Clarabel conic solvers) + calibrated conformal uncertainty bounds on every pixel so unmeasured nullspace features are flagged rather than hallucinated."
        ),
        "killed_impossible_ideas": [
            "Purely unconstrained diffusion/GAN super-resolution on undersampled k-space without hard data-consistency projection + nullspace uncertainty bounds: KILLED for diagnostic use because false-negative lesion erasure in null(A) is unidentifiable from `y = Ax` alone.",
        ],
        "required_wetlab_validation": (
            "Retrospective + prospective blind radiologist ROC reader study on multi-site raw k-space (fastMRI + low-field 64 mT portable MRI) explicitly testing small-lesion false-negative rate under adversarial nullspace perturbations."
        ),
        "falsification_py": """import numpy as np
# Nullspace unidentifiability proof: demonstrate why unconstrained halluncination fails & why hard projection + nullspace error bar is mandatory!
rng = np.random.default_rng(7)
N = 64
# Undersampled Fourier-like measurement operator A (M=24 < N=64)
F_mat = np.fft.fft(np.eye(N)) / np.sqrt(N)
idx = np.sort(rng.choice(N, 24, replace=False))
A = F_mat[idx, :]
# Construct a localized 2-pixel 'lesion' perturbation delta_x projected into null(A)
_, _, Vh = np.linalg.svd(A, full_matrices=True)
V_null = Vh[24:, :].conj().T  # 64 x 40 nullspace basis
e_lesion = np.zeros(N); e_lesion[30] = 1.0
invisible_component = V_null @ (V_null.conj().T @ e_lesion)
meas_leak = np.linalg.norm(A @ invisible_component)
lesion_energy = np.linalg.norm(invisible_component)
assert meas_leak < 1e-12 and lesion_energy > 0.5
print(f"SCREEN_OK: Nullspace lesion energy={lesion_energy:.3f} produces measurement change {meas_leak:.1e} — proves mandatory physical sampling/uncertainty certificate!")
""",
    },
]


def main() -> None:
    NEEDS_DIR.mkdir(parents=True, exist_ok=True)
    OPEN_DIR.mkdir(parents=True, exist_ok=True)

    summary_rows = []
    for sp_item in NEEDS_SPECS:
        anchors = _mine_atlas_anchors(sp_item["keywords"], sp_item["domain_streams"], limit=5)
        ok_py, py_msg = _run_falsification_script(sp_item["falsification_py"])
        assert ok_py, f"Falsification script failed for {sp_item['slug']}: {py_msg}"

        anchor_md = "\n".join(
            f"- **`{a['id']}`** (*{a['stream']}* — {a['title']}): {a['insight']}"
            + (f" *(Bottleneck/Cost in Atlas: {a['cost_paid'][:160]})*" if a["cost_paid"] else "")
            for a in anchors
        ) or "- *(Mined from cross-stream Atlas bottlenecks)*"
        killed_md = "\n".join(f"- {k}" for k in sp_item["killed_impossible_ideas"])

        md = (
            "---\n"
            f"id: {sp_item['slug']}\n"
            "kind: humanity_need_investigation\n"
            f"title: \"{sp_item['title']}\"\n"
            f"epistemic_status: {sp_item['epistemic_rung']}\n"
            "epistemic_ladder: open_investigation -> computationally_screened -> experimentally_supported -> solved\n"
            f"streams: {json.dumps(sp_item['domain_streams'])}\n"
            f"exact_verifier_bridge: \"{sp_item['exact_arena_link']}\"\n"
            f"updated_utc: \"{dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\"\n"
            "---\n\n"
            f"# {sp_item['title']}\n\n"
            f"> **Epistemic Honesty Status:** `{sp_item['epistemic_rung']}` *(Computational & thermodynamic falsification screens ONLY eliminate impossible ideas; physical wet-lab / clinical validation is strictly required before any real-world need can be marked `experimentally_supported` or `solved`.)*\n\n"
            "## 1. Why Existing Solutions Are Inadequate, Too Costly, or Inaccessible\n"
            f"{sp_item['why_inadequate_today']}\n\n"
            "## 2. Grounded Foundation Mined From Clover's Validated Atlas\n"
            f"{anchor_md}\n\n"
            "## 3. Cross-Stream Candidate Mechanism Under Investigation\n"
            f"{sp_item['candidate_transfer']}\n\n"
            "## 4. Impossible Approaches Falsified & Eliminated (`First-Principles Screen`)\n"
            f"{killed_md}\n\n"
            "### Executed Deterministic Falsification Screen (`exit_0`)\n"
            f"- **Screen Output:** `{py_msg}`\n"
            f"```python\n{sp_item['falsification_py'].strip()}\n```\n\n"
            "## 5. Required Physical / Clinical Evidence Before Claiming Any Solution\n"
            f"{sp_item['required_wetlab_validation']}\n"
        )
        (NEEDS_DIR / f"{sp_item['slug']}.md").write_text(md, encoding="utf-8")
        summary_rows.append((sp_item["slug"], sp_item["title"], sp_item["epistemic_rung"], len(anchors), py_msg))

    # Write `problems/HUMANITY_NEEDS_LEDGER.md`
    ledger_lines = [
        "# Clover Track 2B — Humanity's Needs Investigation Ledger",
        "",
        "> Problems where existing solutions are **too costly, inaccessible, energy-intensive, or unsafe**, mined from Section-6 (`Where It Breaks` & `cost_paid`) of Clover's `2,575+` sealed research papers.",
        "> **Strict Epistemic Ladder:** `open_investigation` -> `computationally_screened` -> `experimentally_supported` (external lab data) -> `solved` (independent reproduction). Computational screens kill physically impossible paths; they never fabricate wet-lab cures.",
        "",
        "| ID | Humanity's Need | Status | Atlas Papers Linked | Latest First-Principles Screen Result |",
        "|---|---|---|---:|---|",
    ]
    for slug, title, rung, n_anc, pmsg in summary_rows:
        ledger_lines.append(f"| [`{slug}`](humanity_needs/{slug}.md) | {title} | `{rung}` | {n_anc} | `{pmsg}` |")
    (REPO_ROOT / "problems" / "HUMANITY_NEEDS_LEDGER.md").write_text("\n".join(ledger_lines) + "\n", encoding="utf-8")

    # Also update root `README.md` so Track 1 AND Track 2 are crystal-clear at the front door of GitHub!
    n_sealed = len(list(REPO_ROOT.glob("streams/*/solved/*.md")))
    with PG.ro_conn() as conn:
        cur = conn.cursor()
        tot_cyc = cur.execute("SELECT COUNT(*) FROM open_problem_attempts").fetchone()[0]
        cal_ok = cur.execute("SELECT COUNT(*) FROM open_problems WHERE status='CALIBRATED_MATCHED_RECORD'").fetchone()[0]
        ties_ok = cur.execute("SELECT COUNT(*) FROM open_problems WHERE gate_stage='gate2_open_world_gap' AND best_achieved = known_best_bound AND best_achieved > 0").fetchone()[0]
        new_recs = cur.execute("SELECT COUNT(*) FROM open_problems WHERE status LIKE 'CANDIDATE_WORLD_RECORD%%'").fetchone()[0]

    readme = f"""# Clover Science Atlas — Validated Scientific Memory & Open-Problem Discovery Engine

Clover Science Atlas operates **two coupled, continuous 12-GPU research loops** (`24 × RTX 3090` + `32-core / 128 GB` PostgreSQL 16 MVCC server, governed by [`GOLDEN_RULE.md`](GOLDEN_RULE.md): *"Look before you name. Don't stand between reality and your observation with an answer already prepared."*):

| Research Track | Purpose | Live State | Key Ledgers & Directories |
|---|---|---|---|
| **Track 1: Solved Scientific Knowledge** (`12 GPUs`, `eng-00..11`) | Reconstruct, span-verify, Python-check, and SHA-256 seal what humanity & AI have already discovered across 12 disciplines — recording plain `[s:NNN]` `raw_observation` + `6,500+` `failed_attempts`. | **`{n_sealed:,}+` sealed papers** across all 12 streams | [`streams/`](streams/), [`GROWTH_AND_EXPERIMENTS.md`](GROWTH_AND_EXPERIMENTS.md), [`patterns/PATTERNS_LEDGER.md`](patterns/PATTERNS_LEDGER.md) |
| **Track 2A: Open Standing Problems** (`12 GPUs + 32 CPUs`, `eng-12..23`) | Attack unsolved public bounds & formal sub-theorems where **reality is an uncheatable dual deterministic verifier** (`codetables.de`, `fmm.univ-lille.fr`, `dmgordon.org`, `teorth/erdosproblems` + `Lean 4.16.0` with `0 sorry`). | **`{tot_cyc:,}+` solver cycles** • `{cal_ok}/10` blind calibrations matched • `{ties_ok}` world-best bound tied (`[35,10,12]_2`) • **`{new_recs}` new world records claimed so far** | [`open_problems/OPEN_PROBLEMS_LEDGER.md`](open_problems/OPEN_PROBLEMS_LEDGER.md), [`open_problems/witnesses/`](open_problems/witnesses/), [`problems/open/`](problems/open/) |
| **Track 2B: Humanity's Needs** (`Atlas Bottleneck Miner + Exact-Verifier Bridge`) | Investigate problems where current solutions are **too costly, inaccessible, energy-intensive, or harmful** — pairing first-principles thermodynamic/cost falsification screens with exact-verifier sub-problems (e.g. `2`-disjunct single-round clinical pooling) and explicit wet-lab requirements. | **`5` active `computationally_screened` dossiers** (strict 4-rung epistemic ladder; zero unverified "cure" claims) | [`problems/HUMANITY_NEEDS_LEDGER.md`](problems/HUMANITY_NEEDS_LEDGER.md), [`problems/humanity_needs/`](problems/humanity_needs/) |

---

## Core Operating Principles
1. **[`GOLDEN_RULE.md`](GOLDEN_RULE.md) — Look Before You Name:** Every paper distillation and every open-problem cycle records plain physical/mathematical observation (*what was in the way → what changed → what moved*, what remains and what changes) before applying any taxonomy box.
2. **The Referee Rule (Zero Self-Deception):**
   - In **Exact-Verifier Fields** (coding bounds, covering/pooling designs, exact matrix-multiplication tensor ranks over $\\mathbb{{Z}}/\\mathbb{{Q}}$, extremal graphs, and `Lean 4.16.0` proofs), a candidate counts only if **two independent deterministic checkers** verify it with zero floats, zero sampling, and zero `sorry`.
   - In **Wet-Lab & Clinical Fields** (`Humanity's Needs`), computational and thermodynamic scripts **only falsify physically impossible ideas**; dossiers remain stamped `open_investigation` / `computationally_screened` until external physical or clinical experiments reproduce them.
3. **Coupled Memory (`PostgreSQL 16 MVCC`):** Recurring obstacles encountered by Track 2 automatically queue targeted literature harvesting in Track 1 (`harvester_obstacle_requests`), while Track 1 supplies validated mechanisms and historical `failed_attempts` back to Track 2.

## Repository Map
- [`GOLDEN_RULE.md`](GOLDEN_RULE.md) — Foundational observation rule across all 24 engineers.
- [`open_problems/OPEN_PROBLEMS_LEDGER.md`](open_problems/OPEN_PROBLEMS_LEDGER.md) & [`open_problems/witnesses/`](open_problems/witnesses/) — Live Track-2A solver ledger, telemetry, and machine-verified witnesses.
- [`problems/HUMANITY_NEEDS_LEDGER.md`](problems/HUMANITY_NEEDS_LEDGER.md) & [`problems/humanity_needs/`](problems/humanity_needs/) — Track-2B Humanity's Needs dossiers mined from Atlas bottlenecks with thermodynamic/assay-cost falsification screens.
- [`problems/open/MILLENNIUM-RIEMANN-HYPOTHESIS.md`](problems/open/MILLENNIUM-RIEMANN-HYPOTHESIS.md) — Open-problem obstruction dossier connected to verified $\\zeta(s)$ / bounded-prime-gap landmarks.
- [`benchmarks/MASKED-SOLUTION-PREDICTION-V1.md`](benchmarks/MASKED-SOLUTION-PREDICTION-V1.md) & [`patterns/reports/LOSO-CROSS-STREAM-AUDIT.md`](patterns/reports/LOSO-CROSS-STREAM-AUDIT.md) — Post-cutoff `2025–2026` blind prediction benchmarks & Leave-One-Stream-Out evaluations.
- `streams/<stream>/solved/*.md` — 12 domain streams of SHA-256-sealed breakthroughs.
- `tools/` — PostgreSQL 16 MVCC graph engine (`pg_atlas.py`), Track-1 orchestrator (`run_async_atlas_team.py`), Track-2 Open-Problem Discovery Engine (`run_open_problems_engine.py`), dual exact verifiers (`open_problem_verifiers.py`), and Humanity's Needs miner (`mine_and_investigate_humanity_needs.py`).
"""
    (REPO_ROOT / "README.md").write_text(readme, encoding="utf-8")
    print(f"GENERATED {len(summary_rows)} HUMANITY_NEEDS DOSSIERS + UPDATED README.md ({n_sealed} papers, {tot_cyc} open cycles)!")


if __name__ == "__main__":
    main()
