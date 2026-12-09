#!/usr/bin/env python3
"""Deterministic Clover Scientific Long-Term Memory & 8-Step Discovery Graph Compiler (`v2.1`).

Driven by `schema.json`. Admits ONLY `streams/*/solved/*.md` files whose cryptographic
`gates/<id>.gate.json` seal matches `sha256(md_bytes)` and `distillation_status == 'trusted'`.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sqlite3
import pg_atlas as PG
import subprocess
import sys
from collections import defaultdict
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEMA = json.loads((REPO_ROOT / "schema.json").read_text(encoding="utf-8"))
OUT_DIR = Path("/mnt/nvme1/atlas-graph")



POSITIVE_INTERFACE_VOCAB = {
    "gradient", "gradients", "differentiable", "hessian", "jacobian", "adjoint", "backpropagation",
    "eigenvalue", "eigenvalues", "eigenvector", "spectrum", "spectral", "laplacian", "fourier", "wavelet",
    "orthogonal", "orthogonality", "invariant", "invariance", "equivariant", "equivariance", "symmetry",
    "posterior", "likelihood", "bayesian", "shrinkage", "variance", "covariance", "gaussian", "poisson",
    "entropy", "kl_divergence", "mutual_information", "markov", "martingale", "concentration", "subgaussian",
    "convex", "duality", "lagrangian", "simplex", "polytope", "semidefinite", "sparse", "sparsity", "low_rank",
    "viscosity", "monotone", "contraction", "lyapunov", "hamiltonian", "symplectic", "conserved", "conservation",
    "elliptic", "parabolic", "hyperbolic", "sobolev", "regularity", "variational", "geodesic", "manifold",
    "phase", "coherence", "interferometric", "polarization", "confinement", "dispersion", "bandgap", "phonon",
    "exciton", "plasmon", "cavity", "optomechanical", "quantum", "entanglement", "unitary", "lindblad",
    "phylogenetic", "sequence", "alignment", "motif", "transcript", "expression", "chromatin", "epigenetic",
    "conformational", "folding", "docking", "affinity", "receptor", "synaptic", "spiking", "firing", "cortical",
    "incentive", "auction", "equilibrium", "nash", "pareto", "regret", "bandit", "policy", "bellman",
}

def _iface_tech_tokens(items: list[Any]) -> set[str]:
    blob = " ".join(str(x) for x in (items or [])).lower().replace("-", "_")
    return {w for w in re.findall(r"[a-z_]{4,}", blob) if w in POSITIVE_INTERFACE_VOCAB}

def _norm_slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", str(s).lower()).strip("-")[:80]


def _slot_alignment_score(op_a: dict[str, Any], op_b: dict[str, Any]) -> tuple[float, dict[str, float]]:
    slots = ("before_state", "obstacle", "transformation", "invariant_exploited", "cost_paid")
    per_slot: dict[str, float] = {}
    for sk in slots:
        sa = re.sub(r"[^a-z0-9 ]+", " ", str(op_a.get(sk) or "").lower())
        sb = re.sub(r"[^a-z0-9 ]+", " ", str(op_b.get(sk) or "").lower())
        wa = {w for w in sa.split() if len(w) >= 4}
        wb = {w for w in sb.split() if len(w) >= 4}
        jacc = (len(wa & wb) / max(1, len(wa | wb))) if (wa and wb) else 0.0
        seq = SequenceMatcher(None, sa[:240], sb[:240]).ratio()
        per_slot[sk] = round(0.6 * jacc + 0.4 * seq, 3)
    mean_s = round(sum(per_slot.values()) / len(slots), 3)
    return mean_s, per_slot


def compile_graph(repo_root: Path = REPO_ROOT, out_dir: Path = OUT_DIR, strict: bool = True) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    gates_dir = repo_root / "gates"
    head_sha = subprocess.check_output(["git", "-C", str(repo_root), "rev-parse", "HEAD"], text=True).strip()
    conn = sqlite3.connect(":memory:")
    conn.executescript("""
        PRAGMA page_size = 4096;
        CREATE TABLE nodes (
            id TEXT PRIMARY KEY,
            kind TEXT NOT NULL,
            title TEXT NOT NULL,
            year INTEGER,
            streams_json TEXT NOT NULL,
            solved_by TEXT NOT NULL,
            epistemic_status TEXT NOT NULL,
            distillation_status TEXT NOT NULL,
            license TEXT NOT NULL,
            source_sha256 TEXT NOT NULL,
            path TEXT NOT NULL,
            one_sentence_insight TEXT NOT NULL,
            summary TEXT NOT NULL,
            operator_json TEXT NOT NULL
        );
        CREATE TABLE edges (
            src TEXT NOT NULL,
            rel TEXT NOT NULL,
            dst TEXT NOT NULL,
            meta_json TEXT NOT NULL,
            PRIMARY KEY (src, rel, dst)
        );
        CREATE INDEX idx_edges_dst ON edges(dst, rel);
        CREATE INDEX idx_edges_rel ON edges(rel);

        CREATE TABLE problem_structures (
            problem_id TEXT PRIMARY KEY,
            stream TEXT NOT NULL,
            objects TEXT NOT NULL,
            unknown TEXT NOT NULL,
            constraints TEXT NOT NULL,
            objective TEXT NOT NULL,
            regime TEXT NOT NULL,
            invariants TEXT NOT NULL
        );

        CREATE TABLE failed_attempts (
            id TEXT PRIMARY KEY,
            problem_id TEXT NOT NULL,
            stream TEXT NOT NULL,
            approach TEXT NOT NULL,
            operator_class TEXT NOT NULL,
            failure_class TEXT NOT NULL,
            why_it_failed TEXT NOT NULL,
            span TEXT NOT NULL
        );
        CREATE INDEX idx_failed_class ON failed_attempts(failure_class);
        CREATE INDEX idx_failed_problem ON failed_attempts(problem_id);

        CREATE TABLE operator_interfaces (
            problem_id TEXT PRIMARY KEY,
            stream TEXT NOT NULL,
            operator_class TEXT NOT NULL,
            requires_json TEXT NOT NULL,
            produces_json TEXT NOT NULL,
            conflicts_with_json TEXT NOT NULL
        );
        CREATE INDEX idx_op_iface_class ON operator_interfaces(operator_class);

        CREATE TABLE hypotheses (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            source_ids_json TEXT NOT NULL,
            streams_json TEXT NOT NULL,
            operator_class TEXT NOT NULL,
            structural_alignment_json TEXT NOT NULL,
            slot_match_score REAL NOT NULL,
            prediction TEXT NOT NULL,
            test_protocol TEXT NOT NULL,
            test_result_json TEXT NOT NULL,
            prior_art_json TEXT NOT NULL,
            triviality_assessment TEXT NOT NULL,
            status TEXT NOT NULL
        );

        CREATE TABLE tests (
            id TEXT PRIMARY KEY,
            hypothesis_id TEXT NOT NULL,
            exit_code INTEGER NOT NULL,
            stdout TEXT NOT NULL,
            executed_at TEXT NOT NULL
        );

        CREATE TABLE gate_records (
            id TEXT PRIMARY KEY,
            md_sha256 TEXT NOT NULL,
            source_sha256 TEXT NOT NULL,
            epistemic_status TEXT NOT NULL,
            auditor_score INTEGER NOT NULL,
            critic_score INTEGER NOT NULL,
            sympy_checks_passed INTEGER NOT NULL,
            verified_at TEXT NOT NULL
        );

        CREATE VIRTUAL TABLE nodes_fts USING fts5(
            id UNINDEXED, kind, title, streams, one_sentence_insight,
            summary, problem_structure_text, operator_text, failed_attempts_text
        );
    """)

    md_files = sorted(repo_root.glob("streams/*/solved/*.md"))
    op_class_to_records: dict[str, list[dict[str, Any]]] = defaultdict(list)
    n_trusted = 0
    rejected_files: list[dict[str, str]] = []
    edge_rows: set[tuple[str, str, str, str]] = set()
    raw_combines_candidates: list[tuple[str, str, str, str, dict[str, Any]]] = []
    iface_by_id: dict[str, dict[str, Any]] = {}

    for mp in md_files:
        raw_bytes = mp.read_bytes()
        md_sha = hashlib.sha256(raw_bytes).hexdigest()
        raw = raw_bytes.decode("utf-8", errors="replace").lstrip("\ufeff").strip()
        if not raw.startswith("---\n") or "\n---\n" not in raw:
            if strict:
                raise RuntimeError(f"Malformed frontmatter in {mp}")
            rejected_files.append({"path": str(mp), "reason": "malformed_frontmatter"})
            continue

        fm_s, body = raw.split("\n---\n", 1)
        meta = yaml.safe_load(fm_s[4:])
        if not isinstance(meta, dict):
            if strict:
                raise RuntimeError(f"Non-dict YAML in {mp}")
            continue

        # Enforce required keys & enums from single schema.json
        missing = [k for k in SCHEMA["required_meta"] if k not in meta or meta[k] in (None, "")]
        if missing:
            msg = f"missing_required_keys:{missing}"
            if strict:
                raise RuntimeError(f"{mp}: {msg}")
            rejected_files.append({"path": str(mp), "reason": msg})
            continue

        ep_status = str(meta["epistemic_status"])
        dist_status = str(meta["distillation_status"])
        if ep_status not in SCHEMA["epistemic_statuses"]:
            raise RuntimeError(f"{mp}: invalid epistemic_status={ep_status}")
        if dist_status != "trusted":
            rejected_files.append({"path": str(mp), "reason": f"not_trusted:{dist_status}"})
            if strict:
                raise RuntimeError(f"{mp}: main file has distillation_status={dist_status} != trusted")
            continue

        nid = str(meta["id"]).strip()
        gate_p = gates_dir / f"{nid}.gate.json"
        if not gate_p.is_file():
            if strict:
                raise RuntimeError(f"{mp}: missing cryptographic gate seal {gate_p}")
            rejected_files.append({"path": str(mp), "reason": "missing_gate_json"})
            continue
        gate_obj = json.loads(gate_p.read_text(encoding="utf-8"))
        if not gate_obj.get("passed") or gate_obj.get("md_sha256") != md_sha:
            if strict:
                raise RuntimeError(f"{mp}: gate_sha256_mismatch ({gate_obj.get('md_sha256')} != {md_sha})")
            rejected_files.append({"path": str(mp), "reason": "gate_sha256_mismatch"})
            continue

        kind = str(meta["kind"])
        title = str(meta["title"])
        year = int(meta["year"])
        streams = [str(s).strip() for s in (meta["streams"] if isinstance(meta["streams"], list) else [meta["streams"]]) if str(s).strip()]
        primary_stream = streams[0] if streams else "general"
        op_card = meta["operator_card"]
        ps = meta["problem_structure"]
        oi = meta["operator_interface"]
        iface_by_id[nid] = oi
        fa_list = meta["failed_attempts"]
        rel_path = str(mp.relative_to(repo_root)).replace("\\", "/")
        osi = str(meta["one_sentence_insight"]).strip()
        first_para = body.strip()[:1500]

        conn.execute(
            "INSERT OR REPLACE INTO nodes VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                nid, kind, title, year, json.dumps(streams),
                str(meta["solved_by"]), ep_status, dist_status,
                str(meta["license"]), str(meta["source_sha256"]),
                rel_path, osi, first_para, json.dumps(op_card, sort_keys=True),
            ),
        )

        conn.execute(
            "INSERT OR REPLACE INTO gate_records VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (
                nid, md_sha, str(gate_obj["source_sha256"]), ep_status,
                int(gate_obj.get("auditor_score", 0)), int(gate_obj.get("critic_score", 0)),
                int(gate_obj.get("sympy_checks_passed", 0)), str(gate_obj.get("verified_at", "")),
            ),
        )

        conn.execute(
            "INSERT OR REPLACE INTO problem_structures VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (
                nid, primary_stream,
                str(ps["objects"]), str(ps["unknown"]), str(ps["constraints"]),
                str(ps["objective"]), str(ps["regime"]), str(ps["invariants"]),
            ),
        )

        conn.execute(
            "INSERT OR REPLACE INTO operator_interfaces VALUES (?, ?, ?, ?, ?, ?)",
            (
                nid, primary_stream, str(op_card["operator_class"]),
                json.dumps(oi["requires"]), json.dumps(oi["produces"]), json.dumps(oi["conflicts_with"]),
            ),
        )

        fa_texts: list[str] = []
        for idx, fa in enumerate(fa_list):
            fa_id = f"{nid}-fail-{idx+1}"
            f_cls = str(fa["failure_class"])
            f_app = str(fa["approach"])
            f_why = str(fa["why_it_failed"])
            f_op = str(fa.get("operator_class") or "prior_heuristic")
            f_sp = str(fa.get("span") or "")
            conn.execute(
                "INSERT OR REPLACE INTO failed_attempts VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (fa_id, nid, primary_stream, f_app, f_op, f_cls, f_why, f_sp),
            )
            obs_node = f"FAIL-{_norm_slug(f_cls)}"
            conn.execute(
                "INSERT OR IGNORE INTO nodes VALUES (?, 'failure_class', ?, NULL, '[]', '', 'proved', 'trusted', 'internal', '', '', ?, ?, '{}')",
                (obs_node, f_cls, f"Failure mode: {f_cls}", f_why[:300]),
            )
            edge_rows.add((fa_id, "FAILED_ON", nid, json.dumps({"failure_class": f_cls, "approach": f_app})))
            fa_texts.append(f"{f_app} ({f_cls}): {f_why}")

        ps_txt = " ".join(f"{k}: {v}" for k, v in sorted(ps.items()))
        op_txt = " ".join(f"{k}: {v}" for k, v in sorted(op_card.items()))
        conn.execute(
            "INSERT INTO nodes_fts VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (nid, kind, title, " ".join(streams), osi, body[:4000], ps_txt, op_txt, " | ".join(fa_texts)),
        )
        n_trusted += 1

        op_class_to_records[str(op_card["operator_class"])].append({
            "id": nid, "stream": primary_stream, "title": title, "operator_card": op_card,
        })

        for st in streams:
            sid = f"S-{_norm_slug(st)}"
            conn.execute(
                "INSERT OR IGNORE INTO nodes VALUES (?, 'stream', ?, NULL, ?, '', 'proved', 'trusted', 'internal', '', '', ?, ?, '{}')",
                (sid, st, json.dumps([st]), f"Scientific stream {st}", f"Scientific stream {st}"),
            )
            edge_rows.add((nid, "PART_OF_STREAM", sid, "{}"))

        for u in (meta.get("uses") or []):
            u_slug = f"M-{_norm_slug(u)}"
            conn.execute(
                "INSERT OR IGNORE INTO nodes VALUES (?, 'mechanism', ?, NULL, '[]', '', 'proved', 'trusted', 'internal', '', '', ?, ?, '{}')",
                (u_slug, str(u), f"Mechanism: {u}", f"Mechanism: {u}"),
            )
            edge_rows.add((nid, "USES", u_slug, "{}"))

        for ob in (meta.get("breaks_obstacle") or []):
            o_slug = f"O-{_norm_slug(ob)}"
            conn.execute(
                "INSERT OR IGNORE INTO nodes VALUES (?, 'obstacle', ?, NULL, '[]', '', 'proved', 'trusted', 'internal', '', '', ?, ?, '{}')",
                (o_slug, str(ob), f"Obstacle: {ob}", f"Obstacle: {ob}"),
            )
            edge_rows.add((nid, "BREAKS_OBSTACLE", o_slug, "{}"))

        for dep in (meta.get("depends_on") or []):
            if isinstance(dep, dict) and dep.get("id"):
                edge_rows.add((nid, "DEPENDS_ON", str(dep["id"]).strip(), json.dumps({"reason": dep.get("reason", ""), "span": dep.get("span", "")})))
            elif isinstance(dep, str) and dep.strip():
                edge_rows.add((nid, "DEPENDS_ON", dep.strip(), "{}"))

        for cw in (meta.get("combines_with") or []):
            cw_id = str(cw.get("id") if isinstance(cw, dict) else cw).strip()
            cw_sp = str(cw.get("span", "") if isinstance(cw, dict) else "").strip()
            if cw_id:
                raw_combines_candidates.append((nid, primary_stream, cw_id, cw_sp, oi))

        for src_p in (meta.get("sources") or []):
            if isinstance(src_p, dict) and src_p.get("id"):
                pid = str(src_p["id"]).strip()
                ptitle = str(src_p.get("title") or pid)
                conn.execute(
                    "INSERT OR IGNORE INTO nodes VALUES (?, 'paper', ?, ?, ?, '', ?, 'trusted', ?, ?, ?, ?, ?, '{}')",
                    (pid, ptitle, year, json.dumps(streams), ep_status, str(meta["license"]), str(meta["source_sha256"]), rel_path, ptitle, ptitle),
                )
                edge_rows.add((pid, "SOLVES", nid, "{}"))

    # Populate `hypotheses` table: calibrated threshold >= 0.19 (above refuted H2=0.18 & ResNet-T5=0.03) + top-5 per node -> `candidate_analogy`; weaker pairs stored as `pruned_low_signal` for auditability!
    candidate_hypotheses = 0
    per_node_cand_count: dict[str, int] = defaultdict(int)
    scored_pairs: list[tuple[float, str, dict[str, Any], dict[str, Any], dict[str, float]]] = []
    for op_cls, recs in sorted(op_class_to_records.items()):
        if op_cls == "unclassified_novel":
            continue
        for i in range(len(recs)):
            for j in range(i + 1, len(recs)):
                a, b = recs[i], recs[j]
                if a["stream"] == b["stream"]:
                    continue
                lo, hi = (a, b) if a["id"] < b["id"] else (b, a)
                score, per_slot = _slot_alignment_score(lo["operator_card"], hi["operator_card"])
                scored_pairs.append((score, op_cls, lo, hi, per_slot))
    scored_pairs.sort(key=lambda x: x[0], reverse=True)
    for score, op_cls, lo, hi, per_slot in scored_pairs:
        hid = f"HYP-{lo['id']}__{hi['id']}"
        is_cand = (score >= 0.19 and per_node_cand_count[lo["id"]] < 5 and per_node_cand_count[hi["id"]] < 5)
        st_lbl = "candidate_analogy" if is_cand else "pruned_low_signal"
        if is_cand:
            per_node_cand_count[lo["id"]] += 1
            per_node_cand_count[hi["id"]] += 1
            candidate_hypotheses += 1
        conn.execute(
            "INSERT OR REPLACE INTO hypotheses VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                hid,
                f"Candidate {op_cls} analogy: {lo['stream']} ({lo['id']}) <-> {hi['stream']} ({hi['id']})",
                json.dumps([lo["id"], hi["id"]]),
                json.dumps([lo["stream"], hi["stream"]]),
                op_cls,
                json.dumps(per_slot),
                score,
                "Requires independent mathematical/simulation verification before promotion.",
                "Run tools/clover_discovery_engine.py --test-hypothesis " + hid,
                "{}",
                "{}",
                "slot_aligned_candidate" if is_cand else "below_0.19_or_top5_cap",
                st_lbl,
            ),
        )

    # Load any explicitly tested/confirmed/refuted hypotheses & test logs from `gates/tested_hypotheses.json`
    tested_file = gates_dir / "tested_hypotheses.json"
    if tested_file.is_file():
        tdata = json.loads(tested_file.read_text(encoding="utf-8"))
        for h in tdata.get("hypotheses", []):
            conn.execute(
                "INSERT OR REPLACE INTO hypotheses VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    h["id"], h["title"], json.dumps(h["source_ids"]), json.dumps(h["streams"]),
                    h["operator_class"], json.dumps(h["structural_alignment"]), float(h["slot_match_score"]),
                    h["prediction"], h["test_protocol"], json.dumps(h["test_result"]),
                    json.dumps(h["prior_art"]), h["triviality_assessment"], h["status"],
                ),
            )
        for t in tdata.get("tests", []):
            conn.execute(
                "INSERT OR REPLACE INTO tests VALUES (?, ?, ?, ?, ?)",
                (t["id"], t["hypothesis_id"], int(t["exit_code"]), t["stdout"], t["executed_at"]),
            )

    # Filter `COMBINES_WITH`: require explicit `[s:NNN]` span OR >=2 shared non-stopword technical interface terms
    for src_id, src_st, dst_id, cw_sp, src_oi in raw_combines_candidates:
        if dst_id not in iface_by_id or dst_id == src_id:
            continue
        dst_oi = iface_by_id[dst_id]
        shared_ab = _iface_tech_tokens(src_oi.get("produces", [])) & _iface_tech_tokens(dst_oi.get("requires", []))
        shared_ba = _iface_tech_tokens(dst_oi.get("produces", [])) & _iface_tech_tokens(src_oi.get("requires", []))
        shared = sorted(shared_ab | shared_ba)
        if cw_sp or len(shared) >= 2:
            edge_rows.add((src_id, "COMBINES_WITH", dst_id, json.dumps({"shared_interface_terms": shared[:6], "span": cw_sp})))
        else:
            lo_c, hi_c = (src_id, dst_id) if src_id < dst_id else (dst_id, src_id)
            hid_c = f"COMP-{lo_c}__{hi_c}"
            conn.execute(
                "INSERT OR IGNORE INTO hypotheses VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    hid_c, f"Candidate composition: {lo_c} + {hi_c}",
                    json.dumps([lo_c, hi_c]), json.dumps([src_st]),
                    "operator_composition", json.dumps({"shared_terms": shared}), 0.15,
                    "Proposed by /dev/shm recall; needs >=2 non-stopword interface match or [s:NNN] citation.",
                    "Verify operator interface precondition/guarantee compatibility.", "{}", "{}",
                    "downgraded_weak_combines_with", "candidate_composition",
                ),
            )

    for s, r, d, mj in sorted(edge_rows):
        conn.execute("INSERT OR IGNORE INTO edges VALUES (?, ?, ?, ?)", (s, r, d, mj))

    conn.commit()
    n_nodes = conn.execute("SELECT COUNT(*) FROM nodes").fetchone()[0]
    n_edges = conn.execute("SELECT COUNT(*) FROM edges").fetchone()[0]
    n_failed = conn.execute("SELECT COUNT(*) FROM failed_attempts").fetchone()[0]
    n_hyps = conn.execute("SELECT COUNT(*) FROM hypotheses WHERE status != 'pruned_low_signal'").fetchone()[0]

    # Sync incrementally into PostgreSQL 16 (`INSERT ... ON CONFLICT DO UPDATE` — NO TRUNCATE, zero reader lock!)
    PG.init_pg_schema()
    node_rows = conn.execute("SELECT id,kind,title,year,streams_json,solved_by,epistemic_status,distillation_status,license,source_sha256,path,one_sentence_insight,summary,operator_json FROM nodes").fetchall()
    ps_rows   = conn.execute("SELECT problem_id,stream,objects,unknown,constraints,objective,regime,invariants FROM problem_structures").fetchall()
    ed_rows   = conn.execute("SELECT src,rel,dst,meta_json FROM edges").fetchall()
    fa_rows   = conn.execute("SELECT id,problem_id,stream,approach,operator_class,failure_class,why_it_failed,span FROM failed_attempts").fetchall()
    oi_rows   = conn.execute("SELECT problem_id,stream,operator_class,requires_json,produces_json,conflicts_with_json FROM operator_interfaces").fetchall()
    hy_rows   = conn.execute("SELECT id,title,source_ids_json,streams_json,operator_class,structural_alignment_json,slot_match_score,prediction,test_protocol,test_result_json,prior_art_json,triviality_assessment,status FROM hypotheses WHERE status != 'pruned_low_signal'").fetchall()
    ts_rows   = conn.execute("SELECT id,hypothesis_id,exit_code,stdout,executed_at FROM tests").fetchall()
    gr_rows   = conn.execute("SELECT id,md_sha256,source_sha256,epistemic_status,auditor_score,critic_score,sympy_checks_passed,verified_at FROM gate_records").fetchall()
    conn.close()

    with PG.rw_conn() as pg:
        with pg.pipeline():
            cur = pg.cursor()
            for tbl, cols, pk_cols, rows_data in [
                ("nodes", ["id","kind","title","year","streams_json","solved_by","epistemic_status","distillation_status","license","source_sha256","path","one_sentence_insight","summary","operator_json"], ["id"], node_rows),
                ("problem_structures", ["problem_id","stream","objects","unknown","constraints","objective","regime","invariants"], ["problem_id"], ps_rows),
                ("edges", ["src","rel","dst","meta_json"], ["src","rel","dst"], ed_rows),
                ("failed_attempts", ["id","problem_id","stream","approach","operator_class","failure_class","why_it_failed","span"], ["id"], fa_rows),
                ("operator_interfaces", ["problem_id","stream","operator_class","requires_json","produces_json","conflicts_with_json"], ["problem_id"], oi_rows),
                ("hypotheses", ["id","title","source_ids_json","streams_json","operator_class","structural_alignment_json","slot_match_score","prediction","test_protocol","test_result_json","prior_art_json","triviality_assessment","status"], ["id"], hy_rows),
                ("tests", ["id","hypothesis_id","exit_code","stdout","executed_at"], ["id"], ts_rows),
                ("gate_records", ["id","md_sha256","source_sha256","epistemic_status","auditor_score","critic_score","sympy_checks_passed","verified_at"], ["id"], gr_rows),
            ]:
                phs = ",".join(["%s"] * len(cols))
                upd = ",".join(f"{c}=EXCLUDED.{c}" for c in cols if c not in pk_cols)
                sql = f"INSERT INTO {tbl} ({','.join(cols)}) VALUES ({phs}) ON CONFLICT ({','.join(pk_cols)}) " + (f"DO UPDATE SET {upd}" if upd else "DO NOTHING")
                if rows_data:
                    cur.executemany(sql, rows_data)
                if len(pk_cols) == 1 and rows_data:
                    cur.execute(f"DELETE FROM {tbl} WHERE {pk_cols[0]} != ALL(%s)", ([r[0] for r in rows_data],))
        pg.commit()

    graph_digest = hashlib.sha256(json.dumps([r[0] for r in sorted(gr_rows)]).encode("utf-8")).hexdigest()
    manifest = {
        "schema_version": SCHEMA["schema_version"],
        "backend": "postgresql-16-mvcc",
        "git_main_sha": head_sha,
        "trusted_distilled_files": n_trusted,
        "rejected_unsealed_files": len(rejected_files),
        "total_graph_nodes": n_nodes,
        "total_graph_edges": n_edges,
        "failed_attempts_indexed": n_failed,
        "hypotheses_tracked": n_hyps,
        "graph_gate_sha256": graph_digest,
    }
    (out_dir / "manifest.build.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    try:
        import export_github_ledgers as EGL
        EGL.export_all()
    except Exception as _egl_e:
        print(f"[ledger-export warn] {_egl_e}")
    return manifest


if __name__ == "__main__":
    strict_mode = "--non-strict" not in sys.argv
    print(json.dumps(compile_graph(strict=strict_mode), indent=2))
