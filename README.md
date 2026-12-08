# Agent FRC 2024 proof of concept: conceptual design reboot

A fresh start on the 2024 FRC game, CRESCENDO, using Agent FRC. The earlier design work stays on `main` and in Git history.

**Where it stands.** Three conceptual design candidates (fixed-sub, pivot-climb, turret-mover) are rehearsed, screened and tested across five partner sets, and none is selected. In this model pivot-climb is the only candidate that reliably beats a mid-pack shooter, with every partner set. turret-mover cannot be separated from it or from the reference, and fixed-sub ties the alliance to the SUBWOOFER. Start with the [conceptual design record](kickoff/conceptual-design.md) and the [provisional strategy brief](kickoff/strategy.md). The 2024 SPEAKER points come from a project scoring adapter, because the installed rules kernel does not model the SPEAKER opening.

- [Project workflow](docs/workflow.md): each Agent FRC step and what it produced.
- `kickoff/`: pinned game and field, match scenarios, strategy, concept candidates, limit screens and rehearsal evidence.
- `scripts/`: the scripts that build the scenarios and candidates, run the rehearsals and score them.
- `experiments/`: probes of what the tools can and cannot do for 2024.
- `cad/`: frame outline and, later, the design.

To reproduce, prepare the Agent FRC game runtime, set `PYTHON` to its interpreter and `AGENT_FRC_PLUGIN` to the installed plugin, then run `scripts/build_kickoff_2024.py`, `scripts/build_concepts_2024.py`, `scripts/run_study_2024.py`, `scripts/sweep_study_2024.py`, `scripts/run_partners_2024.py` and `scripts/check_limits_2024.py` with that interpreter.
