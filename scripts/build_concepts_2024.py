"""Write the four 2024 concept candidates as frc-design-kernel/concept@1 documents in kickoff/concepts/.

Every number is a project premise with its label and basis. The candidates differ in how they divide the
functions, not in suppliers:

  under-stage-pivot  short enough to drive under the STAGE (0.711 m), a pivoting shooter that reaches every
                     SPEAKER pose, and a chain climb. Gives up a turret and shooting on the move.
  turret-wing        a tall turret shooter that fires while moving from the WING. Gives up the routes under
                     the STAGE and the climb.
  subwoofer-dasher   a light, fast robot with a fixed short-range shooter that scores only against the
                     SUBWOOFER, and a chain climb. Gives up range.
  low-turret         the turret-wing shooter packaged at 0.60 m to drive under the STAGE, with a chain climb.
                     Gives up release height and packaging room.

Usage: python scripts/build_concepts_2024.py
"""

from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "kickoff" / "concepts"

SWERVE = ("Standard 4-module swerve drivetrain bound (120-240 in/s top speed, 150-400 in/s2 acceleration, "
          "180-540 deg/s rotation); replace with the chosen module, ratio and current limits.")
STAGE = "STAGE lowest overhead part 0.711 m (native field extracted.json, thing.stage-core band bottom)."
MASS = {"min": 46.7, "max": 52.4, "unit": "kg", "label": "assumed",
        "basis": "82-92% of the 56.93 kg (125 lb) robot mass limit, limit.r103 in the native 2024 rules."}


def q(value, unit, basis, label="assumed"):
    return {"value": value, "unit": unit, "label": label, "basis": basis}


def r(lo, hi, unit, basis, label="assumed"):
    return {"min": lo, "max": hi, "unit": unit, "label": label, "basis": basis}


def body(stowed, max_h, basis_h):
    return {
        "frameLength": q(0.70, "m", "27.5 in square swerve frame, within the 120 in (3.048 m) frame perimeter limit."),
        "frameWidth": q(0.70, "m", "27.5 in square swerve frame, within the 120 in (3.048 m) frame perimeter limit."),
        "bumper": q(0.08, "m", "Bumper depth: backing plus pool noodle plus cover."),
        "stowedHeight": q(stowed, "m", basis_h),
        "maxHeight": q(max_h, "m", "Raised height while climbing or shooting, under the 48 in (1.219 m) in-play limit."),
        "maxReach": q(0.20, "m", "Deployed intake beyond the frame perimeter, under the 12 in (0.305 m) extension limit."),
        "groundClearance": q(0.04, "m", "Carpet clearance of the frame."),
    }


def intake(seconds, width=0.60):
    return [{
        "id": "under-bumper", "face": "front", "pieces": ["note"],
        "width": q(width, "m", "Full-width under-bumper roller intake ('touch it, own it')."),
        "extension": q(0.16, "m", "Rollers proud of the bumper (within the 0.305 m R105 extension limit)."),
        "headingTolerance": q(35, "deg", "A NOTE is a ring and centres in a wide roller mouth."),
        "secondsPerPiece": q(seconds, "s", "Touch-to-held time of a full-width roller intake."),
        "requiresStop": False,
        "acquireHeight": r(0.0, 0.42, "m", "Floor and SOURCE chute mouth pickup height band."),
    }]


def storage(transfer):
    return {
        "capacity": {"note": q(1, "pieces", "The in-play possession limit is one NOTE (G408 in the native rules).", "required")},
        "transferTime": q(transfer, "s", "Index from the intake to the shooter."),
    }


def climb(seconds=2.0):
    return {
        "climbTime": q(seconds, "s", "Hook and winch onto a chain (the 2024 rehearsal latches after min(2 s, climbTime))."),
        "reachHeight": q(0.75, "m", "Hook height that reaches a chain (chain low point about 0.72 m)."),
    }


def write(doc):
    """Write one concept as LF JSON, mass range included."""
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{doc['id']}.json").write_bytes((json.dumps(doc, indent=2) + "\n").encode("utf-8"))


def main() -> int:
    write({
        "schema": "frc-design-kernel/concept@1", "id": "under-stage-pivot", "name": "Under-STAGE pivot shooter with climb",
        "basis": ("Short pivoting-arm shooter that drives under the STAGE, shoots from the SUBWOOFER, PODIUM and WING "
                  "poses by changing elevation, and climbs a chain."),
        "body": body(0.60, 0.95, f"Stowed under the STAGE with 0.11 m margin: {STAGE}"),
        "mass": MASS,
        "drive": {"type": "swerve",
                  "topSpeed": q(4.6, "m/s", SWERVE), "accel": q(5.0, "m/s2", SWERVE), "rotation": q(400, "deg/s", SWERVE)},
        "inputs": intake(0.25),
        "storage": storage(0.15),
        "outputs": [{
            "id": "pivot-shooter", "face": "front", "kind": "ranged", "pieces": ["note"],
            "secondsPerPiece": q(0.30, "s", "Feed into spun-up flywheels."),
            "requiresStop": True,
            "successFraction": q(0.92, "1", "Stationary SPEAKER shots inside 4 m with an aimed chassis."),
            "ranged": {
                "releaseHeight": q(0.50, "m", "Exit height of the arm-mounted flywheels."),
                "launchSpeed": r(2.0, 14.0, "m/s", "Flywheel exit speed band (throttled down to ~3-4 m/s for AMP lobs, up to 14 m/s for full-WING SPEAKER shots)."),
                "elevation": r(25, 60, "deg", "Arm pivot travel."),
                "elevationSlew": q(180, "deg/s", "Arm pivot rate."),
                "aimTolerance": q(2.5, "deg", "Chassis heading error that still scores (no turret)."),
            },
        }],
        "concurrency": {"intakeWhileScoring": False},
        "endgame": climb(),
    })
    write({
        "schema": "frc-design-kernel/concept@1", "id": "turret-wing", "name": "Tall turret shooter, fires while moving",
        "basis": ("Turreted, hooded shooter that fires while moving from anywhere in its WING. Too tall for the STAGE, "
                  "so it routes around it, and it does not climb."),
        "body": body(0.84, 1.15, f"Turret and hood stowed above the STAGE clearance on purpose: {STAGE}"),
        "mass": MASS,
        "drive": {"type": "swerve",
                  "topSpeed": q(4.38, "m/s", SWERVE), "accel": q(4.1, "m/s2", SWERVE), "rotation": q(360, "deg/s", SWERVE)},
        "inputs": intake(0.35),
        "storage": storage(0.25),
        "outputs": [{
            "id": "turret-shooter", "face": "front", "kind": "ranged", "pieces": ["note"],
            "secondsPerPiece": q(0.62, "s", "Turret indexing, hood trim, and flywheel recovery between shots."),
            "requiresStop": False,
            "successFraction": q(0.95, "1", "Stationary SPEAKER shots with a high-release turret and adjustable hood."),
            "ranged": {
                "releaseHeight": q(0.75, "m", "Exit height of the turret flywheels."),
                "launchSpeed": r(2.0, 7.2, "m/s", ("Flywheel band throttled down for close AMP lobs and capped at 7.2 m/s "
                                                   "so solvable SPEAKER shots stay inside about 3.9 m (the WING interior), "
                                                   "keeping moving shots honest relative to the around-STAGE travel time.")),
                "elevation": r(35, 65, "deg", "Hood travel."),
                "elevationSlew": q(120, "deg/s", "Hood rate."),
                "turret": r(-180, 180, "deg", "Full turret rotation."),
                "turretSlew": q(150, "deg/s", "Turret slew rate for tall mast inertia."),
                "aimTolerance": q(2.5, "deg", "Azimuth error that still scores."),
                "firesWhileMoving": {
                    "maxRobotSpeed": q(1.1, "m/s", "Speed cap for stable moving shots with a tall turret."),
                    "successFraction": q(0.88, "1", "Share of moving shots that score."),
                },
            },
        }],
        "concurrency": {"intakeWhileScoring": True},
    })
    write({
        "schema": "frc-design-kernel/concept@1", "id": "subwoofer-dasher", "name": "Light SUBWOOFER shooter with climb",
        "basis": ("Light, fast robot with a fixed shooter that scores only against the SUBWOOFER face, under the STAGE, "
                  "and climbs a chain. Range is traded for drive speed and simplicity."),
        "body": body(0.52, 0.90, f"Low fixed shooter, well under the STAGE: {STAGE}"),
        "mass": {"min": 40.0, "max": 47.0, "unit": "kg", "label": "assumed",
                 "basis": "70-83% of the 56.93 kg robot mass limit (limit.r103): no pivot or turret."},
        "drive": {"type": "swerve",
                  "topSpeed": q(5.0, "m/s", SWERVE), "accel": q(5.2, "m/s2", SWERVE), "rotation": q(450, "deg/s", SWERVE)},
        "inputs": intake(0.25),
        "storage": storage(0.10),
        "outputs": [{
            "id": "fixed-shooter", "face": "front", "kind": "ranged", "pieces": ["note"],
            "secondsPerPiece": q(0.25, "s", "Feed into spun-up flywheels."),
            "requiresStop": True,
            "successFraction": q(0.97, "1", "Shots from against the SUBWOOFER face."),
            "ranged": {
                "releaseHeight": q(0.55, "m", "Exit height of the fixed flywheels."),
                "launchSpeed": r(2.0, 7.6, "m/s", ("Flywheel speed band: ~6.65 m/s from the SUBWOOFER approach and "
                                                   "~2.0-3.9 m/s throttled for close AMP lobs; PODIUM shots (> 8 m/s) "
                                                   "remain out of reach.")),
                "elevation": r(62, 62, "deg", "Fixed shooter angle sized to clear the SPEAKER hood lip from the SUBWOOFER approach (~6.55 m)."),
                "aimTolerance": q(12.0, "deg", "Chassis heading tolerance accepted by the 1.05 m wide SPEAKER opening at SUBWOOFER range (no turret)."),
            },
        }],
        "concurrency": {"intakeWhileScoring": False},
        "endgame": climb(),
    })
    write({
        "schema": "frc-design-kernel/concept@1", "id": "low-turret", "name": "Low turret shooter that fits under the STAGE and climbs",
        "basis": ("The turret-wing shooter packaged low enough to drive under the STAGE, with a chain climb: a hybrid "
                  "of turret-wing's moving shots and under-stage-pivot's routes and endgame. The lower release height "
                  "and tighter packaging are the price."),
        "body": body(0.60, 0.95, f"Turret and hood packaged under the STAGE with 0.11 m margin: {STAGE}"),
        "mass": MASS,
        "drive": {"type": "swerve",
                  "topSpeed": q(4.4, "m/s", SWERVE), "accel": q(4.5, "m/s2", SWERVE), "rotation": q(360, "deg/s", SWERVE)},
        "inputs": intake(0.25),
        "storage": storage(0.20),
        "outputs": [{
            "id": "turret-shooter", "face": "front", "kind": "ranged", "pieces": ["note"],
            "secondsPerPiece": q(0.30, "s", "Feed into spun-up flywheels."),
            "requiresStop": False,
            "successFraction": q(0.90, "1", "Stationary SPEAKER shots with a turret and an adjustable hood."),
            "ranged": {
                "releaseHeight": q(0.60, "m", "Exit height of the turret flywheels, lowered to fit under the STAGE."),
                "launchSpeed": r(2.0, 9.0, "m/s", "Flywheel band covering throttled close AMP lobs through mid-WING SPEAKER shots from the lower release."),
                "elevation": r(35, 65, "deg", "Hood travel."),
                "elevationSlew": q(180, "deg/s", "Hood rate."),
                "turret": r(-180, 180, "deg", "Full turret rotation."),
                "turretSlew": q(360, "deg/s", "Turret slew rate."),
                "aimTolerance": q(2.5, "deg", "Azimuth error that still scores."),
                "firesWhileMoving": {
                    "maxRobotSpeed": q(2.5, "m/s", "Speed cap for moving shots."),
                    "successFraction": q(0.80, "1", "Share of moving shots that score (same premise as turret-wing)."),
                },
            },
        }],
        "concurrency": {"intakeWhileScoring": True},
        "endgame": climb(),
    })
    print("wrote", sorted(p.name for p in OUT.glob("*.json")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
