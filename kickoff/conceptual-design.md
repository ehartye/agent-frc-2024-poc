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
| Shooter | 66–74°, 5.3–6.3 m/s, 0.92 | 25–72°, 5–14 m/s, 0.85 stationary | 25–72°, 5–6.8 m/s (range cap, about the WING), turret ±170°, 0.85 stationary, 0.70 moving up to 2 m/s |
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
- **strong-podium:** two championship-class RED shooters and a RED lane warden, shooting from the PODIUM. Its file is still named `strong-defended-podium`. The warden anchored on BLUE lanes all match (`inspect-behavior`) and logged about 22,800 blocks of its own, but no BLUE robot logged a `corridorBlock`. This context tests stronger opponents, not measurable defense.

**Seeds.** Four field seeds per context, paired across candidates.

**Points.** A NOTE entering the SPEAKER during the 15–18 s delay between AUTO and TELEOP is not paid: the kernel's SPEAKER awards cover only 0–15 s and 18–153 s. That dropped 8 B1 NOTES over 128 matrix and partner runs, and 6 NOTES for all robots in the matrix. Points come from the project adapter [`../scripts/score_crescendo.py`](../scripts/score_crescendo.py), through the kernel's own scorer: recorded SPEAKER passages, LEAVE from the AUTO poses, and ONSTAGE for a latched climb. As a control, the scorer reproduces the kernel's two 2024 score cases exactly. Both readings agreed in every match. No match had a rule violation, and no B1 stalled. A full rerun reproduced every unchanged candidate's margins exactly.

**Files.** Inputs: [`scenario-regional-subwoofer.json`](scenario-regional-subwoofer.json), [`scenario-regional-podium.json`](scenario-regional-podium.json), [`scenario-strong-defended-podium.json`](scenario-strong-defended-podium.json), built by [`../scripts/build_kickoff_2024.py`](../scripts/build_kickoff_2024.py). Results: [`evidence/matrix.json`](evidence/matrix.json) from [`../scripts/run_study_2024.py`](../scripts/run_study_2024.py), with the plugin version, kernel revision and sha256 of every input under `provenance`.

| B1 | Mean margin (12) | SUBWOOFER | PODIUM | Strong (PODIUM) | Worst | B1 NOTES / match | Climbs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **pivot-climb** | **+8.0** | +16.5 | +7.0 | +0.5 | −8 | 7.6 | 12 of 12 |
| reference mid-pack shooter | +1.2 | +12.8 | 0.0 | −9.3 | −16 | 6.9 | — |
| **turret-mover** | **0.0** | −1.5 | −0.3 | +1.8 | −21 | 6.8 | 12 of 12 |
| **fixed-sub** | −17.9 | **+16.0** | −40.3 | −29.5 | −49 | 3.2 | — |

Paired by context and seed (12 pairs):

| Comparison | Mean difference | Std. error | First ahead |
| --- | --- | --- | --- |
| pivot-climb − reference | +6.8 | 1.5 | 11 / 12 |
| pivot-climb − turret-mover | +8.0 | 4.6 | 8 / 12 |
| turret-mover − reference | −1.2 | 4.8 | 4 / 12 |
| pivot-climb − fixed-sub | +25.9 | 6.3 | 10 / 12 |
| turret-mover − fixed-sub | +17.9 | 8.4 | 8 / 12 |

**Reading it.**
- **pivot-climb is the only candidate that reliably beats the mid-pack shooter** (11 of 12, by about 7 points). Its climb is worth 3 of them.
- **turret-mover cannot be separated from either the reference or pivot-climb** (pivot-climb leads by +8.0 ± 4.6, under two standard errors). Its level also depends on the range cap: the 6.8 m/s cap was chosen after the first results, and the sweep moves it by about 8 points either way. It fires while moving at an assumed 0.70, against 0.85 standing still, and in this model firing on the move gains it nothing it can't get by stopping. Its real advantages (alignment time, firing through traffic) are not modelled. Every one of its 82 credited NOTES came from inside the WING, the longest at 5.4 m.
- **fixed-sub is as good as anything at the SUBWOOFER** (+16.0 against +16.5 for pivot-climb) **and useless when the alliance shoots from the PODIUM**. It has no ballistic solution there and holds its NOTE for the rest of the match. In this model the shooting spot belongs to the alliance, so the result says "fixed-sub ties the alliance to the SUBWOOFER", not "fixed-sub is weak".
- Absolute scores are low (BLUE 16–75), because the AMP, AMPLIFICATION, the TRAP and PARK are not modelled. Compare margins only.

### Versatility across alliance partners

At the owner's request, each candidate was replayed in B1 with five BLUE partner sets for B2 and B3. RED, the field and the starts stayed fixed. Each set is a native `agent-frc/concept-alliance@1` file in [`partners/`](partners/):
- **weak:** two slow, 0.5-accuracy shooters with rookie drivers;
- **mid:** the matrix's regional shooters;
- **strong:** two championship-class shooters with elite drivers;
- **mixed:** one strong partner and one weak;
- **climb-overlap:** two mid-pack shooters that also go for the alliance's one chain.

The runs used the SUBWOOFER and PODIUM contexts with seeds 1–2, 80 matches in all. The "mid" set reproduced the matrix match for match. Agent FRC has no native partner sweep that a 2024 study can use, so the loop is project code, [`../scripts/run_partners_2024.py`](../scripts/run_partners_2024.py). This gap is logged on the backlog. Results: [`evidence/partners.json`](evidence/partners.json).

The fair measure is each candidate's **lift over the reference shooter given the same partners**, which cancels partner strength:

| B1 lift over reference | weak | mid | strong | mixed | climb-overlap | Spread | Worst |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **pivot-climb** | +3.8 | +7.0 | +3.3 | +7.0 | +1.8 | **5.3** | climb-overlap |
| **turret-mover** | −7.3 | −11.0 | +9.0 | +7.5 | −14.5 | 23.5 | climb-overlap |
| **fixed-sub** | −16.5 | −15.3 | −26.3 | −10.0 | −16.8 | 16.3 | strong |

Raw margins for context: pivot-climb ranged +0.5 (weak) to +18.0 (strong); turret-mover −10.5 to +23.8; fixed-sub −19.8 to −7.5; the reference −3.3 to +14.8.

**Seed noise.** Each cell is 4 matches, so compare the spread across partner sets with the scatter within a set ([`evidence/partners.json`](evidence/partners.json); paired standard errors per cell are 1–4 points for pivot-climb, 4–7 for turret-mover and 10–17 for fixed-sub).

| | Overall lift (20 pairs) | Between-set spread ÷ seed noise |
| --- | --- | --- |
| pivot-climb | **+4.5 ± 1.2** | 0.84: the differences between partner sets are noise |
| turret-mover | −3.3 ± 3.1 | 1.99: real partner dependence at this sample size |
| fixed-sub | −16.9 ± 5.2 | 0.46: noise |

**Reading it.**
- **pivot-climb adds value with every partner set** (overall +4.5 ± 1.2). Its variation across partners is within seed noise, so no partner set is shown to suit it better or worse. The one solid partner effect is role overlap: when both partners also go for the one chain, it latched in 1 of 4 matches against 4 of 4 otherwise.
- **turret-mover depends on its partners**, by about twice the seed noise: it helps beside strong or mixed partners and hurts beside weak, mid or climbing partners. Climbing partners took the chain from it in 2 of 4 matches.
- **fixed-sub** loses to the reference with every partner set, mostly because half these matches use the PODIUM spot; its variation is noise.
- The one-chain-per-alliance limit makes role overlap harsher than on a real STAGE, which has three chains. Treat the climb-overlap column as an upper bound on the conflict.
- Four more seeds per cell (about 10 minutes) would tighten these; not run.

### What moved the result (single-premise sweeps)

[`evidence/sweeps.json`](evidence/sweeps.json) from [`../scripts/sweep_study_2024.py`](../scripts/sweep_study_2024.py). Regional SUBWOOFER and PODIUM contexts, seeds 1–2, paired with the base. The change shown is in B1's alliance margin. Differences smaller than about 5 points with a standard error of 4–6 are noise.

| Candidate | Premise (base) | Low | High | Reading |
| --- | --- | --- | --- | --- |
| pivot-climb | Shot success (0.85) | 0.70: −5.5 ± 1.2 | 0.95: +1.0 ± 0.6 | Accuracy is the premise to measure first |
| turret-mover | Moving-shot success (0.70) | 0.50: −5.5 ± 2.3 | 0.85: +4.0 ± 1.2 | The turret's case rests on it |
| turret-mover | Range cap (6.8 m/s, inside the WING) | 6.3: +7.8 ± 6.1 | 8.5: +16.8 ± 5.9 | Allowing shots from 6–8 m pays at a flat 0.70; that is the model, not evidence |
| turret-mover | Stationary success (0.85) | 0.70: 0 | 0.95: +0.5 ± 0.5 | It rarely shoots stopped |
| fixed-sub | Shot success (0.92) | 0.75: −1.5 ± 1.0 | 0.98: 0 | Few deciding shots |
| pivot-climb, turret-mover | Top speed (4.4 m/s) | 3.6: −0.8 / +7.8 | 5.0: −3.0 / +5.0 | Not monotonic: traffic noise |
| pivot-climb | Climb time (3 s) | 1.5 s: 0 | 6 s: 0 | The climb starts with 12 s left either way |
| pivot-climb | Intake time (0.25 s) and shooter time (0.3 s) per NOTE | 0.1 s / 0.05 s: 0 | 2.0 s / 1.0 s: 0 | **Not modelled**: identical matches ([`evidence/rate-*.json`](evidence/)). With one NOTE per robot the engine never charges either time |

**Climb or keep scoring** (all three contexts, seeds 1–4). Skipping the climb cost pivot-climb **3.0 ± 0.6** points and turret-mover **1.3 ± 0.7**. A 3-point chain climb in the last 12 s is worth more than the cycle it replaces. SPOTLIT and HARMONY bonuses would add to this but are not modelled.

## Iteration history

| Version | Change | Why |
| --- | --- | --- |
| v1 | Three candidates from the compendium archetypes; turret-mover 30 in tall, so it cannot use the under-STAGE lane | — |
| v1.1 | Starting poses moved to x ±6.95, y −3.0 for slot 3 | `req.g303-d`: the engine turns robots in the first tick, and a turned 32 in square left the ROBOT STARTING ZONE |
| v1.2 | SOURCE route limit 16 → 26 m | Robots sat idle for 100+ s once the near NOTES were gone |
| v1.3 | SUBWOOFER spot 0.47 → 0.65 m short of the face; fixed-sub launch band 66–74°, 5.3–6.3 m/s | A shoved robot ended up on the SUBWOOFER with no ballistic solution and stalled for 144 s. The engine loads no field obstacles |
| v2 | turret-mover launch speed capped at 8.5 m/s | Uncapped, it fired 30 of 35 credited shots from 14–16 m, paid at a flat 0.70 |
| v2.1 | Cap lowered to 6.8 m/s | At 8.5 m/s, 82 of its 122 credited NOTES still came from beyond the WING line (6–8 m), because chassis speed adds to the launch. That gave it a false +13.6 lead. At 6.8 m/s every shot is inside the WING and its margin is 0.0 |
| v3 | turret-mover 30 → 27 in, under the STAGE like the others | The engine could not keep a too-tall robot out from under the STAGE. It spent up to 100 s there and was stranded once ([`evidence/height-bypass-turret-30in.json`](evidence/height-bypass-turret-30in.json)). The height trade-off stays untested |

## Deciding requirements and next tests

| Candidate | Requirement to carry into Preliminary Design | Next test |
| --- | --- | --- |
| all | Stationary SPEAKER accuracy ≥ 0.85 at the chosen spot: the premise the pivot ranking hinges on | Shot-accuracy bench test, 50 shots each at the SUBWOOFER and the PODIUM |
| turret-mover | Moving-shot accuracy at or above its stationary accuracy, inside the WING; without that it ties a mid-pack shooter | Moving-shot test across the WING; record hit rate against distance and speed |
| pivot-climb, turret-mover | Partner tolerance: a climb that works when partners also climb (a second or third chain, or a quicker start) | Rerun climb-overlap once the engine allows several chains per alliance |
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
- **Rates.** Intake and shooter time per NOTE change nothing: spin-up, aim settle and feed time are invisible in a one-NOTE game. Backlog: `frc-design-kernel-concept-solver-shot-fidelity` (2024 reproduction; the owner wants both rates adjustable per robot and as a global limit).
- **Shot model.** A hit is a flat draw at any range, with chassis speed added to a moving launch. A stationary robot with no solution waits for the rest of the match. Fire rate is capped by the 0.1 s tick, the launch height is stowed height + 5 cm, and intake time is not used. Backlog: `frc-design-kernel-concept-solver-shot-fidelity`.
- **One shooting spot and one chain per alliance.** Range differences show up only as whether a robot can shoot from the alliance's spot at all.
- **Not modelled:** the AMP, AMPLIFICATION, Coopertition, the TRAP, HIGH NOTES, PARK, SPOTLIT, HARMONY and fouls. Preloads are NOTES under each robot at its start; the SOURCE is a stack of 45 at the CHUTE exit.
- **`concept:study` does not rank 2024.** Run on [`concept-study.json`](concept-study.json) (3 candidates, 2 contexts, seed 1; 2 min 49 s), it returned `status: open`, an empty ranking and no leader ([`concept-results.json`](concept-results.json), [page](concept-results.html)). Its native scores (BLUE 12–15, RED 15) hold no SPEAKER points and score the climbers below fixed-sub. `concept:select` therefore cannot record a choice. Backlog: `agent-frc-concept-study-2026-never-ranks`.
- **No partner sweep.** Partner sets can be passed per run, but there is no native sweep or versatility measure. Backlog: `agent-frc-partner-versatility-sweep`.
- **Season piece flow.** There is no preload, no human-player feed, and every scored piece goes back on the field, so the project used placeholders. The first MATCH_START snapshot is taken after the first turn. Backlog: `frc-design-kernel-concept-solver-piece-flow-gaps`.
