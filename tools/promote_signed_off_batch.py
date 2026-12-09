#!/usr/bin/env python3
"""
Fail-Closed 3-Role Promoter (`promote_signed_off_batch.py` — Opus 5.5 Co-Signed).
Engineers (`eng-00..23`) write ONLY to `/mnt/nvme1/atlas-staging` + `origin/staging`.
NOTHING enters `main` or pushes to public GitHub unless:
  1. A JSON sign-off manifest (`gates/signoffs/signoff_<batch_id>.json`) is provided,
     recording `lead_reviewer = 'copilot-lead'`, `final_reviewer = 'claude-opus-5.5'`,
     `opus_turn_ref`, and the exact `items_reviewed_in_full` + `approved_files` `{rel_path: sha256}`.
  2. Every staged file's on-disk SHA-256 matches the signed-off hash byte-for-byte (any post-review edit fails closed!).
  3. `/srv/atlas/git/clover-science-atlas.git/hooks/pre-receive` independently verifies the new `gates/signoffs/*.signoff.json` inside the pushed commit!
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, "/opt/clover-atlas/repo/tools")
import pg_atlas as PG

REPO_ROOT = Path("/opt/clover-atlas/repo")
STAGING_ROOT = Path("/mnt/nvme1/atlas-staging")


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True, help="Path to Opus+Lead sign-off JSON")
    args = ap.parse_args()

    manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    assert manifest.get("lead_reviewer") == "copilot-lead", "Missing copilot-lead sign-off"
    assert manifest.get("final_reviewer") == "claude-opus-5.5", "Missing claude-opus-5.5 sign-off"
    assert manifest.get("opus_turn_ref"), "Missing opus_turn_ref"
    approved: dict[str, str] = manifest.get("approved_files") or {}
    assert approved, "Empty approved_files in sign-off manifest"

    # Fail-closed SHA-256 verification BEFORE touching REPO_ROOT!
    for rel_p, expected_sha in approved.items():
        src = STAGING_ROOT / rel_p
        if not src.is_file():
            raise RuntimeError(f"FAIL CLOSED: Staged file missing: {src}")
        actual_sha = sha256_file(src)
        if actual_sha != expected_sha:
            raise RuntimeError(f"FAIL CLOSED: SHA-256 mismatch on {rel_p}: staged={actual_sha} != signed={expected_sha}")

    batch_id = manifest.get("batch_id") or dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    signoff_rel = f"gates/signoffs/signoff_{batch_id}.json"
    signoff_dst = REPO_ROOT / signoff_rel
    signoff_dst.parent.mkdir(parents=True, exist_ok=True)

    # Copy verified files from STAGING_ROOT -> REPO_ROOT
    copied_paths = [signoff_rel]
    for rel_p in approved.keys():
        dst = REPO_ROOT / rel_p
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(STAGING_ROOT / rel_p, dst)
        copied_paths.append(rel_p)

    manifest["promoted_at_utc"] = dt.datetime.now(dt.timezone.utc).isoformat()
    signoff_dst.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    # Update PostgreSQL review_signoffs
    with PG.rw_conn() as conn:
        with conn.cursor() as cur:
            for item_id in (manifest.get("approved_item_ids") or []):
                cur.execute("""
                    UPDATE review_signoffs
                    SET review_status='promoted_signed_off', opus_verdict=%s, lead_notes=%s, signed_off_at=now()
                    WHERE item_id=%s
                """, (str(manifest.get("opus_summary", "approved")), str(manifest.get("lead_summary", "approved")), item_id))
            for rej_id, rej_reason in (manifest.get("rejected_items") or {}).items():
                cur.execute("""
                    UPDATE review_signoffs
                    SET review_status='rejected_by_opus', opus_verdict=%s, signed_off_at=now()
                    WHERE item_id=%s
                """, (str(rej_reason), rej_id))
        conn.commit()

    commit_msg = (
        f"feat(opus-signed-{batch_id}): promote {len(approved)} Opus-5.5 & Lead signed-off research artifacts\n\n"
        f"Reviewed-by: Claude Opus 5.5 ({manifest['opus_turn_ref']})\n"
        f"Signed-off-by: Copilot Lead\n"
        f"Signoff-Manifest: {signoff_rel}\n"
        "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
    )
    import compile_science_graph as CG
    CG.compile_graph(REPO_ROOT, Path("/mnt/nvme1/atlas-graph"), strict=True)
    subprocess.check_call(["git", "-C", str(REPO_ROOT), "add"] + copied_paths)
    subprocess.check_call(["git", "-C", str(REPO_ROOT), "commit", "-m", commit_msg])

    env = os.environ.copy()
    env["GIT_ASKPASS"] = "/root/.clover_promoter_only/promoter_git_askpass"
    env["GIT_TERMINAL_PROMPT"] = "0"
    subprocess.check_call(["git", "-C", str(REPO_ROOT), "push", "origin", "HEAD:main"], env=env)
    subprocess.check_call(["git", "-C", str(REPO_ROOT), "push", "github", "HEAD:main"], env=env)
    print(f"PROMOTED & PUSHED SIGNED-OFF BATCH {batch_id} ({len(approved)} files) TO MAIN & GITHUB!")


if __name__ == "__main__":
    main()
