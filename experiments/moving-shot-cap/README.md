# Does the moving-shot speed cap hold low-turret back?

**Question.** In the sweep study, low-turret scored more with a lower top speed (−6.25 at 3.08 m/s against −20.5 at 4.4 m/s). The kernel lets a robot that fires while moving shoot only below its moving-shot `maxRobotSpeed` plus 0.35 m/s (read from `_select_scoring_target` in the kernel's `trials/ai_observation.py`). If that gate is the cause, raising the cap should help as much as lowering the top speed.

**Setup.** low-turret as B1 in the [regional scenario](../../kickoff/scenarios/regional.json), seeds 1–12, with `--set "B1:outputs.0.ranged.firesWhileMoving.maxRobotSpeed.value=4.4"` (the cap raised from 2.5 m/s to its top speed), paired against the sweep study's own low-turret trials. Agent FRC 0.176.0, kernel `bd608d1`. [results.json](results.json) holds every score.

**Result.** BLUE's margin rose by +11.8 on average (95% interval −4.5 to +28.0 with t(11)): from −20.5 to −8.75, in the same direction as the slower top speed and of similar size, but not resolved. The moving-shot accuracy premise (0.80) was held, so a higher cap also means more shots at the same assumed accuracy, which a real robot may not keep at speed.

**Reading.** The speed gate is the likely reason a slower turret scored more, not shown. For design, it says the moving-shot speed and accuracy premises belong together and should be measured together.
