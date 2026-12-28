#!/bin/bash
# prep_sib.sh <pid> <fid> <series>
cd /home/user/maths-mining-instructions; mkdir -p /home/claude/render/$1
python3 outputs/tools/mat_s4_prep.py --pid $1 --fid $2 --series $3 --out /home/claude/render/$1/PREP.md
grep '^Summary\|^located' /home/claude/render/$1/PREP.md
