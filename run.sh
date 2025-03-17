#!/bin/bash

LOGFILE="script_log.txt"
> "$LOGFILE"  # Clear previous log file

# scripts=("CoT_run.py" "ITG_run.py" "RD_run.py" "SDE_run.py")
scripts=("CoT_run.py" "ITG_run.py")

for script in "${scripts[@]}"
do
    echo "Running $script..." | tee -a "$LOGFILE"
    python "$script" 0 10
    if [ $? -eq 0 ]; then
        echo "$script completed successfully." | tee -a "$LOGFILE"
    else
        echo "$script encountered an error!" | tee -a "$LOGFILE"
    fi
    echo "------------------------" >> "$LOGFILE"
done
