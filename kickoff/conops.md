# Concept of Operations (ConOps): 2024 CRESCENDO Candidates

All candidate behaviors execute the [provisional strategy](strategy.md) on the native 2024 field (kernel revision `2418630d644f0159671d6830879f1d8c727abe6e`, `G408` possession cap `1 NOTE`, `STAGE` lowest overhead clearance `0.711 m`). All performance values remain `assumed` premises until verified in CAD and on hardware.

## 1. Nominal Match Cycle Walk

1. **Match Start & `AUTO` (`0–15 s`):** Start inside the `ROBOT STARTING ZONE` (`G303`), score the preloaded `NOTE` into the `SPEAKER` (`5 pts`), clear the starting line (`LEAVE` `2 pts`), and intake + score accessible Wing Spike Marks before returning toward the alliance `WING`/`SOURCE` lanes.
2. **Intake (`SOURCE` & Floor):** In `SOURCE`-fed cycles, pick from the native `3`-slot alliance chute (`1.911 m` span, `2` human players) or nearby loose `NOTES`. Ground intake width is `0.60 m` (`0.25–0.35 s` pickup cadence).
3. **Transit (`STAGE` underpass vs. perimeter):** Candidates with stowed height `<= 0.62 m` (`under-stage-pivot`, `low-turret`, `subwoofer-dasher`, `stage-trap-climber`, and `median-cycler`) drive straight under the `0.711 m` `STAGE` truss along interior corridors; `turret-wing` (`0.84 m` stowed) routes around the `STAGE` perimeter.
4. **Score (`SPEAKER` vs. `AMP`):** Shoot `NOTES` into the `SPEAKER` (`2.041 m` opening; `2 pts`, or `5 pts` when Amplified) or lob throttled `NOTES` (`2.0 m/s` lower bound) into the `AMP` pocket (`0.889 m`; `1 pt`) when `FMS` Amplification / Coopertition triggers.
5. **Endgame (`STAGE` climb, last `20 s`):** Drive into an unoccupied `STAGE` bay, latch onto an open chain (`2.0 s` climb, `0.75–0.78 m` lift height for climbers), and stay `ONSTAGE` (`3 pts` toward the `10`-pt `ENSEMBLE RP` threshold).
6. **Fallback:** Drive to the protected `SUBWOOFER` face or execute defensive zone containment (`defend_zone`) if a `SOURCE` lane or scoring target is temporarily blocked by a partner.

## 2. Candidate Pool & Key Cycle Trades

| Candidate | Stowed / Max Height (`m`) | `STAGE` Underpass | Drive (`m/s`, `m/s²`) | Shooter Band & Aim | Moving Shots | Endgame | Solo 3D Mean (`solo-scoring`) | 3D Ranking Mean (`regional`) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [`under-stage-pivot`](concepts/under-stage-pivot.json) | `0.60 / 0.95` | **Yes** | `4.6`, `5.0` | `2.0–14.0 m/s`, `25–60°` pivot | Stop (`0.92`) | `ONSTAGE` (`2.0 s`) | `48.00` (`2.0` RP) | `−2.50` (`2.25` RP) |
| [`low-turret`](concepts/low-turret.json) | `0.60 / 0.95` | **Yes** | `4.4`, `4.5` | `2.0–9.0 m/s`, `35–65°`, `±180°` | `<= 2.5 m/s` (`0.90 / 0.80`) | `ONSTAGE` (`2.0 s`) | `50.67` (`2.0` RP) | `−4.00` (`2.25` RP) |
| [`turret-wing`](concepts/turret-wing.json) | `0.84 / 1.15` | No (perimeter) | `4.38`, `4.1` | `2.0–7.2 m/s`, `35–65°`, `±180°` | `<= 1.1 m/s` (`0.95 / 0.88`) | None | `49.00` (`2.0` RP) | **`−1.50`** (`1.75` RP) |
| [`subwoofer-dasher`](concepts/subwoofer-dasher.json) | `0.52 / 0.90` | **Yes** | `5.0`, `5.2` | `2.0–7.6 m/s`, fixed `62°` | Stop (`0.97`) | `ONSTAGE` (`2.0 s`) | `47.33` (`2.0` RP) | `−19.75` (`0.25` RP) |
| [`stage-trap-climber`](concepts/stage-trap-climber.json) | `0.60 / 1.18` | **Yes** | `4.5`, `4.6` | `2.5–14.0 m/s`, `22–68°` + `TRAP` | Stop (`0.85`) | `ONSTAGE` + `TRAP` (`2.0 s`) | — | — (`stage-climb-ensemble`: `24.67`, `2.5` RP) |
| [`reference` (`median-cycler`)](bots/median-cycler.json) | `0.62 / 1.122` | **Yes** | `4.4`, `4.5` | `5.4–14.0 m/s`, `25–65°`, `±120°` | `<= 2.5 m/s` (`0.94 / 0.86`) | `ONSTAGE` (`2.0 s`) | `52.33` (`2.0` RP) | `−8.25` (`1.25` RP) |
