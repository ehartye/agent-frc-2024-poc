# Preliminary Design Handoff: Under-STAGE Pivot

- **Handoff ID:** `ph-1-0-157462d9c4`
- **Mode:** `promoted`
- **Preliminary Release:** `1.0`
- **Issue:** `under-stage-pivot-1.0`
- **Gate Verdict:** `layout-checked`
- **Upstream Concept Handoff:** `ch-under-stage-pivot-d53926e63b`

## Envelope & Datums (mm)
- pose: stowed
- posesChecked: stowed,intake_deployed,aimed_speaker,aimed_subwoofer,endgame_climb
- stowedHeightMm: 593.23
- maxHeightMm: 885
- frameLengthMm: 700
- frameWidthMm: 700
- bumperLengthMm: 860
- bumperWidthMm: 860
- maxReachMm: 155.996
- stowedBoundsMm: -430,-430,0,430,430,593.23
- maxBoundsMm: -430,-430,0,505.996,430,885

## Motion Contract
- Motions (7): acquire, transfer, deliver_speaker, reset_arm, endgame_climb, park, service_intake
- Mission Cases: 2
- Displaced Control: bumper_front vs intake_arm_l during acquire

## Bench Tests
- **stage-chain-latch-bench**: Successful single-pass chain latch and 5 s suspension hold rate (pass 0.9, fail 0.7 ratio)

## First Work Items
- **Plan and run bench test: stage-chain-latch-bench**: Successful single-pass chain latch and 5 s suspension hold rate (pass 0.9, fail 0.7 ratio)
