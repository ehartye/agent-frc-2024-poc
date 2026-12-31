"""Write the six 2024 Championship-tier concept candidates as frc-design-kernel/concept@1 JSON files.

Every number is a project premise with its label and basis, calibrated against pre-2024 aggregate
compendium bands (2014-2023, exclusive cutoff before 2024):
  - Drive speed: pre-2024 measured median 4.88 m/s (p75 5.49 m/s), free-speed p25-median 4.97-5.24 m/s.
  - Deploy/intake cadence: pre-2024 playback deploy median 0.47 s (p25-p75 0.27-0.59 s).
  - Chain climb time: pre-2024 playback climb median 1.77 s (p75 3.20 s); team-reported p25 2.88 s.

Zero-extension under-bumper ground intakes (mount: "under-bumper", extension: 0.0) sit flush inside
the bumper perimeter to minimize frame exposure and collision risk while maintaining under-STAGE height.

Candidates:
  under-stage-pivot  Low-profile (0.60 m) variable-angle pivot shooter + AMP/ferry + chain climb.
  low-turret         Under-STAGE (0.62 m) +-180 deg turret shooting on the move + chain climb.
  turret-wing        Tall (0.84 m) +-180 deg moving-shot turret (routes around STAGE, no climb).
  subwoofer-dasher   Lightest fixed-angle (58 deg) point-blank SUBWOOFER shooter + chain climb.
  stage-trap-climber Under-STAGE (0.60 m) pivot shooter + elevator TRAP placer + chain climb.
  amp-specialist     Compact (0.58 m) fast AMP/wing-ferry lobber + chain climb.

Usage: python scripts/build_concepts_2024.py
"""

from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "kickoff" / "concepts"

SWERVE = (
    "Pre-2024 high-tier 4-module swerve band (measured median 4.88 m/s, p75 5.49 m/s; "
    "accel 5.5-6.5 m/s2); replace with chosen module ratio and current limits."
)
STAGE = "STAGE lowest overhead part 0.711 m (native field extracted.json, thing.stage-core band bottom)."
MASS_STD = {
    "min": 46.5,
    "max": 52.0,
    "unit": "kg",
    "label": "assumed",
    "basis": "82-91% of the 56.93 kg (125 lb) robot mass limit (limit.r103 in the native 2024 rules).",
}


def q(value, unit, basis, label="assumed"):
    return {"value": value, "unit": unit, "label": label, "basis": basis}


def r(lo, hi, unit, basis, label="assumed"):
    return {"min": lo, "max": hi, "unit": unit, "label": label, "basis": basis}


def body(stowed, max_h, basis_h, max_reach=0.20):
    return {
        "frameLength": q(0.70, "m", "27.5 in square swerve frame, within the 120 in (3.048 m) frame perimeter limit."),
        "frameWidth": q(0.70, "m", "27.5 in square swerve frame, within the 120 in (3.048 m) frame perimeter limit."),
        "bumper": q(0.08, "m", "Bumper depth: backing plus pool noodle plus cover."),
        "stowedHeight": q(stowed, "m", basis_h),
        "maxHeight": q(max_h, "m", "Raised height while climbing or shooting, under the 48 in (1.219 m) in-play limit."),
        "maxReach": q(max_reach, "m", "Deployed mechanism extension beyond frame perimeter, under the 12 in (0.305 m) limit."),
        "groundClearance": q(0.04, "m", "Carpet clearance of the frame."),
    }


def under_bumper_intake(seconds, width=0.60):
    return [{
        "id": "under-bumper",
        "face": "front",
        "mount": "under-bumper",
        "pieces": ["note"],
        "width": q(width, "m", "Full-width zero-extension under-bumper roller intake."),
        "extension": q(0.0, "m", "Flush inside bumper perimeter (mount: under-bumper, zero frame protrusion)."),
        "headingTolerance": q(35, "deg", "A NOTE is a compliant ring that centers in a wide roller throat."),
        "secondsPerPiece": q(
            seconds,
            "s",
            "Touch-to-held time calibrated to pre-2024 playback deploy band (median 0.47 s, p25-p75 0.27-0.59 s).",
        ),
        "requiresStop": False,
        "acquireHeight": r(0.0, 0.42, "m", "Floor and SOURCE chute mouth pickup height band."),
    }]


def storage(transfer):
    return {
        "capacity": {
            "note": q(1, "pieces", "The in-play possession limit is one NOTE (G408 in the native rules).", "required"),
        },
        "transferTime": q(transfer, "s", "Index path from under-bumper intake to launcher."),
    }


def climb(seconds=2.5, reach=0.88):
    return {
        "climbTime": q(
            seconds,
            "s",
            "Hook-and-winch chain climb calibrated to pre-2024 playback climb band (median 1.77 s, p75 3.20 s; team-reported p25 2.88 s).",
        ),
        "reachHeight": q(reach, "m", "Hook height clearing a chain low point (~0.72 m)."),
    }


def write(doc):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{doc['id']}.json").write_bytes((json.dumps(doc, indent=2) + "\n").encode("utf-8"))


def main() -> int:
    write({
        "schema": "frc-design-kernel/concept@1",
        "id": "under-stage-pivot",
        "name": "Under-STAGE pivot shooter with climb",
        "basis": (
            "Low-profile (0.60 m) variable-angle pivoting-arm shooter with zero-extension under-bumper intake; "
            "shoots SPEAKER from range, AMP lobs, and wing ferry passes, routes under the STAGE, and climbs a chain."
        ),
        "body": body(0.60, 0.95, f"Stowed under the STAGE with 0.11 m margin: {STAGE}"),
        "mass": MASS_STD,
        "drive": {
            "type": "swerve",
            "topSpeed": q(5.0, "m/s", SWERVE),
            "accel": q(6.0, "m/s2", SWERVE),
            "rotation": q(480, "deg/s", SWERVE),
        },
        "inputs": under_bumper_intake(0.45),
        "storage": storage(0.15),
        "outputs": [{
            "id": "pivot-shooter",
            "face": "front",
            "kind": "ranged",
            "pieces": ["note"],
            "secondsPerPiece": q(0.25, "s", "Feed into spun-up variable-angle flywheels."),
            "requiresStop": True,
            "successFraction": q(0.92, "1", "Stationary SPEAKER shots inside 4 m with aimed chassis."),
            "ranged": {
                "releaseHeight": q(0.50, "m", "Exit height of the arm-mounted flywheels."),
                "launchSpeed": r(
                    2.0,
                    14.0,
                    "m/s",
                    "Flywheel exit band covering throttled AMP lobs (~3-4 m/s), wing ferry passes, and long-range SPEAKER shots.",
                ),
                "elevation": r(25, 62, "deg", "Variable pivot travel enabling high-arc re-solves over shot blockers."),
                "elevationSlew": q(180, "deg/s", "Arm pivot rate."),
                "aimTolerance": q(30.0, "deg", "Chassis heading tolerance accepted by SPEAKER/AMP openings (no turret)."),
            },
        }],
        "concurrency": {"intakeWhileScoring": False},
        "endgame": climb(2.5),
    })

    write({
        "schema": "frc-design-kernel/concept@1",
        "id": "low-turret",
        "name": "Low turret shooter that fits under the STAGE and climbs",
        "basis": (
            "Hybrid turret-wing shooter packaged at 0.62 m under the STAGE with zero-extension under-bumper intake, "
            "moving shots (+-180 deg turret), and chain climb. Trades packaging mass and tight turret volume for "
            "shot-blocker perturbation attenuation and under-STAGE routing."
        ),
        "body": body(0.62, 0.98, f"Turret and hood packaged under the STAGE with 0.09 m margin: {STAGE}"),
        "mass": {
            "min": 48.0,
            "max": 53.5,
            "unit": "kg",
            "label": "assumed",
            "basis": "84-94% of the 56.93 kg robot mass limit (limit.r103): compact turret ring + climb packaging.",
        },
        "drive": {
            "type": "swerve",
            "topSpeed": q(4.9, "m/s", SWERVE),
            "accel": q(5.7, "m/s2", SWERVE),
            "rotation": q(420, "deg/s", SWERVE),
        },
        "inputs": under_bumper_intake(0.45),
        "storage": storage(0.20),
        "outputs": [{
            "id": "turret-shooter",
            "face": "front",
            "kind": "ranged",
            "pieces": ["note"],
            "secondsPerPiece": q(0.30, "s", "Feed into spun-up turret flywheels."),
            "requiresStop": False,
            "successFraction": q(
                0.94,
                "1",
                "Stationary SPEAKER shots with +-180 deg turret and adjustable hood (calibrated to pre-2024 compendium turret bands; 0.01 below tall turret-wing for lower release angle).",
            ),
            "ranged": {
                "releaseHeight": q(0.60, "m", "Exit height of the turret flywheels, lowered to fit under the STAGE."),
                "launchSpeed": r(2.0, 12.5, "m/s", "Flywheel band covering close AMP lobs, wing ferries, and SPEAKER shots."),
                "elevation": r(28, 66, "deg", "Adjustable hood travel for arc re-solves over shot blockers."),
                "elevationSlew": q(180, "deg/s", "Hood rate."),
                "turret": r(-180, 180, "deg", "Full turret rotation (0.35x contact perturbation attenuation)."),
                "turretSlew": q(360, "deg/s", "Turret slew rate."),
                "aimTolerance": q(2.5, "deg", "Azimuth error that still scores."),
                "firesWhileMoving": {
                    "maxRobotSpeed": q(2.5, "m/s", "Speed cap for moving shots."),
                    "successFraction": q(
                        0.87,
                        "1",
                        "Share of moving shots that score (calibrated to pre-2024 compendium turret bands; 0.01 below tall turret-wing for compact hood packaging).",
                    ),
                },
            },
        }],
        "concurrency": {"intakeWhileScoring": True},
        "endgame": climb(2.8),
    })

    write({
        "schema": "frc-design-kernel/concept@1",
        "id": "turret-wing",
        "name": "Tall turret shooter, fires while moving",
        "basis": (
            "Tall (0.84 m) +-180 deg turreted, hooded shooter firing while moving from anywhere in its WING "
            "with zero-extension under-bumper intake. Too tall for the STAGE, so it routes around it and omits climb."
        ),
        "body": body(0.84, 1.15, f"Turret and hood stowed above the STAGE clearance on purpose: {STAGE}"),
        "mass": MASS_STD,
        "drive": {
            "type": "swerve",
            "topSpeed": q(5.0, "m/s", SWERVE),
            "accel": q(5.8, "m/s2", SWERVE),
            "rotation": q(400, "deg/s", SWERVE),
        },
        "inputs": under_bumper_intake(0.45),
        "storage": storage(0.20),
        "outputs": [{
            "id": "turret-shooter",
            "face": "front",
            "kind": "ranged",
            "pieces": ["note"],
            "secondsPerPiece": q(0.45, "s", "Turret indexing, hood trim, and flywheel recovery between shots."),
            "requiresStop": False,
            "successFraction": q(0.95, "1", "Stationary SPEAKER shots with high-release turret and adjustable hood."),
            "ranged": {
                "releaseHeight": q(0.75, "m", "Exit height of the tall turret flywheels."),
                "launchSpeed": r(2.0, 12.0, "m/s", "Flywheel band throttled for AMP lobs and full-WING SPEAKER shots."),
                "elevation": r(32, 68, "deg", "Hood travel."),
                "elevationSlew": q(150, "deg/s", "Hood rate."),
                "turret": r(-180, 180, "deg", "Full turret rotation."),
                "turretSlew": q(240, "deg/s", "Turret slew rate for tall mast inertia."),
                "aimTolerance": q(2.5, "deg", "Azimuth error that still scores."),
                "firesWhileMoving": {
                    "maxRobotSpeed": q(1.8, "m/s", "Speed cap for stable moving shots with a tall turret."),
                    "successFraction": q(0.88, "1", "Share of moving shots that score."),
                },
            },
        }],
        "concurrency": {"intakeWhileScoring": True},
    })

    write({
        "schema": "frc-design-kernel/concept@1",
        "id": "subwoofer-dasher",
        "name": "Light SUBWOOFER shooter with climb",
        "basis": (
            "Lightest (42.5-48.0 kg) fast robot with a fixed-angle (58 deg) point-blank shooter and zero-extension "
            "under-bumper intake; drives under the STAGE and climbs a chain. Gives up variable angle and ranged flexibility."
        ),
        "body": body(0.52, 0.90, f"Low fixed shooter, well under the STAGE: {STAGE}"),
        "mass": {
            "min": 42.5,
            "max": 48.0,
            "unit": "kg",
            "label": "assumed",
            "basis": "75-84% of the 56.93 kg robot mass limit (limit.r103): compact frame without pivot or turret.",
        },
        "drive": {
            "type": "swerve",
            "topSpeed": q(5.2, "m/s", SWERVE),
            "accel": q(6.4, "m/s2", SWERVE),
            "rotation": q(500, "deg/s", SWERVE),
        },
        "inputs": under_bumper_intake(0.40),
        "storage": storage(0.12),
        "outputs": [{
            "id": "fixed-shooter",
            "face": "front",
            "kind": "ranged",
            "pieces": ["note"],
            "secondsPerPiece": q(0.25, "s", "Feed into spun-up fixed flywheels."),
            "requiresStop": True,
            "successFraction": q(0.97, "1", "Uncontested shots from against the SUBWOOFER face."),
            "ranged": {
                "releaseHeight": q(0.55, "m", "Exit height of the fixed flywheels."),
                "launchSpeed": r(
                    2.0,
                    8.0,
                    "m/s",
                    "Flywheel speed band: ~6.6-7.6 m/s from SUBWOOFER face and ~2.0-3.9 m/s for close AMP lobs; longer shots out of reach.",
                ),
                "elevation": r(58, 58, "deg", "Fixed angle; cannot re-solve higher arcs around shot blockers."),
                "aimTolerance": q(30.0, "deg", "Chassis heading tolerance accepted by SPEAKER/AMP openings (no turret)."),
            },
        }],
        "concurrency": {"intakeWhileScoring": False},
        "endgame": climb(2.2),
    })

    write({
        "schema": "frc-design-kernel/concept@1",
        "id": "stage-trap-climber",
        "name": "Under-STAGE Trap placer + Chain climber",
        "basis": (
            "Low-profile (0.60 m stowed) shooter-climber with zero-extension under-bumper intake and an elevator-wrist "
            "TRAP placer extending to 2.08 m after climbing under the 0.711 m STAGE."
        ),
        "body": body(0.60, 1.21, f"Stowed under the 0.711 m STAGE with 0.11 m margin: {STAGE}", max_reach=0.25),
        "mass": {
            "min": 49.5,
            "max": 55.0,
            "unit": "kg",
            "label": "assumed",
            "basis": "87-97% of the 56.93 kg robot mass limit (limit.r103): shooter + elevator TRAP placer + climber.",
        },
        "drive": {
            "type": "swerve",
            "topSpeed": q(4.8, "m/s", SWERVE),
            "accel": q(5.5, "m/s2", SWERVE),
            "rotation": q(460, "deg/s", SWERVE),
        },
        "inputs": under_bumper_intake(0.48),
        "storage": storage(0.20),
        "outputs": [
            {
                "id": "pivot-shooter",
                "face": "front",
                "kind": "ranged",
                "pieces": ["note"],
                "secondsPerPiece": q(0.30, "s", "Feed into spun-up flywheels."),
                "requiresStop": True,
                "successFraction": q(0.92, "1", "Stationary SPEAKER and AMP shots inside 4 m."),
                "ranged": {
                    "releaseHeight": q(0.50, "m", "Low pivot shooter exit height."),
                    "launchSpeed": r(2.0, 14.0, "m/s", "Variable flywheel band covering AMP lobs and long-range SPEAKER shots."),
                    "elevation": r(22, 72, "deg", "Wide pivoting hood range for AMP and SPEAKER."),
                    "elevationSlew": q(180, "deg/s", "Hood pivot slew rate."),
                    "aimTolerance": q(46.0, "deg", "Chassis alignment tolerance accepted by SPEAKER/AMP openings."),
                },
            },
            {
                "id": "trap-placer",
                "face": "front",
                "kind": "place",
                "pieces": ["note"],
                "secondsPerPiece": q(0.65, "s", "Elevator lift + TRAP roller release."),
                "requiresStop": True,
                "successFraction": q(0.90, "1", "TRAP placement success when aligned under STAGE."),
                "place": {
                    "standOff": r(0.05, 0.35, "m", "Bumper-to-STAGE TRAP placement standoff."),
                    "headingTolerance": q(15.0, "deg", "TRAP slot alignment tolerance."),
                    "releaseHeight": r(0.5, 2.08, "m", "Elevator/wrist TRAP release height while elevated on STAGE."),
                    "liftRate": q(2.0, "m/s", "Elevator lift speed for TRAP placement."),
                },
            },
        ],
        "concurrency": {"intakeWhileScoring": False},
        "endgame": climb(2.8),
    })

    write({
        "schema": "frc-design-kernel/concept@1",
        "id": "amp-specialist",
        "name": "AMP & Wing-Ferry Specialist with Climb",
        "basis": (
            "Compact (0.58 m stowed) high-speed AMP scorer and wing ferry specialist with zero-extension under-bumper "
            "intake and chain climb. Gives up high-speed long-range SPEAKER shooting to stockpile wing NOTES for partners."
        ),
        "body": body(0.58, 0.92, f"Stowed well under the STAGE with 0.13 m margin: {STAGE}"),
        "mass": {
            "min": 44.0,
            "max": 49.5,
            "unit": "kg",
            "label": "assumed",
            "basis": "77-87% of the 56.93 kg robot mass limit (limit.r103): compact AMP/ferry lobber + climber.",
        },
        "drive": {
            "type": "swerve",
            "topSpeed": q(5.1, "m/s", SWERVE),
            "accel": q(6.2, "m/s2", SWERVE),
            "rotation": q(490, "deg/s", SWERVE),
        },
        "inputs": under_bumper_intake(0.40),
        "storage": storage(0.12),
        "outputs": [{
            "id": "amp-ferry-lobber",
            "face": "front",
            "kind": "ranged",
            "pieces": ["note"],
            "secondsPerPiece": q(0.22, "s", "Fast low-speed roller release for AMP and wing ferry arcs."),
            "requiresStop": True,
            "successFraction": q(0.95, "1", "Short-range AMP and ferry lob accuracy."),
            "ranged": {
                "releaseHeight": q(0.58, "m", "Low angled exit height clearing bumper and STAGE underpass."),
                "launchSpeed": r(2.0, 9.5, "m/s", "Low-to-mid speed band sized for close AMP pockets, wing ferries, and short SPEAKER shots."),
                "elevation": r(32, 62, "deg", "Steep lobbing hood angle clearing chassis cleanly without self-collision."),
                "elevationSlew": q(180, "deg/s", "Hood pivot rate."),
                "aimTolerance": q(35.0, "deg", "Wide tolerance for AMP/ferry targeting."),
            },
        }],
        "concurrency": {"intakeWhileScoring": False},
        "endgame": climb(2.3),
    })

    print("wrote", sorted(p.name for p in OUT.glob("*.json")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
