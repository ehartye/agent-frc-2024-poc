# Conceptual design record: three 2024 SPEAKER cyclers

**Status: ranked, not selected.** The concept study ranks; the team selects with `concept:select` and records its reason. The role under study is provisional ([strategy brief](strategy.md), [role-selection.json](role-selection.json)).

Basis: Agent FRC 0.174.0, frc-design-kernel `bb374cc` (model 33, answers 3), season 2024, `event.regional-district`, kinematic mode, [regional scenario](scenarios/regional.json). Every candidate is a `frc-design-kernel/concept@1` concept bot whose numbers carry a label (`assumed` or `required`) and a basis, written by [build_concepts_2024.py](../scripts/build_concepts_2024.py).

## The candidates

| | [under-stage-pivot](concepts/under-stage-pivot.json) | [turret-wing](concepts/turret-wing.json) | [subwoofer-dasher](concepts/subwoofer-dasher.json) |
| --- | --- | --- | --- |
| Idea | short pivot shooter that drives under the STAGE and climbs | tall turret that fires while moving from the WING | light, fast, fixed SUBWOOFER shooter that climbs |
| Stowed / max height | 0.60 / 0.95 m | 0.84 / 1.15 m | 0.52 / 0.90 m |
| Drive | 4.6 m/s, 5.0 m/s² | 4.3 m/s, 4.5 m/s² | 5.0 m/s, 6.0 m/s² |
| Shooter | pivot 25–60°, 8–14 m/s, stops to shoot, 0.92 | turret ±180°, hood 35–65°, 7–8.5 m/s, 0.90 still / 0.80 moving ≤ 2.5 m/s | fixed 70°, 5.4–6.4 m/s, SUBWOOFER only, 0.97 |
| Climb | chain, 2 s | none | chain, 2 s |
| Mass budget | 46.7–52.4 kg | 46.7–52.4 kg | 40–47 kg |
| Limit screen ([pivot](limits/under-stage-pivot.json), [turret](limits/turret-wing.json), [dasher](limits/subwoofer-dasher.json)) | R103 PASS (4.5 kg margin), G413 PASS | R103 PASS, G413-a PASS by 0.07 m | R103 PASS (9.9 kg margin), G413 PASS |

All three pass `concept:check` with their mass ranges on 0.174.0 (`"valid": true`). The reference is the seeded [median cycler](bots/median-cycler.json): turret ±120°, fires while moving, 4.4 m/s, 0.94, climbs.

## How the evidence was made

- **Studies:** [partner study](study/partners.json) (4 roles × 5 partner sets × seeds 1–4 = 80 matches, [results](results/partners.json), [page](results/partners.html)) and [sweep study](study/sweeps.json) (4 roles + 16 one-at-a-time variants × seeds 1–4 = 80 matches, [results](results/sweeps.json), [page](results/sweeps.html)), written by [build_studies_2024.py](../scripts/build_studies_2024.py) with sha256 pins.
- **Serial runs:** `concept:study` crashes with more than one worker in 0.174.0, so each study ran with `--workers 1`, the two at once, about 45 s a match.
- **Partner sets** change only BLUE's partners (B2, B3); RED stays three climbing median cyclers. `same-role` fills both partner slots with copies of the candidate.
- **Margin** is BLUE paid points minus RED paid points. Each candidate plays the same seeds as the reference, so differences are paired. With 4 seeds the 95% intervals use t(3) = 3.18, not 1.96.
- **The noise floor:** a single robot's margin moves by 22–31 points across the four seeds (`seedSpread`). One TELEOP NOTE is 2 points.

## Ranking (the scenario's own partners)

| Rank | Candidate | Mean margin | 95% interval | Mass max | Features | Pareto |
| --- | --- | ---: | --- | ---: | ---: | --- |
| 1 | under-stage-pivot | −5.0 | −19.5 to +9.5 | 52.4 kg | 3 | yes |
| 2 | reference | −6.25 | −23.6 to +11.1 | 52.4 kg | 5 | yes |
| 3 | subwoofer-dasher | −13.75 | −31.9 to +4.4 | 47 kg | 2 | yes |
| 4 | turret-wing | −17.25 | −38.8 to +4.3 | 52.4 kg | 5 | no |

The study reports `leaderSeparatedFromRunnerUp: false`: the pivot leads the reference by 1.25 points, inside the noise. All margins are negative because BLUE averaged −6.25 even with six identical median cyclers; that side offset is itself inside the noise (its interval covers zero) and cancels in paired comparisons. Read the ranking as **the pivot matches a median robot; the dasher and the turret trail it**.

## Partner versatility

Lift over the reference with the same partners and seeds (points; 95% interval with t(3)):

| Partners | under-stage-pivot | turret-wing | subwoofer-dasher |
| --- | --- | --- | --- |
| weak (two kit workhorses, rookie) | −1.5 (−25.6 to +22.6) | −3.5 (−19.3 to +12.3) | −6.25 (−47.2 to +34.7) |
| mid (two median cyclers) | +1.25 (−20.0 to +22.5) | −11.0 (−22.1 to +0.1) | −7.5 (−36.8 to +21.8) |
| strong (two strong cyclers, elite) | +6.5 (−17.7 to +30.7) | −2.5 (−14.9 to +9.9) | −3.5 (−19.6 to +12.6) |
| mixed (one strong, one kit) | −7.75 (−24.8 to +9.3) | −12.5 (−34.7 to +9.7) | +2.0 (−21.1 to +25.1) |
| **mean over the four** | **−0.4** | **−7.4** | **−3.8** |
| same-role, kept separate (three of the candidate) | +1.75 (−16.7 to +20.2) | −29.75 (−59.9 to +0.4) | −18.25 (−46.7 to +10.2) |

- **No cell is resolved** (`resolved: false` everywhere). The signal-to-noise ratios are 0.75 (pivot), 0.88 (turret) and 0.40 (dasher): the differences between partner sets are smaller than the seed noise within a set.
- **The pivot has the best mean lift (−0.4), not the steadiest.** Its lifts run from −7.75 (mixed) to +6.5 (strong): the largest spread of the three (14.25, against 10 and 9.5), but inside the noise (signal-to-noise 0.75). Three pivots are not distinguishable from three median robots (+1.75, −16.7 to +20.2).
- **The turret is worst beside its own kind:** −29.75, the largest effect in the study, with an interval that only just reaches zero. Part of it is arithmetic: none of the three climbs, which gives up 9 points of ONSTAGE (less the 3 or so NOTES they shoot instead, about 6 points). Hypothesis, not traced in a match: three 0.84 m robots share the lanes around the STAGE.
- **The dasher is weakest beside its own kind:** −18.25. Hypothesis, not traced in a match: three robots that can shoot only from the SUBWOOFER face queue there.
- **Calibrated claim:** at 4 seeds the study can resolve differences of about 20 points per cell. Resolving the 1–8 point differences above would take about 30 paired seeds per cell (paired seed SD about 13 points), about 600 matches or 7–8 hours of serial play for the partner study at this match cost.

## Break-even points

One premise swept at a time, others held at base, against the runner-up's mean margin ([sweep results](results/sweeps.json)).

| Candidate | Premise (base) | Margins at the swept values | Break-even |
| --- | --- | --- | --- |
| under-stage-pivot | top speed (4.6 m/s) | 3.22 → −8, 3.91 → +0.25, 4.6 → −5 | low side 3.22 m/s (interpolated 3.37), but no break-even in 73% of bootstrap resamples. Not monotonic: noise |
| under-stage-pivot | shot success (0.92) | 0.552 → −20.5, 0.736 → −6.75, 0.92 → −5 | low side 0.736 (interpolated 0.79); bootstrap 0.55–0.74, no break-even in 44% of resamples |
| under-stage-pivot | climb time (2 s) | 2 → −5, 4 → −5.5, 8 → −5.5 | none against the reference up to 8 s. Against not climbing (−6, [endgame runs](../experiments/endgame/README.md)) an 8 s climb is about break-even |
| turret-wing | top speed (4.3 m/s) | 3.01 → −10.25, 3.65 → −11.5, 4.3 → −17.25 | not competitive at any value; slower was better (unsettled why: moving shots need the robot under 2.85 m/s) |
| turret-wing | stationary shot success (0.90) | −17.25 at every value | unused: the turret always fires while moving |
| subwoofer-dasher | top speed (5.0 m/s) | 3.5 → −15.75, 4.25 → −9.75, 5.0 → −13.75 | not competitive at any value |
| subwoofer-dasher | shot success (0.97) | 0.582 → −23.75, 0.776 → −20.25, 0.97 → −13.75 | not competitive at any value |
| subwoofer-dasher | climb time (2 s) | 2 → −13.75, 4 → −13.75, 8 → −15 | not competitive at any value |

The study flags the ranking as **not fragile**: no single swept premise puts a different candidate first outside the noise. Three pivot variants would hand the lead to the reference within the noise (top speed 3.22 m/s, shot success 0.552 or 0.736), but its lead over the reference is only 1.25 points. The one clear dose-response is shot success: at 0.552 the pivot falls to −20.5. **Measure the pivot's shot success first** (break-even about 0.79; no break-even in 44% of resamples). The top-speed break-even (about 3.4 m/s) is weaker: no break-even in 73% of resamples.

**Endgame break-even** ([experiment](../experiments/endgame/README.md)): a chain climb pays while it costs no more than one TELEOP NOTE. That held in all four paired seeds (+1 margin each). With an 8 s climb it is about break-even.

## What to take forward

- **under-stage-pivot** is the candidate to beat. It matches the median reference, has the best mean lift across partner sets, has fewer features than the reference (no turret, no moving shots), and its first premise to measure is shot success.
- **subwoofer-dasher** is the light, simple fallback (47 kg max, 2 features). It costs about 4–8 points beside weak, mid and strong partners (+2 beside the mixed pair) and loses most beside its own kind.
- **turret-wing** trails, as modelled, and the reason is mostly its premises. It shoots the most NOTES (13.75 a match) but in seed 1 only 9 of its 14 shots were credited (64%), against 11 of 12 for the pivot: every turret shot is a moving shot at the assumed 0.80, cut further beyond 5.5 m, and its stationary 0.90 never applies. It also gives up the climb. The moving-shot success fraction (`/outputs/0/ranged/firesWhileMoving/successFraction/value`) was not swept; it is the next sweep, and a turret with a climber that fits under the STAGE is the next candidate.
- **Not yet studied:** an AMP specialist (AMPLIFICATION is now modelled), and more seeds.

Packed replays of the most typical match per candidate are in the ignored `artifacts/replays/` folder; rebuild them with `--pack-replays` on the sweep study, whose four replays reproduce their study scores. Replays packed from the partner study drop the partner set (logged to the wiki), so their titles and scores disagree.
