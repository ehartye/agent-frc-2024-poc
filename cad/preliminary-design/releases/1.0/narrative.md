# Under-STAGE Pivot 1.0 — Preliminary Design Narrative

## Architecture Summary

**Under-STAGE Pivot 1.0** implements the selected `under-stage-pivot` 2024 CRESCENDO architecture from [`concept-handoff.json`](concept-handoff.json):

- **Drivetrain & Frame:** Rear-chamfered `700 x 700 mm` (`0.1` rear chamfer) 6061-T6 swerve chassis at `40 mm` ground clearance with six mitered alliance-blue bumper segments (`80 mm` deep, `Z = 40–167 mm`) and a lowered belly-pan SLA battery pocket.
- **Over-Bumper Roller Intake:** Pivoting `560 mm` active-width roller intake deploying `<= 160 mm` beyond the frame perimeter (`X <= 510 mm`, within the `200 mm` conceptual reach premise and `305 mm` R105 limit), with `+/-3 mm` slotted bearing blocks (`intake_roller_slot`) to tune NOTE compression.
- **Enclosed Single-NOTE Indexer Bay:** Full-perimeter `520 x 440 x 85 mm` indexer bay (`Z = 200–285 mm`) above the battery pocket holding one `355.6 mm` OD / `50.8 mm` thick foam NOTE legally (G408).
- **Under-STAGE Pivoting Twin-Flywheel Shooter:** Rear-pivoted `25–60 deg` elevation arm with counter-rotating `101.6 mm` flywheels and feeder roller, stowing at `<= 586 mm` (`> 124 mm` below the `711 mm` STAGE overhead beam) and firing across `3.5–14.0 m/s` for AMP lobs through full-WING SPEAKER shots.
- **Rear Telescoping STAGE Chain Climber:** Twin-hook linear climber stowing at `575 mm` and extending `310 mm` to `885 mm` (`<= 950 mm` conceptual max height) to latch the `720 mm` STAGE chain for ONSTAGE / ENSEMBLE RP.

## Strategic Objectives & Verification Plan

1. **Under-STAGE transit:** Verified across stowed, acquire, transfer, reset, and park poses (`<= 600 mm` stowed height, `> 110 mm` margin under `stage_beam`).
2. **Floor NOTE acquisition:** Verified by planar trial `floor_note_acquire` with `+/-3 mm` `intake_roller_slot` adjustment and unpowered control rejection.
3. **Single-NOTE retention & mass/power budgets:** Verified by kernel cargo bay containment (`bayContainmentOk`), transit passage clearance, dry mass `<= 52.4 kg` (`R103 <= 56.93 kg`), and loaded bus voltage `>= 9.0 V`.
4. **SPEAKER / AMP ranged scoring:** Verified by `cargo.launchPorts` (`pivot_shooter_port`) self-clearance across `25–60 deg` elevation and 3D MuJoCo torus trial `speaker_note_launch` into `speaker_hood` with low-speed control rejection.
5. **Endgame STAGE climb:** Verified geometrically in `endgame_climb` (`885 mm` hook reach above `720 mm` chain) with a dedicated pit bench test for swinging-chain latch reliability.
