"""Compare climbing with not climbing for each candidate, from paired match traces in experiments/endgame/runs/.

The native 2024 referee at kernel 8bd82df never pays ONSTAGE in a kinematic rehearsal (a latch is not observed
when it happens and the microphones are never asserted unlit). This project adapter therefore adds ONSTAGE
points to the native paid margin:

  adjusted margin = native BLUE - native RED + 3 if B1 latched before the end of TELEOP (153 s)

Only B1's own climb is counted: every other robot plays the non-climbing cycler. HARMONY (2 points for two
robots on one chain) and SPOTLIT are not counted; a TRAP is not modelled. The B1 NOTES column counts B1's own
credited SPEAKER passages on the native receipt.

Usage: python scripts/score_endgame_2024.py   (writes experiments/endgame/results.json and prints a table)
"""

from __future__ import annotations

import json
import re
import statistics
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT / "artifacts" / "endgame" / "runs"  # 12 MB per match: kept out of Git
ONSTAGE_POINTS = 3
TELEOP_END_S = 153.0


def read(path: Path) -> dict:
    r = json.loads(path.read_text(encoding="utf-8"))
    s = r["summary"]
    events = r["nativeOutcome"]["readings"][0]["events"]
    latched = s["latchedAtS"].get("B1")
    climbed = latched is not None and latched < TELEOP_END_S
    native = s["blueMatchPoints"] - s["redMatchPoints"]
    return {
        "native": native,
        "adjusted": native + (ONSTAGE_POINTS if climbed else 0),
        "latchedAtS": latched,
        "b1Notes": sum(1 for e in events if e.get("robot") == "B1" and e.get("credited")),
    }


def main() -> int:
    cells: dict[str, dict[int, dict]] = defaultdict(dict)
    for p in sorted(RUNS.glob("*-s*.json")):
        m = re.fullmatch(r"(.+)-s(\d+)\.json", p.name)
        cells[m.group(1)][int(m.group(2))] = read(p)
    out = {"basis": __doc__.strip().splitlines()[0], "onstagePoints": ONSTAGE_POINTS, "cells": {}, "pairs": {}}
    for tag, seeds in sorted(cells.items()):
        adj = [v["adjusted"] for v in seeds.values()]
        out["cells"][tag] = {
            "seeds": sorted(seeds), "meanNative": statistics.mean(v["native"] for v in seeds.values()),
            "meanAdjusted": statistics.mean(adj), "b1NotesMean": statistics.mean(v["b1Notes"] for v in seeds.values()),
            "climbs": sum(1 for v in seeds.values() if v["latchedAtS"] is not None and v["latchedAtS"] < TELEOP_END_S),
            "latchedAtS": [seeds[s]["latchedAtS"] for s in sorted(seeds)],
        }
    # Paired lift of each climbing behavior over the same robot's no-climb runs, seed by seed.
    for tag in cells:
        robot, _, variant = tag.partition("-")
        if variant == "nocl" or f"{robot}-nocl" not in cells:
            continue
        base = cells[f"{robot}-nocl"]
        diffs = [cells[tag][s]["adjusted"] - base[s]["adjusted"] for s in sorted(cells[tag]) if s in base]
        out["pairs"][tag] = {
            "vs": f"{robot}-nocl", "liftPerSeed": diffs, "meanLift": statistics.mean(diffs) if diffs else None,
            "sd": statistics.stdev(diffs) if len(diffs) > 1 else None,
            "noteCost": statistics.mean(base[s]["b1Notes"] - cells[tag][s]["b1Notes"] for s in cells[tag] if s in base),
        }
    (ROOT / "experiments" / "endgame" / "results.json").write_bytes((json.dumps(out, indent=2) + "\n").encode("utf-8"))
    print(f"{'cell':22} {'native':>7} {'adjusted':>9} {'B1 NOTES':>9} climbs  latched")
    for tag, c in out["cells"].items():
        print(f"{tag:22} {c['meanNative']:7.1f} {c['meanAdjusted']:9.1f} {c['b1NotesMean']:9.1f}   {c['climbs']}/{len(c['seeds'])}   {c['latchedAtS']}")
    print()
    for tag, p in out["pairs"].items():
        print(f"{tag:22} lift {p['meanLift']:+.1f} (per seed {p['liftPerSeed']}, sd {p['sd']}), B1 NOTES given up {p['noteCost']:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
