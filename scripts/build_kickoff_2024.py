"""Build the 2024 CRESCENDO corridor graph and rehearsal scenarios from the installed native kernel field.

Uses the kernel's field-graph compiler (``compile_field_graph``, ``validate_corridor_graph``),
native supply/route discovery (``extract_season_supplies``, ``extract_season_human_routes``), and
3D spatial/ballistic oracle (``discover_scoring_targets_from_field``, ``sample_feasible_launch_poses``),
augmented with 2024's STAGE overhead ceiling zones (0.7109 m) and under-STAGE passage portals.

Run with the prepared Python >= 3.14 game runtime:

    python scripts/build_kickoff_2024.py

Writes kickoff/field/corridor-graph.json and kickoff/scenarios/*.json (OUT_DIR overrides kickoff/scenarios).
Output is LF-only and deterministic.
"""
from __future__ import annotations

import json
import math
import os
from pathlib import Path

from frc_design_kernel.trials.concept_geometry import extract_season_supplies
from frc_design_kernel.trials.concept_human_routes import extract_season_human_routes
from frc_design_kernel.trials.concept_spec import (
    ConceptRobotSpec,
    IntakePortSpec,
    OutputPortSpec,
)
from frc_design_kernel.trials.corridor_compiler import (
    _edge_clear,
    compile_field_graph,
    corridor_graph_to_dict,
    validate_corridor_graph,
)
from frc_design_kernel.trials.corridor_nav import (
    BotEnvelope,
    CeilingZone,
    CorridorGraph,
    NavEdge,
    NavNode,
)
from frc_design_kernel.trials.spatial_oracle import (
    discover_scoring_targets_from_field,
    sample_feasible_launch_poses,
)
from game_model.geometry import season_geometry
from game_model.installed import load_installed

ROOT = Path(__file__).resolve().parent.parent
KICKOFF = ROOT / "kickoff"
FIELD_DIR = KICKOFF / "field"
SCENARIO_DIR = Path(os.environ["OUT_DIR"]) if os.environ.get("OUT_DIR") else KICKOFF / "scenarios"
SEASON = "2024"

# Project premises (not kernel facts). Each is named and documented.
SUBWOOFER_POSE_BLUE = [6.55, -1.44]
AMP_FRONT_POSE_BLUE = [6.429, -2.843]
STAGE_UNDERPASS_HEIGHT_M = 0.7109  # lowest overhead part of thing.stage-core (0.71093 m)
USE_FIELD_OBSTACLES = os.environ.get("FIELD_OBSTACLES", "1") == "1"


def r(v: float) -> float:
    return round(float(v), 4)


def mirror(xy: list[float] | tuple[float, float]) -> list[float]:
    return [r(-xy[0]), r(xy[1])]


def _convex_hull(pts):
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


def _hull_y_at(hull, x):
    ys = []
    n = len(hull)
    for i in range(n):
        (x1, y1), (x2, y2) = hull[i], hull[(i + 1) % n]
        if min(x1, x2) <= x <= max(x1, x2) and x1 != x2:
            ys.append(y1 + (y2 - y1) * (x - x1) / (x2 - x1))
    return ys


def _extract_stage_ceiling_zones(field) -> list[CeilingZone]:
    """Derive 3 axis-aligned ceiling strips per STAGE triangle from thing.stage and thing.stage-core."""
    zones: list[CeilingZone] = []
    for it in getattr(field, "items", ()):
        if it.of != "thing.stage":
            continue
        side = it.alliance.name.lower() if getattr(it, "alliance", None) is not None else "none"
        pts = [(float(c[0]), float(c[1])) for p in it.pieces for c in p.plan]
        low = min(float(p.band[0]) for p in it.pieces)
        core = next(
            (i for i in field.items if i.of == "thing.stage-core" and getattr(i, "alliance", None) == it.alliance),
            None,
        )
        if core is not None:
            low = min(low, min(float(p.band[0]) for p in core.pieces))
        xs = [p[0] for p in pts]
        x0, x1 = min(xs), max(xs)
        hull = _convex_hull(pts)
        for k in range(3):
            sx0 = x0 + (x1 - x0) * k / 3.0
            sx1 = x0 + (x1 - x0) * (k + 1) / 3.0
            ys = []
            for j in range(11):
                ys.extend(_hull_y_at(hull, sx0 + (sx1 - sx0) * j / 10.0))
            if ys:
                zones.append(
                    CeilingZone(
                        f"stage-{side}-{k + 1}",
                        r(sx0),
                        r(sx1),
                        r(min(ys)),
                        r(max(ys)),
                        r(low),
                    )
                )
    return zones


def _normalize_graph_for_2024(compiled: CorridorGraph, field) -> CorridorGraph:
    """Attach native STAGE ceiling zones and explicit underpass-stage-* portals clear of truss legs."""
    ceilings = tuple(_extract_stage_ceiling_zones(field))
    max_h = min((z.max_height_m for z in ceilings), default=STAGE_UNDERPASS_HEIGHT_M)
    nodes = dict(compiled.points)
    edges = list(compiled.edges)
    seen = {(e.from_id, e.to_id) if e.from_id < e.to_id else (e.to_id, e.from_id) for e in edges}

    ground_polys = tuple(p for p in compiled.solid_polygons if p.z0 <= 0.35)
    boundary = tuple((float(p[0]), float(p[1])) for p in getattr(field, "boundary", ()))
    if len(boundary) < 3:
        boundary = ((-8.27, -4.105), (8.27, -4.105), (8.27, 4.105), (-8.27, 4.105))

    def add_edge(u: str, v: str, **kwargs):
        pair = (u, v) if u < v else (v, u)
        if pair not in seen and u in nodes and v in nodes:
            seen.add(pair)
            edges.append(NavEdge(u, v, **kwargs))

    # Add symmetric under-STAGE exterior portal nodes clear of truss legs and ceiling strips;
    # direct portal-to-portal edges pass under the 0.7109 m STAGE with tag="underpass-stage-*".
    for side, sgn, reg, outer_links in (
        ("blue", 1.0, "east", {"w": ("g_3_2", "g_3_1", "g_3_3"), "ne": ("g_5_3", "g_4_4", "g_5_4"), "se": ("g_5_1", "g_4_0", "g_5_0")}),
        ("red", -1.0, "west", {"w": ("g_3_2", "g_3_1", "g_3_3"), "ne": ("g_1_3", "g_2_4", "g_1_4"), "se": ("g_1_1", "g_2_0", "g_1_0")}),
    ):
        portals = {
            "w": (f"stage_{side}_w", r(sgn * 1.98), 0.0),
            "ne": (f"stage_{side}_ne", r(sgn * 4.28), 1.16),
            "se": (f"stage_{side}_se", r(sgn * 4.28), -1.16),
        }
        tag = f"underpass-stage-{side}"
        for kind, (pid, px, py) in portals.items():
            nodes[pid] = NavNode(pid, px, py, region="underpass")
            for nb in outer_links[kind]:
                if nb in nodes and _edge_clear(
                    (px, py), (nodes[nb].x_m, nodes[nb].y_m),
                    ground_polys, ceilings, (), boundary, 0.28,
                ):
                    add_edge(pid, nb)
        p_ids = [portals["w"][0], portals["ne"][0], portals["se"][0]]
        for i in range(len(p_ids)):
            for j in range(i + 1, len(p_ids)):
                pa, pb = portals[list(portals)[i]], portals[list(portals)[j]]
                if _edge_clear((pa[1], pa[2]), (pb[1], pb[2]), ground_polys, (), (), boundary, 0.43):
                    add_edge(p_ids[i], p_ids[j], max_height_m=max_h, tag=tag)

    # Add outer Wing center/south transit nodes so bots approach Spike Marks (±5.375, 0.0) and
    # preload/wing stock near (±7.2, -1.76) from the open Wing rather than across the Subwoofer or Truss leg.
    for pid, px, py, reg, neighbors in (
        ("wing_blue_c", 6.05, 0.0, "east", ("g_5_3", "g_5_1", "g_6_2", "g_6_3")),
        ("wing_red_c", -6.05, 0.0, "west", ("g_1_3", "g_1_1", "g_0_2", "g_0_3")),
        ("wing_blue_s", 6.35, -2.65, "east", ("g_5_1", "g_5_0", "g_6_0", "wing_blue_c")),
        ("wing_red_s", -6.35, -2.65, "west", ("g_1_1", "g_1_0", "g_0_0", "wing_red_c")),
    ):
        nodes[pid] = NavNode(pid, px, py, region=reg)
        for nb in neighbors:
            if nb in nodes and _edge_clear(
                (px, py), (nodes[nb].x_m, nodes[nb].y_m),
                ground_polys, ceilings, (), boundary, 0.28,
            ):
                add_edge(pid, nb)

    # Connect corner SOURCE nodes cleanly to center-line / wing transit nodes.
    for u, v in (("supply_1", "g_2_4"), ("supply_2", "g_4_4"), ("supply_1", "g_0_2"), ("supply_2", "g_6_2"), ("supply_1", "g_1_3"), ("supply_2", "g_5_3")):
        if u in nodes and v in nodes and _edge_clear(
            (nodes[u].x_m, nodes[u].y_m), (nodes[v].x_m, nodes[v].y_m),
            ground_polys, ceilings, (), boundary, 0.26,
        ):
            add_edge(u, v)

    # Tag high-clearance perimeter bypass corridors around each STAGE triangle so tall (>= 0.72 m)
    # bots report explicit perimeter lane usage rather than falling back to "direct".
    perim_blue = {
        ("g_3_4", "g_4_4"), ("g_4_4", "g_5_4"), ("g_4_4", "g_5_3"), ("g_3_3", "g_4_4"),
        ("g_3_0", "g_4_0"), ("g_4_0", "g_5_0"), ("g_4_0", "g_5_1"), ("g_3_1", "g_4_0"),
    }
    perim_red = {
        ("g_1_4", "g_2_4"), ("g_2_4", "g_3_4"), ("g_1_3", "g_2_4"), ("g_2_4", "g_3_3"),
        ("g_1_0", "g_2_0"), ("g_2_0", "g_3_0"), ("g_1_1", "g_2_0"), ("g_2_0", "g_3_1"),
    }
    tagged_edges: list[NavEdge] = []
    for e in edges:
        pair = (e.from_id, e.to_id) if e.from_id < e.to_id else (e.to_id, e.from_id)
        if not e.tag and pair in perim_blue:
            tagged_edges.append(NavEdge(
                e.from_id, e.to_id, max_height_m=e.max_height_m, max_width_m=e.max_width_m,
                min_clearance_m=e.min_clearance_m, grade_deg=e.grade_deg,
                speed_factor=e.speed_factor, bidirectional=e.bidirectional, tag="perimeter-stage-blue",
            ))
        elif not e.tag and pair in perim_red:
            tagged_edges.append(NavEdge(
                e.from_id, e.to_id, max_height_m=e.max_height_m, max_width_m=e.max_width_m,
                min_clearance_m=e.min_clearance_m, grade_deg=e.grade_deg,
                speed_factor=e.speed_factor, bidirectional=e.bidirectional, tag="perimeter-stage-red",
            ))
        else:
            tagged_edges.append(e)

    # Split north/south wing nodes (|x| >= 4.9, |y| > 0.5) by region so direct_same_region
    # shortcuts never flip back and forth across STAGE truss-leg polygons.
    for nid, n in list(nodes.items()):
        if n.region in ("west", "east") and abs(n.x_m) >= 4.9 and abs(n.y_m) > 0.5:
            nodes[nid] = NavNode(
                nid, n.x_m, n.y_m,
                region=f"{n.region}-{'n' if n.y_m > 0.0 else 's'}",
                min_clearance_m=n.min_clearance_m,
            )

    return CorridorGraph(
        nodes,
        tagged_edges,
        ceiling_zones=ceilings,
        solid_polygons=compiled.solid_polygons,
    )


def _chain_targets(field, alliance: str) -> list[dict]:
    legs = [
        i for i in field.items
        if i.of == "thing.truss-legs" and getattr(i.alliance, "name", "").lower() == alliance
    ]

    def centre(it):
        xs = [c[0] for p in it.pieces for c in p.plan]
        ys = [c[1] for p in it.pieces for c in p.plan]
        return ((min(xs) + max(xs)) / 2.0, (min(ys) + max(ys)) / 2.0)

    leg = {it.copy: centre(it) for it in legs}
    cx = sum(p[0] for p in leg.values()) / 3.0
    cy = sum(p[1] for p in leg.values()) / 3.0
    pairs = {"thing.chain-center": (2, 3)}
    side_pos = 2 if leg[2][1] > 0 else 3
    side_neg = 3 if side_pos == 2 else 2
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
        mx, my = (ax + bx) / 2.0, (ay + by) / 2.0
        nx, ny = mx - cx, my - cy
        n = math.hypot(nx, ny) or 1.0
        approach = [round(mx + nx / n * 0.62, 3), round(my + ny / n * 0.62, 3)]
        out.append({
            "key": f"{key} {alliance} 1",
            "approachXY": approach,
            "targetXYZ": [round(mx, 3), round(my, 3), 0.76],
            "endsXYZ": [[round(ax, 3), round(ay, 3), 0.76], [round(bx, 3), round(by, 3), 0.76]],
            "awardIds": ["award.onstage"],
            "periods": ["TELEOP"],
            "pointsByPeriod": {"TELEOP": 3.0},
            "minReachHeightM": 0.72,
            "requiredBumperBottomM": 0.08,
            "liftBodyBottomM": 0.14,
            "levelRank": 1,
        })
    return out


def _staffed_supply_doc(sp, *, route_kind: str | None = None, count: int | None = None, interval_s: float | None = None, solo: bool = False) -> dict:
    """Serialize a staffed Source supply with inward-facing rack placement and zone-contained chute drop."""
    rk = route_kind or sp.route_kind
    al = sp.alliance.upper()
    sgn_x = -1.0 if al == "BLUE" else 1.0
    # Place rack directly behind chute mouth along -chute_dir_xy inside zone.source-area
    # so human-player carry/return trajectories maintain minInwardFacingDot >= 0.85.
    top_xyz = list(sp.chute_top_xyz) if sp.chute_top_xyz is not None else [r(sgn_x * 7.513), 3.803, 1.417]
    if rk == "chute":
        rack_xyz = [r(top_xyz[0] + sgn_x * 0.71), r(top_xyz[1] + 1.00), 0.06]
        if sp.drop_xyz is not None and sp.chute_dir_xyz is not None:
            drop_xyz = [r(sp.drop_xyz[0]), r(sp.drop_xyz[1]), 0.12]
            chute_dir = [r(c) for c in sp.chute_dir_xyz]
        else:
            drop_xyz = [r(sgn_x * 7.143), 3.162, 0.12]
            chute_dir = [r(-sgn_x * 0.2597), -0.4501, -0.8544]
        area = sp.area
    else:
        rack_xyz = [r(sgn_x * 6.35), 4.45, 0.06]
        # Over-wall throw crossing y=4.106 guardrail east of x=-6.392 (1.05 m guardrail vs 2.05 m source wall)
        # into open zone.source-zone at (-6.60, 3.65); positive x/negative y dir aligns mannequin inward.
        drop_xyz = [r(sgn_x * 6.60), 3.65, 0.12]
        chute_dir = [r(-sgn_x * 0.20), -0.980, 0.0]
        area = f"zone.source-zone {al.lower()} 1"

    doc: dict = {
        "id": sp.supply_id,
        "alliance": al,
        "kind": sp.kind,
        "count": count if count is not None else int(sp.count),
        "dropXYZ": drop_xyz,
        "area": area,
        "intervalS": interval_s if interval_s is not None else float(sp.interval_s),
        "maxUncollected": 6 if rk == "chute" else int(sp.max_uncollected),
        "chuteDirXYZ": chute_dir,
        "blockedInAuto": bool(sp.blocked_in_auto),
        "stationHumans": 1 if (solo or rk != "chute") else max(1, int(getattr(sp, "station_humans", 2))),
        "routeKind": rk,
    }
    if rk == "chute":
        doc["rackXYZ"] = rack_xyz
        doc["chuteTopXYZ"] = [r(c) for c in top_xyz]
        if solo:
            doc["chuteWidthM"] = 0.84
            doc["chuteSlots"] = 1
            doc["slotDropsXY"] = [
                [r(drop_xyz[0]), r(drop_xyz[1])],
            ]
        else:
            hn = math.hypot(chute_dir[0], chute_dir[1]) or 1.0
            tx, ty = -chute_dir[1] / hn, chute_dir[0] / hn
            doc["chuteWidthM"] = 1.20
            doc["chuteSlots"] = 2
            doc["slotDropsXY"] = [
                [r(drop_xyz[0] + tx * lat), r(drop_xyz[1] + ty * lat)]
                for lat in (-0.30, 0.30)
            ]
    else:
        doc["rackXYZ"] = [r(sgn_x * 6.35), 4.45, 0.06]
        doc["routeId"] = ""
        doc["openingKey"] = ""
        doc["releaseXYZ"] = [r(sgn_x * 6.05), 4.35, 1.35]
        doc["throwSuccess"] = 1.0
    return doc


def build() -> None:
    season = load_installed(SEASON)
    field = season_geometry(season)
    sup = extract_season_supplies(season, field)

    raw_graph = compile_field_graph(
        field,
        clearance_m=0.04,
        include_ramps=True,
        include_ceilings=False,
        supplies=sup.get("staffed_supplies", ()),
        bot_width_m=0.86,
    )
    graph = _normalize_graph_for_2024(raw_graph, field)

    for label, height_m in (("under-stage-0.62m", 0.62), ("tall-0.84m", 0.84)):
        rep = validate_corridor_graph(graph, BotEnvelope(0.86, height_m, 0.04, 25.0, 4.5), margin_m=0.02)
        if not rep.valid:
            raise RuntimeError(
                f"Compiled 2024 corridor graph failed validation for {label}: "
                f"disconnected={rep.disconnected_nodes} blocked={rep.blocked_edges} ramp={rep.ramp_issues}"
            )

    graph_doc = corridor_graph_to_dict(graph)
    graph_doc["basis"] = (
        f"Compiled from installed {SEASON} field geometry via frc_design_kernel.trials.corridor_compiler "
        f"(obstacle-cleared grid, native STAGE ceiling zones at max_height_m={STAGE_UNDERPASS_HEIGHT_M}, "
        "underpass-stage-* portals clear of truss legs, and corner SOURCE transit nodes)."
    )
    FIELD_DIR.mkdir(parents=True, exist_ok=True)
    (FIELD_DIR / "corridor-graph.json").write_bytes((json.dumps(graph_doc, indent=2) + "\n").encode("utf-8"))

    native_areas = sorted({
        f"{it.of} {it.alliance.name.lower() if it.alliance.name in ('BLUE', 'RED') else 'none'} {it.copy}"
        for it in field.items
        if it.of.startswith("zone.")
    })

    stock = [
        {"id": s.piece_id, "kind": s.kind, "at": [r(c) for c in s.at_xyz], "area": s.area}
        for s in sup["stock"]
    ]
    staffed = [_staffed_supply_doc(sp, interval_s=min(1.2, float(sp.interval_s))) for sp in sup["staffed_supplies"]]

    discovered = discover_scoring_targets_from_field(season, field, graph=graph)
    by_key = {(t.alliance, t.opening_key.split(" ", 1)[0]): t for t in discovered if t.mode == "ranged"}
    ref_bot = ConceptRobotSpec(
        "ref", "Ref", 0.70, 0.70, 0.08, 0.60, 0.95, 0.20, 48.0, 4.5, 4.5, 5.0, 1, 0.15,
        (IntakePortSpec("in", "front", 0.60, 0.16, 0.6, 0.25),),
        (OutputPortSpec("out", "front", "ranged", 0.30, release_height_m=0.55,
                        launch_speed_min_mps=5.4, launch_speed_max_mps=14.0,
                        elev_min_rad=0.43, elev_max_rad=1.23),),
    )

    def speaker_target(side: str, after_score: str | None = None) -> dict:
        al = side.upper()
        t_spec = by_key[(al, "thing.speaker-opening")]
        sampled = sample_feasible_launch_poses(t_spec, ref_bot, field, graph, max_poses=8)
        sub_pose = SUBWOOFER_POSE_BLUE if side == "blue" else mirror(SUBWOOFER_POSE_BLUE)
        poses = [sub_pose] + [
            [r(p[0]), r(p[1])]
            for p in sampled
            if math.hypot(p[0] - sub_pose[0], p[1] - sub_pose[1]) > 0.35
            and abs(p[0]) <= 6.95
            and abs(p[0]) >= 5.55
            and p[1] <= -0.25
            and math.hypot(abs(p[0]) - 4.895, p[1]) >= 1.15
        ][:5]
        return {
            "id": f"speaker-{side}",
            "mode": "ranged",
            "openingKey": t_spec.opening_key,
            "centerXYZ": [r(c) for c in t_spec.center_xyz],
            "shootXY": poses[0],
            "shootPosesXY": poses,
            "shootZoneMinXM": 5.30,
            "ferryXY": [5.0, 1.6] if side == "blue" else mirror([5.0, 1.6]),
            "pieceKinds": ["piece.note"],
            "afterScore": after_score or f"supply:notes-source-area-{side}",
            "priority": 2.0,
        }

    def amp_target(side: str, priority: float = 1.0, after_score: str | None = None) -> dict:
        al = side.upper()
        t_spec = by_key[(al, "thing.amp-pocket")]
        front_pose = AMP_FRONT_POSE_BLUE if side == "blue" else mirror(AMP_FRONT_POSE_BLUE)
        sgn = -1.0 if side == "blue" else 1.0
        poses = [[front_pose[0], -2.96], [r(front_pose[0] + sgn * 0.35), -3.00]]
        return {
            "id": f"amp-{side}",
            "mode": "ranged",
            "openingKey": t_spec.opening_key,
            "centerXYZ": [r(c) for c in t_spec.center_xyz],
            "shootXY": poses[0],
            "shootPosesXY": poses,
            "pieceKinds": ["piece.note"],
            "afterScore": after_score or f"supply:notes-source-area-{side}",
            "priority": priority,
        }

    def trap_targets(side: str) -> list[dict]:
        return [
            {
                "id": f"trap-{side}-{t.support_key.rsplit(' ', 1)[-1]}",
                "mode": "place",
                "supportKey": t.support_key,
                "centerXYZ": [r(c) for c in t.center_xyz],
                "shootXY": [r(t.shoot_xy[0]), r(t.shoot_xy[1])],
                "shootPosesXY": [[r(p[0]), r(p[1])] for p in t.shoot_poses_xy],
                "pieceKinds": ["piece.note"],
                "afterScore": "rest",
                "maxPieces": 1,
                "priority": 1.6,
            }
            for t in discovered
            if t.alliance == side.upper() and t.mode == "place" and "trap" in t.support_key
        ]

    starts_blue = [([7.05, 0.55], math.pi), ([6.86, -1.44], math.pi), ([7.45, -3.00], math.pi)]
    robots = []
    for side, sgn in (("BLUE", 1), ("RED", -1)):
        for slot, (xy, yaw) in enumerate(starts_blue, start=1):
            beh = "../behaviors/secondary-lane-cycler.json" if slot == 3 else "../behaviors/project-cycler-climb.json"
            robots.append({
                "id": f"{side[0]}{slot}",
                "alliance": side,
                "slot": slot,
                "bot": "../bots/median-cycler.json",
                "behavior": beh,
                "driver": "veteran",
                "startXY": xy if sgn > 0 else mirror(xy),
                "startYawRad": yaw if sgn > 0 else 0.0,
            })

    base_scenario = {
        "id": "crescendo-2024-full-field",
        "title": "CRESCENDO 2024 regional qualification, six climbing median cyclers",
        "scope": (
            "Full native 2024 field and rules: 11 Spike Mark NOTES, 1-NOTE preloads, staffed SOURCE chutes, "
            "SPEAKER, AMP (Coopertition + Amplification), and STAGE chains with 0.711 m under-STAGE ceiling."
        ),
        "season": SEASON,
        "corridorGraph": "../field/corridor-graph.json",
        "nativeAreas": native_areas,
        "matchLevel": "QUALIFICATION",
        "physicalEvents": ["event.regional-district"],
        "fieldSeed": 1,
        "clearanceMarginM": 0.02,
        "useFieldObstacles": USE_FIELD_OBSTACLES,
        "robots": robots,
        "stock": stock,
        "staffedSupplies": staffed,
        "preload": "season",
        "scoringTargets": {
            "BLUE": [speaker_target("blue"), amp_target("blue")],
            "RED": [speaker_target("red"), amp_target("red")],
        },
        "endgameTargets": {
            "BLUE": _chain_targets(field, "blue"),
            "RED": _chain_targets(field, "red"),
        },
    }

    blue_wing_stock = [s for s in stock if s["area"] in ("zone.wing blue 1", "zone.field none 1")]
    solo_staffed = [_staffed_supply_doc(sp, route_kind="chute", interval_s=2.0, solo=True)
                    for sp in sup["staffed_supplies"] if sp.alliance == "BLUE"]
    solo_scenario = {
        **base_scenario,
        "id": "crescendo-2024-solo",
        "title": "CRESCENDO 2024 solo capability field (B1 only)",
        "scope": (
            "Solo B1 capability evaluation on the full native 2024 field: isolates 1-NOTE shuttle cadence, "
            "STAGE 0.711 m underpass vs perimeter detour, SPEAKER/AMP/Amplify scoring, SOURCE chute feeds, and chain climb."
        ),
        "robots": [robots[0]],
        "stock": blue_wing_stock,
        "staffedSupplies": solo_staffed,
        "scoringTargets": {
            "BLUE": [speaker_target("blue"), amp_target("blue", priority=0.4)],
            "RED": [speaker_target("red"), amp_target("red", priority=0.4)],
        },
    }

    regional_ferry = {
        **base_scenario,
        "id": "crescendo-2024-regional-ferry",
        "title": "CRESCENDO 2024 regional qualification with WING ferry drop",
    }

    # Opportunity 1: Speaker vs Amp vs Coopertition & Amplify timing
    speaker_only_solo = {
        **solo_scenario,
        "id": "crescendo-2024-speaker-only-solo",
        "title": "CRESCENDO 2024 opportunity: pure SPEAKER cycling (no AMP)",
        "scoringTargets": {"BLUE": [speaker_target("blue")], "RED": [speaker_target("red")]},
    }
    speaker_only_alliance = {
        **base_scenario,
        "id": "crescendo-2024-speaker-only-alliance",
        "title": "CRESCENDO 2024 opportunity: 3v3 pure SPEAKER cycling (no AMP)",
        "scoringTargets": {"BLUE": [speaker_target("blue")], "RED": [speaker_target("red")]},
    }
    amp_coop_alliance = {
        **base_scenario,
        "id": "crescendo-2024-amp-coop-alliance",
        "title": "CRESCENDO 2024 opportunity: AMP + Coopertition + Amplify 3v3",
    }

    # Opportunity 2: Stage underpass, Chain climbs + Trap, Ensemble RP (>= 10 STAGE pts & >= 2 ONSTAGE)
    stage_solo = {
        **solo_scenario,
        "id": "crescendo-2024-stage-solo",
        "title": "CRESCENDO 2024 opportunity: solo STAGE underpass, Chain climb & Trap",
        "robots": [robots[0]],
        "scoringTargets": {
            "BLUE": [speaker_target("blue"), amp_target("blue", priority=0.4), *trap_targets("blue")],
            "RED": [speaker_target("red"), amp_target("red", priority=0.4), *trap_targets("red")],
        },
    }
    stage_ensemble = {
        **base_scenario,
        "id": "crescendo-2024-stage-ensemble",
        "title": "CRESCENDO 2024 opportunity: alliance STAGE climb + Trap toward ENSEMBLE RP",
        "robots": [
            robots[0],
            {**robots[1], "bot": "../concepts/under-stage-pivot.json", "behavior": "../behaviors/project-cycler-climb.json"},
            {**robots[2], "bot": "../concepts/stage-trap-climber.json", "behavior": "../behaviors/trap-and-climb.json"},
            robots[3],
            robots[4],
            robots[5],
        ],
        "scoringTargets": {
            "BLUE": [speaker_target("blue"), amp_target("blue"), *trap_targets("blue")],
            "RED": [speaker_target("red"), amp_target("red"), *trap_targets("red")],
        },
    }

    # Opportunity 3: Human Source delivery routes (chute vs over-wall human delivery, BLUE-only human QC)
    _, all_routes = extract_season_human_routes(season, field, route_modes="all")
    raw_over_wall = next(
        s for s in extract_season_human_routes(season, field, route_modes="all")[0]
        if s.alliance == "BLUE" and s.route_kind == "over_wall"
    )
    source_chute_solo = {
        **solo_scenario,
        "id": "crescendo-2024-source-chute",
        "title": "CRESCENDO 2024 route isolation: SOURCE CHUTE human feed",
        "scope": "Isolates BLUE human-assisted SOURCE CHUTE Note delivery (route.note-through-source) with WING/Center stock.",
        "robots": [robots[0]],
        "stock": blue_wing_stock,
        "staffedSupplies": [_staffed_supply_doc(sp, route_kind="chute", count=30, interval_s=2.0, solo=True)
                            for sp in sup["staffed_supplies"] if sp.alliance == "BLUE"],
    }
    source_overwall_solo = {
        **solo_scenario,
        "id": "crescendo-2024-source-overwall",
        "title": "CRESCENDO 2024 route isolation: SOURCE over-wall human delivery",
        "scope": "Isolates BLUE over-wall human Note entry at the SOURCE chute opening (route.note-through-source).",
        "robots": [robots[0]],
        "stock": blue_wing_stock,
        "staffedSupplies": [_staffed_supply_doc(raw_over_wall, route_kind="over_wall", count=30, interval_s=1.8)],
        "scoringTargets": {
            "BLUE": [speaker_target("blue", after_score="leave"), amp_target("blue", priority=0.4, after_score="leave")],
            "RED": [speaker_target("red", after_score="leave"), amp_target("red", priority=0.4, after_score="leave")],
        },
    }

    SCENARIO_DIR.mkdir(parents=True, exist_ok=True)
    outputs = {
        "regional.json": base_scenario,
        "regional-ferry.json": regional_ferry,
        "solo-scenario.json": solo_scenario,
        "scenario-speaker-only-solo.json": speaker_only_solo,
        "scenario-speaker-only-alliance.json": speaker_only_alliance,
        "scenario-amp-coop-alliance.json": amp_coop_alliance,
        "scenario-stage-solo.json": stage_solo,
        "scenario-stage-ensemble.json": stage_ensemble,
        "scenario-source-chute.json": source_chute_solo,
        "scenario-source-overwall.json": source_overwall_solo,
    }
    for name, doc in outputs.items():
        (SCENARIO_DIR / name).write_bytes((json.dumps(doc, indent=2) + "\n").encode("utf-8"))

    print(json.dumps({
        "nodes": len(graph_doc["nodes"]),
        "edges": len(graph_doc["edges"]),
        "ceilingZones": len(graph_doc["ceiling_zones"]),
        "stock": len(stock),
        "scenarios": sorted(outputs.keys()),
    }))


if __name__ == "__main__":
    build()
