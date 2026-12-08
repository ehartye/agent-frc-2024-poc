# Conceptual design record: three 2024 SPEAKER cyclers

**Status: ranked, not selected.** The concept study ranks; the team selects with `concept:select` and records its reason. The role under study is provisional ([strategy brief](strategy.md), [role-selection.json](role-selection.json)).

Basis: Agent FRC 0.175.0, frc-design-kernel `bd608d1` (model 33), season 2024, `event.regional-district`, kinematic mode, [regional scenario](scenarios/regional.json). Each candidate is a `frc-design-kernel/concept@1` concept bot whose numbers carry a label (`assumed` or `required`) and a basis, written by [build_concepts_2024.py](../scripts/build_concepts_2024.py).

## The candidates

| | [under-stage-pivot](concepts/under-stage-pivot.json) | [turret-wing](concepts/turret-wing.json) | [subwoofer-dasher](concepts/subwoofer-dasher.json) |
| --- | --- | --- | --- |
| Idea | short pivot shooter that drives under the STAGE and climbs | tall turret that fires while moving | light, fast, fixed SUBWOOFER shooter that climbs |
| Stowed / max height | 0.60 / 0.95 m | 0.84 / 1.15 m | 0.52 / 0.90 m |
| Drive | 4.6 m/s, 5.0 m/s² | 4.3 m/s, 4.5 m/s² | 5.0 m/s, 6.0 m/s² |
| Shooter | pivot 25–60°, 8–14 m/s, stops to shoot, 0.92 | turret ±180°, hood 35–65°, 7–8.5 m/s, 0.90 still / 0.80 moving ≤ 2.5 m/s | fixed 70°, 5.4–6.4 m/s, SUBWOOFER only, 0.97 |
| Climb | chain, 2 s | none | chain, 2 s |
| Mass budget | 46.7–52.4 kg | 46.7–52.4 kg | 40–47 kg |
| Limit screen ([pivot](limits/under-stage-pivot.json), [turret](limits/turret-wing.json), [dasher](limits/subwoofer-dasher.json)) | all six design-intent rules PASS; R103 margin 4.5 kg | all PASS; G413-a by 0.07 m | all PASS; R103 margin 9.9 kg |

The reference is the seeded [median cycler](bots/median-cycler.json): turret ±120°, fires while moving, 4.4 m/s, 0.94, climbs.

## How the evidence was made

- **Studies:** a [partner study](study/partners.json) (4 roles × 5 partner sets × seeds 1–12 = 240 matches; [results](results/partners.json), [page](results/partners.html)) and a [sweep study](study/sweeps.json) (4 roles and 18 one-at-a-time variants × seeds 1–12 = 264 matches; [results](results/sweeps.json), [page](results/sweeps.html)), written with sha256 pins by [build_studies_2024.py](../scripts/build_studies_2024.py). They ran at the same time, 4 workers each.
- **Partner sets** change only BLUE's partners (B2, B3); RED stays three climbing median cyclers. `same-role` fills both partner slots with copies of the candidate.
- **Margin** is BLUE paid points minus RED paid points. Every candidate plays the same seeds, so differences are paired. With 12 seeds the 95% intervals use t(11) = 2.20.
- **A side offset.** Six identical median cyclers give BLUE −15.1 on average (95% interval −27.3 to −2.9). RED scored at least as many AUTO points as BLUE in each of six checked seeds. The plugin's own starter scenario shows no such offset, so it is a property of this project scenario, and its cause is not traced. It is the same for every candidate, so paired differences cancel it. Read margins relative to the reference, not to zero.
- **The noise:** a candidate's margin ranges over 48–78 points across the 12 seeds (`seedSpread`). One TELEOP NOTE is 2 points.

## Ranking

The two studies rank the candidates differently, and neither separates its leader from the runner-up.

| Candidate | Margin, scenario's own partners ([sweeps](results/sweeps.json)) | 95% interval | Mean lift over the reference across four partner sets ([partners](results/partners.json)) | Mass max | Features | Pareto |
| --- | ---: | --- | ---: | ---: | ---: | --- |
| under-stage-pivot | −10.5 | −25.0 to +4.0 | −2.9 | 52.4 kg | 3 | yes |
| subwoofer-dasher | −12.8 | −28.7 to +3.0 | −6.0 | 47 kg | 2 | yes |
| reference | −15.1 | −27.3 to −2.9 | 0 | 52.4 kg | 5 | no |
| turret-wing | −15.2 | −24.7 to −5.7 | **+4.7** | 52.4 kg | 5 | no |

- With the scenario's own (median) partners, the pivot leads by 2.3 points over the dasher and 4.6 over the reference. That is inside the noise (`leaderSeparatedFromRunnerUp: false`).
- Across weak, mid, strong and mixed partners, the turret has the best mean lift and the pivot the second. No cell for either is resolved.
- **Read it as: no candidate is shown better than a median robot. The pivot and the turret are the two to keep, for different reasons below.**

## Partner versatility

Lift over the reference with the same partners and seeds (points; 95% interval with t(11); **bold** = resolved):

| Partners | under-stage-pivot | turret-wing | subwoofer-dasher |
| --- | --- | --- | --- |
| weak (two kit workhorses, rookie) | −3.0 (−24.9 to +18.9) | +7.1 (−10.5 to +24.6) | −10.0 (−27.2 to +7.2) |
| mid (two median cyclers) | +4.6 (−12.1 to +21.3) | −0.1 (−8.0 to +7.9) | +2.3 (−18.6 to +23.1) |
| strong (two strong cyclers, elite) | −2.4 (−17.3 to +12.5) | +4.5 (−7.0 to +16.0) | −8.7 (−17.8 to +0.5) |
| mixed (one strong, one kit) | −10.7 (−25.8 to +4.5) | +7.4 (−10.3 to +25.2) | −7.8 (−18.9 to +3.4) |
| **mean over the four** | **−2.9** | **+4.7** | **−6.0** |
| same-role, kept separate (three of the candidate) | **−20.2 (−27.9 to −12.4)** | −11.8 (−29.8 to +6.1) | **−28.6 (−48.9 to −8.3)** |

- **The turret is the steadiest.** Its lift spread across the four sets is 7.5 points (between-set SD 3.0), and it matches or beats the reference with every partner set (−0.1 with mid partners), most with the weaker ones (+7 beside kit partners). It needs no lane under the STAGE and no climb, so weak partners cost it least.
- **The pivot and the dasher do worse beside weak and mixed partners** (−3 to −11), and their spreads are wider (15.3 and 12.3 points).
- **Beside copies of itself, each climbing candidate loses, and these are the only resolved cells:** three pivots −20.2, three dashers −28.6. Three robots that all stop to shoot from the same few poses, and all climb, crowd each other. That is a hypothesis; it was not traced in a match. Three turrets lose less (−11.8, not resolved).
- Signal-to-noise ratios (between-set spread over seed noise) are 0.68 (pivot), 0.46 (turret) and 0.70 (dasher): the differences between partner sets are smaller than the seed noise within a set.

## Break-even points

One premise swept at a time, others held at base, against the runner-up's mean margin ([sweep results](results/sweeps.json), 12 seeds per value).

| Candidate | Premise (base) | Mean margin at the swept values | Break-even |
| --- | --- | --- | --- |
| under-stage-pivot | shot success (0.92) | 0.552 → −40.9, 0.736 → −32.9, 0.92 → −10.5 | about 0.90 (interpolated; bracket 0.736–0.92). No break-even in 35% of bootstrap resamples |
| under-stage-pivot | top speed (4.6 m/s) | 3.22 → −19.1, 3.91 → −23.3, 4.6 → −10.5 | about 4.47 m/s (interpolated). Not monotonic, and no break-even in 44% of resamples |
| under-stage-pivot | climb time (2 s) | 2 → −10.5, 4 → −10.5, 8 → −10.8 | none up to 8 s |
| turret-wing | moving-shot success (0.80) | 0.60 → −26.0, 0.80 → −15.2, 0.92 → **+5.75** | not competitive at base; **overtakes the leader at 0.92** |
| turret-wing | stationary shot success (0.90) | 0.54 → −16.0, 0.72 → −15.8, 0.90 → −15.2 | almost unused: the turret fires while moving |
| turret-wing | top speed (4.3 m/s) | 3.01 → −14.7, 3.65 → −16.5, 4.3 → −15.2 | flat |
| subwoofer-dasher | shot success (0.97) | 0.582 → −39.1, 0.776 → −26.6, 0.97 → −12.8 | not competitive at base, rises steadily with success |
| subwoofer-dasher | top speed (5.0 m/s) | 3.5 → −11.6, 4.25 → −19.8, 5.0 → −12.8 | flat within noise |
| subwoofer-dasher | climb time (2 s) | 2 → −12.8, 4 → −12.8, 8 → −13.0 | flat |

The study flags the ranking as **fragile**:
- **The pivot's lead rests on its shot success.** At 0.736 or 0.552, the dasher leads, outside the noise. The pivot needs about 0.90 to stay first, against a premise of 0.92: almost no margin.
- **The turret's standing rests on its moving-shot success.** At 0.92 it would lead the study by about 16 points, the largest single effect of any premise. At 0.60 it falls 11 points. The 0.80 premise has no measured basis.
- Speed and climb time barely matter for any candidate inside the swept ranges.

**Endgame** ([experiment](../experiments/endgame/README.md)): on this kernel a chain climb cost −3.0 on average against cycling to the end (4 paired seeds, not resolved), and the climb-time sweep above is flat. Whether a candidate climbs is a strategy choice worth about one NOTE either way, not a design driver.

## What to take forward

- **under-stage-pivot** leads with median partners, has fewer features than the reference, and passes every limit with margin. Its open risk is accuracy: measure stationary shot success at the SUBWOOFER, PODIUM and WING poses first. Below about 0.90 it loses its lead.
- **turret-wing** is the most versatile across partner sets and the most exposed to one premise. If a moving shot scores 0.92 of the time it would lead everything; at 0.80 it trails. Its first measurement is moving-shot success at 2–2.5 m/s. A turret that fits under the STAGE and climbs is the obvious hybrid.
- **subwoofer-dasher** is the light, simple fallback (47 kg max, 2 features). It trails both, worst beside weak partners and its own kind.
- **Not yet studied:** an AMP specialist (the rehearsal cannot credit AMPLIFICATION or give one robot the AMP; both logged to the wiki), and the source of the scenario's side offset.

Packed replays of each candidate's most typical study match are in the ignored `artifacts/replays/` folder.
