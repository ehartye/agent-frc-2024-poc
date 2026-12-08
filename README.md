# Agent FRC 2024 proof of concept: conceptual design reboot

A fresh start on the 2024 FRC game, CRESCENDO, using Agent FRC. The earlier design work stays on `main` and in Git history.

**Where it stands.** Three conceptual design candidates (fixed-sub, pivot-climb, turret-mover) are rehearsed, screened and tested across five partner sets, and none is selected. In this model pivot-climb is the only candidate that reliably beats a mid-pack shooter, with every partner set. turret-mover cannot be separated from it or from the reference, and fixed-sub ties the alliance to the SUBWOOFER. Start with the [conceptual design record](kickoff/conceptual-design.md) and the [provisional strategy brief](kickoff/strategy.md). The 2024 SPEAKER points come from a project scoring adapter, because the installed rules kernel does not model the SPEAKER opening.

## Match replay

[**Watch a match replay**](https://ehartye.github.io/agent-frc-2024-poc/replay/pivot-climb-podium/): pivot-climb plays BLUE 1 in the regional PODIUM context (seed 1), with its AI paths, NOTES and climb on the 2024 field outline (the viewer does not draw field elements such as the STAGE or SPEAKER). The files are in [`docs/replay/pivot-climb-podium/`](docs/replay/pivot-climb-podium/). The link goes live once this is on `main`.

**Read the score with care.** The viewer's "official referee receipt" shows the native referee's score, **BLUE 12 – RED 15**. That counts LEAVE and a false ONSTAGE credit for every robot that did not climb, and **no SPEAKER NOTES**, because the installed rules kernel does not model the 2024 SPEAKER opening. The project's score for the same match ([`scripts/score_crescendo.py`](scripts/score_crescendo.py)) is **BLUE 68 – RED 60**. B1 scored 8 NOTES (2 in AUTO), left its starting zone and climbed. Its "scored releases" list shows each robot's SPEAKER shots.

- [Project workflow](docs/workflow.md): each Agent FRC step and what it produced.
- `kickoff/`: pinned game and field, match scenarios, strategy, concept candidates, limit screens and rehearsal evidence.
- `scripts/`: the scripts that build the scenarios and candidates, run the rehearsals and score them.
- `experiments/`: probes of what the tools can and cannot do for 2024.
- `cad/`: frame outline and, later, the design.

To reproduce, prepare the Agent FRC game runtime, set `PYTHON` to its interpreter and `AGENT_FRC_PLUGIN` to the installed plugin, then run `scripts/build_kickoff_2024.py`, `scripts/build_concepts_2024.py`, `scripts/run_study_2024.py`, `scripts/sweep_study_2024.py`, `scripts/run_partners_2024.py` and `scripts/check_limits_2024.py` with that interpreter. The replay is rebuilt from `kickoff/` with `concept-rehearsal.mjs match --scenario scenario-regional-podium.json --mode kinematic --seed 1 --swap-bot B1=concepts/pivot-climb.json --swap-behavior B1=concepts/behaviors/cycler-climb.json --pack-viewer ../docs/replay/pivot-climb-podium --season-label "CRESCENDO 2024"`.
