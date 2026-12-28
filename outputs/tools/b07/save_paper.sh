#!/bin/bash
# save_paper.sh <pid> <S3|S4> : notes, logs copy, gate commit
set -e
cd /home/user/maths-mining-instructions
U=/home/claude/render/$1; L=outputs/logs/units
[ -f $U/RETURN.md ] && cp $U/RETURN.md $L/$1-$2-RETURN.md
[ -f $U/NOTES-DRAFT.md ] && cp $U/NOTES-DRAFT.md $L/$1-$2-NOTES-DRAFT.md && python3 outputs/tools/mat_notes_apply.py --draft $U/NOTES-DRAFT.md --year 2022
[ "$2" = S4 ] && python3 /home/claude/scripts/shuffle_same.py $1
# duplicate formula/figure rows (B07: G check does not catch them)
python3 - "$1" <<'P'
import csv,sys,os,collections
for t,k in (('FORMULAE',('instance_id','role','formula')),('FIGURES',('instance_id','description')),('INSTANCES',('instance_id',))):
    f=f'/home/claude/vault/work/{sys.argv[1]}__{t}.csv'
    if os.path.exists(f):
        c=collections.Counter(tuple(r[x] for x in k) for r in csv.DictReader(open(f)))
        d=[x for x,n in c.items() if n>1]
        if d: print('DUPLICATE',t,d[:5]); sys.exit(1)
P
python3 /home/claude/mat_gate.py commit $1 --stage $2 --single-read | grep -v '^ *$' | cut -c1-400 | tail -8
# syllabus_status check (MB2-1)
python3 - "$1" <<'P'
import sys; sys.path.insert(0,'/home/claude'); import pyqkit as K
V='/home/claude/vault'; S={t['topic_id']:t['status'] for t in K.table(V,'j/SYLLABUS.csv')}
R=[r for r in K.table(V,'l1/INSTANCES.csv') if r['paper_id']==sys.argv[1]]
bad=[r['instance_id'] for r in R if S.get(r['topic_id'])!=r['syllabus_status']]
import collections
print('rows',len(R),'origin',sum(r['rel']=='origin' for r in R),'| topics off',bad,'| chapters',dict(sorted(collections.Counter(r['chapter'] for r in R).items())),'| deleted',[r['instance_id'].split('-',3)[-1] for r in R if r['syllabus_status']!='IN'])
P
