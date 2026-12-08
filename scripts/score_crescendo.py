"""Project scoring adapter for 2024 CRESCENDO rehearsals (owner decision of 2026-12-07: hybrid scoring).

The installed frc-design-kernel (dbf91e7) cannot pay a 2024 SPEAKER NOTE: the 2024 field has no SPEAKER opening
geometry, so every passage stays undecided. Its kinematic rehearsal also credits ONSTAGE to every robot and never
credits LEAVE. This adapter reads the physical record of one `concept-rehearsal.mjs match` result and writes a
native match log that the kernel's own scorer (`game_model.batch.score_logs`, the code behind
`python -m game_model score`) pays:

- SPEAKER NOTE (not AMPLIFIED), from each recorded passage at `thing.speaker <alliance> 1`. ASSERTED: the
  rehearsal decides a hit by a draw against the concept's success fraction, not by the NOTE crossing an opening.
- LEAVE, when a robot's bumpers are entirely outside its own ROBOT STARTING ZONE at a frame in AUTO.
- ONSTAGE (not SPOTLIT), for a robot the rehearsal latched to its chain.

Not scored, the same for every robot: the AMP, AMPLIFICATION, Coopertition, the TRAP, HIGH NOTES, PARK, SPOTLIT and
HARMONY, and fouls. Run with the prepared game runtime's interpreter.
"""

from __future__ import annotations

import json
import sys
from math import atan2, cos, sin
from pathlib import Path

from game_model.batch import score_logs
from game_model.installed import load_installed

AUTO_END_S = 15.0
TELEOP_START_S = 18.0
START_ZONE_X_MIN = 6.337  # zone.robot-starting-zone blue 1 (RED mirrors x)
_SEASON = None


def season():
    global _SEASON
    if _SEASON is None:
        _SEASON = load_installed("2024")
    return _SEASON


def _footprint_x(pose, half_x, half_y):
    x, y, _z, qw, _qx, _qy, qz = pose
    yaw = 2.0 * atan2(qz, qw)
    c, s = cos(yaw), sin(yaw)
    return [x + c * dx - s * dy for dx, dy in ((half_x, half_y), (half_x, -half_y), (-half_x, half_y), (-half_x, -half_y))]


def match_log(result: dict, scenario: dict, halves: dict[str, tuple[float, float]]) -> tuple[dict, dict]:
    """The native match log and the physical counts behind it."""
    robots = {r["id"]: r for r in scenario["robots"]}
    happened = {"BLUE": [], "RED": []}
    counts = {rid: {"speakerAuto": 0, "speakerTeleop": 0, "speakerDelay": 0, "leave": False, "onstage": False}
              for rid in robots}
    passages = [e for e in result["nativeOutcome"]["readings"][0]["events"] if e["key"].startswith("thing.speaker ")]
    for e in passages:
        rid = e["robot"]
        own = robots[rid]["alliance"].lower()
        if e["key"] != f"thing.speaker {own} 1":
            continue  # a passage through the opponent's SPEAKER pays nothing
        t = float(e["at"])
        key = "speakerAuto" if t < AUTO_END_S else ("speakerTeleop" if t >= TELEOP_START_S else "speakerDelay")
        counts[rid][key] += 1
    for f in result["frames"]:
        if f["t"] > AUTO_END_S:
            break
        for rid, pose in f["robotPoses"].items():
            if counts[rid]["leave"]:
                continue
            xs = _footprint_x(pose, *halves[rid])
            blue = robots[rid]["alliance"] == "BLUE"
            if (max(xs) < START_ZONE_X_MIN) if blue else (min(xs) > -START_ZONE_X_MIN):
                counts[rid]["leave"] = True
    latched = result["summary"].get("latchedAtS", {})
    for rid in robots:
        counts[rid]["onstage"] = latched.get(rid) is not None
    for al in ("BLUE", "RED"):  # SPEAKER NOTE is an ALLIANCE achievement: no robot number
        for period, key in (("period.auto", "speakerAuto"), ("period.teleop", "speakerTeleop")):
            n = sum(c[key] for rid, c in counts.items() if robots[rid]["alliance"] == al)
            if n:
                happened[al].append({"achievement": "ach.speaker-note", "period": period, "robot": None, "count": n})
    for rid, c in counts.items():
        al, slot = robots[rid]["alliance"], robots[rid]["slot"]
        rows = happened[al]
        if c["leave"]:
            rows.append({"achievement": "ach.leave", "period": "period.auto", "robot": slot, "count": 1})
        if c["onstage"]:  # ONSTAGE (not SPOTLIT) counts only while ONSTAGE holds, so both are listed
            rows.append({"achievement": "ach.onstage", "period": "period.teleop", "robot": slot, "count": 1})
            rows.append({"achievement": "ach.onstage-not-spotlit", "period": "period.teleop", "robot": slot, "count": 1})
    log = {"level": scenario.get("matchLevel", "QUALIFICATION"), "events": scenario.get("physicalEvents", []),
           "alliances": [{"alliance": al, "happened": happened[al], "penalties": []} for al in ("RED", "BLUE")]}
    return log, counts


def points(scored: dict) -> dict:
    """Match points per alliance under each reading of the kernel's open disputes."""
    if "error" in scored:
        raise SystemExit(f"game_model score refused the adapted log: {scored['error']}")
    out = {}
    for rd in scored["readings"]:
        out[rd["reading"]] = {al: rd["alliances"][al]["match_points"]["si"] for al in ("BLUE", "RED")} \
            if isinstance(rd.get("alliances"), dict) else rd
    return out


def score_result(result: dict, scenario: dict, halves: dict) -> dict:
    log, counts = match_log(result, scenario, halves)
    scored = score_logs(season(), [log])[0]
    return {"log": log, "counts": counts, "adapted": points(scored),
            "native": {"BLUE": result["summary"]["blueMatchPoints"], "RED": result["summary"]["redMatchPoints"],
                       "credits": result["summary"].get("creditCounts", {})}}


if __name__ == "__main__":
    res = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    scen = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    hv = {r["id"]: (0.406, 0.406) for r in scen["robots"]}
    print(json.dumps(score_result(res, scen, hv), indent=1))
