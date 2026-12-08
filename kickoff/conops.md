# Concept of operations: a 2024 SPEAKER cycler

The role is in the provisional [strategy brief](strategy.md): score SPEAKER NOTES at least as well as a median robot with any partners, and climb when the climb pays more than the NOTES it costs. This page walks one NOTE through a cycle, then shows how each candidate changes the walk. Times are from single kinematic rehearsals (regional scenario, seed 1, Agent FRC 0.169.0, kernel `8bd82df`) and are premises until measured.

## One NOTE, start to finish (BLUE, TELEOP)

| Step | Where | What happens | Time | Shared resource |
| --- | --- | --- | --- | --- |
| Approach | BLUE's SOURCE end of the field (x ≈ −7 m), 14 m from BLUE's SPEAKER | Drive empty from the SPEAKER to the NOTES the human player put back | about 6–7 s | the lane past the STAGE; partners heading the same way |
| Capture | at the NOTE | Full-width under-bumper rollers take the NOTE on contact | 0.25 s (assumed) | the NOTE: a partner may take it first |
| Retain | inside the robot | Index the NOTE to the shooter. One NOTE is the possession limit (G408) | 0.10–0.20 s | none |
| Transfer | across the field, 14 m | Drive loaded back to a shooting pose, under the STAGE if the robot fits (0.711 m) | about 7 s | the STAGE lanes; the SUBWOOFER face if every robot shoots there |
| Place (shoot) | a SPEAKER pose: SUBWOOFER, PODIUM or WING | Aim the chassis or turret, fire through `thing.speaker-opening` | 0.25–0.30 s, plus aiming | the shooting poses |
| Reset | at the pose | Turn and leave for the SOURCE | under 1 s | none |

A median robot spends about 40% of the match driving empty and about 50% driving loaded. Shooting and collecting take about 10% together. One cycle takes 13–15 s, so the robot scores about 9–10 NOTES of its own. **Drive time is the match.**

## What overlaps, and what cannot

- **Drive and intake overlap.** No candidate stops to collect.
- **Drive and shoot overlap only with a turret that fires while moving.** The other candidates stop at a pose.
- **One NOTE at a time.** Possession is limited to one, so a bigger hopper does not help.
- **The climb replaces cycling.** It starts with about 15 s left, takes up to 2 s once at the chain, and is worth 3 points. A TELEOP NOTE is worth 2.

## How each candidate changes the walk

| Candidate | Transfer | Place | Gives up | NOTES (seed 1) | Seconds per NOTE |
| --- | --- | --- | --- | ---: | ---: |
| [under-stage-pivot](concepts/under-stage-pivot.json) | under the STAGE (34 frames there) | stops at any of the 4 poses | turret, moving shots | 9 | 14.4 |
| [turret-wing](concepts/turret-wing.json) | around the STAGE (0.84 m is too tall) | fires while moving, up to about 5.7 m | under-STAGE lanes, the climb | 7 | 13.4 |
| [subwoofer-dasher](concepts/subwoofer-dasher.json) | under the STAGE (34 frames), fastest drive | stops only at the SUBWOOFER | range | 10 | 14.5 |

The [concept study](conceptual-design.md) compares these over three seeds, five partner sets and swept premises.

## Reserve and fallback

- **Reserve:** the last 15 s go to the climb when the [endgame experiment](../experiments/endgame/) says it pays.
- **Fallback:** if a mechanism fails, drive to the SUBWOOFER, which every candidate can shoot from.
