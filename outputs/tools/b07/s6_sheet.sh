#!/bin/bash
# s6_sheet.sh <cc> : the sheet of a chapter's unsorted rows, unit S6-CH<cc>-2022 (year in the name, never a clock time, so no older proof file can be overwritten)
U=S6-CH$1-2022; cd /home/user/maths-mining-instructions
ls outputs/logs/s6check/$U* /home/claude/vault/work/done/$U* 2>/dev/null | grep -q . && { echo "STOP: files of unit $U exist already"; exit 1; }
python3 - $1 <<'P'
import sys; sys.path.insert(0,'/home/claude'); import pyqkit as K
V='/home/claude/vault'; c={r['instance_id'] for r in K.table(V,'j/CLASSIFY.csv')}
ids=[r['instance_id'] for r in K.table(V,'l1/INSTANCES.csv') if r['chapter']==sys.argv[1] and r['rel']=='origin' and r.get('vi_alt')!='y' and r['instance_id'] not in c]
open(f'/home/claude/render/ids-{sys.argv[1]}.txt','w').write('\n'.join(ids)+'\n'); print(len(ids),'origin rows without a code')
P
python3 /mnt/project/mat_s6.py sheet --chapter $1 --ids /home/claude/render/ids-$1.txt --unit $U
python3 outputs/tools/mat_full.py --unit $U > /home/claude/vault/work/${U}__FULL.md; tail -1 /home/claude/vault/work/${U}__FULL.md
