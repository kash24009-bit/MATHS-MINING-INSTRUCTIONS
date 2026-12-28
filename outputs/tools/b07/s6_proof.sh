#!/bin/bash
# s6_proof.sh <cc> [next cc] : compare the blind codes, proof when every disagreement has a ruling, save; then the next sheet
U=S6-CH$1-2022; cd /home/user/maths-mining-instructions
python3 outputs/tools/check_s6.py compare --unit $U; cat outputs/logs/s6check/${U}__DISAGREE.csv
python3 outputs/tools/check_s6.py proof --unit $U | tail -3 || exit 1
python3 outputs/tools/mat_pairs.py --chapter $1 --apply
cp /home/claude/scripts/s6_*.sh /home/claude/scripts/s6_groups_2022.py /home/claude/render/BRIEF-S6-2022.md /home/claude/render/BRIEF-BLIND-2022.md outputs/tools/b07/
[ -n "$2" ] && /home/claude/scripts/s6_sheet.sh $2
python3 /home/claude/mat_gate.py checkpoint --message "S6 $U proof and pairs" | tail -2 | head -1
