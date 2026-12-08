# Concept of operations: a 2024 SPEAKER cycler that climbs

The role is in the provisional [strategy brief](strategy.md): score SPEAKER NOTES at least as well as a median robot with any partners, and climb a chain when the climb pays more than the NOTES it costs. This page walks one NOTE through a cycle, then shows how each candidate changes the walk. Times come from kinematic rehearsals of the [regional scenario](scenarios/regional.json) (Agent FRC 0.174.0, kernel `bb374cc`) and stay premises until measured on hardware.

## One NOTE, start to finish (BLUE, TELEOP)

| Step | Where | What happens | Time | Shared resource |
| --- | --- | --- | --- | --- |
| Approach | BLUE's SOURCE, at the far end of the field from BLUE's SPEAKER | Drive empty to the NOTE the human player dropped (a new one every 2.5 s, at most 3 waiting) | about 5 s | the lanes past and under the STAGE; partners going the same way |
| Capture | at the NOTE | Full-width under-bumper rollers take the NOTE on contact | 0.25 s (assumed) | the NOTE: a partner may take it first |
| Retain | inside the robot | Index the NOTE to the shooter. One NOTE is the possession limit | 0.10–0.20 s | none |
| Transfer | across the field, about 14 m | Drive loaded to a shooting pose, under the STAGE (0.711 m) if the robot fits | about 5 s | the STAGE lanes; the SUBWOOFER face if every robot shoots there |
| Place (shoot) | a SPEAKER pose: SUBWOOFER, PODIUM or WING | Aim the chassis or turret and fire through `thing.speaker-opening` | 0.25–0.30 s, plus aiming | the four shooting poses |
| Reset | at the pose | Turn and leave for the SOURCE | under 1 s | none |

A median robot spends about 42% of the match driving empty and 44% driving loaded; shooting, collecting and the climb take the rest. It shoots 13–14 NOTES of its own. **Drive time is the match.** The scored NOTE goes back to BLUE's human player, so the SOURCE never runs dry.

## What overlaps, and what cannot

- **Drive and intake overlap.** No candidate stops to collect.
- **Drive and shoot overlap only with a turret that fires while moving**, and only below its moving-shot speed cap (2.5 m/s for turret-wing). The other candidates stop at a pose.
- **One NOTE at a time.** A bigger hopper does not help.
- **The climb replaces about one cycle.** It is worth 3 points against 2 for a TELEOP NOTE, so it pays while it costs no more than one NOTE ([endgame experiment](../experiments/endgame/README.md): +1 margin in each of four paired seeds).

## How each candidate changes the walk

Regional scenario, the scenario's own partners, seeds 1–4 ([sweep study](results/sweeps.json)). "NOTES shot" counts the candidate's own shots, not its scored NOTES; the kernel pays the alliance and leaves per-robot attribution open.

| Candidate | Transfer | Place | Gives up | NOTES shot (mean) | Climbed |
| --- | --- | --- | --- | ---: | --- |
| reference: seeded [median cycler](bots/median-cycler.json) | under the STAGE (0.62 m stowed) | turret ±120°, fires while moving | — | 13.25 | 4 of 4 |
| [under-stage-pivot](concepts/under-stage-pivot.json) | under the STAGE (0.60 m stowed) | stops at the best of 4 poses, pivot 25–60° | turret, moving shots | 11.25 | 4 of 4 |
| [turret-wing](concepts/turret-wing.json) | around the STAGE (0.84 m is too tall) | fires while moving within about 5.7 m | the STAGE lanes, the climb | 13.75 | — |
| [subwoofer-dasher](concepts/subwoofer-dasher.json) | under the STAGE, fastest drive (5.0 m/s) | stops only at the SUBWOOFER face | range | 8.25 | 4 of 4 |

The [conceptual design record](conceptual-design.md) compares these across partner sets and swept premises.

## Reserve and fallback

- **Reserve:** the last 15–18 s go to the climb. The climb module waits until the cycles left are worth less than ONSTAGE.
- **Fallback:** if a mechanism fails, drive to the SUBWOOFER, which every candidate can shoot from.
