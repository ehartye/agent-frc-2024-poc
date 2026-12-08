"""Build the 2024 CRESCENDO Kickoff rehearsal inputs from the installed frc-design-kernel.

Run with the prepared game runtime's interpreter, from the project root:

    <runtime python> scripts/build_kickoff_2024.py

Writes, under kickoff/:
  game/2024/   pinned copies of the kernel's 2024 snapshot and field geometry, with provenance.json
  field/       corridor-graph.json (lanes, STAGE legs, the under-STAGE lane)
  scenario-*.json  six-robot qualification matches for concept-rehearsal

Every number this script invents is a project premise; each carries its basis in the output.
The field frame is the kernel's: metres, BLUE's SPEAKER and ROBOT STARTING ZONE at +x, RED's at -x,
the field mirrored across x = 0 (y is the same for both alliances). Each alliance's SOURCE is at the
far end, in the opponent's half.
"""

from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

import game_model_seasons
from game_model.geometry import read_geometry

ROOT = Path(__file__).resolve().parent.parent
KICKOFF = ROOT / "kickoff"
KERNEL_REVISION = "dbf91e7e05d74f64ea184ec51bedd8c72eb46eae"
SEASON_DIR = Path(game_model_seasons.__file__).parent / "2024"

NOTE_RADIUS_M = 0.1778  # dim.note-outside-diameter 14 in nominal (kernel, of thing.note-outside), manual 5.7
NOTE_MASS_KG = 0.2353  # dim.note-mass 8.3 oz nominal (kernel), manual 5.7
SOURCE_NOTES = 45  # supply.notes-source-area: 45-48 per alliance (kernel), manual 6.3.4

# Sourced field positions (kernel dbf91e7 2024 geometry, BLUE side; RED mirrors x).
SUBWOOFER_FRONT_X = 7.352  # thing.subwoofer blue 1 plan x min
SPEAKER_Y = -1.44  # thing.subwoofer blue 1 plan y -2.492..-0.393 centre; AprilTag 7 at y -1.44
SPEAKER_OPENING_XYZ = (7.95, SPEAKER_Y, 2.05)  # hood front edge x 7.795, hood band 1.984 m up; opening 1.98-2.11 m
PODIUM_FACE_X = 5.197  # thing.truss-legs blue 1 (PODIUM leg) plan x max
UNDER_STAGE_M = 0.711  # thing.stage-core / core-gusset band min: underside of the STAGE
CHAIN_CENTER_X = 2.51  # thing.stage blue 1 centre-chain piece x 2.498..2.525, band 0.718..1.179
START_ZONE_X_MIN = 6.337  # zone.robot-starting-zone blue 1
SOURCE_XY = (-6.95, 3.15)  # in zone.source-zone blue 1 (x -8.271..-6.388, y 2.475..4.106), in front of the CHUTE
WING_NOTES_Y = (0.0, -1.447, -2.896)  # thing.spike-mark-wing blue 1..3, x 5.21..5.54
WING_NOTE_X = 5.375
CENTER_NOTES_Y = (3.352, 1.676, 0.0, -1.676, -3.352)  # thing.spike-mark-center 1..5 at x 0
OFF_FIELD_X = 40.0  # scored NOTES leave the FIELD through the SPEAKER (route.note-through-speaker)

HALF_EXTENT_M = 0.35 + 0.08  # reference body: 0.70 m frame + 0.08 m bumper
SHOOT_SPOTS = {
    # 0.65 m short of the SUBWOOFER face: the engine counts a robot within 0.42 m of the spot as there, loads no
    # field obstacles, and a robot pushed onto the SUBWOOFER has no ballistic solution and stalls.
    "subwoofer": (round(SUBWOOFER_FRONT_X - 0.652, 3), SPEAKER_Y),
    "podium": (round(PODIUM_FACE_X + HALF_EXTENT_M + 0.05, 3), 0.0),
}


def write_lf(path: Path, text: str) -> None:
    """Write UTF-8 with LF line ends on every OS, so the sha256 pins match the committed bytes."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def copy_game() -> dict:
    out = KICKOFF / "game" / "2024"
    if out.exists():
        shutil.rmtree(out)
    (out / "field").mkdir(parents=True)
    shutil.copy2(SEASON_DIR / "snapshot.json", out / "snapshot.json")
    for name in ("authored.json", "cad.json", "extracted.json"):
        shutil.copy2(SEASON_DIR / "field" / name, out / "field" / name)
    files = {p.relative_to(out).as_posix(): sha256(p) for p in sorted(out.rglob("*.json"))}
    prov = {
        "schema": "agent-frc-2024-poc/kernel-copy@1",
        "kernelRepository": "https://github.com/ehartye/frc-design-kernel.git",
        "kernelRevision": KERNEL_REVISION,
        "season": "2024",
        "basis": "Verbatim copies of game_model_seasons/2024 from the runtime prepared by Agent FRC 0.165.0; "
                 "concept-rehearsal scenarios name a snapshot path and field directory, not a season key.",
        "files": files,
    }
    write_lf(out / "provenance.json", json.dumps(prov, indent=2) + "\n")
    return prov


def check_geometry() -> None:
    """Fail loudly if the kernel geometry no longer matches the numbers this script hard-codes."""
    field = read_geometry(SEASON_DIR / "field")

    def plan(of: str, alliance: str = "BLUE", copy: int = 1, piece: int = 0):
        item = next(i for i in field.items if i.of == of and getattr(i.alliance, "name", "") == alliance and i.copy == copy)
        return item.pieces[piece]

    sub = plan("thing.subwoofer")
    if abs(min(p[0] for p in sub.plan) - SUBWOOFER_FRONT_X) > 0.01:
        raise SystemExit("SUBWOOFER moved; re-derive the scenario")
    leg = plan("thing.truss-legs")
    if abs(max(p[0] for p in leg.plan) - PODIUM_FACE_X) > 0.01:
        raise SystemExit("PODIUM leg moved; re-derive the scenario")
    zone = plan("zone.robot-starting-zone")
    if abs(min(p[0] for p in zone.plan) - START_ZONE_X_MIN) > 0.01:
        raise SystemExit("ROBOT STARTING ZONE moved; re-derive the scenario")
    if abs(plan("thing.stage-core").band[0] - UNDER_STAGE_M) > 0.005:
        raise SystemExit("STAGE underside changed; re-derive the scenario")
    for i, y in enumerate(WING_NOTES_Y, start=1):
        p = plan("thing.spike-mark-wing", copy=i)
        if abs(sum(q[1] for q in p.plan) / len(p.plan) - y) > 0.02:
            raise SystemExit("wing spike marks moved; re-derive the scenario")
    if any(i.kind.name == "OPENING" for i in field.items if i.of in ("thing.speaker", "thing.amp")):
        print("NOTE: the kernel now models a SPEAKER or AMP opening; revisit the project scoring adapter.")


def mirror(p):
    return (-p[0], p[1])


def corridor_graph() -> dict:
    # BLUE-half nodes; the RED half mirrors x. Shared midfield nodes at x 0.
    blue = {
        "sub": (*SHOOT_SPOTS["subwoofer"], "wing"),
        "podium": (*SHOOT_SPOTS["podium"], "wing"),
        "start-n": (6.9, 1.6, "wing"),
        "start-s": (6.9, -3.1, "wing"),
        "wing-n": (5.6, 2.45, "wing"),
        "wing-c": (5.9, -0.75, "wing"),
        "wing-s": (5.6, -3.35, "wing"),
        "stage-in": (5.45, -0.95, "wing"),  # gap between the PODIUM leg (y +-0.305) and the AMP-side leg
        "stage-mid": (3.75, -0.55, "stage"),
        "stage-out": (1.95, 0.0, "field"),  # under the centre chain (band from 0.718 m)
        "lane-n": (3.0, 2.55, "field"),
        "lane-s": (3.0, -2.75, "field"),
        "mid-n": (1.2, 2.55, "field"),
        "mid-s": (1.2, -2.75, "field"),
        "red-source": (6.95, 3.15, "source"),  # RED's SOURCE sits at BLUE's end
    }
    nodes = []
    for side, f in (("b", lambda p: p), ("r", mirror)):
        for nid, (x, y, region) in blue.items():
            px, py = f((x, y))
            nodes.append({"id": f"{side}-{nid}", "x_m": round(px, 4), "y_m": round(py, 4), "region": region})
    for i, y in enumerate(CENTER_NOTES_Y, start=1):
        nodes.append({"id": f"c{i}", "x_m": 0.0, "y_m": y, "region": "field"})
    under = {"max_height_m": UNDER_STAGE_M, "tag": "under-stage"}
    rows = [
        ("sub", "wing-c", {}), ("sub", "start-s", {}), ("sub", "podium", {}), ("podium", "wing-c", {}),
        ("start-n", "sub", {}), ("start-n", "wing-n", {}), ("start-n", "podium", {}), ("start-n", "red-source", {}),
        ("start-s", "wing-s", {}), ("wing-c", "wing-s", {}), ("wing-c", "stage-in", {}), ("podium", "wing-n", {}),
        ("wing-n", "lane-n", {}), ("wing-s", "lane-s", {}), ("lane-n", "mid-n", {}), ("lane-s", "mid-s", {}),
        ("wing-n", "red-source", {}),
        ("stage-in", "stage-mid", under), ("stage-mid", "stage-out", under),
    ]
    edges = []
    for side in ("b", "r"):
        for a, b, extra in rows:
            edges.append({"from": f"{side}-{a}", "to": f"{side}-{b}", **extra})
        edges += [{"from": f"{side}-mid-n", "to": "c1"}, {"from": f"{side}-mid-n", "to": "c2"},
                  {"from": f"{side}-stage-out", "to": "c2"}, {"from": f"{side}-stage-out", "to": "c3"},
                  {"from": f"{side}-stage-out", "to": "c4"}, {"from": f"{side}-mid-s", "to": "c4"},
                  {"from": f"{side}-mid-s", "to": "c5"}]
    edges += [{"from": f"c{i}", "to": f"c{i + 1}"} for i in range(1, 5)]
    edges += [{"from": "b-mid-n", "to": "r-mid-n"}, {"from": "b-mid-s", "to": "r-mid-s"}]
    zones = [{"id": f"under-stage-{side}", "x_min_m": x0, "x_max_m": x1, "y_min_m": -1.557, "y_max_m": 1.557,
              "max_height_m": UNDER_STAGE_M} for side, (x0, x1) in (("blue", (2.398, 5.095)), ("red", (-5.095, -2.398)))]
    return {
        "basis": "Hand-derived from kernel dbf91e7 2024 geometry: SUBWOOFER front x 7.352, PODIUM leg face x 5.197, "
                 "STAGE legs (thing.truss-legs), STAGE underside 0.711 m (thing.stage-core band), STAGE ZONE x 2.398-5.095 "
                 "|y| < 1.557, centre chain x 2.51 from 0.718 m, SOURCE ZONE at the far end. The under-STAGE lane enters "
                 "between the PODIUM leg and the AMP-side leg; a robot taller than 0.711 m must use the side lanes.",
        # ceiling_zones are left out on purpose: with them, a too-tall robot that a direct-line replan carried into a
        # STAGE ZONE stopped there for the rest of the match (no eligible behavior). The under-STAGE height limit is
        # kept on the graph edges; stage_intrusions() in run_study_2024.py counts any frame a too-tall robot spends
        # under a STAGE.
        "nodes": nodes, "edges": edges, "ceiling_zones": [],
        "stageZonesForAudit": zones,
    }


def stock(starts: dict) -> list[dict]:
    rows = []
    for side, f in (("blue", lambda p: p), ("red", mirror)):
        for i, y in enumerate(WING_NOTES_Y, start=1):
            x, py = f((WING_NOTE_X, y))
            rows.append({"id": f"wing-{side}-{i}", "kind": "piece.note", "at": [x, py, 0.025], "area": f"zone.wing {side} 1"})
        sx, sy = f(SOURCE_XY)
        for k in range(SOURCE_NOTES):
            # PREMISE: the HUMAN PLAYER keeps NOTES ready at the CHUTE exit; modelled as a stack at one point.
            rows.append({"id": f"src-{side}-{k + 1}", "kind": "piece.note", "at": [sx, sy, 0.025],
                         "area": f"zone.source-zone {side} 1"})
    for i, y in enumerate(CENTER_NOTES_Y, start=1):
        rows.append({"id": f"center-{i}", "kind": "piece.note", "at": [0.0, y, 0.025], "area": "zone.field"})
    for rid, (xy, alliance, _slot) in starts.items():
        # PREMISE: the preloaded NOTE (supply.notes-preload, 0-1 per robot) sits under the robot at its start
        # pose; the engine has no preload, so each robot takes it in the first tick.
        rows.append({"id": f"pre-{rid}", "kind": "piece.note", "at": [xy[0], xy[1], 0.025],
                     "area": f"zone.wing {alliance.lower()} 1"})
    return rows


STARTS = {
    # Bumpers entirely in zone.robot-starting-zone (x >= 6.337 m, -3.655 <= y <= 3.59) at MATCH_START (req.g303-d),
    # at any heading: the engine may turn a robot in the first tick, and a turned 32 in square reaches 0.574 m.
    "B1": ([6.95, SPEAKER_Y], "BLUE", 1), "B2": ([6.95, 1.2], "BLUE", 2), "B3": ([6.95, -3.0], "BLUE", 3),
    "R1": ([-6.95, SPEAKER_Y], "RED", 1), "R2": ([-6.95, 1.2], "RED", 2), "R3": ([-6.95, -3.0], "RED", 3),
}


def scenario(context: str, spot: str, robots: list[dict]) -> dict:
    sx, sy = SHOOT_SPOTS[spot]
    return {
        "id": f"crescendo-2024-{context}",
        "title": f"CRESCENDO 2024 qualification match, {context} (kernel dbf91e7)",
        "scope": "match",
        "basis": "Six-robot QUALIFICATION match on the full native 2024 field. Scoring: every alliance shoots into its "
                 f"SPEAKER from the {spot} spot. Omitted, equal for every robot: the AMP, AMPLIFICATION and Coopertition "
                 "(the rehearsal engine has one scoring target per alliance), the TRAP and HIGH NOTES, PARK and "
                 "SPOTLIGHT. The native referee cannot credit SPEAKER NOTES in 2024 (no opening geometry); the project "
                 "adapter scripts/score_crescendo.py pays them through game_model score.",
        "kernelRevision": KERNEL_REVISION,
        "seasonSnapshot": "game/2024/snapshot.json",
        "fieldGeometryDir": "game/2024/field",
        "corridorGraph": "field/corridor-graph.json",
        "nativeAreas": ["zone.field", "zone.wing blue 1", "zone.wing red 1", "zone.source-zone blue 1",
                        "zone.source-zone red 1"],
        "matchLevel": "QUALIFICATION",
        "physicalEvents": ["event.regional-district"],
        "pieceRadiusM": NOTE_RADIUS_M,
        "pieceMassKg": NOTE_MASS_KG,
        "fieldSeed": 1,
        "robots": robots,
        "stock": stock(STARTS),
        "scoringTargets": {
            "BLUE": {"openingKey": "thing.speaker blue 1", "centerXYZ": list(SPEAKER_OPENING_XYZ),
                     "shootXY": [sx, sy], "returnXM": OFF_FIELD_X},
            "RED": {"openingKey": "thing.speaker red 1", "centerXYZ": [-SPEAKER_OPENING_XYZ[0], SPEAKER_OPENING_XYZ[1], SPEAKER_OPENING_XYZ[2]],
                    "shootXY": [-sx, sy], "returnXM": -OFF_FIELD_X},
        },
        "endgameTargets": {
            "BLUE": {"key": "thing.chain-center blue 1", "approachXY": [CHAIN_CENTER_X - 0.6, 0.0], "targetXYZ": [CHAIN_CENTER_X, 0.0, 0.75]},
            "RED": {"key": "thing.chain-center red 1", "approachXY": [-(CHAIN_CENTER_X - 0.6), 0.0], "targetXYZ": [-CHAIN_CENTER_X, 0.0, 0.75]},
        },
    }


CONTEXTS = {
    # id: (shooting spot, RED overrides)
    "regional-subwoofer": ("subwoofer", {}),
    "regional-podium": ("podium", {}),
    "strong-defended-podium": ("podium", {"R1": ("cast/bots/champ-shooter.json", "cast/behaviors/speaker-cycler.json", "elite"),
                                          "R2": ("cast/bots/champ-shooter.json", "cast/behaviors/speaker-cycler.json", "elite"),
                                          "R3": ("cast/bots/regional-shooter.json", "cast/behaviors/lane-warden.json", "veteran")}),
}


def main() -> None:
    check_geometry()
    prov = copy_game()
    write_lf(KICKOFF / "field" / "corridor-graph.json", json.dumps(corridor_graph(), indent=1) + "\n")
    wrote = ["kickoff/game/2024", "kickoff/field/corridor-graph.json"]
    for context, (spot, red) in CONTEXTS.items():
        robots = []
        for rid, (xy, alliance, slot) in STARTS.items():
            bot, behavior, driver = red.get(rid, ("cast/bots/regional-shooter.json", "cast/behaviors/speaker-cycler.json", "veteran"))
            robots.append({"id": rid, "alliance": alliance, "slot": slot, "bot": bot, "behavior": behavior,
                           "driver": driver, "startXY": xy, "startYawRad": 3.14159 if alliance == "BLUE" else 0.0})
        path = KICKOFF / f"scenario-{context}.json"
        write_lf(path, json.dumps(scenario(context, spot, robots), indent=1) + "\n")
        wrote.append(path.relative_to(ROOT).as_posix())
    print(json.dumps({"wrote": wrote, "kernelRevision": prov["kernelRevision"], "shootSpots": SHOOT_SPOTS}, indent=1))


if __name__ == "__main__":
    main()
