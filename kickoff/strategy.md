# 2024 CRESCENDO strategy brief (provisional)

**Status: provisional. The agent recorded this role to frame the concept study; the team has not chosen it.** The saved selection is [role-selection.json](role-selection.json) (`"status": "provisional"`). Reopen it when the team picks a role or the rules basis changes.

## Rules basis

- Game: 2024 CRESCENDO, native kernel season `2024` at frc-design-kernel `bd608d1` (model 33), Agent FRC 0.176.0 (the same kernel as 0.175.0; every number below reproduced exactly).
- Event context `event.regional-district`, QUALIFICATION matches. The open dispute `dispute.onstage-item-g` is carried; every number below is the same under both readings.
- Field: the native 2024 field, with the project corridor graph in [corridor-graph.json](field/corridor-graph.json) written by [build_kickoff_2024.py](../scripts/build_kickoff_2024.py). The seeded starter scenario ([scenario.json](scenario.json)) runs on this release but has no STAGE in its graph and no chain targets, so the project scenario replaces it.

## What the clock and supply allow

Whiteboard box scores checked against the native rules, piece supply and match clock with `proposal:check`:

| Proposal | Verdict |
| --- | --- |
| [Three SPEAKER cyclers](proposals/speaker-cyclers.json): 6 AUTO and 20 TELEOP NOTES, LEAVE | PASS, 76–76, 34% of the robot clock ([output](evidence/proposal-speaker-cyclers.txt)) |
| [The same, all climbing](proposals/speaker-cyclers-climb.json): 3 fewer TELEOP NOTES, ONSTAGE ×3 | PASS, 79 (+3) under both readings ([output](evidence/proposal-speaker-cyclers-climb.txt)) |
| [One AMP-and-SPEAKER robot](proposals/amp-speaker-climb.json): 4 AMP NOTES, 2 AMPLIFICATIONS, 8 AMPLIFIED NOTES | PASS, 99 (+20 over the climbing plan) ([output](evidence/proposal-amp-speaker-climb.txt)) |
| [Faster cyclers](proposals/strong-shooters.json): 7 AUTO and 30 TELEOP NOTES | FAIL: AUTO needs 46.8 robot-s of 45 ([output](evidence/proposal-strong-shooters.txt)) |

On paper the AMP plan is the best. The rehearsal cannot play it (below).

## The rehearsal

[regional.json](scenarios/regional.json): six seeded median cyclers ([bot](bots/median-cycler.json)) with the project's [climbing cycler](behaviors/project-cycler-climb.json), native preloads, SPIKE MARK NOTES and each alliance's own SOURCE feed. Measured on seed 1 (179–167, 122 SPEAKER NOTES, 12 s per match):

- **Driving empty is the match.** Each robot drives empty for 43–58% of the match. Loaded driving is only 9–30%, because the median cycler shoots while moving from midfield. Shooting takes 11–16% and the climb about 11%.
- **The noise floor is very wide.** With the same robots, BLUE's margin ranged from −44 to +33 over seeds 1–12 ([endgame runs](../experiments/endgame/README.md)). The scenario also favours RED by about 15 points (see the [conceptual design record](conceptual-design.md)).
- **Climbing costs a little.** Climbing changed BLUE's margin by −2.4 on average against cycling to the end (12 paired seeds, 95% interval −4.0 to −0.8). A robot that cycles a NOTE in about 6 s gives up 0–4 NOTES for 3 points of ONSTAGE ([endgame](../experiments/endgame/README.md)).
- **The AMP cannot pay in the rehearsal.** With the AMP first for all of BLUE, BLUE banked NOTES but was never credited an AMPLIFICATION (a field-system state the rehearsal never asserted) and lost 83–168 and 55–177 ([probe](evidence/amp-first-probe.json)). A behavior cannot pick a target per robot, so "one AMP robot, two SPEAKER robots" cannot be written. Both are logged to the wiki.

## Which role: the meta matrix

`meta:discover` played the five seeded alliances in a symmetric round robin on [regional-ferry.json](scenarios/regional-ferry.json) (the scenario plus a WING ferry drop, so the seeded ferry feeder has somewhere to pass): 4 seeds, 85 matches, 3 minutes on 6 workers ([report](meta/meta-matrix.md)).

| Alliance | Mean margin | W-L-T |
| --- | ---: | --- |
| split-lane-offense (three cyclers, split collection areas) | +21.1 | 12-4-0 |
| baseline-cyclers (three independent cyclers) | +18.1 | 14-2-0 |
| feeder-synergy (two cyclers and a ferry feeder) | −8.2 | 7-9-0 |
| choke-control (two cyclers and a corridor warden) | −13.8 | 4-12-0 |
| pin-pressure (two cyclers and a pin defender) | −17.1 | 3-13-0 |

Three scorers beat every alliance that gave a slot to feeding or defense, by 15.5 to 38.75 points head to head. Split-lane beat the baseline by 6 points head to head, well inside the noise, though the report gives it all the Nash weight; read the two as tied.

## Provisional role

**An independent SPEAKER cycler that scores at least as many NOTES as a median robot with any partners, and climbs only when the climb costs no more than one NOTE.**

- **Opening:** score the preload, LEAVE, take the nearest WING NOTES.
- **Main:** cycle NOTES from the alliance's own SOURCE to the SPEAKER, shooting as early as the robot can.
- **Closing:** at today's cycle rate, keep cycling. Climb when cycles are slow (traffic, a far SOURCE) or when the ranking point needs it.
- **Partner it enables:** none in particular. It needs no feeder.
- **Fallback:** SUBWOOFER shots, which every candidate can make.
- **Left out:** the AMP and AMPLIFICATION, for the rehearsal reasons above. It is the first role to revisit once the rehearsal can play it.
- **What would disconfirm it:** a candidate that cannot match the median reference beside weak partners.
