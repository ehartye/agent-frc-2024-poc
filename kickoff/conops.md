# Concept of operations: a 2024 SPEAKER cycler

The role is in the provisional [strategy brief](strategy.md): score SPEAKER NOTES at least as well as a median robot with any partners, and climb only when the climb costs no more than one NOTE. This page walks one NOTE through a cycle, then shows how each candidate changes the walk. Times come from kinematic rehearsals of the [regional scenario](scenarios/regional.json) (Agent FRC 0.176.0, kernel `bd608d1`) and stay premises until measured on hardware.

## One NOTE, start to finish (BLUE, TELEOP)

| Step | Where | What happens | Time | Shared resource |
| --- | --- | --- | --- | --- |
| Approach | BLUE's SOURCE, at the far end of the field from BLUE's SPEAKER | Drive empty to the NOTE BLUE's human player dropped (a new one every 2.5 s, at most 3 waiting) | 2–3 s | the lanes past and under the STAGE; partners going the same way |
| Capture | at the NOTE | Full-width under-bumper rollers take the NOTE on contact | 0.25 s (assumed) | the NOTE: a partner may take it first |
| Retain | inside the robot | Index the NOTE to the shooter. One NOTE is the possession limit | 0.10–0.20 s | none |
| Transfer | toward BLUE's SPEAKER | Drive loaded until the robot can shoot: a moving shooter fires from midfield, a stopping shooter drives to a pose | 1–4 s | the STAGE lanes; the SUBWOOFER face if every robot shoots there |
| Place (shoot) | in range of the SPEAKER | Aim the chassis or turret and fire through `thing.speaker-opening` | 0.25–0.30 s, plus aiming | the four shooting poses |
| Reset | where it shot | Turn and leave for the SOURCE | under 1 s | none |

The median robot delivers a NOTE every 5.4 s and shoots about 25 a match. It spends 43% of the match driving empty and 30% driving loaded. **Drive time is the match, and how early a robot can shoot sets how much of it is loaded.** The scored NOTE goes back to BLUE's human player, so the SOURCE never runs dry.

## What overlaps, and what cannot

- **Drive and intake overlap.** No candidate stops to collect.
- **Drive and shoot overlap only for a robot that fires while moving**, and only below its moving-shot speed cap. That is the median reference, turret-wing and low-turret.
- **One NOTE at a time.** A bigger hopper does not help.
- **The climb replaces about two NOTES.** It is worth 3 points, so on this kernel it costs about 2.4 points on average (12 paired seeds, resolved; [endgame experiment](../experiments/endgame/README.md)).

## How each candidate changes the walk

Regional scenario, the scenario's own partners. "NOTES shot" is the mean over seeds 1–12 of the candidate's own shots ([sweep study](results/sweeps.json)); seconds per delivered NOTE are from seed 1. Shots are attempts: the kernel pays the alliance and leaves per-robot credit open.

| Candidate | Transfer | Place | Gives up | NOTES shot | Seconds per NOTE | Climbed |
| --- | --- | --- | --- | ---: | ---: | --- |
| reference: seeded [median cycler](bots/median-cycler.json) | under the STAGE (0.62 m) | turret ±120°, fires while moving | — | 25.2 | 5.4 | 12 of 12 |
| [under-stage-pivot](concepts/under-stage-pivot.json) | under the STAGE (0.60 m) | stops at the best of 4 poses, pivot 25–60° | turret, moving shots | 23.4 | 6.2 | 12 of 12 |
| [turret-wing](concepts/turret-wing.json) | around the STAGE (0.84 m is too tall) | fires while moving | the STAGE lanes, the climb | 33.1 | 3.2 | — |
| [subwoofer-dasher](concepts/subwoofer-dasher.json) | under the STAGE, fastest drive (5.0 m/s) | stops only at the SUBWOOFER face | range | 18.8 | 8.6 | 12 of 12 |
| [low-turret](concepts/low-turret.json) | under the STAGE (0.60 m) | turret ±180°, fires while moving from a 0.60 m release | release height, packaging room | 31.8 | 3.7 | 12 of 12 |

The [conceptual design record](conceptual-design.md) compares these across partner sets and swept premises.

## Reserve and fallback

- **Reserve:** at today's cycle rate, keep cycling through the last 20 s. Climb when cycles are slow or a ranking point needs it; the climb cannot start before the last 20 s.
- **Fallback:** if a mechanism fails, drive to the SUBWOOFER, which every candidate can shoot from.
