"""Write the 2024 concept candidates, the reference cast and their behaviors.

Run from the project root with any Python 3.14:

    python scripts/build_concepts_2024.py

Writes kickoff/concepts/*.json (frc-design-kernel/concept@1), kickoff/concepts/behaviors/*.json and
kickoff/cast/{bots,behaviors}/*.json. Every quantity carries a label and a basis. Archetypes cite the
private frc wiki pages compendium-bot-2024-<team> (2024 CRESCENDO robot compendium).
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KICKOFF = ROOT / "kickoff"


def q(value, unit, basis, label="assumed"):
    return {"value": value, "unit": unit, "label": label, "basis": basis}


def rng(lo, hi, unit, basis, label="assumed"):
    return {"min": lo, "max": hi, "unit": unit, "label": label, "basis": basis}


ONE_NOTE = "G409 / R-rule piece count: a ROBOT may control at most 1 NOTE (kernel limits.piece_counts most 1 per robot)"
MASS = rng(93.75, 118.75, "lb", "75-95% of 125 lb, under the kernel's R103 limit of 125.5 lb (limit.r103, kernel dbf91e7); project mass budget premise, the same for every candidate")
UNDER_STAGE = "Under the STAGE: the STAGE underside is 0.711 m (28.0 in) above the carpet (thing.stage-core band, kernel dbf91e7)"


def body(stowed_in, max_in, basis_h, frame_in=26.0):
    return {
        "frameLength": q(frame_in, "in", "Square swerve frame; 4 x 26 in = 104 in, inside the 120 in FRAME PERIMETER limit (R101)"),
        "frameWidth": q(frame_in, "in", "Square swerve frame"),
        "bumper": q(3.0, "in", "Backing plus pool noodle plus cover; confirm against R4xx bumper rules"),
        "stowedHeight": q(stowed_in, "in", basis_h),
        "maxHeight": q(max_in, "in", basis_h),
        "maxReach": q(0.0, "in", "Under-bumper intake: nothing extends past the FRAME PERIMETER"),
        "groundClearance": q(0.4, "in", "Swerve belly pan; the same for every candidate"),
    }


def drive(top_mps, basis):
    return {
        "type": "swerve",
        "topSpeed": q(top_mps, "m/s", basis),
        "accel": q(4.5, "m/s2", "Below wheel traction once current limits apply; the same for every candidate"),
        "rotation": q(360, "deg/s", "Typical tuned swerve rotation cap; the same for every candidate"),
    }


def under_bumper_intake(faces=("front",), tolerance=40.0, basis="Full-width under-bumper roller intake (604, 254, 5940, 6328 in the compendium)"):
    return [{
        "id": f"intake-{face}", "face": face, "pieces": ["note"],
        "width": q(22.0, "in", basis),
        "extension": q(0.0, "in", "Under the bumper: no deploy"),
        "headingTolerance": q(tolerance, "deg", "Wide roller centres a 14 in ring over most approach angles (604: 'intake at the source with a wide tolerance')"),
        "acquireHeight": rng(0, 2.5, "in", "A NOTE lies flat on the carpet; it is 2 in thick (manual 5.7)"),
        "secondsPerPiece": q(0.25, "s", "Touch-it-own-it under-bumper intake; 2026 rehearsal found intake time is not modelled, so this is a stated premise only"),
        "requiresStop": False,
    } for face in faces]


def storage(transfer_s, basis):
    return {"capacity": {"note": q(1, "pieces", ONE_NOTE, "required")}, "transferTime": q(transfer_s, "s", basis)}


def shooter(release_in, speed, elevation, accuracy, accuracy_basis, *, turret=None, moving=None, seconds=0.3, aim_deg=3.0):
    out = {
        "id": "shooter", "face": "front", "kind": "ranged", "pieces": ["note"],
        "secondsPerPiece": q(seconds, "s", "Flywheel already at speed; feed and exit time"),
        "requiresStop": moving is None,
        "successFraction": q(accuracy, "1", accuracy_basis),
        "ranged": {
            "releaseHeight": q(release_in, "in", "Shooter exit height above the carpet"),
            "launchSpeed": speed,
            "elevation": elevation,
            "elevationSlew": q(180, "deg/s", "Pivot or fixed hood; slew is not deciding"),
            "aimTolerance": q(aim_deg, "deg", "Heading error the shot tolerates at the SPEAKER opening (41 in wide)"),
        },
    }
    if turret:
        out["ranged"]["turret"] = turret
        out["ranged"]["turretSlew"] = q(360, "deg/s", "Turret slew; tracking keeps it near the target")
    if moving:
        out["ranged"]["firesWhileMoving"] = moving
    return out


def concept(cid, name, basis, body_, drive_, inputs, storage_, outputs, endgame=None):
    c = {
        "schema": "frc-design-kernel/concept@1", "id": cid, "name": name, "basis": basis,
        "body": body_, "mass": MASS, "drive": drive_, "inputs": inputs, "storage": storage_, "outputs": outputs,
        "concurrency": {"intakeWhileScoring": False},
    }
    if endgame:
        c["endgame"] = endgame
    return c


SUB_ONLY_SPEED = rng(5.3, 6.3, "m/s", "Fixed geometry tuned for the SUBWOOFER shot: a narrow exit-speed band. Stands for the real limit, accuracy falling with range, which the engine cannot express")
SUB_ONLY_ELEV = rng(66, 74, "deg", "Fixed launcher angle for a steep SUBWOOFER shot. With the speed band, the engine (which launches from stowed height + 0.05 m at the robot centre) finds a solution from 0.8-1.7 m and none from the PODIUM spot (2.7 m needs about 6.6 m/s)")
PIVOT_SPEED = rng(5.0, 14.0, "m/s", "Variable-speed flywheel; podium and wing-line shots (6328: 'speaker shots from the podium and subwoofer')")
TURRET_SPEED = rng(5.0, 6.8, "m/s", "Range premise, not a flywheel limit: capped so every credited shot is inside the WING. The engine pays a moving shot at a flat success fraction at any range and adds chassis speed to the launch; at 8.5 m/s, 82 of 122 credited NOTES came from beyond the WING line (6-8 m). At 6.8 m/s the longest credited shot was 5.4 m, and the PODIUM shot (2.7 m) still solves standing still")
PIVOT_ELEV = rng(25, 72, "deg", "Pivoting launcher (604, 6328, 5940 elevator-mounted)")

CANDIDATES = {
    "fixed-sub": concept(
        "fixed-sub", "Fixed SUBWOOFER shooter",
        "Allocation A, the simple baseline: under-bumper intake into a fixed-angle shooter that scores from the SUBWOOFER only. "
        "Fits under the STAGE. Gives up range, the climb, the AMP and the TRAP for the fewest mechanisms. Archetype: 3467's "
        "subwoofer five-note fallback ('works if cameras or arm do not') and its week-1 aim to fit under 26 in.",
        body(24.0, 24.0, f"{UNDER_STAGE}; 3467 aimed below 26 in"),
        drive(4.4, "About 80% of a Kraken X60 L3 swerve free speed (5940: 19 ft/s free = 5.8 m/s)"),
        under_bumper_intake(),
        storage(0.15, "Short straight feed into the shooter"),
        [shooter(20.0, SUB_ONLY_SPEED, SUB_ONLY_ELEV, 0.92, "Close, fixed shot: high repeatability expected at the SUBWOOFER (3467 ran a subwoofer five-note auto without vision); measure")],
    ),
    "pivot-climb": concept(
        "pivot-climb", "Pivot shooter with climb",
        "Allocation B: under-bumper intake, pivoting shooter that scores from the SUBWOOFER and the PODIUM, fits under the STAGE, "
        "single-chain climb. Gives up shooting on the move, the AMP and the TRAP. Archetypes: 604 (drive under the stage, shoot "
        "from far away), 6328 (podium and subwoofer, under the stage, climb), 5940 (short enough to pass under the stage).",
        body(26.0, 26.0, f"{UNDER_STAGE}; pivot stowed flat (5940 drives under the stage with the elevator down)"),
        drive(4.4, "About 80% of a Kraken X60 L3 swerve free speed (5940: 19 ft/s free = 5.8 m/s)"),
        under_bumper_intake(),
        storage(0.2, "Indexer to shooter"),
        [shooter(22.0, PIVOT_SPEED, PIVOT_ELEV, 0.85, "Stationary shots at 1-3 m from a tuned pivot; 1690 'focused on making its shots, even if that meant driving a few extra feet'; measure")],
        endgame={"climbTime": q(3.0, "s", "Hooks pull the chain down (6328, 1678); 3467 climbed alone with 2-3 s left"),
                 "reachHeight": q(0.85, "m", "Hook reach above the chain's lowest point, 0.718 m (thing.stage chain band)")},
    ),
    "turret-mover": concept(
        "turret-mover", "Turret shooter, fires while moving, fast climb",
        "Allocation C: under-bumper intake feeding a turret that keeps tracking the SPEAKER and fires while moving; "
        "fast climb. Fits under the STAGE like the others. Gives up simplicity and mass margin (254: 'very overweight'; "
        "turret energy chain constrained the electronics). Archetypes: 254 (turret for shooting on the move and faster "
        "alignment, climb under 2 s), 2910 (turret stays pointed at the goal). A taller turret that loses the under-STAGE "
        "lane was tried first; the engine could not keep it out from under the STAGE, so that trade-off stays untested.",
        body(27.0, 27.0, f"{UNDER_STAGE}; ASSUMED: turret ring plus feeder stack fits under 27 in (254, 2910 drove a turret; height not sourced). Check in CAD"),
        drive(4.4, "About 80% of a Kraken X60 L3 swerve free speed; the same as the other candidates"),
        under_bumper_intake(),
        storage(0.25, "Feeder rolls the NOTE around the turret (254)"),
        [shooter(26.0, TURRET_SPEED, PIVOT_ELEV, 0.85, "Stationary accuracy as pivot-climb; measure",
                 turret={"min": -170, "max": 170, "unit": "deg", "label": "assumed", "basis": "Turret with an energy chain, less than a full turn (254)"},
                 moving={"maxRobotSpeed": q(2.0, "m/s", "Fires while driving up to 2 m/s"),
                         "successFraction": q(0.7, "1", "ASSUMED: moving shots are less accurate than stationary ones; the deciding premise to measure")})],
        endgame={"climbTime": q(2.0, "s", "254 demand: the climb had to take under 2 seconds"),
                 "reachHeight": q(0.85, "m", "Hook reach above the chain's lowest point, 0.718 m")},
    ),
}

CAST = {
    "regional-shooter": concept(
        "regional-shooter", "Regional mid-pack shooter (project reference peer)",
        "Reference peer for matched contexts: a working pivot shooter without a climb, under the STAGE, average accuracy. "
        "Not a candidate.",
        body(26.0, 26.0, UNDER_STAGE),
        drive(4.0, "Mid-pack swerve, slower than the candidates"),
        under_bumper_intake(basis="Generic under-bumper intake"),
        storage(0.25, "Generic indexer"),
        [shooter(22.0, PIVOT_SPEED, PIVOT_ELEV, 0.7, "Mid-pack accuracy premise", aim_deg=4.0)],
    ),
    "weak-shooter": concept(
        "weak-shooter", "Weak shooter (project reference partner)",
        "Reference partner for the versatility study: slow, inaccurate, no climb, under the STAGE. Not a candidate.",
        body(26.0, 26.0, UNDER_STAGE),
        drive(3.4, "Low-geared or poorly tuned swerve"),
        under_bumper_intake(tolerance=20.0, basis="Narrow intake, needs alignment"),
        storage(0.4, "Slow indexer"),
        [shooter(22.0, PIVOT_SPEED, PIVOT_ELEV, 0.5, "Weak accuracy premise", aim_deg=6.0)],
    ),
    "regional-climber": concept(
        "regional-climber", "Regional mid-pack shooter with a climb (project reference partner)",
        "Reference partner for the versatility study: the regional shooter plus a chain climb, so it competes with a "
        "climbing candidate for the alliance's one chain. Not a candidate.",
        body(26.0, 26.0, UNDER_STAGE),
        drive(4.0, "Mid-pack swerve, slower than the candidates"),
        under_bumper_intake(basis="Generic under-bumper intake"),
        storage(0.25, "Generic indexer"),
        [shooter(22.0, PIVOT_SPEED, PIVOT_ELEV, 0.7, "Mid-pack accuracy premise", aim_deg=4.0)],
        endgame={"climbTime": q(4.0, "s", "Mid-pack chain climb"),
                 "reachHeight": q(0.85, "m", "Hook reach above the chain's lowest point, 0.718 m")},
    ),
    "champ-shooter": concept(
        "champ-shooter", "Championship-class shooter (project reference opponent)",
        "Reference opponent for the strong context: a fast, accurate pivot shooter without a climb, under the STAGE.",
        body(26.0, 26.0, UNDER_STAGE),
        drive(4.6, "Championship swerve"),
        under_bumper_intake(basis="Championship under-bumper intake"),
        storage(0.15, "Fast indexer"),
        [shooter(22.0, PIVOT_SPEED, PIVOT_ELEV, 0.9, "Championship accuracy premise")],
    ),
}

ARBITER = {"decision_interval_s": 0.25, "commitment_s": 0.45, "confirm_s": 1.2, "recovery_s": 1.0, "cooldown_s": 1.5}
SELECTOR = {"module": "nearest", "areas": {
    "zone.wing blue 1": {"priority": 3.0, "max_route_m": 8.0},
    "zone.field": {"priority": 2.5, "max_route_m": 10.0},
    "zone.source-zone blue 1": {"priority": 2.0, "max_route_m": 26.0},
}}


def cycler(label, climb=False):
    behaviors = [
        {"module": "score_target", "priority": 3.0, "params": {"min_batch": 1, "when_closed": "stage"}},
        {"module": "collect_stock", "priority": 2.0, "params": {}},
    ]
    if climb:
        behaviors.insert(0, {"module": "endgame_climb", "priority": 5.0,
                             "params": {"start_remaining_s": 12.0, "expected_points": 3.0, "cycle_points": 2.0}})
    return {"format": 1, "label": label, "arbiter": ARBITER, "behaviors": behaviors, "stock_selector": SELECTOR}


WARDEN = {"format": 1, "label": "Lane warden (project reference defender)", "arbiter": ARBITER,
          "behaviors": [{"module": "corridor_warden", "priority": 4.0, "params": {"standoff_m": 0.35, "ally_yield_radius_m": 1.4}}]}


def dump(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((json.dumps(obj, indent=1) + "\n").encode("utf-8"))


def main() -> None:
    for cid, c in CANDIDATES.items():
        dump(KICKOFF / "concepts" / f"{cid}.json", c)
    dump(KICKOFF / "concepts" / "behaviors" / "cycler-no-climb.json", cycler("Candidate SPEAKER cycler, no climb"))
    dump(KICKOFF / "concepts" / "behaviors" / "cycler-climb.json", cycler("Candidate SPEAKER cycler with centre-chain climb", climb=True))
    for cid, c in CAST.items():
        dump(KICKOFF / "cast" / "bots" / f"{cid}.json", c)
    dump(KICKOFF / "cast" / "behaviors" / "speaker-cycler.json", cycler("SPEAKER cycler, no climb (project reference peer)"))
    dump(KICKOFF / "cast" / "behaviors" / "lane-warden.json", WARDEN)
    dump(KICKOFF / "cast" / "behaviors" / "speaker-cycler-climb.json", cycler("SPEAKER cycler with centre-chain climb (project reference partner)", climb=True))
    members = lambda b2, b3: [{"slot": 1, "bot": "../cast/bots/regional-shooter.json", "behavior": "../cast/behaviors/speaker-cycler.json", "driver": "veteran"},
                              {"slot": 2, **b2}, {"slot": 3, **b3}]
    weak = {"bot": "../cast/bots/weak-shooter.json", "behavior": "../cast/behaviors/speaker-cycler.json", "driver": "rookie"}
    mid = {"bot": "../cast/bots/regional-shooter.json", "behavior": "../cast/behaviors/speaker-cycler.json", "driver": "veteran"}
    strong = {"bot": "../cast/bots/champ-shooter.json", "behavior": "../cast/behaviors/speaker-cycler.json", "driver": "elite"}
    climber = {"bot": "../cast/bots/regional-climber.json", "behavior": "../cast/behaviors/speaker-cycler-climb.json", "driver": "veteran"}
    for pid, name, basis, b2, b3 in (
        ("weak", "Two weak partners", "Slow, inaccurate shooters with rookie drivers", weak, weak),
        ("mid", "Two mid-pack partners", "The matrix's regional shooters (control)", mid, mid),
        ("strong", "Two strong partners", "Championship-class shooters with elite drivers", strong, strong),
        ("mixed", "One strong, one weak partner", "A typical uneven qualification draw", strong, weak),
        ("climb-overlap", "Two partners who also climb", "Role overlap: mid-pack shooters that also go for the alliance's one chain in the last 12 s", climber, climber),
    ):
        dump(KICKOFF / "partners" / f"{pid}.json", {"schema": "agent-frc/concept-alliance@1", "id": pid, "name": name,
             "authors": ["agent-frc-2024-poc"], "basis": basis + ". Slot 1 is replaced by the candidate (--swap-bot B1).",
             "members": members(b2, b3)})
    print("wrote", len(CANDIDATES), "candidates and", len(CAST), "cast bots")


if __name__ == "__main__":
    main()
