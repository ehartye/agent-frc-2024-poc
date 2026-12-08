# 2024 CRESCENDO strategy brief (provisional)

**Status: provisional. The agent recorded this role to frame the concept study; the team has not chosen it.** The saved selection is [role-selection.json](role-selection.json) (`"status": "provisional"`). Reopen it when the team picks a role or the rules basis changes.

## Rules basis

- Game: 2024 CRESCENDO, native kernel season `2024` at frc-design-kernel `bb374cc` (model 33, answers 3), Agent FRC 0.174.0.
- Event context `event.regional-district`, QUALIFICATION matches. The open dispute `dispute.onstage-item-g` is carried; the rehearsal pays ONSTAGE under both readings.
- Field: the native 2024 field (`thing.speaker-opening`, `thing.amp-pocket`, the chains, STAGE underside 0.711 m), with the project corridor graph in [corridor-graph.json](field/corridor-graph.json) written by [build_kickoff_2024.py](../scripts/build_kickoff_2024.py).

## What the clock and supply allow

Whiteboard box scores checked against the native rules, piece supply and match clock with `proposal:check`. In 0.174.0 that command crashes on the pinned kernel, so it was run through the project's [compat shim](../scripts/proposal_check_compat.py), which changes only a module name.

| Proposal | Verdict |
| --- | --- |
| [Three SPEAKER cyclers](proposals/speaker-cyclers.json): 6 AUTO and 20 TELEOP NOTES, LEAVE | PASS, 76 points and 2 RP each side, 34% of the robot clock ([output](evidence/proposal-speaker-cyclers.txt)) |
| [The same, all climbing](proposals/speaker-cyclers-climb.json): 3 fewer TELEOP NOTES, ONSTAGE ×3 | TIGHT; no score printed, because ONSTAGE touches the open dispute ([output](evidence/proposal-speaker-cyclers-climb.txt)) |
| [One AMP-and-SPEAKER robot](proposals/amp-speaker-climb.json): 4 AMP NOTES, 2 AMPLIFICATIONS, 8 AMPLIFIED NOTES | TIGHT, same reason ([output](evidence/proposal-amp-speaker-climb.txt)) |
| [Faster cyclers](proposals/strong-shooters.json): 7 AUTO and 30 TELEOP NOTES | FAIL: AUTO needs 46.8 robot-s of 45 ([output](evidence/proposal-strong-shooters.txt)) |

TELEOP leaves room for many more NOTES than a median alliance scores (34% of the robot clock), so travel and range decide the match, not the supply.

## The rehearsal

[regional.json](scenarios/regional.json): six seeded median cyclers ([bots](bots/median-cycler.json) from `kickoff:seed-cast`) with the project's [climbing cycler](behaviors/project-cycler-climb.json), native preloads, the 11 SPIKE MARK NOTES, and each alliance's 45 SOURCE NOTES fed by its own human player. The season's own stock and SOURCE feeds are written explicitly because the native ones carry the opponent's zone tag, so no robot could reach its own SOURCE (logged to the wiki). Measured:

- **Travel is the match.** A median robot spends about 40% of the match driving empty and 45% driving loaded; shooting and collecting take about 10% together (`timeDiagnostics`).
- **The noise floor is wide.** With `under-stage-pivot` as B1 and five median cyclers, BLUE's margin ranged from −16 to +7 over seeds 1–4, changing only the seed ([endgame runs](../experiments/endgame/README.md)). One TELEOP NOTE is 2 points.
- **The climb pays a little.** Climbing raised BLUE's margin by exactly +1 in four paired seeds: 3 points of ONSTAGE for one 2-point NOTE ([endgame](../experiments/endgame/README.md)).

## Which role: the meta matrix

`meta:discover` played the five seeded alliances in a symmetric round robin. It runs only with one worker in 0.174.0, so it took 16 and 35 minutes.

- **[Without ferry drops](meta/meta-matrix-no-ferry.md) (1 seed):** `feeder-synergy` scored exactly like `baseline-cyclers`. The scenario had no `ferryXY`, so the ferry robot never ferried. This matrix measured the scenario, not the ferry role.
- **[With a WING ferry drop](meta/meta-matrix.md) (2 seeds, [scenario](scenarios/regional-ferry.json)):**

| Alliance | Mean margin | W-L-T |
| --- | ---: | --- |
| split-lane-offense (three cyclers, split collection areas) | +19.8 | 7-1-0 |
| baseline-cyclers (three independent cyclers) | +15.1 | 7-1-0 |
| feeder-synergy (two cyclers and a ferry feeder) | −7.4 | 3-5-0 |
| pin-pressure (two cyclers and a pin defender) | −13.2 | 1-7-0 |
| choke-control (two cyclers and a corridor warden) | −14.3 | 2-6-0 |

Three scorers beat every alliance that gave a slot to feeding or defense, by 14.5 to 33 points head to head. The two scoring alliances differ by 0.75 points head to head, far inside the noise. The report still gives one of them 99% of the Nash weight and calls the other "dominated"; read them as tied.

## Provisional role

**An independent SPEAKER cycler that scores at least as many NOTES as a median robot with any partners, and climbs a chain when the climb pays more than the NOTES it costs.**

- **Opening:** score the preload, LEAVE, take the nearest WING NOTES.
- **Main:** cycle NOTES from the alliance's own SOURCE to the SPEAKER. Shoot from the pose that is closest for this robot.
- **Closing:** climb a chain when the cycles left are worth less than ONSTAGE.
- **Partner it enables:** none in particular. It needs no feeder.
- **Fallback:** SUBWOOFER shots, which every candidate can make.
- **Left out:** the AMP and AMPLIFICATION. They are modelled, but the project behavior ranks the SPEAKER first, and the rehearsed cyclers scored no AMP NOTES, and no seeded alliance specialises in it. An AMP role is the next one to test.
- **What would disconfirm it:** a candidate that cannot beat the median reference beside weak partners.
