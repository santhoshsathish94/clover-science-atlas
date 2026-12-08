#!/usr/bin/env python3
"""Deterministic Clover Scientific Long-Term Memory Graph Compiler (`science_graph.sqlite3`).

Compiles all `streams/*/solved/*.md`, `papers/**/*.md`, and `edges/**/*.md` on `main` into:
  - `/mnt/nvme1/atlas-graph/science_graph.sqlite3` (SQLite WAL/immutable + FTS5 `nodes_fts` + typed edges + derived `SHARES_OPERATOR_WITH` cross-stream isomorphisms)
  - `/mnt/nvme1/atlas-graph/edges.jsonl` & `manifest.build.json`
  - Ready for atomic `<1 ms` hop / `1-5 ms` RRF mounting in `/dev/shm/clover-memory/science/`!
"""
from __future__ import annotations

import hashlib
import json
import re
import sqlite3
import subprocess
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any
import yaml

REPO_ROOT = Path("/opt/clover-atlas/repo")
OUT_DIR = Path("/mnt/nvme1/atlas-graph")


def _norm_slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", str(s).lower()).strip("-")[:80]


def compile_graph(repo_root: Path = REPO_ROOT, out_dir: Path = OUT_DIR) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    head_sha = subprocess.check_output(["git", "-C", str(repo_root), "rev-parse", "HEAD"], text=True).strip()
    tmp_db = out_dir / "science_graph.tmp.sqlite3"
    final_db = out_dir / "science_graph.sqlite3"
    if tmp_db.exists():
        tmp_db.unlink()

    conn = sqlite3.connect(str(tmp_db))
    conn.executescript("""
        PRAGMA page_size = 4096;
        CREATE TABLE nodes (
            id TEXT PRIMARY KEY,
            kind TEXT NOT NULL,
            title TEXT NOT NULL,
            year INTEGER,
            streams_json TEXT NOT NULL,
            solved_by TEXT,
            verification_status TEXT,
            path TEXT,
            summary TEXT NOT NULL,
            operator_json TEXT
        );
        CREATE TABLE edges (
            src TEXT NOT NULL,
            rel TEXT NOT NULL,
            dst TEXT NOT NULL,
            meta_json TEXT,
            PRIMARY KEY (src, rel, dst)
        );
        CREATE INDEX idx_edges_dst ON edges(dst, rel);
        CREATE INDEX idx_edges_rel ON edges(rel);
        CREATE VIRTUAL TABLE nodes_fts USING fts5(id UNINDEXED, kind, title, streams, summary, operator_text);
    """)

    md_files = sorted(list(repo_root.glob("streams/*/solved/*.md")) + list(repo_root.glob("papers/*/*/*.md")))
    op_signature_to_nodes: dict[str, list[tuple[str, str]]] = defaultdict(list)
    n_problems = 0
    edge_rows: set[tuple[str, str, str, str]] = set()

    for mp in md_files:
        raw = mp.read_text(encoding="utf-8", errors="replace").lstrip("\ufeff").strip()
        if not raw.startswith("---\n") or "\n---\n" not in raw:
            continue
        fm_s, body = raw.split("\n---\n", 1)
        meta = yaml.safe_load(fm_s[4:])
        if not isinstance(meta, dict) or not meta.get("id"):
            continue
        nid = str(meta["id"]).strip()
        kind = str(meta.get("kind") or "solved_problem")
        title = str(meta.get("title") or mp.stem)
        year = int(meta["year"]) if str(meta.get("year") or "").isdigit() else None
        streams = meta.get("streams") if isinstance(meta.get("streams"), list) else [str(meta.get("streams") or "general")]
        streams_clean = [str(s).strip() for s in streams if str(s).strip()]
        op_card = meta.get("operator_card") if isinstance(meta.get("operator_card"), dict) else {}
        rel_path = str(mp.relative_to(repo_root)).replace("\\", "/")
        first_para = body.strip()[:1200]

        conn.execute(
            "INSERT OR REPLACE INTO nodes VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                nid, kind, title, year, json.dumps(streams_clean),
                str(meta.get("solved_by") or ""), str(meta.get("verification_status") or ""),
                rel_path, first_para, json.dumps(op_card, sort_keys=True),
            ),
        )
        op_txt = " ".join(f"{k}: {v}" for k, v in sorted(op_card.items()))
        conn.execute(
            "INSERT INTO nodes_fts VALUES (?, ?, ?, ?, ?, ?)",
            (nid, kind, title, " ".join(streams_clean), body[:4000], op_txt),
        )
        n_problems += 1

        for st in streams_clean:
            sid = f"S-{_norm_slug(st)}"
            conn.execute(
                "INSERT OR IGNORE INTO nodes VALUES (?, 'stream', ?, NULL, ?, '', '', '', ?, '{}')",
                (sid, st, json.dumps([st]), f"Scientific stream {st}"),
            )
            edge_rows.add((nid, "PART_OF_STREAM", sid, "{}"))

        for u in (meta.get("uses") or []):
            u_slug = f"M-{_norm_slug(u)}"
            conn.execute(
                "INSERT OR IGNORE INTO nodes VALUES (?, 'mechanism', ?, NULL, '[]', '', '', '', ?, '{}')",
                (u_slug, str(u), f"Mechanism/Operator: {u}"),
            )
            edge_rows.add((nid, "USES", u_slug, "{}"))
            for st in streams_clean:
                op_signature_to_nodes[u_slug].append((nid, st))

        for ob in (meta.get("breaks_obstacle") or []):
            o_slug = f"O-{_norm_slug(ob)}"
            conn.execute(
                "INSERT OR IGNORE INTO nodes VALUES (?, 'obstacle', ?, NULL, '[]', '', '', '', ?, '{}')",
                (o_slug, str(ob), f"Bottleneck/Obstacle: {ob}"),
            )
            edge_rows.add((nid, "BREAKS_OBSTACLE", o_slug, "{}"))

        for dep in (meta.get("depends_on") or []):
            if isinstance(dep, dict) and dep.get("id"):
                did = str(dep["id"]).strip()
                edge_rows.add((nid, "DEPENDS_ON", did, json.dumps({"reason": dep.get("reason", "")})))
            elif isinstance(dep, str) and dep.strip():
                edge_rows.add((nid, "DEPENDS_ON", dep.strip(), "{}"))

        for src_p in (meta.get("sources") or []):
            if isinstance(src_p, dict) and src_p.get("id"):
                pid = str(src_p["id"]).strip()
                ptitle = str(src_p.get("title") or pid)
                conn.execute(
                    "INSERT OR IGNORE INTO nodes VALUES (?, 'paper', ?, ?, ?, '', '', '', ?, '{}')",
                    (pid, ptitle, year, json.dumps(streams_clean), ptitle),
                )
                edge_rows.add((pid, "SOLVES", nid, "{}"))

    # Derive cross-stream SHARES_OPERATOR_WITH edges automatically
    cross_stream_links = 0
    for m_id, members in op_signature_to_nodes.items():
        uniq = sorted(set(members))
        for i in range(len(uniq)):
            for j in range(i + 1, len(uniq)):
                a_id, a_st = uniq[i]
                b_id, b_st = uniq[j]
                if a_id != b_id and a_st != b_st:
                    lo, hi = (a_id, b_id) if a_id < b_id else (b_id, a_id)
                    edge_rows.add((lo, "SHARES_OPERATOR_WITH", hi, json.dumps({"via": m_id, "streams": [a_st, b_st]})))
                    cross_stream_links += 1

    for s, r, d, mj in sorted(edge_rows):
        conn.execute("INSERT OR IGNORE INTO edges VALUES (?, ?, ?, ?)", (s, r, d, mj))

    conn.commit()
    n_nodes = conn.execute("SELECT COUNT(*) FROM nodes").fetchone()[0]
    n_edges = conn.execute("SELECT COUNT(*) FROM edges").fetchone()[0]
    conn.close()

    if final_db.exists():
        final_db.unlink()
    tmp_db.rename(final_db)

    edges_jsonl = out_dir / "edges.jsonl"
    with edges_jsonl.open("w", encoding="utf-8") as fh:
        for s, r, d, mj in sorted(edge_rows):
            fh.write(json.dumps({"src": s, "rel": r, "dst": d, "meta": json.loads(mj)}) + "\n")

    manifest = {
        "git_main_sha": head_sha,
        "distilled_files": n_problems,
        "total_graph_nodes": n_nodes,
        "total_graph_edges": n_edges,
        "cross_stream_operator_edges": cross_stream_links,
        "sqlite_sha256": hashlib.sha256(final_db.read_bytes()).hexdigest(),
    }
    (out_dir / "manifest.build.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest


if __name__ == "__main__":
    print(json.dumps(compile_graph(), indent=2))
