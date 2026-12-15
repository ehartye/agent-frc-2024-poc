# Strategy Brief: 2024 CRESCENDO Regional / District Qualification

- **Role selection:** [`role-selection.json`](role-selection.json) (`cycler.primary`, independent `NOTE` cycler with `AMP` Coopertition / Amplification support and `STAGE` climb)
- **Game & rules basis:** Season `2024` (`CRESCENDO`), kernel revision `2418630d644f0159671d6830879f1d8c727abe6e`, `event.regional-district`, `QUALIFICATION` matches.

## 1. Strategic Priorities

1. **AUTONOMOUS preload + Spike Mark cycle (`leave` + `AUTO SPEAKER` `5 pts/NOTE`)**: Score the preloaded `NOTE`, leave the starting zone (`2 pts`), and clear nearby Wing Spike Mark `NOTES` before crossing to Teleop.
2. **Primary `SPEAKER` + `SOURCE` cycling (`2 pts` unamplified, `5 pts` amplified)**: Feed cleanly from the alliance `SOURCE` chute (`3` slots across `1.911 m`, `2` human feeders) or `STAGE`/Midline floor `NOTES`, minimizing idle queue time against same-role partners.
3. **Coopertition + `AMP` timing (`1 pt/NOTE`, enables `45 -> 30` Coopertition threshold / `2` `AMP` `NOTES` -> `10 s` Amplification)**: Shift to `AMP` scoring (`0.889 m` pocket) when FMS store/Amplify windows make `SPEAKER` multipliers pay off (`2` vs `5` `pts/NOTE`), advancing toward `MELODY RP` (`18` `NOTES` uncoopertited, `15` with Coopertition).
4. **Endgame `STAGE` Chain Climb (`ONSTAGE` `3 pts`, `HARMONY` `+2 pts`, `TRAP` `5 pts`, `ENSEMBLE RP` at `10` Stage points with `>= 2` `ONSTAGE` robots)**: Clear the `0.711 m` `STAGE` underpass where possible during Teleop and climb onto an open `STAGE` chain when `ENDGAME` opens; missing the climb sacrifices `ENSEMBLE RP` directly in 3D trials (`stage-climb-ensemble`).

## 2. Proposal Checks & R1 3D Validation

- **Static & baseline probes:** [`meta/meta-matrix.md`](meta/meta-matrix.md), [`evidence/proposal-amp-speaker-climb.txt`](evidence/proposal-amp-speaker-climb.txt), and [`evidence/amp-first-probe.json`](evidence/amp-first-probe.json).
- **What R1 3D MuJoCo studies resolved:** Earlier kinematic builds could not evaluate full Amplification windows or `STAGE` climb physics cleanly. On kernel `2418630d644f0159671d6830879f1d8c727abe6e` with `physics3d --strict-qc`:
  - `speaker-vs-amp-coop` (`45` matches) exercises live `AMP`, Coopertition, and Amplify switching with `0` rule violations (`22.2%` `MELODY RP`, `28.9%` `ENSEMBLE RP`).
  - `stage-climb-ensemble` (`30` matches) demonstrates direct `ENSEMBLE RP` impact (`2.833` mean RP for `low-turret` and `under-stage-pivot` vs `1.667` RP for non-climbing `turret-wing`).
  - `human-source-routes` (`24` matches) confirms legal `SOURCE` chute human delivery (`matchQc.humanPlayers` pass, inward-facing `>= 0.963`).

## 3. What Would Disconfirm This Strategy

- A `cycle`-focused robot that loses to the seeded median cycler (`median-cycler`) alongside strong or same-role partners, or fails to hold `>= 0.85` stationary / `>= 0.88` moving shot accuracy in 3D sensitivity sweeps (`conceptual-design.md`).
