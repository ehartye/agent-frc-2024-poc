# Does the 0.165.0 rehearsal engine run a 2024 match?

**Question.** Agent FRC 0.165.0 replaced the planar Field Lab with `concept-rehearsal.mjs` (kernel `dbf91e7`). Can it put 2024 NOTES on the field, shoot them at the SPEAKER and pay them?

**Answer: it moves and shoots NOTES; it cannot pay them.** Run on 2026-12-07 with `PYTHON` set to the prepared interpreter:

```
node <plugin>/scripts/concept-rehearsal.mjs match --scenario scenario.json --mode kinematic --json-out <file>
```

- Two NOTES (one under B1 as its preload, one on a wing spike mark) were captured and shot (`shotCounts.B1: 2`). The scenario's own `pieceRadiusM` (0.1778 m) stands in for the NOTE size the kernel does not give the piece.
- Each release is recorded as a passage at `thing.speaker blue 1` with `credited: []`; `ach.speaker-note` stays undecided: the 2024 field has no SPEAKER opening.
- The referee credited ONSTAGE to all six robots although none climbed.
- `req.g303-d` flagged three probe robots whose bumpers started outside the ROBOT STARTING ZONE; they therefore never earned LEAVE either.

This led to the owner's choice of hybrid scoring: `scripts/score_crescendo.py` pays recorded SPEAKER passages, LEAVE and latched climbs through the kernel's own scorer. The game files are the pinned copies in `kickoff/game/2024/`. Friction is on the Agent FRC wiki backlog (`agent-frc-2024-speaker-amp-not-openings`, `frc-design-kernel-concept-solver-2024-onstage-leave`).
