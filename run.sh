#!/bin/bash

LOGFILE="script_log.txt"
> "$LOGFILE"  # Clear previous log file

# Validate arguments
if [ "$#" -ne 2 ]; then
    echo "Usage: $0 <start_index> <end_index>"
    exit 1
fi

START_INDEX=$1
END_INDEX=$2

MODES=("REGULAR" "SYMMETRIC")
 scripts=("CoT_run.py" "ITG_run.py" "RD_run.py" "SDE_run.py")

for MODE in "${MODES[@]}"; do
    for script in "${scripts[@]}"; do
        echo "Running $script with mode: $MODE, start_index: $START_INDEX, end_index: $END_INDEX" | tee -a "$LOGFILE"
        python "$script" "$MODE" "$START_INDEX" "$END_INDEX"

        if [ $? -eq 0 ]; then
            echo "$script completed successfully for mode: $MODE" | tee -a "$LOGFILE"
        else
            echo "$script encountered an error for mode: $MODE" | tee -a "$LOGFILE"
        fi

        echo "------------------------" >> "$LOGFILE"
    done
done