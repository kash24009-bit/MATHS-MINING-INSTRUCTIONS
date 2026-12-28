#!/bin/bash
# prep_scheme.sh <pid> <fid> <npages> [origin fid] [origin pages]
cd /home/user/maths-mining-instructions; U=/home/claude/render/$1-S5; mkdir -p $U
if [ -n "$4" ]; then X="--origin-scheme $4 --origin-pages 1-$5"; fi
python3 outputs/tools/mat_s5_prep.py --pid $1 --scheme $2 --pages 1-$3 $X --out $U/PREP.md | tail -1
python3 /mnt/project/mat_marks.py --fid $2 --pages 3-$3 --out $U/PREP.md | tail -1
grep -m2 -i located $U/PREP.md
python3 -c "
import sys; sys.path.insert(0,'/home/claude'); import pyqkit as K
n=max(int(e['errata_id'][-3:]) for e in K.table('/home/claude/vault','l1/ERRATA.csv',errata=False) if e['errata_id'].startswith('ER-B07-')); print('next ER-B07-%03d'%(n+1))
e=[f['formula_id'] for f in K.table('/home/claude/vault','l1/FORMULAE.csv') if f['formula_id'].startswith('EQ-$1-')]; print('last',max(e))"
