# 2024 CRESCENDO robot project (proof of concept)

Conceptual design reboot for a 2024 CRESCENDO robot on season `2024` (`event.regional-district`, `QUALIFICATION` matches; `concept:check` and showcase verified on kernel revision `a52d8fc8b7bbe454fcaf7cacadb247ecffe8efa3`). Everything here is modelled in 3D MuJoCo and kinematic simulation; no physical robot has been built yet, and team concept selection (`concept:select`) is still pending.

## Summary

- **Role:** Independent full-field `NOTE` cycler prioritizing `AUTO` Speaker, `SOURCE`-fed Teleop `SPEAKER` / `AMP` Coopertition & Amplification cycles, and Endgame `STAGE` chain climb ([`kickoff/strategy.md`](kickoff/strategy.md), [`kickoff/conops.md`](kickoff/conops.md)).
- **Candidates (`concept:check` `5/5` valid):** [`under-stage-pivot`](kickoff/concepts/under-stage-pivot.json), [`low-turret`](kickoff/concepts/low-turret.json), [`turret-wing`](kickoff/concepts/turret-wing.json), [`subwoofer-dasher`](kickoff/concepts/subwoofer-dasher.json), and [`stage-trap-climber`](kickoff/concepts/stage-trap-climber.json), compared against the seeded reference [`median-cycler`](kickoff/bots/median-cycler.json).
- **Solo 3D Foundation (`physics3d --strict-qc`):** `15/15` matches passed QC (`0` rule violations) and `5/5` `soloExpectation` checks passed ([`kickoff/solo-evaluation.md`](kickoff/solo-evaluation.md), [`kickoff/results/solo-scoring.json`](kickoff/results/solo-scoring.json)).
- **Per-Opportunity 3D Studies (`physics3d --strict-qc`):**
  - [`speaker-vs-amp-coop`](kickoff/results/speaker-vs-amp-coop.json) (`45` 3D matches): `turret-wing` (`+21.11` overall) and `low-turret` (`+16.56`, `2.445` RP, `+0.67` in `amp-coop-alliance`) lead live Amplification + Coopertition switching.
  - [`stage-climb-ensemble`](kickoff/results/stage-climb-ensemble.json) (`30` 3D matches): `low-turret` (`+33.83`, `2.833` RP, separated) and `under-stage-pivot` (`+30.00`, `2.833` RP) lead; omitting the climb drops `turret-wing` to `1.667` RP (`−4.33` in `stage-ensemble`).
  - [`human-source-routes`](kickoff/results/human-source-routes.json) (`24` 3D matches): `8/8` packed 3D replays pass `matchQc.humanPlayers` (`0` violations).
- **Gated Comparative Studies (`--require-solo-foundation --strict-qc`):**
  - **3D `ranking`** (`20` `physics3d` matches on [`regional.json`](kickoff/scenarios/regional.json)): `turret-wing` (`−1.50`, `1.75` RP), `under-stage-pivot` (`−2.50`, `2.25` RP), `low-turret` (`−4.00`, `2.25` RP), `reference` (`−8.25`, `1.25` RP), `subwoofer-dasher` (`−19.75`, `0.25` RP).
  - **`partners`** (`50` matches across `weak`, `mid`, `strong`, `mixed`, `same-role`): `reference` (`+11.90`, `2.80` RP) and `under-stage-pivot` (`+11.70`, `3.00` RP, `+23.0` `same-role`) lead versatility.
  - **`sweeps`** (`62` matches): `under-stage-pivot` leads at `+22.0` (`3.5` RP) with break-even bounds `>= 4.46 m/s` top speed and `>= 0.848` stationary accuracy; `low-turret` scales steeply with moving-shot accuracy (`0.60 -> +3.0` to `0.92 -> +18.0`).
- **Recommendation ([`kickoff/conceptual-design.md`](kickoff/conceptual-design.md)):** Shortlist `under-stage-pivot`, `low-turret`, and `turret-wing` for team decision; drop `subwoofer-dasher`.

## Showcase & Workflow

- **Interactive Showcase:** [`docs/index.html`](docs/index.html) -> [`docs/concept/index.html`](docs/concept/index.html) publishes `17` packed 3D MuJoCo match replays (`docs/concept/replays/manifest.json`) and all `7` interactive study pages (`docs/concept/studies/`).
- **Workflow Index:** [`docs/workflow.md`](docs/workflow.md).
