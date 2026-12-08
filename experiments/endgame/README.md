# Endgame: climb or keep cycling?

**Question.** For each climbing candidate, does climbing a chain at the end of the match pay more than the NOTES it costs?

**Why a separate experiment.** At kernel `8bd82df` the native 2024 referee never pays ONSTAGE in a kinematic rehearsal: a latch is not observed when it happens, and the microphones are never asserted unlit, so `ach.onstage-not-spotlit` stays undecided. A climb therefore only costs NOTES on the native score, so the concept studies run every robot on the non-climbing `cycler`. This experiment adds the climb back with a project adapter, [`scripts/score_endgame_2024.py`](../../scripts/score_endgame_2024.py): adjusted margin = native margin + 3 when B1 latched before 153 s.

**Method.** The candidate plays B1 in [`kickoff/scenarios/regional.json`](../../kickoff/scenarios/regional.json); the other five robots are median cyclers that do not climb. Each pair runs the same seed with B1 on [`cycler`](../../kickoff/behaviors/cycler.json) and on [`cycler-climb`](../../kickoff/behaviors/cycler-climb.json), or on a variant here that starts the climb with 10 or 20 s left. Every match runs to the 158 s assessment horizon. Seeds 1–3. The matches were run by the agent with the installed plugin (Agent FRC 0.169.0, kernel `8bd82df`), one per command:

```sh
node <plugin>/scripts/concept-rehearsal.mjs match --scenario kickoff/scenarios/regional.json --mode kinematic \
  --seed <1|2|3> --seconds 158 --swap-bot B1=<concept> --swap-behavior B1=<behavior> --json-out artifacts/endgame/runs/<cell>-s<seed>.json
```

The traces (about 12 MB each) stay in the ignored `artifacts/` folder; [`results.json`](results.json) holds the summary.

## Result

| Cell | Native margin | Adjusted margin | B1 NOTES | Climbs |
| --- | ---: | ---: | ---: | --- |
| reference, no climb | +0.3 | +0.3 | 9.3 | 0/3 |
| reference, climb at 15 s | −5.0 | −2.0 | 8.3 | 3/3 |
| under-stage-pivot, no climb | −9.3 | −9.3 | 9.3 | 0/3 |
| under-stage-pivot, climb at 10 s | −8.7 | −5.7 | 8.7 | 3/3 |
| under-stage-pivot, climb at 15 s | −10.0 | −7.0 | 8.3 | 3/3 |
| under-stage-pivot, climb at 20 s | −10.0 | −7.0 | 8.3 | 3/3 |
| subwoofer-dasher, no climb | +6.3 | +6.3 | 8.7 | 0/3 |
| subwoofer-dasher, climb at 15 s | +6.3 | +9.3 | 7.7 | 3/3 |

Paired lift of climbing over the same robot not climbing (adjusted points, per seed):

- subwoofer-dasher: +3.0 (+1, +3, +5), giving up 1.0 NOTE.
- under-stage-pivot: +3.7 at 10 s (+3, +1, +7), giving up 0.67 NOTES; +2.3 at 15 s and at 20 s (+3, +5, −1), giving up 1.0 NOTE. The 15 s and 20 s settings latched at the same times, because the behavior's point gate (`expected_points` 4 against 2 points per remaining cycle) decides when to leave, not the start setting.
- reference: −2.3 (+1, −9, +1). One seed lost 9 points.

**Break-even.** A climb is worth 3 points (ONSTAGE, no HARMONY or SPOTLIT) and costs the TELEOP NOTES not scored meanwhile, 2 points each. It pays while it costs fewer than 1.5 NOTES. The candidates measured gave up 0.67–1.0 NOTES, so climbing paid about +1 to +4 points. That is within the 2–6 point SD of these three-seed pairs, so the sign is likely but the size is not settled.

**Limits.** HARMONY (two robots on one chain, +2), SPOTLIT (+1) and TRAP (+5) are not modelled, and the rehearsal latches every climb after at most 2 s (`min(2 s, climbTime)`), so a slower real climb costs more than shown.
