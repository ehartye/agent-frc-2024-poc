# Can the installed Field Lab rehearse CRESCENDO NOTE scoring?

**Question.** With Agent FRC 0.162.0 and the prepared frc-design-kernel `8f616019e5d189ba1d3036b6bf2dde248942622b` (native game model 27, answers 2), can a 2024 NOTE be put on the field, picked up and credited through the SPEAKER or AMP?

**Answer: no.** Run on 2026-12-07.

| Probe | Input | Result |
| --- | --- | --- |
| Target bindings | `field-lab-bindings.py < bindings-request.json` | `bindings-summary.json`: `thing.speaker blue 1`, `thing.amp blue 1` and `thing.trap blue 1` bind as `SHAPE` with no outline or pass-through direction. A ranged `attempt` needs `OPENING`. `piece.note` resolves with `radius: null` and mass 0.2353 kg. |
| Preloaded shots | `kickoff.mjs --scenario scenario.json` | `shot-run.txt`: `Supply the native preload piece dimensions and a roster holder.` (exit 2) |
| Wing pickup | `kickoff.mjs --scenario pickup-scenario.json` | `pickup-run.txt`: `Native size or mass is missing for piece.note.` (exit 2) |
| Empty match | six robots, no stock | Runs to completion: the season loads. |
| Limits screen | `concept-check.mjs <example concept> --season 2024 --kernel-revision 8f61601... --event event.regional-district` | Works: native findings for the 2024 robot rules. |

**Why.** The kernel records the NOTE's 14 in outside diameter on `thing.note-outside`, a part of the NOTE, not on `piece.note`, so the plugin finds no size. The 2024 field has no authored openings; only 2026 does, at this revision and at kernel main `dbf91e7`.

Positions in the scenarios come from the kernel's 2024 field: blue SPEAKER AprilTag 7 at x 8.31, y −1.44 m; blue AMP AprilTag 6 at x 6.43, y −4.10 m; blue wing spike marks 2.8956 m from the alliance wall.

**Retired commands.** Agent FRC 0.165.0 removed `kickoff.mjs` and `field-lab-bindings.py`, and its rehearsal reads a different scenario format, so these probes no longer run as written. The 2024 field gaps they found are unchanged at kernel `dbf91e7`; see `../new-engine-probe/study.md`.
