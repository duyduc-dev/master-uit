#!/bin/sh
# Train both models on Imagenette in rounds of 100 epochs. Each round starts from the weights of the
# round before (with a new learning-rate schedule) and keeps its own results:
#   round 1: runs/imagenette/   round 2: runs/imagenette_round2/   round 3: runs/imagenette_round3/
# Finished runs are skipped and an interrupted run continues, so run this again after a stop.
#   caffeinate -i sh continue_imagenette.sh [last round, default 3]
set -e
cd "$(dirname "$0")"
last=${1:-3}
round=1
previous=""
while [ "$round" -le "$last" ]; do
    if [ "$round" -eq 1 ]; then name=imagenette; else name=imagenette_round$round; fi
    for model in repvit_m0_9 mobilenet_v3_large; do
        if [ -f "runs/$name/$model/metrics.json" ]; then
            echo "round $round, $model: already finished"
            continue
        fi
        echo "round $round, $model"
        if [ -z "$previous" ]; then
            uv run python -u -W ignore train_imagenette.py --model $model --run-name $name
        else
            uv run python -u -W ignore train_imagenette.py --model $model --run-name $name \
                --init "runs/$previous/$model/last.pt"
        fi
    done
    previous=$name
    round=$((round + 1))
done
echo "all rounds up to $last finished"
