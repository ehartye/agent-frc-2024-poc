# Conceptual design record: 2024 SPEAKER cyclers

**Status: ranked, not selected.** The concept study ranks; the team selects with `concept:select` and records its reason. The role under study is provisional ([strategy brief](strategy.md), [role-selection.json](role-selection.json)).

Basis: Agent FRC 0.176.0, frc-design-kernel `bd608d1` (model 33), season 2024, `event.regional-district`, kinematic mode, [regional scenario](scenarios/regional.json). Each candidate is a `frc-design-kernel/concept@1` concept bot whose numbers carry a label (`assumed` or `required`) and a basis, written by [build_concepts_2024.py](../scripts/build_concepts_2024.py).

**Three candidates go forward: turret-wing, low-turret and under-stage-pivot.** A fourth, subwoofer-dasher, was studied and is dropped: it is the worst overall (−10.6 over both sides, resolved) and the worst beside its own kind.

## The candidates

| | [turret-wing](concepts/turret-wing.json) | [low-turret](concepts/low-turret.json) | [under-stage-pivot](concepts/under-stage-pivot.json) | [subwoofer-dasher](concepts/subwoofer-dasher.json) (dropped) |
| --- | --- | --- | --- | --- |
| Idea | tall turret that fires while moving | the same turret packaged under the STAGE, with a climb | short pivot shooter that drives under the STAGE and climbs | light, fast, fixed SUBWOOFER shooter that climbs |
| Stowed / max height | 0.84 / 1.15 m | 0.60 / 0.95 m | 0.60 / 0.95 m | 0.52 / 0.90 m |
| Drive | 4.3 m/s, 4.5 m/s² | 4.4 m/s, 4.5 m/s² | 4.6 m/s, 5.0 m/s² | 5.0 m/s, 6.0 m/s² |
| Shooter | turret ±180°, hood 35–65°, 7–8.5 m/s, release 0.75 m; 0.90 still / 0.80 moving ≤ 2.5 m/s | turret ±180°, hood 35–65°, 7–9 m/s, release 0.60 m; 0.90 still / 0.80 moving ≤ 2.5 m/s | pivot 25–60°, 8–14 m/s, stops to shoot, 0.92 | fixed 70°, 5.4–6.4 m/s, SUBWOOFER only, 0.97 |
| Climb | none (cannot reach a chain under the STAGE) | chain, 2 s | chain, 2 s | chain, 2 s |
| Mass budget | 46.7–52.4 kg | 46.7–52.4 kg | 46.7–52.4 kg | 40–47 kg |
| Limit screen | [all PASS](limits/turret-wing.json); G413-a by 0.07 m | [all PASS](limits/low-turret.json) | [all PASS](limits/under-stage-pivot.json) | [all PASS](limits/subwoofer-dasher.json) |

The reference is the seeded [median cycler](bots/median-cycler.json): turret ±120°, fires while moving, 4.4 m/s, 0.94, climbs.

## How the evidence was made

- **Three studies, 972 matches, run at the same time on 4 workers each** ([builder](../scripts/build_studies_2024.py), sha256 pins):
  - a [BLUE partner study](study/partners.json): the candidate in B1, its partners in B2 and B3; 5 roles × 5 partner sets × seeds 1–12 = 300 matches ([results](results/partners.json), [page](results/partners.html));
  - a [RED partner study](study/partners-red.json): the same from R1, partners in R2 and R3 ([results](results/partners-red.json), [page](results/partners-red.html));
  - a [sweep study](study/sweeps.json) from B1: 5 roles and 26 one-at-a-time variants × seeds 1–12 = 372 matches ([results](results/sweeps.json), [page](results/sweeps.html)).
- **Why two sides.** Six identical median cyclers give BLUE −15.1 on average (95% interval −27.3 to −2.9) in this scenario, and the candidates' order changes with the side they play from, so every ranking below pools both sides. The cause of the side offset is not traced.
- **Partner sets** ([BLUE](partners/project-weak.json), [RED](partners/project-weak-red.json)) change only the candidate's own partners: weak (two kit workhorses, rookie), mid (two climbing median cyclers, the scenario's own), strong (two strong cyclers, elite), mixed (one strong, one kit). `same-role` fills both partner slots with copies of the candidate and is kept separate.
- **Lift** is the candidate's margin minus the reference's margin with the same partners, side and seed. Intervals are 95%: t(11) for one side and one set; t(23) for one set over both sides; and for the overall figure, each seed's eight lifts (four sets × two sides) are averaged first and a t(11) interval is taken over the 12 seed means, because lifts that share a seed are not independent.
- **The noise:** a candidate's margin ranges over 48–78 points across the 12 seeds; one TELEOP NOTE is 2 points.
- **Reproducibility:** this rerun's sweep matches, RED mid-partner cells, endgame runs and meta matrix reproduced the 0.175.0 runs exactly (same kernel, same seeds).

## Ranking (both sides, four partner sets)

| Candidate | Lift from BLUE | Lift from RED | **Both sides, four sets** | Beside its own kind (both sides) | Features | Mass max |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| turret-wing | +4.7 | +0.8 | **+2.8 (−3.3 to +8.8)** | −26.0 (−40.1 to −11.9) | 5 | 52.4 kg |
| low-turret | −1.8 | +1.9 | **+0.1 (−6.8 to +7.0)** | −25.2 (−36.4 to −14.1) | 5 | 52.4 kg |
| reference | 0 | 0 | 0 | — | 5 | 52.4 kg |
| under-stage-pivot | −2.9 | −13.3 | **−8.1 (−13.1 to −3.0)** | −29.2 (−38.9 to −19.5) | 3 | 52.4 kg |
| subwoofer-dasher | −6.0 | −15.2 | **−10.6 (−13.5 to −7.7)** | −40.4 (−53.3 to −27.4) | 2 | 47 kg |

- **No candidate is shown better than a median robot.** The two turrets are level with it; the turret-wing's +2.8 is not resolved.
- **The pivot and the dasher are resolved worse than a median robot** over both sides and four partner sets. From BLUE alone the pivot looked level (−2.9, and first in the one-sided sweep study); from RED it trails in every partner set, resolved in three of four.
- **About 2.4 points of turret-wing's lead is not climbing.** It is the only candidate that does not climb, and on this kernel a climb costs 2.4 points (95% interval −4.0 to −0.8, [endgame](../experiments/endgame/README.md)). Without that, it and low-turret are level.
- **Every candidate loses beside copies of itself,** by 25–40 points, all resolved. Three of anything crowd the same poses and lanes (a hypothesis, not traced in a match). The turrets lose the fewest raw points, but against three times their own mid-partner lift they show the largest crowding penalty (about −38 for turret-wing and −29 for low-turret, against −25 for the pivot and −23 for the dasher), which cuts against their versatility: two turrets on one alliance would not stack.

## Partner versatility

Lift over the reference with each partner set, both sides pooled (24 seeds; t(23) intervals):

| Partners | turret-wing | low-turret | under-stage-pivot | subwoofer-dasher |
| --- | --- | --- | --- | --- |
| weak (two kit workhorses) | +3.2 (−7.6 to +14.1) | −1.4 (−13.8 to +11.0) | −10.0 (−22.8 to +2.7) | **−17.4 (−30.6 to −4.3)** |
| mid (two median cyclers) | +4.0 (−4.0 to +12.1) | +1.3 (−9.0 to +11.5) | −1.5 (−13.1 to +10.2) | −5.9 (−18.1 to +6.4) |
| strong (two strong cyclers) | −1.2 (−9.6 to +7.1) | −1.6 (−9.2 to +6.0) | −8.5 (−18.3 to +1.3) | **−10.9 (−19.2 to −2.7)** |
| mixed (one strong, one kit) | +5.0 (−5.3 to +15.2) | +2.0 (−7.0 to +11.0) | **−12.3 (−21.7 to −3.0)** | −8.2 (−16.9 to +0.6) |

- **The two turrets are the most versatile:** pooled over both sides, each is within ±5 of the reference with every partner set (single-side cells range from −6.9 to +8.2). low-turret is the steadiest: its pooled per-set lifts span 3.6 points, turret-wing's 6.2, the pivot's 10.9 and the dasher's 11.5.
- **The stopping shooters suffer most beside weaker partners:** the pivot is −10 to −12 beside weak and mixed partners, the dasher −17 beside weak partners.
- Signal-to-noise ratios (between-set spread over seed noise) are 0.46–0.93 for every candidate and side: the differences between partner sets are mostly inside the seed noise.

## Break-even points

One premise swept at a time, others held at base, from BLUE (B1) with the scenario's own partners, 12 seeds per value ([sweep results](results/sweeps.json)). From BLUE the pivot is the leader, so "competitive" means "at least the pivot's −10.5". Read the values as the size of each premise's effect; the side changes who the leader is. Where a candidate is not competitive with the leader, the break-even is given against the reference instead (BLUE side).

| Candidate | Premise (base) | Mean margin at the swept values | What it shows |
| --- | --- | --- | --- |
| turret-wing | moving-shot success (0.80) | 0.60 → −26.0, 0.80 → −15.2, 0.92 → +5.75 | the deciding premise: +21 points at 0.92 (the study marks that flip within the noise), −11 at 0.60. **Break-even against the reference (−15.1): about 0.80**, its base value, so any shortfall puts it below a median robot from BLUE |
| turret-wing | stationary shot success (0.90) | −16.0, −15.8, −15.2 | almost unused: it fires while moving |
| turret-wing | top speed (4.3 m/s) | 3.01 → −14.7, 3.65 → −16.5, 4.3 → −15.2 | flat |
| low-turret | moving-shot success (0.80) | 0.60 → −26.2, 0.80 → −20.5, 0.92 → +1.25 | the deciding premise: overtakes the pivot at 0.92 (within the noise). **Break-even against the reference: about 0.83** (interpolated) |
| low-turret | top speed (4.4 m/s) | 3.08 → −6.25, 3.74 → −10.6, 4.4 → −20.5 | **slower scores more**: at 3.08 m/s it would lead (within the noise); it matches the reference below about 4.0 m/s (interpolated). Likely cause, read from the kernel source: a moving shooter may fire only below its moving-shot cap plus 0.35 m/s (2.85 m/s). A [paired test](../experiments/moving-shot-cap/README.md) raising the cap to 4.4 m/s moved it +11.8 (−4.5 to +28.0): consistent, not resolved |
| low-turret | stationary success (0.90); climb time (2 s) | −25.0 to −20.5; flat | small |
| under-stage-pivot | shot success (0.92) | 0.552 → −40.9, 0.736 → −32.9, 0.92 → −10.5 | break-even about 0.90 (interpolated; no break-even in 35% of bootstrap resamples); the dasher overtakes below it, outside the noise |
| under-stage-pivot | top speed (4.6 m/s) | 3.22 → −19.1, 3.91 → −23.3, 4.6 → −10.5 | break-even about 4.47 m/s, not monotonic; no break-even in 44% of resamples |
| under-stage-pivot | climb time (2 s) | −10.5, −10.5, −10.8 | flat up to 8 s |
| subwoofer-dasher | shot success, top speed, climb time | 0.582 → −39.1 … 0.97 → −12.8; flat; flat | not competitive at any value |

The study flags the BLUE-side ranking as **fragile** (the pivot's shot success). **Endgame:** a climb costs 2.4 points on this kernel ([experiment](../experiments/endgame/README.md), 12 paired seeds, resolved), and climb time barely matters up to 8 s.

## What to take forward

1. **turret-wing:** the best bet across sides and partners (+2.8, not resolved), about 2.4 of it from not climbing. First measurement: moving-shot success at 2–2.5 m/s; at 0.92 it would lead clearly, at 0.60 it would trail badly.
2. **low-turret:** level with a median robot (+0.1), the steadiest across partner sets, and it climbs. Same first measurement as turret-wing (break-even about 0.83). Its top-speed result points at the moving-shot speed cap as the limit (a raised cap helped, not resolved), so measure moving-shot speed and accuracy together. It is not exactly turret-wing lowered: its launch band is 7–9 m/s against 7–8.5, so the two differ in range as well as height.
3. **under-stage-pivot:** the simplest climbing shooter (3 features) but resolved below a median robot over both sides (−8.1). Keep it only if a measured stationary shot success well above 0.92 is plausible.

**Not yet studied:** an AMP specialist (the rehearsal cannot credit AMPLIFICATION or give one robot the AMP; logged to the wiki), the cause of the scenario's side offset, and sweeps from RED.

Packed replays of each candidate's most typical study match (15 in all, one per candidate per study, the partner-study ones beside weak partners) are in the ignored `artifacts/replays/` folder.
