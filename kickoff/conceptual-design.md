# 2024 conceptual design record

**Status: three candidates studied, none selected.** The evidence does not pick a winner: every candidate's margin over the median reference is within seed noise overall, and the leader changes with the partners. Selection belongs to the team (`concept:select` records its reason). This page says what each candidate is, what the evidence shows, where each breaks even and what to measure first.

Basis: Agent FRC 0.169.0 (`3040791`), frc-design-kernel `8bd82df` (model 33, answers 3), native season `2024`, event `event.regional-district`, kinematic tier. Role: the provisional [strategy brief](strategy.md). Walk-through: the [concept of operations](conops.md).

## The candidates

| | [under-stage-pivot](concepts/under-stage-pivot.json) | [turret-wing](concepts/turret-wing.json) | [subwoofer-dasher](concepts/subwoofer-dasher.json) |
| --- | --- | --- | --- |
| Idea | Short pivot-arm shooter, drives under the STAGE, shoots from any pose, climbs | Tall turret shooter that fires while moving from the WING | Light, fast, fixed SUBWOOFER-only shooter, climbs |
| Height stowed / max | 0.60 / 0.95 m (under the 0.711 m STAGE) | 0.84 / 1.15 m (routes around the STAGE) | 0.52 / 0.90 m |
| Drive | 4.6 m/s | 4.3 m/s | 5.0 m/s |
| Shooter | 8–14 m/s, 25–60°, stops to shoot | 7.0–8.5 m/s (capped to the WING), 35–65°, turret ±180°, moving 2.5 m/s | 5.4–6.4 m/s at a fixed 70° |
| Accuracy | 0.92 | 0.90 still, 0.80 moving | 0.97 |
| Climb | yes | no | yes |
| Gives up | turret, moving shots | STAGE lanes, climb | range |
| Mass budget ([kept apart](concepts/mass-budgets.json)) | 46.7–52.4 kg | 46.7–52.4 kg | 40.0–47.0 kg |

All three pass the native limit screen ([limits](limits/)): `limit.g413-a` (in-play height), `limit.r104-perimeter` and `limit.r104-height`, under both readings of `dispute.onstage-item-g`. Mass and extension were not screened: a concept with a mass range crashes the screen at this kernel.

**Reference.** Every comparison is against the seeded median cycler ([`reference-median`](cast/bots/reference-median.json): 4.4 m/s, turret ±120°, fires while moving). The candidate plays B1; the other five robots are median cyclers unless a partner set says otherwise. Every robot plays the non-climbing [`cycler`](behaviors/cycler.json), and the climb is compared separately.

## Evidence

### 1. Across partners ([`study/partners.json`](study/partners.json) → [`results/partners.json`](results/partners.json), [page](results/partners.html))

Four roles × five partner sets × seeds 1–3, 60 native matches. Mean margin across all fifteen contexts:

| Candidate | Mean margin | 95% CI | Lift over reference | Seed SE | Partner SD | Worst partners |
| --- | ---: | --- | ---: | ---: | ---: | --- |
| under-stage-pivot | +5.5 | −1.7 to +12.7 | +2.1 | 11.9 | 11.2 | mid (−8.3) |
| reference | +3.3 | −4.1 to +10.8 | 0 | | | |
| subwoofer-dasher | −0.5 | −7.4 to +6.4 | −3.9 | 11.3 | 13.2 | weak (−26.7) |
| turret-wing | −4.3 | −11.5 to +3.0 | −7.6 | 11.8 | 6.9 | weak (−19.3) |

Lift over the reference, by BLUE's partners (paired over seeds; SE in brackets):

| Partners | under-stage-pivot | turret-wing | subwoofer-dasher |
| --- | ---: | ---: | ---: |
| weak: two kit-class SUBWOOFER shooters | −6.7 (12.0) | −19.3 (8.8) | **−26.7 (6.6)** |
| mid: two median cyclers | −8.3 (5.5) | −8.3 (18.0) | +7.3 (16.3) |
| strong: two strong cyclers | −5.0 (3.1) | −3.3 (5.2) | −1.0 (3.8) |
| mixed: one strong, one kit | +10.7 (22.7) | −8.3 (5.2) | −9.0 (17.1) |
| same role: two copies of itself | **+20.0 (2.9)** | +1.3 (15.3) | +10.0 (5.1) |

What is settled, and what is not:

- **subwoofer-dasher depends on who else uses the SUBWOOFER.** Beside two slow kit robots (rookie drivers) that also shoot only from the SUBWOOFER, it loses 26.7 points to the reference (SE 6.6), the clearest result in the study. The reference, which can shoot from anywhere, did its best (+10.7) beside the same partners. Beside two fast copies of itself the dasher gains 10 (SE 5.1). The likely cause is slow partners holding the SUBWOOFER face, not the sharing as such. That reading is inferred, not traced.
- **Three under-STAGE pivots work well together** (+20.0, SE 2.9). The likely reason is that the STAGE lanes and four shooting poses keep them out of each other's way. Also inferred, not traced.
- **turret-wing never beats the reference with confidence.** Its range cap removes the long shots that made earlier turret concepts look strong, and its height denies it the STAGE lanes.
- **Everything else is inside seed noise.** Three seeds give a seed SE of about 11–12 points per candidate, while one TELEOP NOTE is 2 points.

### 2. Break-even points ([`study/sweeps.json`](study/sweeps.json) → [`results/sweeps.json`](results/sweeps.json), [page](results/sweeps.html))

Mid partners, seeds 1–3, 48 native matches. Each axis changes one premise of one candidate, and the runner-up is the best other base candidate in this one context.

| Candidate | Premise | Base | Margin at each value | Break-even |
| --- | --- | --- | --- | --- |
| subwoofer-dasher (leads here, +6.3) | shot success | 0.97 | 0.58: −4.0, 0.78: +1.0, 0.97: +6.3 | **0.58** (95% interval 0.58–0.78; 75% of resamples find no break-even in range) |
| subwoofer-dasher | top speed | 5.0 m/s | 3.5: +3.3, 4.25: +11.7, 5.0: +6.3 | none down to 3.5 m/s |
| under-stage-pivot (−9.3, CI −16.2 to −2.5) | shot success | 0.92 | 0.55: −18.7, 0.74: −13.7, 0.92: −9.3 | not competitive here; no overtake in range |
| under-stage-pivot | top speed | 4.6 m/s | 3.22: −0.7, 3.91: +2.0, 4.6: −9.3 | not competitive; noise (see below) |
| turret-wing (−9.3) | shot success (stationary) | 0.90 | −9.3 at every value | **flat**: it always fires while moving, so this premise is never used |
| turret-wing | top speed | 4.3 m/s | 3.01: +11.7, 3.65: +5.0, 4.3: −9.3 | "overtakes at 3.01": noise (see below) |

Climb or keep cycling ([`experiments/endgame/`](../experiments/endgame/), paired seeds 1–3, project ONSTAGE adapter):

| Candidate | Lift from climbing | NOTES given up |
| --- | ---: | ---: |
| subwoofer-dasher | +3.0 (+1, +3, +5) | 1.0 |
| under-stage-pivot, climb at 10 s left | +3.7 (+3, +1, +7) | 0.67 |
| under-stage-pivot, climb at 15 s left | +2.3 (+3, +5, −1) | 1.0 |

**The climb breaks even at 1.5 NOTES given up** (3 points for ONSTAGE, 2 points per TELEOP NOTE). Both climbing candidates gave up 0.67–1.0 NOTES, so climbing paid about +2 to +4 points. That gain stays inside the noise, and it would grow with HARMONY, which is not modelled.

**Reading the speed axes.** Driving slower cannot genuinely help, yet two speed axes scored better at lower speed. With a seed SD of about 13 points on three seeds, single steps are not resolved. The study flags the ranking as fragile on exactly those two flips (turret-wing at 3.01 m/s, subwoofer-dasher at success 0.58). Treat the first as noise and the second as the one real break-even.

## Fragility and what to measure first

1. **subwoofer-dasher's shot success.** It leads the mid context only while its SUBWOOFER shot scores above about 0.6–0.8. Measure it on a practice SPEAKER first.
2. **Partner range for subwoofer-dasher.** Scout how many likely partners also shoot only from the SUBWOOFER. Beside two of them it is the worst choice.
3. **under-stage-pivot's cycle time.** It leads across all partners on the strength of the STAGE lanes and the same-role result. Confirm the 0.60 m stowed height leaves the 0.11 m margin under the STAGE with bumpers and the arm stowed.
4. **More seeds before any selection.** Any difference under about 20 points needs more than three seeds.

## What the tools could not do (2024, this kernel)

These limits shape every number above. Each is filed in the agent-frc backlog in the FRC wiki.

- **ONSTAGE is never paid natively**, so the climb is scored by a project adapter.
- **The native SOURCE feed crashes the referee**, so scored NOTES return straight to the alliance's SOURCE, with no feed interval.
- **Moving shots pass the SPEAKER opening only about half the time**, and accuracy does not fall with range. turret-wing's launch speed is capped as a stand-in.
- **A concept with a mass range crashes the limit screen and the study**, so mass budgets are kept beside the concepts and the study shows no mass cost or Pareto flag.
- **No AMP shot was chosen and AMPLIFICATION is not modelled.** The AMP is out of scope.
- **The corridor graph, chain targets, shooting poses and partner cast are project-built** ([`scripts/build_kickoff_2024.py`](../scripts/build_kickoff_2024.py), [`scripts/build_studies_2024.py`](../scripts/build_studies_2024.py)).
- **The study timeout assumes 4 s per match.** A 2024 match takes 90–140 s here, so the studies ran through an agent-side call with a longer budget.

## Reproduce

Prepare the Agent FRC 0.169.0 game runtime at kernel `8bd82df` and install season 2024, then run:

1. `python scripts/build_kickoff_2024.py <season>/field`
2. `python scripts/build_concepts_2024.py`
3. `python scripts/build_studies_2024.py`
4. Run each study with `concept-tournament.mjs` (budget 6600 s; see above).
5. Run the endgame matches in [`experiments/endgame/README.md`](../experiments/endgame/README.md), then `python scripts/score_endgame_2024.py`.
