# Conceptual Design Record: 2024 CRESCENDO SPEAKER / AMP / STAGE Cyclers

**Status: `CP1–CP4` approved — team selected [`under-stage-pivot`](concepts/under-stage-pivot.json) ([`concept-selection.json`](concept-selection.json), `7` locked design premises in [`premises/`](premises/)), ready for `concept:promote` to Preliminary Design 1.0.** This record evaluates the 2024 candidate pool on season `2024` (`event.regional-district`, `QUALIFICATION` matches; `6/6` `concept:check` receipts, `CP3b` candidate pool, `solo-scoring`, `ranking`, and `CP4` selection verified on kernel revision `4b41457e06850392f27f1fe10c00f76ce4ba7289`) across a passing **Solo 3D Foundation (`15/15` `physics3d --strict-qc`, `5/5` `soloExpectation`)**, three **Per-Opportunity 3D Studies (`physics3d --strict-qc`)**, and gated multi-seed **`ranking` (`physics3d`)**, **`partners`**, and **`sweeps`** studies.

---

## 1. Concept of Operations (ConOps)

- **Role & priority:** Independent full-field `NOTE` cycler ([`strategy.md`](strategy.md), [`conops.md`](conops.md)) scoring `AUTO` preload + Spike Mark `NOTES`, cycling from the alliance `SOURCE` chutes (`3` native slots across `1.911 m`, `2` human feeders), dynamically shifting to `AMP` for Coopertition / Amplification when `FMS` store priority triggers, and climbing a `STAGE` chain (`ONSTAGE` `3 pts`) when compatible.
- **Native 2024 physical constraints verified in 3D:**
  - `NOTE` possession limit `1` (`G408`); `robot` mass limit `56.93 kg` (`R103`); bumper perimeter `<= 3.048 m` (`R104`); stowed/extended heights under `1.219 m` (`R104`).
  - `STAGE` underpass lowest overhead clearance `0.711 m` (`thing.stage-core`): `<= 0.62 m` candidates shortcut cleanly under the `STAGE`; `0.84 m` `turret-wing` routes around the perimeter.
  - Throttled close-range shooter bands (`2.0 m/s` floor) permit both `AMP` pocket lobs (`0.889 m`) and `SPEAKER` shots (`2.041 m`).

---

## 2. Candidate Pool & Verified Premises (`concept:check` 6/6 `feasible: true`)

All five concepts ([`under-stage-pivot`](concepts/under-stage-pivot.json), [`low-turret`](concepts/low-turret.json), [`turret-wing`](concepts/turret-wing.json), [`subwoofer-dasher`](concepts/subwoofer-dasher.json), and opportunity climber [`stage-trap-climber`](concepts/stage-trap-climber.json)) plus the seeded reference [`median-cycler`](bots/median-cycler.json) pass `concept:check` against kernel `4b41457e06850392f27f1fe10c00f76ce4ba7289` with `0` rule failures across both `dispute.onstage-item-g` readings. Every performance number is labelled `assumed` (except `G408` capacity `1 NOTE`, `required`).

| Parameter | `under-stage-pivot` | `low-turret` | `turret-wing` | `subwoofer-dasher` | `stage-trap-climber` | `reference` (`median-cycler`) |
| --- | --- | --- | --- | --- | --- | --- |
| Stowed / Max height (`m`) | `0.60 / 0.95` (under `STAGE`) | `0.60 / 0.95` (under `STAGE`) | `0.84 / 1.15` (routes around `STAGE`) | `0.52 / 0.90` (under `STAGE`) | `0.60 / 1.18` (under `STAGE`) | `0.62 / 1.122` (under `STAGE`) |
| Mass range (`kg`) | `46.7–52.4` | `46.7–52.4` | `46.7–52.4` | `40.0–47.0` | `47.5–53.0` | `46.7–52.4` |
| Drive (`m/s`, `m/s²`, `deg/s`) | `4.6`, `5.0`, `400` | `4.4`, `4.5`, `360` | `4.38`, `4.1`, `360` | `5.0`, `5.2`, `450` | `4.5`, `4.6`, `380` | `4.4`, `4.5`, `280` |
| Intake (`width`, cadence) | `0.60 m`, `0.25 s` | `0.60 m`, `0.25 s` | `0.60 m`, `0.35 s` | `0.60 m`, `0.25 s` | `0.60 m`, `0.25 s` | `0.55 m`, `0.30 s` |
| Shooter band / hood (`m/s`, `deg`) | `2.0–14.0`, `25–60°` (pivot) | `2.0–9.0`, `35–65°` (`±180°` turret) | `2.0–7.2`, `35–65°` (`±180°` turret) | `2.0–7.6`, fixed `62°` (`12°` tol) | `2.5–14.0`, `22–68°` + `TRAP` placer | `5.4–14.0`, `25–65°` (`±120°` turret) |
| Moving shots & accuracy | Stop (`0.92`) | Moving `<= 2.5 m/s` (`0.90 / 0.80`) | Moving `<= 1.1 m/s` (`0.95 / 0.88`) | Stop (`0.97`) | Stop (`0.85`), `TRAP` (`0.90`) | Moving `<= 2.5 m/s` (`0.94 / 0.86`) |
| Endgame (`STAGE` chain) | `ONSTAGE` (`2.0 s`, `0.75 m`) | `ONSTAGE` (`2.0 s`, `0.75 m`) | None | `ONSTAGE` (`2.0 s`, `0.75 m`) | `ONSTAGE` + `TRAP` (`2.0 s`, `0.78 m`) | `ONSTAGE` (`2.0 s`, `0.78 m`) |

---

## 3. Solo 3D Foundation & Per-Opportunity 3D Studies (`physics3d --strict-qc`)

### 3.1 Solo 3D Foundation ([`results/solo-scoring.json`](results/solo-scoring.json), [page](../docs/concept/studies/solo-scoring.html), [`solo-evaluation.md`](solo-evaluation.md))

`15` `physics3d` matches (`5` roles × `3` seeds on kernel `4b41457e`), **`15/15` `qcPassed: true`**, `0` violations, **`soloExpectation.allPassed: true` (`5/5`)**:

| Rank | Candidate | Solo 3D mean | 95% CI | Mean RP | Stage underpass / climb |
| ---: | --- | ---: | --- | ---: | --- |
| 1 | `low-turret` | **+51.33** | 47.54 to 55.13 | 2.0 | `100%` underpass, `TELEOP L1` (`3 pts`) |
| 2 | `reference` (`median-cycler`) | **+51.33** | 47.54 to 55.13 | 2.0 | `100%` underpass, `TELEOP L1` (`3 pts`) |
| 3 | `turret-wing` | **+48.33** | 45.46 to 51.20 | 2.0 | Perimeter detour (`0.84 m`), no climb |
| 4 | **`under-stage-pivot`** | **+48.00** | 48.00 to 48.00 | 2.0 | `100%` underpass, `TELEOP L1` (`3 pts`) |
| 5 | `subwoofer-dasher` | **+45.00** | 40.70 to 49.30 | 2.0 | `100%` underpass, `TELEOP L1` (`3 pts`) |

### 3.2 Opportunity 1: Speaker vs. Amp, Coopertition & Amplify ([`results/speaker-vs-amp-coop.json`](results/speaker-vs-amp-coop.json), [page](../docs/concept/studies/speaker-vs-amp-coop.html))

`45` `physics3d` matches across `speaker-only-solo`, `speaker-only-alliance`, and `amp-coop-alliance` (`0` rule violations, `15/15` packed consequential 3D replays pass QC; `22.2%` `MELODY RP`, `28.9%` `ENSEMBLE RP`):

| Rank | Candidate | Mean margin | `speaker-only-solo` | `speaker-only-alliance` | `amp-coop-alliance` | Mean RP |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | `turret-wing` | **+21.11** | +49.00 | **+16.67** | −2.33 | 2.00 |
| 2 | `low-turret` | **+16.56** | +50.67 | −1.67 | **+0.67** | **2.445** |
| 3 | `reference` | +13.33 | +52.33 | −3.67 | −8.67 | 1.778 |
| 4 | `subwoofer-dasher` | +12.67 | +47.33 | +3.67 | −13.00 | 1.444 |
| 5 | `under-stage-pivot` | +12.44 | +49.00 | −4.00 | −7.67 | 1.778 |

### 3.3 Opportunity 2: Stage Underpass, Chain Climbs + Trap & Ensemble RP ([`results/stage-climb-ensemble.json`](results/stage-climb-ensemble.json), [page](../docs/concept/studies/stage-climb-ensemble.html))

`30` `physics3d` matches across `stage-solo` and `stage-ensemble` (`0` rule violations, `8` packed 3D replays pass QC; `30%` `ENSEMBLE RP`, `40%` `MELODY RP`):

| Rank | Candidate | Mean margin | `stage-solo` | `stage-ensemble` | Mean RP | Focal / alliance climb |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 1 | **`low-turret`** *(separated)* | **+33.83** | **+51.67** | **+16.00** | **2.833** | `100%` focal `L1`, `2.5` alliance `L1` |
| 2 | **`under-stage-pivot`** | **+30.00** | +48.33 | +11.67 | **2.833** | `100%` focal `L1`, `2.5` alliance `L1` |
| 3 | `subwoofer-dasher` | +24.67 | +46.67 | +2.67 | 2.667 | `100%` focal `L1`, `2.5` alliance `L1` |
| 4 | `stage-trap-climber` | +24.67 | +48.00 | +1.33 | 2.500 | `100%` focal `L1`, `2.33` alliance `L1` |
| 5 | `turret-wing` | +21.67 | +47.67 | −4.33 | 1.667 | `0%` focal climb, `1.5` alliance `L1` |

Missing the `STAGE` climb (`turret-wing`) drops alliance `ENSEMBLE RP` directly (`1.667` vs `2.833` RP) and flips `stage-ensemble` margin negative (`−4.33` vs `+16.00`).

### 3.4 Opportunity 3: Human Source Delivery Routes ([`results/human-source-routes.json`](results/human-source-routes.json), [page](../docs/concept/studies/human-source-routes.html))

`24` `physics3d` matches across `source-chute` and `source-overwall` (`0` rule violations, `8/8` packed 3D replays pass `matchQc.humanPlayers` with BLUE-only activation and `minInwardFacingDot = 0.963–0.980`):

| Rank | Candidate | Mean margin | `source-chute` | `source-overwall` | Mean RP |
| ---: | --- | ---: | ---: | ---: | ---: |
| 1 | `reference` | **+52.83** | +52.33 | +53.33 | 2.0 |
| 2 | `turret-wing` | +51.00 | +49.00 | +53.00 | **2.5** |
| 3 | `low-turret` | +50.33 | +49.33 | +51.33 | 2.0 |
| 4 | `under-stage-pivot` | +49.00 | +48.00 | +50.00 | 2.0 |

---

## 4. Gated Multi-Seed Ranking, Partner Sensitivity & Sweeps

All three comparative studies are gated with `--solo-foundation kickoff/results/solo-scoring.json --require-solo-foundation --strict-qc` (`soloFoundation.verified: true`, `missingCandidates: []`, `failedCandidates: []`, `0` rule violations).

### 4.1 Comparative 3D Ranking ([`results/ranking.json`](results/ranking.json), [page](../docs/concept/studies/ranking.html))

`20` `physics3d` qualification matches (`5` roles × seeds `1–4` on [`regional.json`](scenarios/regional.json), kernel `4b41457e`, `checkpointStatus: "approved"`, `soloFoundation.verified: true`), `0` rule violations, `0/20` focal `B1` QC flags, `fragile: false`, overlapping 95% CIs, and `5/5` consequential 6-robot 3D replays packed and strict-QC passed:

| Rank | Candidate | Mean margin | 95% CI | Mean RP | Pareto | Packed 3D replay |
| ---: | --- | ---: | --- | ---: | --- | --- |
| 1 | `reference` (`median-cycler`) | **+8.00** | −16.48 to +32.48 | **2.50** | **yes** | `reference-s4` |
| 2 | `low-turret` | **+2.25** | −9.32 to +13.82 | **2.50** | no | `low-turret-s2` |
| 3 | `subwoofer-dasher` | −2.25 | −17.42 to +12.92 | 2.00 | **yes** | `subwoofer-dasher-s1` |
| 4 | `turret-wing` | −3.00 | −23.21 to +17.21 | 1.50 | no | `turret-wing-s1` |
| 5 | **`under-stage-pivot`** *(selected)* | −4.75 | −20.09 to +10.59 | 2.00 | no | `under-stage-pivot-s1` |

### 4.2 Partner Ecosystem Versatility ([`results/partners.json`](results/partners.json), [page](../docs/concept/studies/partners.html))

`50` kinematic matches across `weak`, `mid`, `strong`, `mixed`, and `same-role` BLUE partner pairings (seeds `1–2`):

| Rank | Candidate | Mean margin | `weak` | `mid` | `strong` | `mixed` | `same-role` | Mean RP | Pareto |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `reference` | **+11.90** | +5.5 | +18.5 | +6.5 | +10.5 | +18.5 | 2.80 | yes |
| 2 | **`under-stage-pivot`** | **+11.70** | −10.0 | **+22.0** | +18.5 | +5.0 | **+23.0** | **3.00** | yes |
| 3 | `turret-wing` | +8.00 | **+21.5** | +13.5 | +6.5 | +8.5 | −10.0 | 2.80 | no |
| 4 | `subwoofer-dasher` | +5.50 | +9.5 | +4.5 | **+19.5** | +2.0 | −8.0 | 2.50 | yes |
| 5 | `low-turret` | +0.60 | −3.5 | +9.5 | +0.5 | +6.0 | −9.5 | 2.00 | no |

**Versatility takeaway:** `under-stage-pivot` produces the highest partner RP (`3.00`), thrives alongside strong partners (`+18.5`) and copies of itself (`+23.0` in `same-role`), whereas `turret-wing` excels with weak partners (`+21.5`) but drops to `−10.0` in `same-role` when multiple tall bots crowd the perimeter lanes and `SOURCE` approaches.

### 4.3 Concept Parameter Sweeps & Break-Even Thresholds ([`results/sweeps.json`](results/sweeps.json), [page](../docs/concept/studies/sweeps.html))

`62` kinematic matches (`5` base roles + `26` one-at-a-time variants × seeds `1–2` on `regional.json`), `fragile: false` (all `4` leader flips `withinNoise: true`):

- **`under-stage-pivot` leads the 2-seed sweep baseline at `+22.0` (`3.5` RP)** ahead of `reference` (`+18.5`), `turret-wing` (`+13.5`), `low-turret` (`+9.5`), and `subwoofer-dasher` (`+4.5`).
- **Break-even requirements vs. `reference` (`+18.5`):**
  - `under-stage-pivot` top speed must stay **`>= 4.46 m/s`** (`3.22 -> +15`, `3.91 -> +5`, `4.6 -> +22`).
  - `under-stage-pivot` stationary shot accuracy must stay **`>= 0.848`** (`0.552 -> −2`, `0.736 -> +13`, `0.92 -> +22`).
  - `under-stage-pivot` climb time is insensitive across `2–8 s` (`+22` to `+19`, competitive throughout).
- **Sensitivity takeaways for other candidates:**
  - `low-turret` depends entirely on moving-shot accuracy (`0.60 -> +3.0`, `0.80 -> +9.5`, `0.92 -> +18.0`; stationary `successFraction` is unused while moving), and slows slightly at high cruise speed (`3.74 -> +12.0` vs `4.4 -> +9.5`).
  - `turret-wing` scales cleanly with drive speed (`3.05 -> −1.0`, `3.70 -> +8.5`, `4.38 -> +13.5`).
  - `subwoofer-dasher` stays uncompetitive (`+4.5` base) due to `SUBWOOFER`-only range restriction.

---

## 5. CP4 Tournament Selection (`under-stage-pivot`) & Next Step

All `35` packed replays (`22` `physics3d` MuJoCo including `5` consequential 6-robot `ranking` replays + `8` CP1 rough cuts + `5` CP2 kinematic routines) and all `7` interactive study pages are published in [`docs/concept/index.html`](../docs/concept/index.html) (`0` dangling refs).

- **Selected concept (`CP4` approved by `2024 Strategy Subteam`):** **`under-stage-pivot`** ([`concept-selection.json`](concept-selection.json), `7` locked design premises under [`premises/`](premises/)).
- **Selection basis:** Across overlapping 4-seed 3D `ranking` 95% CIs (`−4.75 [−20.09, +10.59]`, `2.00` RP, `0` focal `B1` QC flags, `15/15` `solo-scoring` `physics3d --strict-qc` PASS at `+48.00` with `100%` under-`STAGE` clearance & `ONSTAGE` chain climb), `under-stage-pivot` leads all build candidates in partner versatility (`+11.70`, `3.00` RP, `+23.0` `same-role`) and kinematic parameter sweeps (`+22.0`, `3.50` RP; break-evens `>= 4.46 m/s` drive and `>= 0.848` stationary shot accuracy), places `#2` in `stage-climb-ensemble` (`+30.00`, `2.833` RP), and avoids the `5`-feature under-`STAGE` turret + hood + climber packaging risk of `low-turret` with a `3`-feature pivoting shooter.
- **Next step:** `CP1–CP4` are locked and clean (`kickoff-checkpoints.mjs status --dir kickoff --up-to CP4` `approved`, `--diff` `clean`); ready for `concept:promote` to Preliminary Design 1.0.
