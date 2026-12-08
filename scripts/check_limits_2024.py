"""Screen each 2024 concept candidate against the native 2024 robot rules with design-intent claims.

Run from the project root with PYTHON and AGENT_FRC_PLUGIN set as for run_study_2024.py:

    <runtime python> scripts/check_limits_2024.py

Writes kickoff/limits/claims/<id>.claims.json and .coverage.json (DESIGN INTENT from the concept premise, not
inspection evidence) and kickoff/limits/<id>.json (the concept:check report).
"""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KICKOFF = ROOT / "kickoff"
KERNEL = "dbf91e7e05d74f64ea184ec51bedd8c72eb46eae"
CANDIDATES = ("fixed-sub", "pivot-climb", "turret-mover")
READINGS = ("dispute.onstage-item-g as 6.5.2 says", "dispute.onstage-item-g as Glossary ONSTAGE says")
CLIMB_LIFT_IN = 0.17 / 0.0254  # the rehearsal engine raises a climbing robot 0.17 m above its stowed height


def claim(subject, measure, value_in_unit, unit, reference="NOT_APPLICABLE", excludes=()):
    return {"subject": subject, "measure": measure, "value": [f"{value_in_unit:g}", unit], "when": [], "basis": "MEASURED",
            "per": ["EACH_ITEM"], "reference": reference, "excludes": list(excludes)}


def claims_for(c: dict) -> tuple[list, list]:
    b = c["body"]
    perim = 2 * (b["frameLength"]["value"] + b["frameWidth"]["value"])
    stowed, top = b["stowedHeight"]["value"], b["maxHeight"]["value"]
    in_match = top + (CLIMB_LIFT_IN if c.get("endgame") else 0.0)
    reach = b["maxReach"]["value"]
    rows = [
        claim("thing.frame-perimeter", "PERIMETER", perim, "in"),
        claim("thing.robot", "HEIGHT", stowed, "in"),
        claim("thing.robot", "HEIGHT", round(in_match, 2), "in"),
        claim("thing.robot", "EXTENSION", reach, "in", "thing.frame-perimeter:OWN"),
        claim("thing.robot", "EXTENSION", reach, "in", "thing.frame-perimeter:OWN", ("thing.bumpers", "thing.start-minor-protrusion")),
        claim("thing.robot", "MASS", c["mass"]["max"], "lb", excludes=("thing.bumpers", "thing.battery", "thing.location-tag")),
    ]
    why = (f"DESIGN INTENT, not inspection evidence: worst-case value from the concept premise kickoff/concepts/{c['id']}.json "
           f"(perimeter 2 x ({b['frameLength']['value']:g} + {b['frameWidth']['value']:g}) in, stowed and in-match height"
           f"{' including the 0.17 m climb lift the rehearsal applies' if c.get('endgame') else ''}, reach, mass budget max). "
           "Replace with measured claims at inspection.")
    # 2024 has an open dispute (dispute.onstage-item-g), so the screen has two named readings and no base reading;
    # the robot-size claims are the same under both.
    coverage = [{"rule": r, "reading": reading, "claims": idx, "basis": why} for reading in READINGS for r, idx in (
        ("limit.r104-perimeter", [0]), ("limit.r104-height", [1]), ("limit.g413-a", [2]),
        ("limit.r105", [3]), ("limit.g413-b", [3]), ("limit.r102", [4]), ("limit.r103", [5]))]
    return rows, coverage


def main() -> None:
    plugin = Path(os.environ["AGENT_FRC_PLUGIN"])
    out_dir = KICKOFF / "limits"
    (out_dir / "claims").mkdir(parents=True, exist_ok=True)
    summary = {}
    for cid in CANDIDATES:
        c = json.loads((KICKOFF / "concepts" / f"{cid}.json").read_text(encoding="utf-8"))
        rows, cov = claims_for(c)
        cp, vp = out_dir / "claims" / f"{cid}.claims.json", out_dir / "claims" / f"{cid}.coverage.json"
        cp.write_bytes((json.dumps(rows, indent=2) + "\n").encode("utf-8"))
        vp.write_bytes((json.dumps(cov, indent=2) + "\n").encode("utf-8"))
        proc = subprocess.run(["node", str(plugin / "scripts" / "concept-check.mjs"), f"kickoff/concepts/{cid}.json",
                               "--season", "2024", "--kernel-revision", KERNEL, "--event", "event.regional-district",
                               "--claims", cp.relative_to(ROOT).as_posix(), "--coverage", vp.relative_to(ROOT).as_posix()],
                              cwd=ROOT, capture_output=True, text=True)
        if proc.returncode != 0:
            raise SystemExit(f"concept:check failed for {cid}: {proc.stderr[-800:] or proc.stdout[-800:]}")
        report = json.loads(proc.stdout)
        (out_dir / f"{cid}.json").write_bytes((json.dumps(report, indent=1) + "\n").encode("utf-8"))
        keep = {"limit.r104-perimeter", "limit.r104-height", "limit.g413-a", "limit.r105", "limit.g413-b", "limit.r102", "limit.r103"}
        rows_out = {}
        for rd in report["limits"]["reply"]["readings"]:
            for f in rd["findings"]:
                if f["rule"] in keep:
                    rows_out.setdefault(f["rule"], set()).add((f["status"], json.dumps(f["margin"])))
        statuses = {}
        for rd in report["limits"]["reply"]["readings"]:
            for f in rd["findings"]:
                statuses[f["status"]] = statuses.get(f["status"], 0) + 1
            break
        summary[cid] = {"screened": {r: sorted(v) for r, v in rows_out.items()}, "allStatusesFirstReading": statuses}
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
