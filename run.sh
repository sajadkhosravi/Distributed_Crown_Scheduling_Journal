#!/bin/bash

LOGFILE="combinations_log.txt"
> "$LOGFILE"  # Clear previous log file

options1=("SAME" "ADD_EDGE")
options2=("STRICT" "RELAXED")
options3=("LOOSE" "MODERATE" "TIGHT")
options4=("CONST" "DYNAMIC")
options5=("ILP" "SAST")

for opt1 in "${options1[@]}"; do
  for opt2 in "${options2[@]}"; do
    for opt3 in "${options3[@]}"; do
      for opt4 in "${options4[@]}"; do
        for opt5 in "${options5[@]}"; do
          echo "Running: python3 run.py $opt1 $opt2 $opt3 $opt4 $opt5" | tee -a "$LOGFILE"
          python3 SDE_run.py "$opt1" "$opt2" "$opt3" "$opt4" "$opt5"
          if [ $? -eq 0 ]; then
              echo "Success: $opt1 $opt2 $opt3 $opt4 $opt5" | tee -a "$LOGFILE"
          else
              echo "Failed:  $opt1 $opt2 $opt3 $opt4 $opt5" | tee -a "$LOGFILE"
          fi
          echo "----------------------------------------" >> "$LOGFILE"
        done
      done
    done
  done
done
