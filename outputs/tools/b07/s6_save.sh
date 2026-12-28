#!/bin/bash
# s6_save.sh <cc> : proof check before the commit, the commit, the blind sample, the pairs of codes met by 2022 rows
set -e; U=S6-CH$1-2022; cd /home/user/maths-mining-instructions
python3 outputs/tools/check_s6.py pre --unit $U | grep -v '^PASS' || true
grep -q '^FAIL' outputs/logs/s6check/${U}__PRECHECK.txt && { echo "PRE FAIL"; exit 1; }
cp /home/claude/render/$U-WHY.csv outputs/logs/s6check/${U}__WHY.csv
python3 /home/claude/mat_gate.py commit $U --stage OTHER --no-progress | grep -v Dash | cut -c1-240 | tail -4
python3 /mnt/project/mat_s6.py coverage | grep 2022
python3 outputs/tools/check_s6.py sample --unit $U
python3 outputs/tools/mat_pairs.py --chapter $1 --codes --year 2022
