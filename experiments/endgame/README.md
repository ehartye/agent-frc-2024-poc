# Endgame: does the climb pay?

**Question.** In the regional scenario, does `under-stage-pivot` score more for its alliance by climbing a chain at the end than by cycling NOTES to the buzzer? When should it start?

**Setup.** [`run.sh`](run.sh) plays the [regional scenario](../../kickoff/scenarios/regional.json) with `under-stage-pivot` as B1, kinematic mode, seeds 1–4, under three closing plans. Every other robot is a climbing median cycler. Agent FRC 0.174.0, kernel `bb374cc`. ONSTAGE is paid natively at this kernel (`ach.onstage-not-spotlit`, 3 points), so this experiment needs no project scoring.

| Plan | B1 behavior |
| --- | --- |
| no-climb | [`project-cycler`](../../kickoff/behaviors/project-cycler.json): cycle NOTES to the end |
| climb-at-15 | [`project-cycler-climb`](../../kickoff/behaviors/project-cycler-climb.json): `endgame_climb`, `start_remaining_s` 15 |
| climb-at-25 | [`climb-at-25`](behaviors/climb-at-25.json): the same with `start_remaining_s` 25 |

## Result

BLUE margin (BLUE minus RED paid points) per seed:

| Plan | Seed 1 | Seed 2 | Seed 3 | Seed 4 | B1 NOTES (seeds 1–4) |
| --- | ---: | ---: | ---: | ---: | --- |
| no-climb | −8 | −16 | +6 | −6 | 12, 11, 12, 11 |
| climb-at-15 | −7 | −15 | +7 | −5 | 11, 10, 11, 11 |
| climb-at-25 | −7 | −15 | +7 | −5 | 11, 10, 11, 11 |

- **The climb pays, by a little.** Against no-climb, climbing raised BLUE's margin by exactly +1 in all four paired seeds: 3 points of ONSTAGE less the one TELEOP NOTE (2 points) it gave up in three seeds. In seed 4 it cost no NOTE, and the margin still rose by only 1 because other robots' timing shifted. B1 latched between 142.6 s and 151.6 s of the 158 s match.
- **Break-even.** A climb is worth one TELEOP NOTE and a half. It pays while it costs at most one NOTE, so while the drive to the chain plus the climb fits in about one cycle (13–15 s here). In the [sweep study](../../kickoff/results/sweeps.json) an 8 s climb gave −5.5 against −6 for no climb here (different runs, same seeds): about break-even.
- **The start time did not matter.** `start_remaining_s` 25 played exactly as 15, to the same latch times. `inspect-behavior --robot B1` shows why: B1's first `endgame_climb` decision (`drive_to_endgame`) came at t = 138.2 s with `start_remaining_s` 15, 25 and even 60 (with `expected_points` 40). That is the first decision tick after the last 20 s of the 158 s match begin, so the approach cannot start earlier, and earlier settings change nothing.
- **Native ONSTAGE works.** Every robot that latched was paid `ach.onstage-not-spotlit`: 6 credits a match with six climbers, 5 when B1 did not climb.

Per-match scores, B1 NOTES, latch times and ONSTAGE credits are in [results.json](results.json). The full match files (252 MB) stay in the ignored `artifacts/endgame-runs/`; rerun `run.sh` to reproduce them.
