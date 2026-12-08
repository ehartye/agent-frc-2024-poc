# 2024 CRESCENDO conceptual design: three candidates

**Status: three candidates ready for the team's selection. Nothing is selected.** The ranking below is a recommendation from a modelled field, not a decision. Read [the strategy brief](strategy.md) first: the role is provisional. The SPEAKER points come from a project scoring adapter, not the native referee (see [Tool limits](#tool-limits)). That was the owner's choice of 2026-12-07.

## Concept of operations

**Role:** independent SPEAKER cycler in BLUE slot 1, with a single-chain climb where the candidate has one ([strategy brief](strategy.md)). **Scored event:** a NOTE entering the BLUE SPEAKER, 5 points in AUTO and 2 in TELEOP. **Reserve:** the last 12 s for the climb. **Fallback:** WING clean-up.

One NOTE's path in TELEOP:

1. **Approach.** From the shooting spot, drive about 14 m to the BLUE SOURCE at the far end (x −6.95, y 3.15). The route runs along a side lane or under the STAGE (0.711 m underside).
2. **Capture.** An under-bumper intake takes the NOTE the HUMAN PLAYER drops at the CHUTE exit.
3. **Retention.** One NOTE at a time (the one-NOTE control rule).
4. **Transfer.** Indexer or feeder to the shooter, 0.15–0.25 s.
5. **Placement.** Back in the WING, stop at the shooting spot (SUBWOOFER x 6.70 or PODIUM x 5.68) and shoot into the SPEAKER opening at about 2.05 m. The turret candidate fires while still driving.
6. **Reset.** The scored NOTE leaves the field through the SPEAKER and returns to a HUMAN PLAYER.

Overlap: intake and travel overlap, and the turret overlaps aiming and travel. Shared resources: each alliance has one shooting spot and one chain in this model, and the long SOURCE run is shared with two partners.

## The candidates

Each is a `frc-design-kernel/concept@1` file in [`concepts/`](concepts/), written by [`../scripts/build_concepts_2024.py`](../scripts/build_concepts_2024.py). Every number has a label and a basis. The archetypes are 2024 robots from the private frc wiki compendium (`compendium-bot-2024-<team>`).

| | **fixed-sub** | **pivot-climb** | **turret-mover** |
| --- | --- | --- | --- |
| Allocation | Fixed-angle SUBWOOFER shooter, no climb | Pivot shooter, SUBWOOFER and PODIUM, chain climb | Turret, fires while moving, fast climb |
| Gives up | Range, the climb, AMP, TRAP | Moving fire, AMP, TRAP | Simplicity and mass margin; AMP, TRAP |
| Archetype | 3467's no-vision SUBWOOFER fallback | 604, 6328, 5940 | 254, 2910 |
| Frame / height | 26 × 26 in / 24 in | 26 × 26 in / 26 in | 26 × 26 in / 27 in (assumed) |
| Under the STAGE (28.0 in) | yes | yes | yes, assumed; see iteration v3 |
| Shooter | 66–74°, 5.3–6.3 m/s, 0.92 | 25–72°, 5–14 m/s, 0.85 stationary | 25–72°, 5–8.5 m/s, turret ±170°, 0.85 stationary, 0.70 moving up to 2 m/s |
| Climb | none | 3 s | 2 s |
| Drive | 4.4 m/s | 4.4 m/s | 4.4 m/s |
| Mass budget | 93.75–118.75 lb (75–95% of 125 lb) | same | same |

### Official limits screen (design intent)

`concept:check` against the native 2024 rules (kernel `dbf91e7`, `event.regional-district`, both readings of `dispute.onstage-item-g`). The design-intent claims in [`limits/claims/`](limits/claims/) give numeric margins for the rules a concept can decide. They are not inspection evidence, and coverage stays **open** until the robot is measured. Reports: [`limits/`](limits/). Script: [`../scripts/check_limits_2024.py`](../scripts/check_limits_2024.py).

| Rule | Limit | fixed-sub | pivot-climb | turret-mover |
| --- | --- | --- | --- | --- |
| R104 starting FRAME PERIMETER | 120 in | PASS, 16 in spare | PASS, 16 in spare | PASS, 16 in spare |
| R104 starting height | 4 ft | PASS, 24 in spare | PASS, 22 in spare | PASS, 21 in spare |
| G413-A height in a match | 4 ft | PASS, 24 in spare | PASS, 15.3 in spare (climb lift included) | PASS, 14.3 in spare (climb lift included) |
| R105 / G413-B / R102 extension | 12 in / 12 in / 0 | PASS, under-bumper intake | PASS | PASS |
| R103 robot weight | 125.5 lb (kernel) | PASS at budget max, 6.75 lb spare | PASS | PASS |

Each screen also lists 178 rules that need measured claims (CANNOT_TELL) and 172 that inspectors or referees judge.

## Rehearsal evidence

**Engine.** Agent FRC 0.165.0 `concept-rehearsal.mjs match --mode kinematic` on the full native 2024 field. Six robots: 11 field NOTES, 45 per SOURCE, one preload each, 153 s. The candidate plays B1 and nothing else changes.

**Contexts.**
- **regional-subwoofer:** five mid-pack shooters; the alliance shoots from the SUBWOOFER.
- **regional-podium:** the same cast, shooting from the PODIUM.
- **strong-defended-podium:** two championship-class RED shooters and a RED lane warden.

**Seeds.** Four field seeds per context, paired across candidates.

**Points.** From the project adapter [`../scripts/score_crescendo.py`](../scripts/score_crescendo.py), through the kernel's own scorer: recorded SPEAKER passages, LEAVE from the AUTO poses, and ONSTAGE for a latched climb. Both readings agreed in every match. No match had a rule violation, and no B1 stalled.

**Files.** Inputs: [`scenario-regional-subwoofer.json`](scenario-regional-subwoofer.json), [`scenario-regional-podium.json`](scenario-regional-podium.json), [`scenario-strong-defended-podium.json`](scenario-strong-defended-podium.json), built by [`../scripts/build_kickoff_2024.py`](../scripts/build_kickoff_2024.py). Results: [`evidence/matrix.json`](evidence/matrix.json) from [`../scripts/run_study_2024.py`](../scripts/run_study_2024.py).

| B1 | Mean margin (12) | SUBWOOFER | PODIUM | Strong + defended | Worst | B1 NOTES / match | Climbs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **turret-mover** | **+13.6** | +13.5 | +14.8 | +12.5 | −7 | 10.0 | 12 of 12 |
| **pivot-climb** | **+8.0** | +16.5 | +7.0 | +0.5 | −8 | 7.6 | 12 of 12 |
| reference mid-pack shooter | +1.2 | +12.8 | 0.0 | −9.3 | −16 | 6.9 | — |
| **fixed-sub** | −17.9 | **+16.0** | −40.3 | −29.5 | −49 | 3.2 | — |

Paired by context and seed (12 pairs):

| Comparison | Mean difference | Std. error | First ahead |
| --- | --- | --- | --- |
| turret-mover − pivot-climb | +5.6 | 4.1 | 6 / 12 |
| turret-mover − reference | +12.4 | 4.2 | 9 / 12 |
| pivot-climb − reference | +6.8 | 1.5 | 11 / 12 |
| pivot-climb − fixed-sub | +25.9 | 6.3 | 10 / 12 |
| turret-mover − fixed-sub | +31.5 | 8.2 | 9 / 12 |

**Reading it.**
- **pivot-climb beats the mid-pack shooter almost every time** (11 of 12), by about 7 points. Its climb is worth 3 of them.
- **turret-mover leads on average, but not clearly over pivot-climb** (+5.6 ± 4.1, ahead in 6 of 12). It holds up best under defense (+12.5 against +0.5). Its lead rests on two assumed numbers, moving-shot accuracy and range; see the sweeps.
- **fixed-sub is as good as anything at the SUBWOOFER** (+16.0 against +16.5 for pivot-climb) **and useless when the alliance shoots from the PODIUM**. It has no ballistic solution there and holds its NOTE for the rest of the match. In this model the shooting spot belongs to the alliance, so the result says "fixed-sub ties the alliance to the SUBWOOFER", not "fixed-sub is weak".
- Absolute scores are low (BLUE 41–72), because the AMP, AMPLIFICATION, the TRAP and PARK are not modelled. Compare margins only.

### What moved the result (single-premise sweeps)

[`evidence/sweeps.json`](evidence/sweeps.json) from [`../scripts/sweep_study_2024.py`](../scripts/sweep_study_2024.py). Regional SUBWOOFER and PODIUM contexts, seeds 1–2, paired with the base. The change shown is in B1's alliance margin.

| Candidate | Premise (base) | Low | High | Reading |
| --- | --- | --- | --- | --- |
| pivot-climb | Shot success (0.85) | 0.70: −5.5 ± 1.2 | 0.95: +1.0 ± 0.6 | Accuracy is the premise to measure first |
| turret-mover | Moving-shot success (0.70) | 0.50: −6.0 ± 2.0 | 0.85: +1.8 ± 1.8 | The turret's lead depends on it |
| turret-mover | Range: launch cap (8.5 m/s, about 6 m) | 7.5 m/s: −6.8 ± 5.5 | 10 m/s: +8.0 ± 6.8 | How far it can credibly score decides the turret |
| turret-mover | Stationary success (0.85) | 0.70: 0 | 0.95: 0 | It almost never shoots stopped |
| fixed-sub | Shot success (0.92) | 0.75: −1.0 ± 1.0 | 0.98: −1.0 ± 1.0 | Few shots; not deciding |
| pivot-climb, turret-mover | Top speed (4.4 m/s) | 3.6: −0.8 / +2.0 | 5.0: −3.0 / +2.8 | Traffic noise, not monotonic |
| pivot-climb | Climb time (3 s) | 1.5 s: 0 | 6 s: 0 | The climb starts with 12 s left either way |

**Climb or keep scoring** (all three contexts, seeds 1–4). Skipping the climb cost pivot-climb **3.0 ± 0.6** points and turret-mover **1.7 ± 0.8**. A 3-point chain climb in the last 12 s is worth more than the cycle it replaces. SPOTLIT and HARMONY bonuses would add to this but are not modelled.

## Iteration history

| Version | Change | Why |
| --- | --- | --- |
| v1 | Three candidates from the compendium archetypes; turret-mover 30 in tall, so it cannot use the under-STAGE lane | — |
| v1.1 | Starting poses moved to x ±6.95, y −3.0 for slot 3 | `req.g303-d`: the engine turns robots in the first tick, and a turned 32 in square left the ROBOT STARTING ZONE |
| v1.2 | SOURCE route limit 16 → 26 m | Robots sat idle for 100+ s once the near NOTES were gone |
| v1.3 | SUBWOOFER spot 0.47 → 0.65 m short of the face; fixed-sub launch band 66–74°, 5.3–6.3 m/s | A shoved robot ended up on the SUBWOOFER with no ballistic solution and stalled for 144 s. The engine loads no field obstacles |
| v2 | turret-mover launch speed capped at 8.5 m/s | Uncapped, it fired 30 of 35 credited shots from 14–16 m, paid at a flat 0.70 |
| v3 | turret-mover 30 → 27 in, under the STAGE like the others | The engine could not keep a too-tall robot out from under the STAGE. It spent up to 100 s there and was stranded once ([`evidence/height-bypass-turret-30in.json`](evidence/height-bypass-turret-30in.json)). The height trade-off stays untested |

## Deciding requirements and next tests

| Candidate | Requirement to carry into Preliminary Design | Next test |
| --- | --- | --- |
| all | Stationary SPEAKER accuracy ≥ 0.85 at the chosen spot: the premise the pivot ranking hinges on | Shot-accuracy bench test, 50 shots each at the SUBWOOFER and the PODIUM |
| turret-mover | Moving-shot accuracy ≥ 0.70 up to 2 m/s, and the credible range | Moving-shot test across the WING; record hit rate against distance |
| turret-mover | Turret, feeder and shooter stack under 27 in, so it can pass under the STAGE | CAD height stack-up; rerun the 30 in variant once the engine enforces height |
| pivot-climb, turret-mover | Chain climb within 3 s, from 12 s left, robot under 4 ft while climbing | Climb mechanism timing on a chain mock-up |
| fixed-sub | Only sensible with partners who can also score from the SUBWOOFER | Decide alliance shooting-spot policy before choosing it |
| all | AMP and TRAP capability, left out of every candidate | A model with a second scoring target, or a hand calculation, before the team rules them out |

## Tool limits

All were found during this study and logged on the Agent FRC wiki backlog. They limit what the numbers above can show.

- **SPEAKER and AMP are not openings in the 2024 field.** The native referee leaves every SPEAKER passage undecided, so `concept:study` cannot rank a 2024 study by NOTE points. The ranking here comes from the project adapter, which treats the rehearsal's hit draw as a SPEAKER NOTE. The kernel also gives the NOTE no size of its own, so the scenarios set `pieceRadiusM` (0.1778 m) from the kernel's sourced part. Backlog: `agent-frc-2024-speaker-amp-not-openings`.
- **False ONSTAGE.** The kinematic rehearsal credits ONSTAGE to every robot in AUTO and TELEOP. The adapter ignores native ONSTAGE and pays only latched climbs. Backlog: `frc-design-kernel-concept-solver-2024-onstage-leave`.
- **No field obstacles.** Robots can be pushed onto the SUBWOOFER, PODIUM and STAGE legs. Backlog: `frc-design-kernel-concept-solver-no-field-obstacles`.
- **Height limits bypassed.** A too-tall robot drives under the STAGE or is stranded there. Backlog: `frc-design-kernel-concept-solver-height-limits-bypassed`.
- **Shot model.** A hit is a flat draw at any range. A stationary robot with no solution waits for the rest of the match. Fire rate is capped by the 0.1 s tick, the launch height is stowed height + 5 cm, and intake time is not used. Backlog: `frc-design-kernel-concept-solver-shot-fidelity`.
- **One shooting spot and one chain per alliance.** Range differences show up only as whether a robot can shoot from the alliance's spot at all.
- **Not modelled:** the AMP, AMPLIFICATION, Coopertition, the TRAP, HIGH NOTES, PARK, SPOTLIT, HARMONY and fouls. Preloads are NOTES under each robot at its start; the SOURCE is a stack of 45 at the CHUTE exit.
- **`concept:study` and `concept:select` were not run.** They rank by native paid margin, which cannot include a 2024 SPEAKER NOTE, and the 2026 reboot found `concept:study` withholds its ranking on undecided observations. A team selection should be recorded once the kernel models the 2024 openings.
