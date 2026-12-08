# 2024 CRESCENDO strategy brief (provisional)

**Status: provisional. The team has not chosen a role.** This brief sets the role the conceptual design study assumed, so the three candidates can be compared on one task. It is not the output of a Strategy comparison. The planar Strategy lab was retired before 0.165.0, its successor `meta:discover` was not tried here, and the 0.165.0 rehearsal cannot pay a 2024 SPEAKER NOTE natively (see [Tool limits](conceptual-design.md#tool-limits)).

## Game basis

- Season 2024 CRESCENDO, native rules and field from frc-design-kernel `dbf91e7` (model 33, answers 3), pinned in [`game/2024/`](game/2024/provenance.json). Event context `event.regional-district`, QUALIFICATION. Field drawing FE-2024 rev A.
- Points ([compendium restating the manual](https://firstfrc.blob.core.windows.net/frc2024/Manual/2024GameManual.pdf)): LEAVE 2; SPEAKER NOTE 5 in AUTO, 2 in TELEOP, 5 while AMPLIFIED; AMP NOTE 2 in AUTO, 1 in TELEOP; TRAP 5; ONSTAGE 3, 4 if SPOTLIT, HARMONY +2; PARK 1.
- Each ROBOT may control one NOTE at a time. Each alliance has 3 wing NOTES, 5 shared centre-line NOTES and 45–48 NOTES at its SOURCE, at the far end of the field.

## Provisional role

**Independent SPEAKER cycler in BLUE slot 1, with a single-chain climb where the robot has one.** Score the preload and the near NOTES in AUTO, then cycle the SOURCE to the SPEAKER in TELEOP, and climb in the last 12 s.

- **Why this role.** Most 2024 points came from SPEAKER NOTES. Every top-20 robot in the compendium scored in the SPEAKER, and several built around it alone (3467: "be the best note scorer possible and leave the trap"; 2056 ignored the trap). It needs no partner, so it can be compared alone.
- **Fallback.** Clean up loose NOTES in the WING, or stage a NOTE for a partner.
- **What would reopen it.** Evidence that the AMP and AMPLIFICATION change the alliance result more than one robot's SPEAKER cycle. 33 Buzz built around AMPLIFICATION, and 1678 saw ferrying as needed once AMPLIFICATION was capped. That needs a model with both targets, which the current rehearsal lacks.
- **Left out, and why.** The AMP, AMPLIFICATION, Coopertition, the TRAP, HIGH NOTES, SPOTLIT and HARMONY: the rehearsal has one scoring target per alliance and no TRAP or MICROPHONE. These are open questions for the team, not decisions.

## What the team needs to decide

1. Accept or change the role. In particular, whether the robot must also score the AMP. Every candidate here gives it up.
2. Whether the TRAP is a goal. 604 and 6328 made it a priority; 2056 and 3467 left it.
3. Which shooting distance the alliance plans around. The study runs separate SUBWOOFER and PODIUM contexts because the rehearsal gives each alliance one shooting spot.
