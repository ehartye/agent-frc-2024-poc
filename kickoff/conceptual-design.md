# Conceptual Design Record: 2024 CRESCENDO SPEAKER / AMP / STAGE Cyclers

**Status: ranked in 3D MuJoCo + kinematic sensitivity, team selection pending (`concept:select`).** This reboot evaluates the 2024 candidate pool on season `2024` (kernel revision `2418630d644f0159671d6830879f1d8c727abe6e`, `event.regional-district`, `QUALIFICATION` matches) starting from a passing **Solo 3D Foundation (`15/15` `physics3d --strict-qc`, `5/5` `soloExpectation`)**, three **Per-Opportunity 3D Studies (`physics3d --strict-qc`)**, and gated multi-seed **`ranking` (`physics3d`)**, **`partners`**, and **`sweeps`** studies.

---

## 1. Concept of Operations (ConOps)

- **Role & priority:** Independent full-field `NOTE` cycler ([`strategy.md`](strategy.md), [`conops.md`](conops.md)) scoring `AUTO` preload + Spike Mark `NOTES`, cycling from the alliance `SOURCE` chutes (`3` native slots across `1.911 m`, `2` human feeders), dynamically shifting to `AMP` for Coopertition / Amplification when `FMS` store priority triggers, and climbing a `STAGE` chain (`ONSTAGE` `3 pts`) when compatible.
- **Native 2024 physical constraints verified in 3D:**
  - `NOTE` possession limit `1` (`G408`); `robot` mass limit `56.93 kg` (`R103`); bumper perimeter `<= 3.048 m` (`R104`); stowed/extended heights under `1.219 m` (`R104`).
  - `STAGE` underpass lowest overhead clearance `0.711 m` (`thing.stage-core`): `<= 0.62 m` candidates shortcut cleanly under the `STAGE`; `0.84 m` `turret-wing` routes around the perimeter.
  - Throttled close-range shooter bands (`2.0 m/s` floor) permit both `AMP` pocket lobs (`0.889 m`) and `SPEAKER` shots (`2.041 m`).

---

## 2. Candidate Pool & Verified Premises (`concept:check` 5/5 `valid: true`)

All five concepts ([`under-stage-pivot`](concepts/under-stage-pivot.json), [`low-turret`](concepts/low-turret.json), [`turret-wing`](concepts/turret-wing.json), [`subwoofer-dasher`](concepts/subwoofer-dasher.json), and opportunity climber [`stage-trap-climber`](concepts/stage-trap-climber.json)) pass `concept:check` against kernel `2418630d644f0159671d6830879f1d8c727abe6e` with `0` rule failures across both `dispute.onstage-item-g` readings. Every performance number is labelled `assumed` (except `G408` capacity `1 NOTE`, `required`).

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

`15` `physics3d` matches (`5` roles × `3` seeds), **`15/15` `qcPassed: true`**, `0` violations, **`soloExpectation.allPassed: true` (`5/5`)**:

| Rank | Candidate | Solo 3D mean | 95% CI | Mean RP | Stage underpass / climb |
| ---: | --- | ---: | --- | ---: | --- |
| 1 | `reference` (`median-cycler`) | **+52.33** | 46.08 to 58.59 | 2.0 | `100%` underpass, `TELEOP L1` (`3 pts`) |
| 2 | `low-turret` | **+50.67** | 47.80 to 53.54 | 2.0 | `100%` underpass, `TELEOP L1` (`3 pts`) |
| 3 | `turret-wing` | **+49.00** | 49.00 to 49.00 | 2.0 | Perimeter detour (`0.84 m`), no climb |
| 4 | `under-stage-pivot` | **+48.00** | 43.70 to 52.30 | 2.0 | `100%` underpass, `TELEOP L1` (`3 pts`), `pareto: true` |
| 5 | `subwoofer-dasher` | **+47.33** | 44.46 to 50.20 | 2.0 | `100%` underpass, `TELEOP L1` (`3 pts`), `pareto: true` |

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

`20` `physics3d` qualification matches (`5` roles × seeds `1–4` on [`regional.json`](scenarios/regional.json)), `fragile: false`, `5/5` consequential `rank-*` 3D replays packed and QC-passed:

| Rank | Candidate | Mean margin | 95% CI | Mean RP | Pareto | Packed 3D replay (`score`) |
| ---: | --- | ---: | --- | ---: | --- | --- |
| 1 | `turret-wing` | **−1.50** | −8.68 to +5.68 | 1.75 | **yes** | `rank-turret-wing-regional-s1` (`63–71`) |
| 2 | **`under-stage-pivot`** | **−2.50** | −31.85 to +26.85 | **2.25** | **yes** | `rank-under-stage-pivot-regional-s2` (`71–65`) |
| 3 | `low-turret` | −4.00 | −36.79 to +28.79 | **2.25** | no | `rank-low-turret-regional-s2` (`52–77`) |
| 4 | `reference` (`median-cycler`) | −8.25 | −25.60 to +9.10 | 1.25 | yes | `rank-reference-regional-s1` (`57–77`) |
| 5 | `subwoofer-dasher` | −19.75 | −46.51 to +7.01 | 0.25 | yes | `rank-subwoofer-dasher-regional-s3` (`59–86`) |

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

## 5. Showcase & Next Step

All `41` packed `physics3d` MuJoCo replays and all `7` interactive study pages are published in [`docs/concept/index.html`](../docs/concept/index.html) (`5` `solo-*`, `8` `opp-stage-*`, `8` `opp-human-*`, `15` `opp-amp-*`, `5` `rank-*`; `0` violations).

- **Leading candidates for `concept:select`:** **`under-stage-pivot`** (`#2` in 3D `ranking` with highest RP `2.25`, `#1` candidate in `partners` at `+11.70` / `3.00` RP and `+23.0` `same-role`, `#1` in `sweeps` at `+22.0`, `#2` in `stage-climb-ensemble` at `+30.00` / `2.833` RP, `3`-feature simplicity) vs. **`low-turret`** (`#1` separated leader in `stage-climb-ensemble` at `+33.83` / `2.833` RP, `#1` candidate in `solo-scoring` at `+50.67`, positive in `amp-coop-alliance`, contingent on hitting `>= 0.88–0.92` moving shot accuracy) vs. **`turret-wing`** (`#1` raw margin in 3D `ranking` at `−1.50` and `speaker-vs-amp-coop` at `+21.11`, but drops `ENSEMBLE RP` without a `STAGE` climb).
- **`subwoofer-dasher`** is recommended dropped (`−19.75` in 3D `ranking`, `0.25` RP, `+4.5` in `sweeps`).
