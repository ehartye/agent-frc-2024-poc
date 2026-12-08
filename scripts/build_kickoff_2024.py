"""Build the 2024 (CRESCENDO) corridor graph and rehearsal scenarios from native field geometry.

Agent FRC 0.174.0's `seed-cast` writes a starter scenario and corridor graph (kickoff/scenario.json), but for
2024 its 9-node graph has no STAGE ceiling, it has no endgame targets, one shooting pose per target, and stock
areas the rehearsal cannot match. This project script writes a fuller scenario from the installed season pack's
field/extracted.json (pass its field directory):

  kickoff/field/corridor-graph.json   a grid of waypoints clear of floor-level fixtures, plus ceiling
                                      zones under each STAGE (lowest overhead part 0.711 m)
  kickoff/scenarios/*.json            concept-rehearsal scenarios on the native 2024 season

Every number written here is a project premise and is labelled where it is used.

Usage:
  python scripts/build_kickoff_2024.py <season-pack>/field
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KICKOFF = ROOT / "kickoff"

GRID_STEP_M = 1.9          # waypoint spacing (premise)
ROBOT_HALF_M = 0.45         # half of a 0.70 m frame plus bumpers: keepout around floor fixtures (premise)
FLOOR_BAND_TOP_M = 0.25     # a fixture whose band starts below this blocks the floor
FIELD_X, FIELD_Y = 8.2705, 4.1056

# Field items whose plan blocks driving. Tape, marks and carpet do not.
SKIP_PREFIXES = ("thing.carpet", "thing.center-line", "thing.spike-mark", "thing.starting-line", "thing.coach-line",
                 "thing.alliance-wall", "thing.driver-station", "thing.guardrail")


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((json.dumps(data, indent=2) + "\n").encode("utf-8"))


def point_seg_dist(p, a, b) -> float:
    ax, ay = a
    bx, by = b
    px, py = p
    dx, dy = bx - ax, by - ay
    l2 = dx * dx + dy * dy
    t = 0.0 if l2 == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / l2))
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


def point_in_poly(p, poly) -> bool:
    x, y = p
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            inside = not inside
    return inside


def poly_dist(p, poly) -> float:
    if point_in_poly(p, poly):
        return 0.0
    return min(point_seg_dist(p, poly[i], poly[(i + 1) % len(poly)]) for i in range(len(poly)))


def seg_poly_dist(a, b, poly) -> float:
    """Smallest distance between segment ab and polygon poly (sampled along ab)."""
    n = max(2, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 0.05))
    return min(poly_dist((a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n), poly) for k in range(n + 1))


def floor_obstacles(extracted: dict) -> list[dict]:
    out = []
    for it in extracted["items"]:
        of = it.get("of", "")
        if it.get("kind") != "shape" or not of.startswith("thing.") or of.startswith(SKIP_PREFIXES):
            continue
        for piece in it.get("pieces", []):
            band = piece.get("band") or [0, 0]
            if band[0] is None or band[0] > FLOOR_BAND_TOP_M or (band[1] is not None and band[1] <= 0.05):
                continue
            plan = [tuple(c[:2]) for c in piece.get("plan", [])]
            if len(plan) >= 3:
                out.append({"of": f"{of} {it.get('alliance')} {it.get('copy')}", "plan": plan})
    return out


def stage_ceiling_zones(extracted: dict) -> list[dict]:
    """Axis-aligned strips covering each STAGE triangle (legs and chains), ceiling = lowest overhead part."""
    zones = []
    for it in extracted["items"]:
        if it.get("of") != "thing.stage":
            continue
        pts = [tuple(c[:2]) for p in it["pieces"] for c in p["plan"]]
        low = min(p["band"][0] for p in it["pieces"])
        core = next(i for i in extracted["items"] if i.get("of") == "thing.stage-core" and i.get("alliance") == it.get("alliance"))
        low = min(low, min(p["band"][0] for p in core["pieces"]))
        xs = [p[0] for p in pts]
        x0, x1 = min(xs), max(xs)
        strips = 3
        hull = convex_hull(pts)
        for k in range(strips):
            sx0 = x0 + (x1 - x0) * k / strips
            sx1 = x0 + (x1 - x0) * (k + 1) / strips
            ys = []
            for j in range(11):
                x = sx0 + (sx1 - sx0) * j / 10
                ys.extend(hull_y_at(hull, x))
            if ys:
                zones.append({"id": f"stage-{it['alliance']}-{k + 1}", "x_min_m": round(sx0, 4), "x_max_m": round(sx1, 4),
                              "y_min_m": round(min(ys), 4), "y_max_m": round(max(ys), 4), "max_height_m": round(low, 4)})
    return zones


def convex_hull(pts):
    pts = sorted(set(pts))
    if len(pts) <= 2:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def hull_y_at(hull, x):
    ys = []
    n = len(hull)
    for i in range(n):
        (x1, y1), (x2, y2) = hull[i], hull[(i + 1) % n]
        if min(x1, x2) <= x <= max(x1, x2) and x1 != x2:
            ys.append(y1 + (y2 - y1) * (x - x1) / (x2 - x1))
    return ys


def build_graph(extracted: dict) -> dict:
    obstacles = floor_obstacles(extracted)
    nodes = []
    nx = int((2 * (FIELD_X - ROBOT_HALF_M)) / GRID_STEP_M)
    ny = int((2 * (FIELD_Y - ROBOT_HALF_M)) / GRID_STEP_M)
    x0 = -(nx * GRID_STEP_M) / 2
    y0 = -(ny * GRID_STEP_M) / 2
    grid = {}
    for i in range(nx + 1):
        for j in range(ny + 1):
            p = (round(x0 + i * GRID_STEP_M, 4), round(y0 + j * GRID_STEP_M, 4))
            if any(poly_dist(p, o["plan"]) < ROBOT_HALF_M for o in obstacles):
                continue
            # Inside the field boundary (the SOURCE walls cut the corners).
            if p[1] > FIELD_Y - ROBOT_HALF_M - (max(0.0, abs(p[0]) - 6.39198) * (1.08368 / 1.87852)):
                continue
            nid = f"n{i:02d}_{j:02d}"
            grid[(i, j)] = nid
            nodes.append({"id": nid, "x_m": p[0], "y_m": p[1], "region": "blue" if p[0] > 0 else "red"})
    pos = {n["id"]: (n["x_m"], n["y_m"]) for n in nodes}
    edges = []
    for (i, j), nid in grid.items():
        for di, dj in ((1, 0), (0, 1), (1, 1), (1, -1)):
            other = grid.get((i + di, j + dj))
            if other is None:
                continue
            a, b = pos[nid], pos[other]
            if any(seg_poly_dist(a, b, o["plan"]) < ROBOT_HALF_M for o in obstacles):
                continue
            edges.append({"from": nid, "to": other})
    return {
        "basis": (f"Generated by scripts/build_kickoff_2024.py from the native 2024 field/extracted.json: a {GRID_STEP_M} m grid, "
                  f"nodes and edges kept {ROBOT_HALF_M} m from every floor-level fixture (band starting below {FLOOR_BAND_TOP_M} m), "
                  "and ceiling zones covering each STAGE triangle at its lowest overhead part."),
        "obstaclesUsed": sorted({o["of"] for o in obstacles}),
        "nodes": nodes,
        "edges": edges,
        "ceiling_zones": stage_ceiling_zones(extracted),
    }


NATIVE_AREAS: list[str] = []


def RECYCLE(sign: int) -> dict:
    """A scored NOTE goes back to the scoring alliance's human player, who feeds it in again through its SOURCE."""
    return {"afterScore": "supply:notes-source-area-" + ("blue" if sign > 0 else "red")}


def mirror(xy):
    return [-xy[0], xy[1]]


# --- Scenario -----------------------------------------------------------------------------------------------
# BLUE's ALLIANCE WALL and SPEAKER are at +x; RED's at -x (native field frame). Positions below are written for
# BLUE and mirrored for RED.

FERRY_XY_BLUE = (5.0, 1.6)   # project premise: a drop in BLUE's own WING, 1.6 m off the SPIKE MARK line
SPEAKER_CENTER_BLUE = [8.042, -1.441, 2.041]   # centre of thing.speaker-opening blue 1 (authored.json outline)
SPEAKER_POSES_BLUE = [
    [6.85, -1.44],   # against the SUBWOOFER face
    [5.60, -0.55],   # beside the PODIUM
    [5.40, -2.70],   # WING, AMP side
    [6.20, 0.70],    # WING, source side of the SUBWOOFER
]
AMP_CENTER_BLUE = [6.429, -4.093, 0.889]       # centre of thing.amp-pocket blue 1
AMP_POSE_BLUE = [6.43, -3.55]
STARTS_BLUE = [([7.55, 0.60], math.pi), ([6.90, -1.44], math.pi), ([7.55, -3.00], math.pi)]


def chain_targets(extracted: dict, alliance: str) -> list[dict]:
    legs = [i for i in extracted["items"] if i.get("of") == "thing.truss-legs" and i.get("alliance") == alliance]

    def centre(it):
        xs = [c[0] for p in it["pieces"] for c in p["plan"]]
        ys = [c[1] for p in it["pieces"] for c in p["plan"]]
        return ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)
    leg = {it["copy"]: centre(it) for it in legs}
    cx = sum(p[0] for p in leg.values()) / 3
    cy = sum(p[1] for p in leg.values()) / 3
    # copy 1 is the PODIUM leg; 2 and 3 are the legs near the CENTER LINE.
    pairs = {"thing.chain-center": (2, 3)}
    side_pos = 2 if leg[2][1] > 0 else 3
    side_neg = 3 if side_pos == 2 else 2
    # chain-left is on the scoring-table side (+y) for red and the AMP side (-y) for blue (authored reasons).
    if alliance == "blue":
        pairs["thing.chain-left"] = (1, side_neg)
        pairs["thing.chain-right"] = (1, side_pos)
    else:
        pairs["thing.chain-left"] = (1, side_pos)
        pairs["thing.chain-right"] = (1, side_neg)
    out = []
    for key, (a, b) in pairs.items():
        ax, ay = leg[a]
        bx, by = leg[b]
        mx, my = (ax + bx) / 2, (ay + by) / 2
        nx, ny = mx - cx, my - cy
        n = math.hypot(nx, ny)
        approach = [round(mx + nx / n * 0.55, 3), round(my + ny / n * 0.55, 3)]
        out.append({"key": f"{key} {alliance} 1", "approachXY": approach, "targetXYZ": [round(mx, 3), round(my, 3), 0.95],
                    "endsXYZ": [[round(ax, 3), round(ay, 3), 0.95], [round(bx, 3), round(by, 3), 0.95]]})
    return out


def stock(extracted: dict) -> list[dict]:
    """The 11 staged NOTES, at the native SPIKE MARKS, tagged so both alliances can collect them.

    With "stock": "season" the kernel tags the five CENTER NOTES `zone.bumper-zone blue 1`, and the rehearsal
    never lets a robot take a piece in a zone tagged for the opponent, so RED could not collect them.
    """
    out = []
    for it in extracted["items"]:
        of = it.get("of")
        if of not in ("thing.spike-mark-wing", "thing.spike-mark-center"):
            continue
        xs = [c[0] for p in it["pieces"] for c in p["plan"]]
        ys = [c[1] for p in it["pieces"] for c in p["plan"]]
        x, y = round((min(xs) + max(xs)) / 2, 3), round((min(ys) + max(ys)) / 2, 3)
        if of == "thing.spike-mark-wing":
            al = it["alliance"]
            out.append({"id": f"note-wing-{al}-{it['copy']}", "kind": "piece.note", "at": [x, y, 0.0254], "area": f"zone.wing {al} 1"})
        else:
            out.append({"id": f"note-center-{it['copy']}", "kind": "piece.note", "at": [x, y, 0.0254], "area": "zone.field none 1"})
    return sorted(out, key=lambda r: r["id"])


def sources() -> list[dict]:
    """Each alliance's human player feeds NOTES into its own SOURCE ZONE, at the opponent's end of the field.

    The season supplies drop BLUE's NOTES at (-7.702, 2.72) tagged `zone.robot-starting-zone red 1`; a robot never
    takes a piece in a zone tagged for the opponent, so no robot could collect its own human player's NOTES.
    These drops sit inside the alliance's own SOURCE ZONE, about 0.36 m off the SOURCE wall. HIGH NOTES are left out:
    the human player throws them at the microphones, they are not robot stock.
    """
    rows = []
    for al, sign in (("blue", -1), ("red", 1)):
        rows.append({"id": f"notes-source-area-{al}", "alliance": al.upper(), "kind": "piece.note", "count": 45,
                     "dropXYZ": [6.8 * sign, 3.45, 0.12], "area": f"zone.source-zone {al} 1",
                     "intervalS": 2.5, "maxUncollected": 3})
    return rows


def scenario(extracted: dict, sid: str, title: str, bot: str, behavior: str, driver: str, extra: dict | None = None) -> dict:
    robots = []
    for alliance, sign in (("BLUE", 1), ("RED", -1)):
        for slot, (xy, yaw) in enumerate(STARTS_BLUE, start=1):
            robots.append({
                "id": f"{alliance[0]}{slot}", "alliance": alliance, "slot": slot,
                "bot": bot, "behavior": behavior, "driver": driver,
                "startXY": xy if sign > 0 else mirror(xy),
                "startYawRad": yaw if sign > 0 else 0.0,
            })

    def speaker(al):
        sign = 1 if al == "blue" else -1
        c = SPEAKER_CENTER_BLUE if sign > 0 else [-SPEAKER_CENTER_BLUE[0], SPEAKER_CENTER_BLUE[1], SPEAKER_CENTER_BLUE[2]]
        poses = SPEAKER_POSES_BLUE if sign > 0 else [mirror(p) for p in SPEAKER_POSES_BLUE]
        return {"id": f"speaker-{al}", "mode": "ranged", "openingKey": f"thing.speaker-opening {al} 1", "centerXYZ": c,
                "shootPosesXY": poses, "pieceKinds": ["piece.note"], **RECYCLE(sign), "priority": 2.0}

    def amp(al):
        sign = 1 if al == "blue" else -1
        c = AMP_CENTER_BLUE if sign > 0 else [-AMP_CENTER_BLUE[0], AMP_CENTER_BLUE[1], AMP_CENTER_BLUE[2]]
        pose = AMP_POSE_BLUE if sign > 0 else mirror(AMP_POSE_BLUE)
        return {"id": f"amp-{al}", "mode": "ranged", "openingKey": f"thing.amp-pocket {al} 1", "centerXYZ": c,
                "shootPosesXY": [pose], "pieceKinds": ["piece.note"], **RECYCLE(sign), "priority": 1.0}

    sc = {
        "id": sid,
        "title": title,
        "scope": "2024 CRESCENDO qualification match on the native kernel season; project corridor graph and target poses.",
        "season": "2024",
        "corridorGraph": "../field/corridor-graph.json",
        "nativeAreas": NATIVE_AREAS,
        "matchLevel": "QUALIFICATION",
        "physicalEvents": ["event.regional-district"],
        # Explicit stock and SOURCE feeds instead of "season": see stock() and sources() for why.
        "stock": stock(extracted),
        "staffedSupplies": sources(),
        "preload": "season",
        "fieldSeed": 1,
        "robots": robots,
        "scoringTargets": {"BLUE": [speaker("blue"), amp("blue")], "RED": [speaker("red"), amp("red")]},
        "endgameTargets": {"BLUE": chain_targets(extracted, "blue"), "RED": chain_targets(extracted, "red")},
    }
    if extra:
        sc.update(extra)
    return sc


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    field_dir = Path(sys.argv[1])
    extracted = json.loads((field_dir / "extracted.json").read_text(encoding="utf-8"))
    authored = json.loads((field_dir / "authored.json").read_text(encoding="utf-8"))
    # Every native zone copy, so behaviors' bare area names (zone.wing) resolve per alliance.
    NATIVE_AREAS[:] = sorted({f"{it['of']} {it['alliance']} {it['copy']}" for it in authored["items"]
                              if it.get("of", "").startswith("zone.") and it.get("kind") == "shape"})
    graph = build_graph(extracted)
    write_json(KICKOFF / "field" / "corridor-graph.json", graph)
    seeded = ".."
    write_json(KICKOFF / "scenarios" / "regional.json", scenario(
        extracted, "regional-2024", "Regional qualification, six climbing median cyclers",
        f"{seeded}/bots/median-cycler.json", "../behaviors/project-cycler-climb.json", "veteran"))
    # The same match with a ferry drop on each SPEAKER target, so a ferry_stock behavior has somewhere to pass
    # NOTES to (the alliance's own WING, clear of the SPIKE MARKS and the STAGE). Without ferryXY it never ferries.
    ferry = scenario(extracted, "regional-ferry-2024", "Regional qualification with WING ferry drops",
                     f"{seeded}/bots/median-cycler.json", "../behaviors/project-cycler-climb.json", "veteran")
    for al, targets in ferry["scoringTargets"].items():
        for tgt in targets:
            if tgt["id"].startswith("speaker-"):
                tgt["ferryXY"] = list(FERRY_XY_BLUE) if al == "BLUE" else list(mirror(FERRY_XY_BLUE))
    write_json(KICKOFF / "scenarios" / "regional-ferry.json", ferry)
    print(f"corridor graph: {len(graph['nodes'])} nodes, {len(graph['edges'])} edges, "
          f"{len(graph['ceiling_zones'])} ceiling zones, obstacles {graph['obstaclesUsed']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
