#!/bin/bash

ROOT="$(cd "$(dirname "$0")" && pwd)"
RESULTS="$ROOT/results"

cd /workspaces/ns-3 || exit 1

for seed in $(seq 1 10); do
 for ue in $(seq 1 6); do
  for mode in 0 1; do

   tag="ue${ue}_mode${mode}_seed${seed}"

   if grep -q "Mean flow delay:" "$RESULTS/$tag" 2>/dev/null; then
     echo "Skipping completed: $tag"
     continue
   fi

   echo "Running: $tag"

   if /usr/bin/python3 ./ns3 run --no-build \
   "final-traffic --gNbNum=2 --ueCount=$ue --simTime=2s --poisson=$mode --RngRun=$seed --simTag=$tag --outputDir=$RESULTS" \
   > "$RESULTS/$tag.log" 2>&1; then

     echo "Finished: $tag"

   else

     echo "FAILED: $tag"
     echo "$tag" >> "$RESULTS/failed_runs.txt"

   fi

  done
 done
done

echo "ALL SIMULATION ATTEMPTS FINISHED"
