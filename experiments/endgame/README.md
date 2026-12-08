# Endgame: does the climb pay?

**Question.** In the regional scenario, does `under-stage-pivot` score more for its alliance by climbing a chain at the end than by cycling NOTES to the buzzer?

**Setup.** [`run.sh`](run.sh) plays the [regional scenario](../../kickoff/scenarios/regional.json) with `under-stage-pivot` as B1, kinematic mode, seeds 1–12 (`SEEDS=12 bash experiments/endgame/run.sh`), under three closing plans. Every other robot is a climbing median cycler. Agent FRC 0.176.0 (same kernel `bd608d1` as 0.175.0). ONSTAGE is paid natively (`ach.onstage-not-spotlit`, 3 points).

| Plan | B1 behavior |
| --- | --- |
| no-climb | [`project-cycler`](../../kickoff/behaviors/project-cycler.json): cycle NOTES to the end |
| climb-at-15 | [`project-cycler-climb`](../../kickoff/behaviors/project-cycler-climb.json): `endgame_climb`, `start_remaining_s` 15 |
| climb-at-25 | [`climb-at-25`](behaviors/climb-at-25.json): the same with `start_remaining_s` 25 |

## Result

Rerun on Agent FRC 0.176.0: all 36 matches reproduced the 0.175.0 run exactly, seed for seed (same kernel, same seeds).

Climbing against cycling to the end, paired by seed (BLUE margin with the climb minus BLUE margin without it):

| Seed | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Change in margin | −1 | −7 | +1 | −5 | +1 | −1 | −5 | −3 | −1 | −1 | −4 | −3 |
| B1 NOTES given up | 2 | 4 | 2 | 3 | 0 | 2 | 4 | 2 | 1 | 2 | 2 | 4 |

- **The climb costs about 2.4 points.** Mean change −2.42, 95% interval −4.0 to −0.8 with t(11): resolved. B1 gave up 0–4 NOTES (2.3 on average) for 3 points of ONSTAGE, and latched between 141.1 s and 149.5 s. On this kernel a median robot cycles a NOTE in about 6 s, so the last 20 s hold two or three NOTES, worth more than the climb.
- **Break-even.** A climb is worth one and a half TELEOP NOTES. It pays only when it costs at most one NOTE, so when cycles take longer than about 10–15 s (far from the SOURCE, or in traffic). Agent FRC 0.174.0's slower kernel had that, and the climb paid +1 in all four of its seeds.
- **The start time did not matter.** `start_remaining_s` 25 played exactly as 15 in all 12 seeds: the climb approach cannot start before the last 20 s of the 158 s match (seen in 0.174.0 with `inspect-behavior`).
- **The noise is wide.** Without the climb, BLUE's margin ranged from −44 to +33 across the 12 seeds; the paired difference is what resolves.

Per-match scores, B1 NOTES, latch times and ONSTAGE credits are in [results.json](results.json). The full match files stay in the ignored `artifacts/endgame-runs/`; rerun `run.sh` to reproduce them.
