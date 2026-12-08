#!/usr/bin/env bash
# Paired endgame runs: under-stage-pivot as B1 in the regional scenario, seeds 1-4, three closing plans.
# Usage (from the project root, with P set to the Agent FRC plugin root and FRC_GAME_RUNTIME/PYTHON set):
#   bash experiments/endgame/run.sh
set -u
run() { # plan behavior
  for seed in $(seq 1 ${SEEDS:-4}); do
    node "$P/scripts/concept-rehearsal.mjs" match --scenario kickoff/scenarios/regional.json --mode kinematic --seed "$seed" \
      --swap-bot B1=kickoff/concepts/under-stage-pivot.json --swap-behavior "B1=$2" \
      --json-out "artifacts/endgame-runs/$1-s$seed.json" > /dev/null 2>&1 || echo "failed $1 seed $seed"
  done
}
run no-climb kickoff/behaviors/project-cycler.json &
run climb-at-15 kickoff/behaviors/project-cycler-climb.json &
run climb-at-25 experiments/endgame/behaviors/climb-at-25.json &
wait
