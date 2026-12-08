"""Rehearse the 2024 concept candidates in B1 and score them with the project adapter.

Run with the prepared game runtime's interpreter from the project root, with PYTHON set to that interpreter and
AGENT_FRC_PLUGIN set to the installed plugin root (the plugin is the agent's tool; the project never vendors it):

    <runtime python> scripts/run_study_2024.py [--seeds 4] [--workers 6] [--set B1:<dot.path>=<value> ...] [--tag NAME]

For every candidate, context and field seed it runs `concept-rehearsal.mjs match --mode kinematic` with B1 swapped
to the candidate (everything else in the context fixed), then scores the match with scripts/score_crescendo.py.
Raw match files go to artifacts/runs/ (ignored). The compact results go to kickoff/evidence/<tag>.json.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import statistics
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from score_crescendo import score_result  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
KICKOFF = ROOT / "kickoff"
RUNS = ROOT / "artifacts" / "runs"
HALF_M = 0.4064  # 26 in frame / 2 + 3 in bumper, every robot in the study

CANDIDATES = {
    "reference": ("cast/bots/regional-shooter.json", "cast/behaviors/speaker-cycler.json"),
    "fixed-sub": ("concepts/fixed-sub.json", "concepts/behaviors/cycler-no-climb.json"),
    "pivot-climb": ("concepts/pivot-climb.json", "concepts/behaviors/cycler-climb.json"),
    "turret-mover": ("concepts/turret-mover.json", "concepts/behaviors/cycler-climb.json"),
}
CONTEXTS = ("regional-subwoofer", "regional-podium", "strong-defended-podium")


def run_one(candidate: str, context: str, seed: int, sets: list[str], tag: str, extra: tuple = (), suffix: str = "") -> dict:
    bot, behavior = CANDIDATES[candidate]
    slug = "--" + "_".join(re.sub(r"[^A-Za-z0-9.]+", "-", s) for s in sets) if sets else ""
    out = RUNS / tag / f"{candidate}--{context}--s{seed}{slug}{suffix}.json"  # distinct per premise and partner set
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["node", str(Path(os.environ["AGENT_FRC_PLUGIN"]) / "scripts" / "concept-rehearsal.mjs"), "match",
           "--scenario", f"scenario-{context}.json", "--mode", "kinematic", "--seed", str(seed),
           "--swap-bot", f"B1={bot}", "--swap-behavior", f"B1={behavior}", "--json-out", str(out)]
    for s in sets:
        cmd += ["--set", s]
    cmd += list(extra)
    proc = subprocess.run(cmd, cwd=KICKOFF, capture_output=True, text=True)
    if proc.returncode != 0 or not out.exists():
        return {"candidate": candidate, "context": context, "seed": seed, "error": (proc.stderr or proc.stdout)[-600:]}
    result = json.loads(out.read_text(encoding="utf-8"))
    scenario = json.loads((KICKOFF / f"scenario-{context}.json").read_text(encoding="utf-8"))
    scored = score_result(result, scenario, {r["id"]: (HALF_M, HALF_M) for r in scenario["robots"]})
    reading = next(iter(scored["adapted"].values()))
    readings_agree = all(v == reading for v in scored["adapted"].values())
    tb = result["summary"]["timeBuckets"]["B1"]
    return {
        "candidate": candidate, "context": context, "seed": seed,
        "blue": reading["BLUE"], "red": reading["RED"], "margin": reading["BLUE"] - reading["RED"],
        "readingsAgree": readings_agree,
        "b1": scored["counts"]["B1"] | {"shots": result["summary"]["shotCounts"]["B1"],
                                        "captured": result["summary"]["capturedCounts"]["B1"],
                                        "latchedAtS": result["summary"]["latchedAtS"].get("B1"),
                                        "deliverS": tb["deliverS"], "travelEmptyS": tb["travelEmptyS"],
                                        "travelLoadedS": tb["travelLoadedS"], "idleOrDisabledS": tb["idleOrDisabledS"],
                                        "endgameS": tb["endgameS"]},
        "blueSpeaker": sum(c["speakerAuto"] + c["speakerTeleop"] for r, c in scored["counts"].items() if r.startswith("B")),
        "native": scored["native"],
        "violations": sorted({v["rule"] + ":" + v["robot"] for v in result["liveViolations"]}),
    }


def provenance() -> dict:
    """Pin what produced the runs: plugin version, kernel revision and the bytes of every input file."""
    plugin = Path(os.environ["AGENT_FRC_PLUGIN"])
    version = json.loads((plugin / "package.json").read_text(encoding="utf-8"))["version"]
    files = sorted({p for c in CANDIDATES.values() for p in c} | {f"scenario-{c}.json" for c in CONTEXTS} |
                   {"field/corridor-graph.json", "game/2024/provenance.json"} |
                   {p.relative_to(KICKOFF).as_posix() for d in ("cast", "partners") for p in (KICKOFF / d).rglob("*.json")})
    return {"agentFrc": version,
            "kernelRevision": json.loads((KICKOFF / "game/2024/provenance.json").read_text(encoding="utf-8"))["kernelRevision"],
            "inputs": {f: hashlib.sha256((KICKOFF / f).read_bytes()).hexdigest() for f in files},
            "scorer": hashlib.sha256((ROOT / "scripts" / "score_crescendo.py").read_bytes()).hexdigest()}


def summarize(rows: list[dict]) -> dict:
    ok = [r for r in rows if "error" not in r]
    by = {}
    for r in ok:
        by.setdefault(r["candidate"], {}).setdefault(r["context"], {})[r["seed"]] = r
    out = {"candidates": {}, "paired": {}}
    for cand, ctxs in by.items():
        margins = [r["margin"] for c in ctxs.values() for r in c.values()]
        out["candidates"][cand] = {
            "meanMargin": round(statistics.fmean(margins), 2), "n": len(margins), "worstMargin": min(margins),
            "byContext": {ctx: round(statistics.fmean(r["margin"] for r in c.values()), 2) for ctx, c in ctxs.items()},
            "meanB1Speaker": round(statistics.fmean(r["b1"]["speakerAuto"] + r["b1"]["speakerTeleop"] for c in ctxs.values() for r in c.values()), 2),
            "climbs": sum(1 for c in ctxs.values() for r in c.values() if r["b1"]["onstage"]),
        }
    names = list(by)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            diffs = [by[a][ctx][s]["margin"] - by[b][ctx][s]["margin"]
                     for ctx in by[a] if ctx in by[b] for s in by[a][ctx] if s in by[b][ctx]]
            if len(diffs) > 1:
                out["paired"][f"{a} - {b}"] = {"meanDiff": round(statistics.fmean(diffs), 2),
                                                "stdErr": round(statistics.stdev(diffs) / len(diffs) ** 0.5, 2),
                                                "aWins": sum(d > 0 for d in diffs), "n": len(diffs)}
    out["errors"] = [r for r in rows if "error" in r]
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, default=4)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--set", action="append", default=[])
    ap.add_argument("--tag", default="matrix")
    ap.add_argument("--candidates", default=",".join(CANDIDATES))
    ap.add_argument("--contexts", default=",".join(CONTEXTS))
    a = ap.parse_args()
    jobs = [(c, ctx, s) for c in a.candidates.split(",") for ctx in a.contexts.split(",") for s in range(1, a.seeds + 1)]
    with ThreadPoolExecutor(a.workers) as pool:
        rows = list(pool.map(lambda j: run_one(*j, a.set, a.tag), jobs))
    doc = {"schema": "agent-frc-2024-poc/concept-matrix@1", "tag": a.tag, "sets": a.set, "seeds": a.seeds,
           "provenance": provenance(),
           "basis": "B1 swapped to each candidate; contexts, starts, stock and peers fixed; paired by context and field "
                    "seed. Points from scripts/score_crescendo.py (asserted SPEAKER NOTES, LEAVE, latched ONSTAGE).",
           "summary": summarize(rows), "runs": rows}
    path = KICKOFF / "evidence" / f"{a.tag}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((json.dumps(doc, indent=1) + "\n").encode("utf-8"))
    print(json.dumps(doc["summary"], indent=1))


if __name__ == "__main__":
    main()
