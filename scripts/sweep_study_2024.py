"""Single-premise sweeps and the climb contrast for the 2024 concept candidates.

Run like scripts/run_study_2024.py (runtime interpreter, PYTHON and AGENT_FRC_PLUGIN set). Each sweep changes one
quantity of B1's concept with `--set B1:<path>=<value>` and replays the same contexts and field seeds as the base,
so every difference is paired. The climb contrast replays a climbing candidate with the no-climb behavior.
Writes kickoff/evidence/sweeps.json.
"""

from __future__ import annotations

import json
import statistics
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_study_2024 as study  # noqa: E402

CONTEXTS = ("regional-subwoofer", "regional-podium")
SEEDS = (1, 2)
SWEEPS = [
    # (candidate, label, dot path, values)
    ("fixed-sub", "Shot success", "outputs.0.successFraction.value", (0.75, 0.98)),
    ("pivot-climb", "Shot success", "outputs.0.successFraction.value", (0.7, 0.95)),
    ("turret-mover", "Stationary shot success", "outputs.0.successFraction.value", (0.7, 0.95)),
    ("turret-mover", "Moving shot success", "outputs.0.ranged.firesWhileMoving.successFraction.value", (0.5, 0.85)),
    ("pivot-climb", "Top speed m/s", "drive.topSpeed.value", (3.6, 5.0)),
    ("turret-mover", "Top speed m/s", "drive.topSpeed.value", (3.6, 5.0)),
    ("pivot-climb", "Climb time s", "endgame.climbTime.value", (1.5, 6.0)),
    ("turret-mover", "Launch speed cap m/s (range)", "outputs.0.ranged.launchSpeed.max", (6.3, 8.5)),
]
VARIANTS = {"pivot-climb": "concepts/behaviors/cycler-no-climb.json", "turret-mover": "concepts/behaviors/cycler-no-climb.json"}


def run(candidate, context, seed, sets, tag, behavior=None):
    if behavior:
        saved = study.CANDIDATES[candidate]
        study.CANDIDATES[candidate + "@no-climb"] = (saved[0], behavior)
        candidate = candidate + "@no-climb"
    return study.run_one(candidate, context, seed, sets, tag)


def main() -> None:
    jobs = []
    for cand, label, path, values in SWEEPS:
        for v in values:
            for ctx in CONTEXTS:
                for s in SEEDS:
                    jobs.append(((cand, ctx, s, [f"B1:{path}={v}"], "sweeps"), (cand, label, path, v)))
    for cand, behavior in VARIANTS.items():
        for ctx in CONTEXTS + ("strong-defended-podium",):
            for s in (1, 2, 3, 4):
                jobs.append(((cand, ctx, s, [], "sweeps"), (cand, "Skip the climb", "behavior", behavior)))
    with ThreadPoolExecutor(8) as pool:
        rows = list(pool.map(lambda j: run(*j[0][:4], j[0][4], j[1][3] if j[1][2] == "behavior" else None), jobs))
    base = {(r["candidate"], r["context"], r["seed"]): r for r in json.load(open(study.KICKOFF / "evidence" / "matrix.json"))["runs"]}
    table = {}
    for (args, meta), r in zip(jobs, rows):
        cand, ctx, seed = args[0], args[1], args[2]
        key = (meta[0], meta[1], str(meta[3]) if meta[2] != "behavior" else "no climb")
        if "error" in r:
            table.setdefault(key, {"errors": []})["errors"] = table[key].get("errors", []) + [r["error"]]
            continue
        b = base[(cand, ctx, seed)]
        table.setdefault(key, {"diffs": [], "b1Speaker": []})
        table[key]["diffs"].append(r["margin"] - b["margin"])
        table[key]["b1Speaker"].append(r["b1"]["speakerAuto"] + r["b1"]["speakerTeleop"])
    out = []
    for (cand, label, value), t in table.items():
        d = t.get("diffs", [])
        out.append({"candidate": cand, "premise": label, "value": value, "n": len(d),
                    "meanMarginChange": round(statistics.fmean(d), 2) if d else None,
                    "stdErr": round(statistics.stdev(d) / len(d) ** 0.5, 2) if len(d) > 1 else None,
                    "meanB1Speaker": round(statistics.fmean(t["b1Speaker"]), 2) if d else None,
                    "errors": t.get("errors", [])})
    doc = {"schema": "agent-frc-2024-poc/concept-sweeps@1", "provenance": study.provenance(),
           "basis": "One premise changed per row; the change in B1's alliance margin against the base candidate in "
                    "kickoff/evidence/matrix.json, paired by context and field seed. Sweeps: regional SUBWOOFER and "
                    "PODIUM contexts, seeds 1-2. Climb contrast: all three contexts, seeds 1-4.",
           "rows": out, "runs": rows}
    (study.KICKOFF / "evidence" / "sweeps.json").write_bytes((json.dumps(doc, indent=1) + "\n").encode("utf-8"))
    for r in out:
        print(f"{r['candidate']:13s} {r['premise']:30s} {r['value']:>9s}  n={r['n']:2d}  dMargin={r['meanMarginChange']}  se={r['stdErr']}  B1 NOTES={r['meanB1Speaker']}  err={len(r['errors'])}")


if __name__ == "__main__":
    main()
