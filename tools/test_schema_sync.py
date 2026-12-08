#!/usr/bin/env python3
"""CI Schema Drift + Planted-Error Gate Recall Suite (Opus 5.5 Checklist)."""
from __future__ import annotations

import hashlib
import json
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))

import verify_distillation_0b as V0
import verify_trusted_gate as VG
import compile_science_graph as CG


def run_tests() -> None:
    # 1. Verify single schema.json object identity across all tools
    s_raw = json.loads((REPO_ROOT / "schema.json").read_text(encoding="utf-8"))
    assert V0.SCHEMA == s_raw, "verify_distillation_0b SCHEMA drifted!"
    assert VG.SCHEMA == s_raw, "verify_trusted_gate SCHEMA drifted!"
    assert CG.SCHEMA == s_raw, "compile_science_graph SCHEMA drifted!"
    schema_md = (REPO_ROOT / "SCHEMA.md").read_text(encoding="utf-8")
    assert s_raw["schema_version"] in schema_md, "SCHEMA.md version drifted!"
    print("[PASS 1/6] Zero schema drift across schema.json, SCHEMA.md, 0B verifier, 4-Pillar Gate, and Graph Compiler.")

    # 2. Planted Error #1: Identity Mismatch (`ARXIV-2312.02142` labelled FunSearch on disk)
    bad_fun = REPO_ROOT / "streams/ai-solved-science/solved/2023-mathematical-discoveries-from-program-search-with-large-language-arxiv-2312.02142.md"
    if bad_fun.is_file():
        r1 = VG.verify_four_pillars(bad_fun, write_seal=False)
        assert not r1["pillars"]["identity_verified"], "Failed to catch ARXIV-2312.02142 identity mismatch!"
        print("[PASS 2/6] Caught ARXIV-2312.02142 FunSearch identity mismatch:", [e for e in r1["errors"] if "mismatch" in e])

    # 3. Planted Error #2: Identity Mismatch (`ARXIV-2001.08361` labelled Sherwood Climate Sensitivity)
    bad_clim = REPO_ROOT / "streams/earth-climate/solved/2020-an-assessment-of-earth-s-climate-sensitivity-using-multiple-line-arxiv-2001.08361.md"
    if bad_clim.is_file():
        r2 = VG.verify_four_pillars(bad_clim, write_seal=False)
        assert not r2["pillars"]["identity_verified"], "Failed to catch ARXIV-2001.08361 identity mismatch!"
        print("[PASS 3/6] Caught ARXIV-2001.08361 Climate Sensitivity identity mismatch:", [e for e in r2["errors"] if "mismatch" in e])

    # 4. Planted Error #3: Broken [d:] SymPy/NumPy check in Section 5
    ok_py, errs_py, _ = VG.run_derived_python_checks(
        "Toy check [d:bad_eig]:\n```python\n# [d:bad_eig]\nimport numpy as np\nA = np.array([[0,1,1],[1,0,0],[1,0,0]], float)\nv = np.array([1.0, (1+3**0.5)/2, (1+3**0.5)/2])\nassert np.allclose(A @ v, (2**0.5) * v), 'wrong eigenvector!'\n```"
    )
    assert not ok_py and any("wrong eigenvector" in e for e in errs_py), "Failed to catch wrong 3x3 eigenvector!"
    ok_py_good, _, n_good = VG.run_derived_python_checks(
        "Toy check [d:good_eig]:\n```python\n# [d:good_eig]\nimport numpy as np\nA = np.array([[0,1,1],[1,0,0],[1,0,0]], float)\nv = np.array([1.0, 2**-0.5, 2**-0.5])\nassert np.allclose(A @ v, (2**0.5) * v)\n```"
    )
    assert ok_py_good and n_good == 1, "Good 3x3 eigenvector should pass!"
    print("[PASS 4/6] Deterministic [d:] Python check caught Opus/eng-18 wrong eigenvector and passed exact (1, 1/sqrt(2), 1/sqrt(2))!")

    # 5. Planted Error #4 & #5: Missing epistemic_status & placeholder fallback rejected
    ok_m, errs_m = V0.verify_distilled_markdown("---\nschema_version: '2.1'\nid: X\nepistemic_status: invalid_val\noperator_card:\n  before_state: Structured before_state extracted from X\n---\nbody")
    assert not ok_m
    assert any("invalid_epistemic_status" in e for e in errs_m) and any("banned_placeholder" in e for e in errs_m)
    print("[PASS 5/6] Caught invalid epistemic_status and banned placeholder fallback.")

    # 6. Planted Error #6: Strict compiler refuses any unsealed file on main
    import subprocess
    with tempfile.TemporaryDirectory() as td:
        tr = Path(td)
        subprocess.check_call(["git", "init", "-q", str(tr)])
        subprocess.check_call(["git", "-C", str(tr), "config", "user.email", "t@c.com"])
        subprocess.check_call(["git", "-C", str(tr), "config", "user.name", "t"])
        unsealed = tr / "streams/mathematics/solved/2020-fake-unsealed.md"
        unsealed.parent.mkdir(parents=True, exist_ok=True)
        unsealed.write_text("---\nschema_version: '2.1'\nid: FAKE\n---\nbody", encoding="utf-8")
        subprocess.check_call(["git", "-C", str(tr), "add", "."])
        subprocess.check_call(["git", "-C", str(tr), "commit", "-q", "-m", "init"])
        try:
            CG.compile_graph(repo_root=tr, out_dir=tr / "out", strict=True)
            raise AssertionError("Strict compiler should reject unsealed file!")
        except RuntimeError as exc:
            print("[PASS 6/6] Strict compiler blocked unsealed file as required:", str(exc)[:100])


if __name__ == "__main__":
    run_tests()
    print("ALL_6_GATE_AND_DRIFT_TESTS_PASSED")
