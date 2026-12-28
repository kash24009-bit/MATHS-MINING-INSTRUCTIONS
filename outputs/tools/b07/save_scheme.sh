#!/bin/bash
# save_scheme.sh <pid> <code e.g. 65/1/1>
set -e
cd /home/user/maths-mining-instructions
U=/home/claude/render/$1-S5; L=outputs/logs/units
[ -f $U/RETURN.md ] && cp $U/RETURN.md $L/$1-S5-RETURN.md
[ -f $U/NOTES-DRAFT.md ] && cp $U/NOTES-DRAFT.md $L/$1-S5-NOTES-DRAFT.md && python3 outputs/tools/mat_notes_apply.py --draft $U/NOTES-DRAFT.md --year 2022
python3 - "$1" "$2" <<'P'
import sys,re
pid,code=sys.argv[1:]; d=open(f'/home/claude/render/{pid}-S5/NOTES-DRAFT.md').read()
m=re.search(r'^## conventions[^\n]*\n(.*?)(?=^## (?:notes|qqueue)|\Z)',d,re.S|re.M)
c='/home/claude/vault/CONVENTIONS.md'; h=f'## 2026-12-28 · Examiner instructions 2022, {code} (B07)'
if m and m.group(1).strip() and h not in open(c).read():
    body='\n'.join(l for l in m.group(1).strip().split('\n') if not l.startswith('## '))
    open(c,'a').write('\n'+h+'\n'+body.strip()+'\n'); print('conventions entry filed',len(body))
P
python3 - "$1" <<'P'
import csv,sys,os,collections
sys.path.insert(0,'/home/claude'); import pyqkit as K
V='/home/claude/vault'; pid=sys.argv[1]
c=collections.Counter(); f=f'{V}/work/{pid}__STEP-AWARDS.csv'
A=list(csv.DictReader(open(f))); d=[k for k,n in collections.Counter((r['instance_id'],r['step_no']) for r in A).items() if n>1]
if d: print('DUPLICATE step',d[:5]); sys.exit(1)
I={r['instance_id']:r for r in K.table(V,'l1/INSTANCES.csv')}
s=collections.defaultdict(float)
for r in A: s[r['instance_id']]+=float(r['marks'])
own=[i for i in s if I[i]['rel']=='shuffle']; miss=[r['instance_id'] for r in I.values() if r['paper_id']==pid and r['rel']=='origin' and r['instance_id'] not in s]
q=collections.defaultdict(float); mk={}
for i,v in s.items(): k=(I[i]['q_no'],I[i]['side']); q[k]+=v; mk[k]=I[i]['q_marks_printed']
off=[(k,v,mk[k]) for k,v in q.items() if abs(v-float(mk[k]))>1e-9]
print('lines',len(A),'on',len(s),'rows | own lines on shuffles',own,'| origin rows without lines',miss,'| sums off (parts of a shared question may be partial)',off)
P
python3 /home/claude/mat_gate.py commit $1 --stage S5 --single-read --progress "Y2022 S5 scheme $2 (" | cut -c1-400 | grep -v Dashboard | tail -7
