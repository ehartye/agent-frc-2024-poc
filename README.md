# Agent FRC 2024 proof of concept: conceptual design on Agent FRC 0.169.0

A fresh conceptual design for the 2024 FRC game, CRESCENDO, run on Agent FRC 0.169.0 with the frc-design-kernel at `8bd82df`. Earlier work stays in `main`'s history, and an earlier rerun on Agent FRC 0.165.0 is on the `conceptual-design-reboot` branch.

**Where it stands.** There are three conceptual design candidates: [under-stage-pivot](kickoff/concepts/under-stage-pivot.json), [turret-wing](kickoff/concepts/turret-wing.json) and [subwoofer-dasher](kickoff/concepts/subwoofer-dasher.json). Each has been screened against the native 2024 robot rules and compared with a median reference across five partner sets, with break-even sweeps and a climb-or-cycle comparison. None is selected, and none separates from the median reference: each scores about as many of its own NOTES as the reference, and the margin differences are inside seed noise. Two partner results are suggestive but unconfirmed. The one settled break-even is arithmetic: a climb pays while it costs fewer than 1.5 TELEOP NOTES. The record says what to rerun to settle the rest.

Start with the [conceptual design record](kickoff/conceptual-design.md). The role it assumes is in the provisional [strategy brief](kickoff/strategy.md), and the [concept of operations](kickoff/conops.md) walks one NOTE through a cycle.

- [Project workflow](docs/workflow.md): each Agent FRC step and what it produced.
- `kickoff/`: the scenario, corridor graph, behaviors, seeded and project partner cast, candidates, limit screens, studies and results.
- `experiments/endgame/`: climbing compared with cycling, scored with a project ONSTAGE adapter.
- `scripts/`: the project scripts that write the scenario, candidates and studies and summarize the endgame. Project code never runs the plugin; the agent runs the plugin's commands.
