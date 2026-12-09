#!/usr/bin/env python3
"""Unified 20-GPU Clover Fleet REST + Thin MCP + `/dev/shm` Memory Server (`k3:8890`).

Fronts all 5 `4x RTX 3090` Clover `:8790` box load balancers (`clover_lb_8790.py`) + `:8791..8794`
`/v1/clover/metrics` ledgers, exposing:
  - POST /v1/chat/completions        (sticky `X-Clover-Session` B=1 routing preserving MTP=1 & 259x cache)
  - POST /v1/chat/completions/batch  (fleet-sharded batching across 5x:8790 LBs, capped <=16/box + T=0 clubbing)
  - GET  /v1/fleet/metrics           (live aggregated GPU/LB/Clover metrics, queue counts, p50/p90 wall_s)
  - GET  /v1/memory/recall?q=...     (<4 ms `/dev/shm/clover-memory/science_graph.sqlite3` FTS5+Structure RRF)
  - GET|POST /mcp                    (thin JSON-RPC 2.0 MCP tools: `fleet_status`, `queue_status`, `memory_recall`)
"""
from __future__ import annotations

import concurrent.futures
import hashlib
import json
import pg_atlas as PG
import subprocess
import sys
import threading
import time
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
import requests

REPO_ROOT = Path("/opt/clover-atlas/repo")
sys.path.insert(0, str(REPO_ROOT / "tools"))
import atlas_shm_memory as MEM

SSH_KEY = "/opt/clover-atlas/gpu_fleet_ed25519"
QUEUE_DB = Path("/mnt/nvme1/atlas-sources/queue.sqlite3")
GRAPH_DIR = Path("/mnt/nvme1/atlas-graph")

FLEET_BOXES = [
    {"box": "BoxA", "host": "151.237.25.16",  "ssh_port": 22887, "lb_local": 18790, "worker_base": 19000},
    {"box": "BoxB", "host": "151.237.25.16",  "ssh_port": 26971, "lb_local": 18791, "worker_base": 19004},
    {"box": "BoxC", "host": "137.175.22.196", "ssh_port": 19751, "lb_local": 18792, "worker_base": 19008},
    {"box": "BoxD", "host": "151.237.25.16",  "ssh_port": 27101, "lb_local": 18793, "worker_base": 19012},
    {"box": "BoxE", "host": "70.53.222.28",   "ssh_port": 53142, "lb_local": 18794, "worker_base": 19016},
    {"box": "BoxF", "host": "38.34.175.110",  "ssh_port": 13377, "lb_local": 18795, "worker_base": 19020},
]


class FleetCoordinator:
    def __init__(self) -> None:
        self._lb_tunnels: dict[str, subprocess.Popen] = {}
        self._lock = threading.Lock()
        self.box_health: dict[str, dict[str, Any]] = {b["box"]: {"ok": False, "inflight": 0} for b in FLEET_BOXES}
        self.disconnect_strikes: dict[str, int] = {b["box"]: 0 for b in FLEET_BOXES}
        self.total_dispatched = 0
        self.total_batched_items = 0
        self.total_clubbed_saved = 0
        self.per_worker_ledger: dict[int, dict[str, Any]] = {}
        self.cached_clover_ledgers: dict[str, Any] = {"workers_reporting": "warming"}
        self._ensure_lb_tunnels()
        self._refresh_lb_status()
        self._refresh_worker_ledgers()
        threading.Thread(target=self._watchdog_loop, daemon=True).start()

    def _ensure_lb_tunnels(self) -> None:
        for b in FLEET_BOXES:
            bname = b["box"]
            proc = self._lb_tunnels.get(bname)
            if proc is not None and proc.poll() is None:
                continue
            subprocess.run(["pkill", "-f", f"127.0.0.1:{b['lb_local']}:127.0.0.1:8790"], check=False)
            cmd = [
                "ssh", "-n", "-i", SSH_KEY, "-p", str(b["ssh_port"]),
                "-o", "StrictHostKeyChecking=no", "-o", "ExitOnForwardFailure=yes",
                "-o", "ConnectTimeout=15", "-o", "ControlMaster=auto", "-o", "ControlPath=/tmp/clover_cm_%h_%p", "-o", "ControlPersist=600", "-o", "ServerAliveInterval=15", "-o", "ServerAliveCountMax=3",
                "-N", "-L", f"127.0.0.1:{b['lb_local']}:127.0.0.1:8790",
                f"root@{b['host']}",
            ]
            self._lb_tunnels[bname] = subprocess.Popen(cmd)
        time.sleep(2.0)

    def _refresh_lb_status(self) -> None:
        for b in FLEET_BOXES:
            bname = b["box"]
            try:
                r = requests.get(f"http://127.0.0.1:{b['lb_local']}/v1/lb/status", timeout=3.5)
                if r.status_code == 200:
                    d = r.json()
                    self.box_health[bname] = {
                        "ok": bool(d.get("ok", True)),
                        "lb_port": b["lb_local"],
                        "workers_total": d.get("workers_total", 4),
                        "workers_busy": d.get("workers_busy", 0),
                        "inflight": d.get("total_inflight", 0),
                        "clubbed_hits": d.get("clubbed_hits", 0),
                        "batched_requests": d.get("batched_requests", 0),
                        "host": f"{b['host']}:{b['ssh_port']}",
                        "disconnect_strikes": self.disconnect_strikes.get(bname, 0),
                    }
                    continue
            except Exception:
                pass
            self.disconnect_strikes[bname] = self.disconnect_strikes.get(bname, 0) + 1
            self.box_health[bname] = {"ok": False, "host": f"{b['host']}:{b['ssh_port']}", "lb_port": b["lb_local"], "inflight": 99, "disconnect_strikes": self.disconnect_strikes[bname], "evict_recommended": self.disconnect_strikes[bname] >= 5}

    def _refresh_worker_ledgers(self) -> None:
        ports = [b["worker_base"] + g for b in FLEET_BOXES for g in range(4)]
        def _fetch_one(wp: int) -> dict[str, Any] | None:
            try:
                r = requests.get(f"http://127.0.0.1:{wp}/v1/clover/metrics", timeout=1.2)
                return r.json() if r.status_code == 200 else None
            except Exception:
                return None
        with concurrent.futures.ThreadPoolExecutor(max_workers=24) as ex:
            res = list(ex.map(_fetch_one, ports))
        for wp, d in zip(ports, res):
            if d:
                self.per_worker_ledger[wp] = d
        tot_calls, tot_prompt_toks, tot_comp_toks, active_20 = 0, 0, 0, 0
        p50_rates: list[float] = []
        tools_used_union: set[str] = set()
        tools_unused_sample: list[str] = []
        for wp in ports:
            d = self.per_worker_ledger.get(wp)
            if not d:
                continue
            active_20 += 1
            uvu = d.get("used_vs_unused") or {}
            q4 = (uvu.get("models_used") or {}).get("qwen4-35b-a3b") or {}
            tot_calls += int(q4.get("calls") or 0)
            tot_prompt_toks += int(q4.get("prompt_tokens") or 0)
            tot_comp_toks += int(q4.get("completion_tokens") or 0)
            p50 = float((q4.get("decode_tok_per_s") or {}).get("p50") or 0.0)
            if p50 > 0:
                p50_rates.append(p50)
            tools_used_union.update((uvu.get("tools_used") or {}).keys())
            if not tools_unused_sample:
                tools_unused_sample = list(uvu.get("tools_unused") or [])
        self.cached_clover_ledgers = {
            "workers_reporting": f"{active_20}/24",
            "qwen4_total_calls": tot_calls,
            "qwen4_prompt_tokens": tot_prompt_toks,
            "qwen4_completion_tokens": tot_comp_toks,
            "mean_worker_p50_decode_tok_s": round(sum(p50_rates) / max(1, len(p50_rates)), 2),
            "tools_used": sorted(tools_used_union),
            "tools_unused_count": len(tools_unused_sample),
        }

    def _watchdog_loop(self) -> None:
        while True:
            try:
                self._ensure_lb_tunnels()
                self._refresh_lb_status()
                self._refresh_worker_ledgers()
            except Exception:
                pass
            time.sleep(6.0)

    def healthy_boxes(self) -> list[dict[str, Any]]:
        out = [b for b in FLEET_BOXES if self.box_health.get(b["box"], {}).get("ok")]
        return out or list(FLEET_BOXES)

    def dispatch_single(self, body: dict[str, Any], headers_in: dict[str, str]) -> tuple[int, dict[str, Any]]:
        sess = str(headers_in.get("X-Clover-Session") or body.get("user") or "")
        owner = str(headers_in.get("X-Clover-Owner") or "atlas-worker")
        hbox = self.healthy_boxes()
        if sess:
            idx = int(hashlib.sha256(sess.encode("utf-8")).hexdigest()[:8], 16) % len(hbox)
            # Sticky primary box first; overflow to least-inflight box if primary box has all 4 GPUs busy!
            primary = hbox[idx]
            others = sorted([b for b in hbox if b["box"] != primary["box"]], key=lambda x: self.box_health.get(x["box"], {}).get("inflight", 0))
            ordered = [primary] + others if self.box_health.get(primary["box"], {}).get("inflight", 0) < 4 else others + [primary]
        else:
            ordered = sorted(hbox, key=lambda x: self.box_health.get(x["box"], {}).get("inflight", 0))

        fwd_hdrs = {"Content-Type": "application/json", "X-Clover-Owner": owner}
        if sess:
            fwd_hdrs["X-Clover-Session"] = sess

        last_err = "no healthy boxes"
        for b in ordered[:3]:
            try:
                with self._lock:
                    self.total_dispatched += 1
                r = requests.post(f"http://127.0.0.1:{b['lb_local']}/v1/chat/completions", headers=fwd_hdrs, json=body, timeout=(4.0, 105.0))
                if r.status_code == 200:
                    resp_j = r.json()
                    resp_j.setdefault("x_fleet_box", b["box"])
                    return 200, resp_j
                last_err = f"HTTP {r.status_code}: {r.text[:160]}"
            except Exception as exc:
                last_err = str(exc)
        return 502, {"error": {"message": f"Fleet dispatch failed: {last_err}"}}

    def dispatch_batch(self, requests_list: list[dict[str, Any]]) -> tuple[int, dict[str, Any]]:
        if not requests_list:
            return 200, {"object": "chat.completion.batch", "count": 0, "results": []}
        t0 = time.perf_counter()
        # T=0 deterministic request clubbing across entire 20-GPU fleet!
        club_map: dict[str, int] = {}
        uniq_reqs: list[dict[str, Any]] = []
        orig_to_uniq: list[int] = []
        clubbed = 0
        for req in requests_list:
            if float(req.get("temperature", 0.0)) == 0.0:
                ck = hashlib.sha256(json.dumps(req, sort_keys=True).encode("utf-8")).hexdigest()
                if ck in club_map:
                    orig_to_uniq.append(club_map[ck])
                    clubbed += 1
                    continue
                club_map[ck] = len(uniq_reqs)
            orig_to_uniq.append(len(uniq_reqs))
            uniq_reqs.append(req)

        hbox = self.healthy_boxes()
        # Shard unique requests evenly across healthy 4-GPU `:8790` box LBs (capped <= 12 per box chunk!)
        shards: dict[int, list[tuple[int, dict[str, Any]]]] = {i: [] for i in range(len(hbox))}
        for u_idx, u_req in enumerate(uniq_reqs):
            shards[u_idx % len(hbox)].append((u_idx, u_req))

        uniq_results: list[dict[str, Any] | None] = [None] * len(uniq_reqs)

        def _run_box_shard(box_cfg: dict[str, Any], items: list[tuple[int, dict[str, Any]]]) -> None:
            for off in range(0, len(items), 12):
                chunk = items[off : off + 12]
                payload = {"requests": [x[1] for x in chunk]}
                r = requests.post(f"http://127.0.0.1:{box_cfg['lb_local']}/v1/chat/completions/batch", json=payload, timeout=(4.0, 120.0))
                r.raise_for_status()
                res_arr = r.json().get("results") or []
                for (u_i, _), r_item in zip(chunk, res_arr):
                    uniq_results[u_i] = r_item

        with concurrent.futures.ThreadPoolExecutor(max_workers=len(hbox)) as ex:
            futs = [ex.submit(_run_box_shard, hbox[i], shards[i]) for i in range(len(hbox)) if shards[i]]
            for f in futs:
                f.result()

        with self._lock:
            self.total_batched_items += len(requests_list)
            self.total_clubbed_saved += clubbed

        final_results = []
        for idx, u_idx in enumerate(orig_to_uniq):
            base = dict(uniq_results[u_idx] or {})
            base["index"] = idx
            final_results.append(base)
        return 200, {
            "object": "chat.completion.batch",
            "count": len(requests_list),
            "unique_executed": len(uniq_reqs),
            "clubbed_coalesced": clubbed,
            "boxes_used": len(hbox),
            "wall_ms": round((time.perf_counter() - t0) * 1000.0, 2),
            "results": final_results,
        }

    def fleet_metrics_snapshot(self) -> dict[str, Any]:
        with PG.ro_conn() as conn:
            q_stats = dict(conn.cursor().execute("SELECT status, COUNT(*) FROM tasks GROUP BY status").fetchall())
            macro_stats = dict(conn.cursor().execute("SELECT epistemic_rung, COUNT(*) FROM macro_pattern_outcomes GROUP BY epistemic_rung").fetchall())

        manifest = {}
        mf = GRAPH_DIR / "manifest.build.json"
        if mf.is_file():
            manifest = json.loads(mf.read_text(encoding="utf-8"))

        recent_walls = []
        ab_stats: dict[str, dict[str, Any]] = {}
        lj = GRAPH_DIR / "live_landings.jsonl"
        if lj.is_file():
            all_lines = lj.read_text(encoding="utf-8", errors="replace").splitlines()
            for ln in all_lines[-25:]:
                if ln.strip():
                    obj = json.loads(ln)
                    if obj.get("status") == "trusted" and "wall_s" in obj:
                        recent_walls.append(float(obj["wall_s"]))
            for ln in all_lines:
                if not ln.strip():
                    continue
                obj = json.loads(ln)
                arm = obj.get("memory_ab_arm")
                if not arm or obj.get("ab_epoch") != "v4_surgical_prod" or obj.get("status") not in ("trusted", "quarantined"):
                    continue
                st = ab_stats.setdefault(arm, {"n": 0, "trusted": 0, "rev0_trusted": 0, "rev_sum": 0, "canon_reused": 0})
                st["n"] += 1
                if obj["status"] == "trusted":
                    st["trusted"] += 1
                    if int(obj.get("revisions_used", 0)) == 0:
                        st["rev0_trusted"] += 1
                    st["rev_sum"] += int(obj.get("revisions_used", 0))
                    st["canon_reused"] += int(obj.get("canon_uses_reused", 0))
        for arm, st in ab_stats.items():
            st["pass_rate"] = round(st["trusted"] / max(1, st["n"]), 4)
            st["rev0_rate_among_trusted"] = round(st["rev0_trusted"] / max(1, st["trusted"]), 4)
            st["unconditional_rev0_pass_rate"] = round(st["rev0_trusted"] / max(1, st["n"]), 4)
            st["mean_revisions"] = round(st["rev_sum"] / max(1, st["trusted"]), 3)
        recent_walls.sort()

        return {
            "ok": True,
            "fleet_gateway": "k3:8890",
            "boxes": self.box_health,
            "clover_worker_ledgers": self.cached_clover_ledgers,
            "memory_ab_experiment": ab_stats,
            "gateway_totals": {
                "single_dispatched": self.total_dispatched,
                "batched_items": self.total_batched_items,
                "clubbed_saved": self.total_clubbed_saved,
            },
            "queue_counts": q_stats,
            "trusted_graph_manifest": manifest,
            "database_backend": "postgresql-16-mvcc-16gb-ram",
            "macro_pattern_rungs": macro_stats,
            "recent_25_trusted_wall_s": {
                "count": len(recent_walls),
                "p50_s": recent_walls[len(recent_walls) // 2] if recent_walls else None,
                "min_s": recent_walls[0] if recent_walls else None,
                "max_s": recent_walls[-1] if recent_walls else None,
            },
        }


FLEET: FleetCoordinator | None = None

MCP_TOOLS = [
    {
        "name": "fleet_status",
        "description": "Live 20-GPU Clover fleet status, `/v1/clover/metrics`, `:8790` LB inflight/clubbing, and p50 paper wall_s.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "queue_status",
        "description": "Per-stream breakdown of trusted, in_progress, ready, triage_rejected, and quarantined papers.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "memory_recall",
        "description": "Sub-4ms `/dev/shm` Long-Term Memory FTS5 + Problem-Structure RRF recall over Trusted Clover Science Atlas.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string"},
                "top_k": {"type": "integer", "default": 5},
            },
            "required": ["query"],
        },
    },
]


class FleetHandler(BaseHTTPRequestHandler):
    def log_message(self, fmt: str, *args: Any) -> None:
        return

    def _send(self, code: int, obj: Any) -> None:
        raw = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:  # noqa: N802
        assert FLEET is not None
        parsed = urllib.parse.urlparse(self.path)
        p = parsed.path.rstrip("/") or "/"
        qs = urllib.parse.parse_qs(parsed.query)
        if p in ("/health", "/v1/health"):
            self._send(200, {"status": "ok", "healthy_boxes": len(FLEET.healthy_boxes())})
        elif p in ("/v1/fleet/metrics", "/metrics"):
            self._send(200, FLEET.fleet_metrics_snapshot())
        elif p in ("/v1/memory/recall", "/memory/recall"):
            q = (qs.get("q") or [""])[0]
            tk = int((qs.get("top_k") or ["5"])[0])
            excl = (qs.get("exclude_id") or [""])[0]
            self._send(200, MEM.recall(q, exclude_id=excl, top_k=tk))
        elif p in ("/mcp", "/v1/mcp"):
            self._send(200, {"protocol": "mcp", "server": "clover-science-atlas-fleet", "tools": [t["name"] for t in MCP_TOOLS]})
        else:
            self._send(404, {"error": f"Unknown GET path {p}"})

    def do_POST(self) -> None:  # noqa: N802
        assert FLEET is not None
        p = urllib.parse.urlparse(self.path).path.rstrip("/")
        n = int(self.headers.get("Content-Length") or 0)
        body = json.loads(self.rfile.read(n).decode("utf-8")) if n > 0 else {}

        if p in ("/v1/chat/completions", "/chat/completions"):
            code, resp = FLEET.dispatch_single(body, dict(self.headers.items()))
            self._send(code, resp)
        elif p in ("/v1/chat/completions/batch", "/chat/completions/batch"):
            code, resp = FLEET.dispatch_batch(body.get("requests") or [])
            self._send(code, resp)
        elif p in ("/mcp", "/v1/mcp"):
            rid = body.get("id")
            method = body.get("method")
            params = body.get("params") or {}
            if method == "initialize":
                res = {"protocolVersion": "2024-11-05", "serverInfo": {"name": "clover-fleet-8890", "version": "2.1"}, "capabilities": {"tools": {}}}
            elif method == "tools/list":
                res = {"tools": MCP_TOOLS}
            elif method == "tools/call":
                nm = params.get("name")
                args = params.get("arguments") or {}
                if nm == "fleet_status":
                    out = FLEET.fleet_metrics_snapshot()
                elif nm == "queue_status":
                    with PG.ro_conn() as conn:
                        rows = conn.cursor().execute("SELECT stream, status, COUNT(*) FROM tasks GROUP BY stream, status ORDER BY stream").fetchall()
                    out = {"rows": rows}
                elif nm == "memory_recall":
                    out = MEM.recall(str(args.get("query") or ""), top_k=int(args.get("top_k") or 5))
                else:
                    self._send(200, {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"Unknown tool {nm}"}})
                    return
                res = {"content": [{"type": "text", "text": json.dumps(out, indent=2)}]}
            else:
                self._send(200, {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"Unknown method {method}"}})
                return
            self._send(200, {"jsonrpc": "2.0", "id": rid, "result": res})
        else:
            self._send(404, {"error": f"Unknown POST path {p}"})


def main() -> None:
    global FLEET
    FLEET = FleetCoordinator()
    srv = ThreadingHTTPServer(("127.0.0.1", 8890), FleetHandler)
    print("[fleet-8890] Listening on http://127.0.0.1:8890 (REST + Batch + Metrics + /dev/shm Memory + MCP)", flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
