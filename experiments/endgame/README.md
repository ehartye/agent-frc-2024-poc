# Endgame: does the climb pay?

**Question.** In the regional scenario, does `under-stage-pivot` score more for its alliance by climbing a chain at the end than by cycling NOTES to the buzzer?

**Setup.** [`run.sh`](run.sh) plays the [regional scenario](../../kickoff/scenarios/regional.json) with `under-stage-pivot` as B1, kinematic mode, seeds 1–4, under three closing plans. Every other robot is a climbing median cycler. Agent FRC 0.175.0, kernel `bd608d1`. ONSTAGE is paid natively (`ach.onstage-not-spotlit`, 3 points).

| Plan | B1 behavior |
| --- | --- |
| no-climb | [`project-cycler`](../../kickoff/behaviors/project-cycler.json): cycle NOTES to the end |
| climb-at-15 | [`project-cycler-climb`](../../kickoff/behaviors/project-cycler-climb.json): `endgame_climb`, `start_remaining_s` 15 |
| climb-at-25 | [`climb-at-25`](behaviors/climb-at-25.json): the same with `start_remaining_s` 25 |

## Result

BLUE margin (BLUE minus RED paid points), and B1's captured NOTES, per seed:

| Plan | Seed 1 | Seed 2 | Seed 3 | Seed 4 | B1 NOTES (seeds 1–4) |
| --- | ---: | ---: | ---: | ---: | --- |
| no-climb | −43 | +12 | −11 | +22 | 22, 25, 27, 22 |
| climb-at-15 | −44 | +5 | −10 | +17 | 20, 21, 25, 19 |
| climb-at-25 | −44 | +5 | −10 | +17 | 20, 21, 25, 19 |

- **The climb no longer pays.** Against cycling to the end, climbing changed BLUE's margin by −1, −7, +1 and −5: a mean of −3.0 (paired SD 3.7; 95% interval with t(3) −8.8 to +2.8, so not resolved). B1 gave up 2–4 NOTES for 3 points of ONSTAGE. On this kernel a median robot cycles a NOTE in about 6 s, so the last 15 s hold two or three NOTES, worth more than the climb.
- **Break-even.** A climb is worth one and a half TELEOP NOTES. It pays only when it costs at most one NOTE, so when cycles take longer than about 10–15 s (for example far from the SOURCE, or with traffic). Agent FRC 0.174.0's slower kernel had that, and the climb paid +1 in all four seeds.
- **The start time did not matter.** 25 played exactly as 15: the climb approach cannot start before the last 20 s of the 158 s match (seen in 0.174.0 with `inspect-behavior`).
- **The noise is wide.** The same robots ranged from −44 to +22 across seeds.

Per-match scores, B1 NOTES, latch times and ONSTAGE credits are in [results.json](results.json). The full match files stay in the ignored `artifacts/endgame-runs/`; rerun `run.sh` to reproduce them.
