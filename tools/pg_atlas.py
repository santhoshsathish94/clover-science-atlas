#!/usr/bin/env python3
"""Unified PostgreSQL 16 MVCC Engine for Clover Science Atlas (`clover_atlas` on `127.0.0.1:5432`)."""
from __future__ import annotations

import os
import subprocess
import threading
from contextlib import contextmanager
from typing import Any, Iterator

import psycopg
from psycopg_pool import ConnectionPool

DSN_RW = os.environ.get("CLOVER_PG_RW", "postgresql://atlas_rw:clover_atlas_rw_local@127.0.0.1:5432/clover_atlas")
DSN_RO = os.environ.get("CLOVER_PG_RO", "postgresql://atlas_ro:clover_atlas_ro_local@127.0.0.1:5432/clover_atlas")

_POOL_LOCK = threading.Lock()
_POOL_RW: ConnectionPool | None = None
_POOL_RO: ConnectionPool | None = None
_POOL_PID: int = -1


def _reset_pools_if_forked() -> None:
    global _POOL_RW, _POOL_RO, _POOL_PID
    pid = os.getpid()
    if _POOL_PID != pid:
        _POOL_RW = None
        _POOL_RO = None
        _POOL_PID = pid


def get_rw_pool() -> ConnectionPool:
    global _POOL_RW
    with _POOL_LOCK:
        _reset_pools_if_forked()
        if _POOL_RW is None:
            _POOL_RW = ConnectionPool(DSN_RW, min_size=2, max_size=10, timeout=15.0, check=ConnectionPool.check_connection, open=True)
        return _POOL_RW


def get_ro_pool() -> ConnectionPool:
    global _POOL_RO
    with _POOL_LOCK:
        _reset_pools_if_forked()
        if _POOL_RO is None:
            _POOL_RO = ConnectionPool(DSN_RO, min_size=1, max_size=8, timeout=10.0, kwargs={"autocommit": True}, check=ConnectionPool.check_connection, open=True)
        return _POOL_RO


@contextmanager
def rw_conn() -> Iterator[psycopg.Connection]:
    with get_rw_pool().connection() as conn:
        yield conn


@contextmanager
def ro_conn() -> Iterator[psycopg.Connection]:
    with get_ro_pool().connection() as conn:
        yield conn


SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS tasks (
    id TEXT PRIMARY KEY,
    stream TEXT NOT NULL,
    title TEXT,
    year INTEGER,
    solved_by TEXT,
    source_tier TEXT,
    source_url TEXT,
    n_spans INTEGER DEFAULT 0,
    depth INTEGER DEFAULT 0,
    status TEXT NOT NULL DEFAULT 'ready',
    leased_by TEXT,
    leased_at TEXT,
    out_path TEXT,
    attempts INTEGER DEFAULT 0,
    selection_tier TEXT,
    fwci DOUBLE PRECISION DEFAULT 0.0,
    field_pct DOUBLE PRECISION DEFAULT 0.0,
    salvage_attempts INTEGER DEFAULT 0,
    lease_until TIMESTAMPTZ,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS idx_tasks_claim ON tasks(stream, status, field_pct DESC, n_spans DESC);
CREATE INDEX IF NOT EXISTS idx_tasks_lease ON tasks(status, lease_until) WHERE status = 'in_progress';

CREATE TABLE IF NOT EXISTS nodes (
    id TEXT PRIMARY KEY,
    kind TEXT NOT NULL,
    title TEXT NOT NULL,
    year INTEGER,
    streams_json TEXT NOT NULL DEFAULT '[]',
    solved_by TEXT,
    epistemic_status TEXT,
    distillation_status TEXT,
    license TEXT,
    source_sha256 TEXT,
    path TEXT,
    one_sentence_insight TEXT,
    summary TEXT,
    operator_json TEXT,
    fts_doc tsvector GENERATED ALWAYS AS (
        setweight(to_tsvector('english', coalesce(title, '')), 'A') ||
        setweight(to_tsvector('english', coalesce(one_sentence_insight, '')), 'B') ||
        setweight(to_tsvector('english', coalesce(summary, '')), 'B') ||
        setweight(to_tsvector('english', coalesce(operator_json, '')), 'C')
    ) STORED
);
CREATE INDEX IF NOT EXISTS idx_nodes_kind ON nodes(kind);
CREATE INDEX IF NOT EXISTS idx_nodes_fts ON nodes USING GIN(fts_doc);

CREATE TABLE IF NOT EXISTS problem_structures (
    problem_id TEXT PRIMARY KEY,
    stream TEXT,
    objects TEXT,
    unknown TEXT,
    constraints TEXT,
    objective TEXT,
    regime TEXT,
    invariants TEXT,
    fts_struct tsvector GENERATED ALWAYS AS (
        to_tsvector('english', coalesce(objects,'') || ' ' || coalesce(unknown,'') || ' ' ||
                               coalesce(constraints,'') || ' ' || coalesce(objective,'') || ' ' ||
                               coalesce(regime,'') || ' ' || coalesce(invariants,''))
    ) STORED
);
CREATE INDEX IF NOT EXISTS idx_prob_struct_fts ON problem_structures USING GIN(fts_struct);

CREATE TABLE IF NOT EXISTS edges (
    src TEXT NOT NULL,
    rel TEXT NOT NULL,
    dst TEXT NOT NULL,
    meta_json TEXT NOT NULL DEFAULT '{}',
    PRIMARY KEY (src, rel, dst)
);
CREATE INDEX IF NOT EXISTS idx_edges_rel_dst ON edges(rel, dst);
CREATE INDEX IF NOT EXISTS idx_edges_src ON edges(src);

CREATE TABLE IF NOT EXISTS failed_attempts (
    id TEXT PRIMARY KEY,
    problem_id TEXT NOT NULL,
    stream TEXT NOT NULL,
    approach TEXT,
    operator_class TEXT,
    failure_class TEXT,
    why_it_failed TEXT,
    span TEXT
);
CREATE INDEX IF NOT EXISTS idx_failed_problem ON failed_attempts(problem_id);
CREATE INDEX IF NOT EXISTS idx_failed_fc ON failed_attempts(failure_class);

CREATE TABLE IF NOT EXISTS operator_interfaces (
    problem_id TEXT PRIMARY KEY,
    stream TEXT,
    operator_class TEXT,
    requires_json TEXT,
    produces_json TEXT,
    conflicts_with_json TEXT
);

CREATE TABLE IF NOT EXISTS hypotheses (
    id TEXT PRIMARY KEY,
    title TEXT,
    source_ids_json TEXT,
    streams_json TEXT,
    operator_class TEXT,
    structural_alignment_json TEXT,
    slot_match_score DOUBLE PRECISION,
    prediction TEXT,
    test_protocol TEXT,
    test_result_json TEXT,
    prior_art_json TEXT,
    triviality_assessment TEXT,
    status TEXT
);
CREATE INDEX IF NOT EXISTS idx_hyp_status_score ON hypotheses(status, slot_match_score DESC);

CREATE TABLE IF NOT EXISTS tests (
    id TEXT PRIMARY KEY,
    hypothesis_id TEXT,
    exit_code INTEGER,
    stdout TEXT,
    executed_at TEXT
);

CREATE TABLE IF NOT EXISTS gate_records (
    id TEXT PRIMARY KEY,
    md_sha256 TEXT,
    source_sha256 TEXT,
    epistemic_status TEXT,
    auditor_score INTEGER,
    critic_score INTEGER,
    sympy_checks_passed INTEGER,
    verified_at TEXT
);

CREATE TABLE IF NOT EXISTS attempts (
    attempt_id BIGSERIAL PRIMARY KEY,
    paper_id TEXT NOT NULL,
    stage TEXT NOT NULL,
    engineer TEXT NOT NULL,
    round INTEGER NOT NULL,
    source_kind TEXT NOT NULL,
    stream TEXT NOT NULL,
    errors_before_json TEXT NOT NULL,
    errors_after_json TEXT NOT NULL,
    strategy_id TEXT NOT NULL,
    signature_json TEXT NOT NULL,
    attempt_excerpt TEXT NOT NULL,
    outcome TEXT NOT NULL,
    gate_version TEXT NOT NULL,
    memory_arm TEXT NOT NULL,
    ts TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS idx_attempts_arm ON attempts(memory_arm, stage);

CREATE TABLE IF NOT EXISTS strategy_stats (
    context_key TEXT NOT NULL,
    strategy_id TEXT NOT NULL,
    attempt_label TEXT NOT NULL,
    attempts_n INTEGER NOT NULL DEFAULT 0,
    worked_n INTEGER NOT NULL DEFAULT 0,
    failed_n INTEGER NOT NULL DEFAULT 0,
    beta_rate DOUBLE PRECISION NOT NULL DEFAULT 0.5,
    worked_example TEXT NOT NULL DEFAULT '',
    failed_example TEXT NOT NULL DEFAULT '',
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    PRIMARY KEY (context_key, strategy_id)
);
CREATE INDEX IF NOT EXISTS idx_strategy_ctx ON strategy_stats(context_key);

CREATE TABLE IF NOT EXISTS macro_pattern_outcomes (
    pattern_id TEXT PRIMARY KEY,
    source_file TEXT NOT NULL,
    hypothesis_title TEXT NOT NULL,
    attempted_mechanism TEXT NOT NULL,
    epistemic_rung TEXT NOT NULL,
    novelty_status TEXT NOT NULL,
    outcome TEXT NOT NULL,
    evidence_summary TEXT NOT NULL,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS frozen_macro_laws (
    law_version TEXT NOT NULL,
    failure_class TEXT NOT NULL,
    operator_class TEXT NOT NULL,
    blind_papers_n INTEGER NOT NULL,
    streams_n INTEGER NOT NULL,
    lift DOUBLE PRECISION NOT NULL,
    bh_fdr_q DOUBLE PRECISION NOT NULL,
    loso_heldout_streams_tested INTEGER NOT NULL,
    loso_heldout_hits INTEGER NOT NULL,
    loso_predictive_lift DOUBLE PRECISION NOT NULL,
    epistemic_rung TEXT NOT NULL,
    PRIMARY KEY (law_version, failure_class, operator_class)
);
"""


def init_pg_schema(drop_first: bool = False) -> None:
    with rw_conn() as conn:
        with conn.cursor() as cur:
            if drop_first:
                cur.execute("DROP SCHEMA public CASCADE; CREATE SCHEMA public; GRANT ALL ON SCHEMA public TO atlas_rw; GRANT USAGE ON SCHEMA public TO atlas_ro;")
            cur.execute(SCHEMA_SQL)
        conn.commit()
    subprocess.run(
        ["su", "-", "postgres", "-c", "psql -d clover_atlas -c 'GRANT SELECT ON ALL TABLES IN SCHEMA public TO atlas_ro; ALTER DEFAULT PRIVILEGES FOR ROLE atlas_rw IN SCHEMA public GRANT SELECT ON TABLES TO atlas_ro;'"],
        check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )


def claim_task_skip_locked(stream: str, worker_tag: str, priority_ids: list[str] | None = None, lease_minutes: int = 12) -> tuple[str, str] | None:
    """Atomically reclaim expired leases and claim 1 ready task via `FOR UPDATE SKIP LOCKED` in <1ms!"""
    with rw_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE tasks SET status='ready', lease_until=NULL WHERE status='in_progress' AND lease_until IS NOT NULL AND lease_until < now()"
            )
            picked = None
            if priority_ids:
                cur.execute("""
                    SELECT id, coalesce(solved_by, '') FROM tasks
                    WHERE id = ANY(%s) AND stream = %s AND selection_tier = 'problem_driven' AND status = 'ready'
                    FOR UPDATE SKIP LOCKED LIMIT 1
                """, (priority_ids, stream))
                picked = cur.fetchone()
            if not picked:
                cur.execute("""
                    SELECT id, coalesce(solved_by, '') FROM tasks
                    WHERE stream = %s AND selection_tier = 'problem_driven' AND status IN ('ready', 'ready_salvage') AND n_spans >= 10
                    ORDER BY CASE WHEN status='ready' THEN 0 ELSE 1 END, field_pct DESC, n_spans DESC
                    FOR UPDATE SKIP LOCKED LIMIT 1
                """, (stream,))
                picked = cur.fetchone()
            if not picked:
                conn.commit()
                return None
            tid, solved_by = picked
            cur.execute(
                "UPDATE tasks SET status='in_progress', leased_by=%s, lease_until=now() + (%s || ' minutes')::interval, updated_at=now() WHERE id=%s",
                (worker_tag, str(lease_minutes), tid),
            )
        conn.commit()
        return str(tid), str(solved_by)
