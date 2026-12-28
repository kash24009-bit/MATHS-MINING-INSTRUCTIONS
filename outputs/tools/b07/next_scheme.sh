#!/bin/bash
# next_scheme.sh <prev pid> <prev code> <pid> <code> <fid> <pages> [origin fid] [origin pages]
set -e
bash /home/claude/scripts/save_scheme.sh $1 $2
/home/claude/scripts/prep_scheme.sh $3 $5 $6 $7 $8 | grep -i located || true
python3 /home/claude/scripts/unit_scheme.py $3 $4 $5 $6
