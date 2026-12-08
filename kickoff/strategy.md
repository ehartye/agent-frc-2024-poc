# 2024 CRESCENDO strategy brief (provisional)

**Status: provisional. The role below was chosen by the agent to frame the concept study. The team has not chosen it.** Reopen it when the team picks a role, when the rules basis changes, or when the endgame can be scored natively. The documented role step was not run: no `meta:discover` round-robin and no saved `role-selection.json`. At 90–140 s per 2024 match a five-alliance round-robin would have taken hours, so the role comes from `proposal:check` box scores and the rehearsal diagnostics below.

## Rules basis

- Game: 2024 CRESCENDO, native kernel season `2024` at frc-design-kernel `8bd82df` (model 33, answers 3), Agent FRC 0.169.0.
- Event context `event.regional-district`, QUALIFICATION matches. Both readings of the open dispute `dispute.onstage-item-g` are carried. They agree on every number below.
- Field: the native 2024 field (`thing.speaker-opening`, `thing.amp-pocket`, STAGE underside 0.711 m), with the project corridor graph in [`field/corridor-graph.json`](field/corridor-graph.json).

## What the clock and supply allow

Whiteboard box scores checked against the native rules, piece supply and match clock with `proposal:check` ([proposals](proposals/), [output](evidence/)):

| Proposal | BLUE | Verdict |
| --- | --- | --- |
| Three SPEAKER cyclers: 6 AUTO and 20 TELEOP NOTES, LEAVE | 76 points, 2 RP | PASS, 34% of the robot clock |
| The same, each robot climbing (3 fewer TELEOP NOTES, ONSTAGE ×3) | open: ONSTAGE depends on the disputed reading | PASS |
| A faster alliance: 7 AUTO and 30 TELEOP NOTES | 101 points, 3 RP | FAIL: AUTO needs 46.8 robot-s of 45 available |

`proposal:check` priced every NOTE at its default 14 m round trip, which is a TELEOP trip, so its AUTO limits (7 and 9 AUTO NOTES rejected) are conservative. The rehearsed alliances scored 5–7 AUTO NOTES from preloads and the nearby WING NOTES. TELEOP has room for many more NOTES than a median alliance scores, so drive speed and range decide the match.

## The rehearsal

[`scenarios/regional.json`](scenarios/regional.json): six seeded median cyclers ([`seeded-cast/`](seeded-cast/), from `kickoff:seed-cast`) with the project [`cycler`](behaviors/cycler.json) behavior, native preloads and season stock. Scored NOTES return to the scoring alliance's SOURCE, standing in for the human player (the native SOURCE feed crashes the referee at this kernel). Measured on that scenario:

- **Travel is the match.** Each median robot spent 36–41% of the match driving empty and 45–52% driving loaded, 9–11% shooting and 2–4% collecting (`timeDiagnostics`, regional seed 1).
- **The noise floor is wide.** Six identical robots finished −16, +8 and +5 on seeds 1–3, an SD of about 13 points. One NOTE is 2 points in TELEOP.
- **The SPEAKER pays natively, ONSTAGE does not.** Each NOTE through `thing.speaker-opening` is paid `ach.speaker-note`. No climb is paid at this kernel, so the endgame is compared separately ([endgame](../experiments/endgame/)).

## Provisional role

**A SPEAKER cycler that scores at least as many NOTES as a median robot with any partners, and climbs when the climb pays more than the NOTES it costs.**

- **Opening:** score the preload, LEAVE, collect the WING NOTES.
- **Main:** cycle NOTES from the alliance's SOURCE to the SPEAKER.
- **Closing:** climb a chain or keep cycling, whichever pays more (see the endgame experiment).
- **Partner it enables:** none in particular. It stands alone and does not need a feeder.
- **Fallback:** keep scoring SUBWOOFER shots.
- **What would disconfirm it:** a candidate that cannot beat the median reference beside weak partners.

The AMP and AMPLIFICATION are left out: no AMP shot was chosen in the rehearsals, and AMPLIFICATION is not modelled.
